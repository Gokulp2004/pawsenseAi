"""
FLAN-T5 Training Pipeline — Standalone script for fine-tuning
FLAN-T5 on veterinary Q&A datasets using PyTorch.

Usage:
    python -m models.training_pipeline
"""
import os
import json
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM,
    get_linear_schedule_with_warmup,
)


class VetQADataset(Dataset):
    """PyTorch Dataset for veterinary Q&A data."""

    def __init__(self, data: list, tokenizer, max_input_len: int = 128, max_target_len: int = 384):
        self.data = data
        self.tokenizer = tokenizer
        self.max_input_len = max_input_len
        self.max_target_len = max_target_len

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        item = self.data[idx]
        input_text = item["input"]
        target_text = item["output"]

        source = self.tokenizer(
            input_text,
            max_length=self.max_input_len,
            padding="max_length",
            truncation=True,
            return_tensors="pt",
        )
        target = self.tokenizer(
            target_text,
            max_length=self.max_target_len,
            padding="max_length",
            truncation=True,
            return_tensors="pt",
        )

        labels = target["input_ids"].squeeze()
        labels[labels == self.tokenizer.pad_token_id] = -100

        return {
            "input_ids": source["input_ids"].squeeze(),
            "attention_mask": source["attention_mask"].squeeze(),
            "labels": labels,
        }


def load_combined_dataset(data_dir: str) -> list:
    """Load and combine all JSON datasets from the data directory."""
    combined = []
    for filename in os.listdir(data_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(data_dir, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    combined.extend(data)
    print(f"Loaded {len(combined)} total Q&A pairs from {data_dir}")
    return combined


def train(
    data_dir: str = None,
    output_dir: str = None,
    base_model: str = "google/flan-t5-base",
    epochs: int = 5,
    batch_size: int = 8,
    learning_rate: float = 3e-5,
    max_input_len: int = 128,
    max_target_len: int = 384,
):
    """Fine-tune FLAN-T5 on veterinary Q&A data."""
    from config import DATA_DIR, MODEL_DIR

    data_dir = data_dir or DATA_DIR
    output_dir = output_dir or MODEL_DIR

    # Load data
    all_data = load_combined_dataset(data_dir)
    if not all_data:
        print("No data found. Exiting.")
        return

    # Split into train/val (90/10)
    split_idx = int(len(all_data) * 0.9)
    train_data = all_data[:split_idx]
    val_data = all_data[split_idx:]
    print(f"Train: {len(train_data)}, Validation: {len(val_data)}")

    # Load tokenizer and model
    print(f"Loading base model: {base_model}")
    tokenizer = AutoTokenizer.from_pretrained(base_model)
    model = AutoModelForSeq2SeqLM.from_pretrained(base_model)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")
    model.to(device)

    # Create datasets and dataloaders
    train_dataset = VetQADataset(train_data, tokenizer, max_input_len, max_target_len)
    val_dataset = VetQADataset(val_data, tokenizer, max_input_len, max_target_len)

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False)

    # Optimizer and scheduler
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)
    total_steps = len(train_loader) * epochs
    scheduler = get_linear_schedule_with_warmup(
        optimizer, num_warmup_steps=0, num_training_steps=total_steps
    )

    # Training loop
    best_val_loss = float("inf")
    for epoch in range(epochs):
        # Train
        model.train()
        total_train_loss = 0
        for batch_idx, batch in enumerate(train_loader):
            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"].to(device)

            outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
            loss = outputs.loss
            total_train_loss += loss.item()

            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()
            scheduler.step()
            optimizer.zero_grad()

            if (batch_idx + 1) % 50 == 0:
                print(f"  Epoch {epoch+1}/{epochs} | Batch {batch_idx+1}/{len(train_loader)} | Loss: {loss.item():.4f}")

        avg_train_loss = total_train_loss / len(train_loader)

        # Validation
        model.eval()
        total_val_loss = 0
        with torch.no_grad():
            for batch in val_loader:
                input_ids = batch["input_ids"].to(device)
                attention_mask = batch["attention_mask"].to(device)
                labels = batch["labels"].to(device)

                outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
                total_val_loss += outputs.loss.item()

        avg_val_loss = total_val_loss / len(val_loader) if val_loader else 0
        print(f"Epoch {epoch+1}/{epochs} | Train Loss: {avg_train_loss:.4f} | Val Loss: {avg_val_loss:.4f}")

        # Save best model
        if avg_val_loss < best_val_loss:
            best_val_loss = avg_val_loss
            os.makedirs(output_dir, exist_ok=True)
            model.save_pretrained(output_dir)
            tokenizer.save_pretrained(output_dir)
            print(f"  ✅ Best model saved to {output_dir}")

    print(f"\n🎉 Training complete! Best validation loss: {best_val_loss:.4f}")
    print(f"Model saved to: {output_dir}")


if __name__ == "__main__":
    train()
