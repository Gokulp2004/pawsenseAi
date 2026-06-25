"""
PawSense AI — Test Suite
Covers config, data loading, search, model manager, and RAG pipeline.
"""
import os
import sys
import json
import pytest

# Ensure project root is on path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def test_config_imports():
    """Test that config.py loads without errors."""
    from config import (
        BASE_DIR, DATA_DIR, MODEL_DIR, FAISS_INDEX_DIR,
        BASE_MODEL_NAME, EMBEDDING_MODEL_NAME,
        PET_CARE_DATA, CATTLE_CARE_DATA,
        APP_TITLE,
    )
    assert APP_TITLE == "🐾 PawSense AI"
    assert "flan-t5" in BASE_MODEL_NAME
    assert "MiniLM" in EMBEDDING_MODEL_NAME


def test_pet_care_dataset_exists():
    """Test that the pet care dataset exists and is valid JSON."""
    from config import PET_CARE_DATA
    assert os.path.exists(PET_CARE_DATA), f"File not found: {PET_CARE_DATA}"
    with open(PET_CARE_DATA, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, list)
    assert len(data) > 50, f"Expected 50+ entries, got {len(data)}"
    # Check structure
    for item in data[:5]:
        assert "input" in item, "Missing 'input' field"
        assert "output" in item, "Missing 'output' field"
        assert len(item["input"]) > 10
        assert len(item["output"]) > 20


def test_cattle_care_dataset_exists():
    """Test that the cattle care dataset exists and is valid JSON."""
    from config import CATTLE_CARE_DATA
    assert os.path.exists(CATTLE_CARE_DATA), f"File not found: {CATTLE_CARE_DATA}"
    with open(CATTLE_CARE_DATA, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, list)
    assert len(data) > 30, f"Expected 30+ entries, got {len(data)}"


def test_firebase_service_fallback():
    """Test that Firebase service gracefully falls back when not configured."""
    from services.firebase_service import load_local_dataset
    from config import PET_CARE_DATA
    data = load_local_dataset(PET_CARE_DATA)
    assert isinstance(data, list)
    assert len(data) > 0


def test_firebase_service_missing_file():
    """Test that loading a missing file returns empty list."""
    from services.firebase_service import load_local_dataset
    data = load_local_dataset("nonexistent_file.json")
    assert data == []


def test_faiss_index_manager_init():
    """Test that FAISSIndexManager initializes correctly."""
    from search.faiss_index import FAISSIndexManager
    import tempfile
    with tempfile.TemporaryDirectory() as tmpdir:
        manager = FAISSIndexManager(index_dir=tmpdir)
        assert not manager.has_index("test")


def test_faiss_index_build_and_search():
    """Test building a FAISS index and searching it."""
    import numpy as np
    from search.faiss_index import FAISSIndexManager
    import tempfile

    with tempfile.TemporaryDirectory() as tmpdir:
        manager = FAISSIndexManager(index_dir=tmpdir)

        # Create dummy data
        dataset = [
            {"input": "What is a dog?", "output": "A dog is a domesticated animal."},
            {"input": "What is a cat?", "output": "A cat is a small feline."},
            {"input": "What is a cow?", "output": "A cow is a bovine animal."},
        ]
        embeddings = np.random.randn(3, 64).astype("float32")

        # Build index
        manager.build_index("test", embeddings, dataset)
        assert manager.has_index("test")

        # Search
        query = np.random.randn(64).astype("float32")
        results = manager.search("test", query, top_k=2)
        assert len(results) == 2
        assert "score" in results[0]
        assert "data" in results[0]


def test_faiss_index_save_and_load():
    """Test persisting and loading a FAISS index."""
    import numpy as np
    from search.faiss_index import FAISSIndexManager
    import tempfile

    with tempfile.TemporaryDirectory() as tmpdir:
        manager = FAISSIndexManager(index_dir=tmpdir)

        dataset = [{"input": "test Q", "output": "test A"}]
        embeddings = np.random.randn(1, 32).astype("float32")

        manager.build_index("persist_test", embeddings, dataset)
        manager.save_index("persist_test")

        # Create new manager and load
        manager2 = FAISSIndexManager(index_dir=tmpdir)
        loaded = manager2.load_index("persist_test")
        assert loaded
        assert manager2.has_index("persist_test")


def test_model_manager_import():
    """Test that ModelManager can be imported."""
    from models.model_manager import ModelManager
    manager = ModelManager()
    assert not manager.is_loaded()
    assert manager.model_source is None


def test_rag_service_import():
    """Test that RAGService can be imported and instantiated."""
    from services.rag_service import RAGService
    from search.semantic_search import SemanticSearchEngine
    from models.model_manager import ModelManager

    se = SemanticSearchEngine.__new__(SemanticSearchEngine)
    se.model_name = "all-MiniLM-L6-v2"
    se.embedder = None
    se.index_manager = None

    mm = ModelManager.__new__(ModelManager)
    mm.model_dir = ""
    mm.base_model_name = "google/flan-t5-base"
    mm.tokenizer = None
    mm.model = None
    mm.model_source = None

    rag = RAGService(se, mm)
    assert rag is not None


def test_speech_service_import():
    """Test that speech service functions are importable."""
    from services.speech_service import text_to_speech, speech_to_text_from_file
    assert callable(text_to_speech)
    assert callable(speech_to_text_from_file)


def test_ui_modules_import():
    """Test that all UI modules can be imported."""
    from ui.styles import get_custom_css
    css = get_custom_css()
    assert "<style>" in css
    assert "Inter" in css


def test_training_pipeline_import():
    """Test that training pipeline can be imported."""
    from models.training_pipeline import VetQADataset, load_combined_dataset
    assert callable(load_combined_dataset)


def test_training_pipeline_load_data():
    """Test loading combined dataset from data directory."""
    from models.training_pipeline import load_combined_dataset
    from config import DATA_DIR
    data = load_combined_dataset(DATA_DIR)
    assert isinstance(data, list)
    assert len(data) > 100, f"Expected 100+ entries, got {len(data)}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
