"""
Semantic Search Engine — Combines MiniLM embeddings with FAISS
for category-aware veterinary Q&A retrieval.
"""
import json
import os
import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer

from search.faiss_index import FAISSIndexManager


class SemanticSearchEngine:
    """Loads datasets, encodes them with MiniLM, indexes with FAISS, and searches."""

    def __init__(self, embedding_model_name: str = None):
        from config import EMBEDDING_MODEL_NAME
        self.model_name = embedding_model_name or EMBEDDING_MODEL_NAME
        self.embedder = None
        self.index_manager = FAISSIndexManager()

    @st.cache_resource
    def _load_embedder(_self):
        return SentenceTransformer(_self.model_name)

    def get_embedder(self):
        if self.embedder is None:
            self.embedder = self._load_embedder()
        return self.embedder

    def load_and_index_dataset(self, category: str, data_path: str, force_rebuild: bool = False):
        """Load a JSON dataset, encode it, and build/load a FAISS index."""
        # Try loading from disk first
        if not force_rebuild and self.index_manager.load_index(category):
            return True

        if not os.path.exists(data_path):
            return False

        with open(data_path, "r", encoding="utf-8") as f:
            dataset = json.load(f)

        if not dataset:
            return False

        # Encode all input questions
        embedder = self.get_embedder()
        corpus = [item.get("input", "") for item in dataset]
        embeddings = embedder.encode(corpus, convert_to_numpy=True, show_progress_bar=False)
        embeddings = embeddings.astype("float32")

        # Build and save index
        self.index_manager.build_index(category, embeddings, dataset)
        self.index_manager.save_index(category)
        return True

    def search(self, category: str, query: str, top_k: int = 3):
        """Search for relevant Q&A pairs given a query."""
        if not self.index_manager.has_index(category):
            return []

        embedder = self.get_embedder()
        query_embedding = embedder.encode(query, convert_to_numpy=True).astype("float32")
        return self.index_manager.search(category, query_embedding, top_k)

    def initialize_all(self, data_sources: dict, force_rebuild: bool = False):
        """Initialize indexes for all categories.
        data_sources: {"pet_care": "/path/to/pet.json", "cattle_care": "/path/to/cattle.json"}
        """
        results = {}
        for category, path in data_sources.items():
            results[category] = self.load_and_index_dataset(category, path, force_rebuild)
        return results
