"""
Model Manager — Handles FLAN-T5 model loading with fallback logic.
Tries finetuned model first, falls back to base google/flan-t5-base.
"""
import os
import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


class ModelManager:
    """Loads and manages the FLAN-T5 model and tokenizer."""

    def __init__(self):
        from config import MODEL_DIR, BASE_MODEL_NAME
        self.model_dir = MODEL_DIR
        self.base_model_name = BASE_MODEL_NAME
        self.tokenizer = None
        self.model = None
        self.model_source = None  # "finetuned" or "base"

    @st.cache_resource
    def _load_model(_self):
        """Load model with fallback: finetuned → base HuggingFace."""
        tokenizer = None
        model = None
        source = None

        # Try 1: Load finetuned local model
        if os.path.isdir(_self.model_dir):
            config_exists = os.path.exists(os.path.join(_self.model_dir, "config.json"))
            if config_exists:
                try:
                    tokenizer = AutoTokenizer.from_pretrained(_self.model_dir)
                    model = AutoModelForSeq2SeqLM.from_pretrained(_self.model_dir)
                    source = "finetuned"
                    return tokenizer, model, source
                except Exception as e:
                    st.warning(f"Could not load finetuned model: {e}")

        # Try 2: Load base model from HuggingFace
        try:
            st.info(f"Loading base model: {_self.base_model_name}...")
            tokenizer = AutoTokenizer.from_pretrained(_self.base_model_name)
            model = AutoModelForSeq2SeqLM.from_pretrained(_self.base_model_name)
            source = "base"
            return tokenizer, model, source
        except Exception as e:
            st.error(f"Failed to load any model: {e}")
            return None, None, None

    def load(self):
        """Load the model and tokenizer."""
        self.tokenizer, self.model, self.model_source = self._load_model()
        return self.is_loaded()

    def is_loaded(self) -> bool:
        return self.tokenizer is not None and self.model is not None

    def generate_answer(self, prompt: str, max_length: int = 256, num_beams: int = 4) -> str:
        """Generate an answer given a prompt."""
        if not self.is_loaded():
            return "⚠️ Model not loaded. Please check the configuration."

        try:
            inputs = self.tokenizer(
                prompt,
                return_tensors="pt",
                padding=True,
                truncation=True,
                max_length=512,
            )
            output = self.model.generate(
                input_ids=inputs["input_ids"],
                attention_mask=inputs["attention_mask"],
                max_length=max_length,
                num_beams=num_beams,
                repetition_penalty=1.5,
                no_repeat_ngram_size=3,
                early_stopping=True,
            )
            answer = self.tokenizer.decode(output[0], skip_special_tokens=True)
            return answer if answer.strip() else "I'm not sure about that. Please try rephrasing your question."
        except Exception as e:
            return f"Error generating response: {e}"

    def get_model_info(self) -> dict:
        """Return information about the loaded model."""
        return {
            "loaded": self.is_loaded(),
            "source": self.model_source,
            "model_dir": self.model_dir,
            "base_model": self.base_model_name,
        }
