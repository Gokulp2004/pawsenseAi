"""
FAISS Index Manager — Build, save, load, and query FAISS indexes
for fast semantic similarity search over veterinary Q&A datasets.
"""
import os
import json
import numpy as np

try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False


class FAISSIndexManager:
    """Manages FAISS indexes for pet care and cattle care Q&A datasets."""

    def __init__(self, index_dir: str = None):
        from config import FAISS_INDEX_DIR
        self.index_dir = index_dir or FAISS_INDEX_DIR
        os.makedirs(self.index_dir, exist_ok=True)
        self.indexes = {}      # category -> faiss.Index
        self.datasets = {}     # category -> list of {input, output}

    def build_index(self, category: str, embeddings: np.ndarray, dataset: list):
        """Build a FAISS inner-product index from embeddings."""
        if not FAISS_AVAILABLE:
            # Fallback: store raw embeddings for brute-force numpy search
            self.indexes[category] = embeddings
            self.datasets[category] = dataset
            return

        dim = embeddings.shape[1]
        # Normalize for cosine similarity via inner product
        faiss.normalize_L2(embeddings)
        index = faiss.IndexFlatIP(dim)
        index.add(embeddings)
        self.indexes[category] = index
        self.datasets[category] = dataset

    def save_index(self, category: str):
        """Persist a FAISS index and its dataset to disk."""
        if category not in self.indexes:
            return

        idx_path = os.path.join(self.index_dir, f"{category}.index")
        data_path = os.path.join(self.index_dir, f"{category}_data.json")

        if FAISS_AVAILABLE and isinstance(self.indexes[category], faiss.Index):
            faiss.write_index(self.indexes[category], idx_path)
        else:
            np.save(idx_path + ".npy", self.indexes[category])

        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(self.datasets[category], f, ensure_ascii=False, indent=2)

    def load_index(self, category: str) -> bool:
        """Load a previously saved FAISS index from disk."""
        idx_path = os.path.join(self.index_dir, f"{category}.index")
        npy_path = idx_path + ".npy"
        data_path = os.path.join(self.index_dir, f"{category}_data.json")

        if not os.path.exists(data_path):
            return False

        with open(data_path, "r", encoding="utf-8") as f:
            self.datasets[category] = json.load(f)

        if FAISS_AVAILABLE and os.path.exists(idx_path):
            self.indexes[category] = faiss.read_index(idx_path)
            return True
        elif os.path.exists(npy_path):
            self.indexes[category] = np.load(npy_path)
            return True

        return False

    def search(self, category: str, query_embedding: np.ndarray, top_k: int = 3):
        """Search the index and return top-k results with scores."""
        if category not in self.indexes or category not in self.datasets:
            return []

        query = query_embedding.reshape(1, -1).astype("float32")

        if FAISS_AVAILABLE and isinstance(self.indexes[category], faiss.Index):
            faiss.normalize_L2(query)
            scores, indices = self.indexes[category].search(query, top_k)
            results = []
            for score, idx in zip(scores[0], indices[0]):
                if idx < len(self.datasets[category]) and idx >= 0:
                    results.append({
                        "score": float(score),
                        "index": int(idx),
                        "data": self.datasets[category][idx],
                    })
            return results
        else:
            # Numpy fallback for brute-force cosine similarity
            embeddings = self.indexes[category]
            norms_q = np.linalg.norm(query, axis=1, keepdims=True)
            norms_e = np.linalg.norm(embeddings, axis=1, keepdims=True)
            query_norm = query / (norms_q + 1e-10)
            emb_norm = embeddings / (norms_e + 1e-10)
            similarities = (query_norm @ emb_norm.T).flatten()
            top_indices = np.argsort(similarities)[::-1][:top_k]
            results = []
            for idx in top_indices:
                if idx < len(self.datasets[category]):
                    results.append({
                        "score": float(similarities[idx]),
                        "index": int(idx),
                        "data": self.datasets[category][idx],
                    })
            return results

    def has_index(self, category: str) -> bool:
        return category in self.indexes and category in self.datasets
