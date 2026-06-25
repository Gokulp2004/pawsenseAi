"""
Firebase Service — Handles Firebase Realtime Database operations
with graceful degradation when credentials are unavailable.
"""
import os
import json
import streamlit as st

# Only import firebase if we might use it
firebase_admin = None
credentials = None
db = None


def _lazy_import_firebase():
    """Lazy import to avoid ImportError when firebase-admin is not installed."""
    global firebase_admin, credentials, db
    if firebase_admin is None:
        try:
            import firebase_admin as _fa
            from firebase_admin import credentials as _cred, db as _db
            firebase_admin = _fa
            credentials = _cred
            db = _db
        except ImportError:
            pass


class FirebaseService:
    """Manages Firebase connections and data operations."""

    def __init__(self):
        from config import FIREBASE_CRED_PATH, FIREBASE_DB_URL, FIREBASE_ENABLED
        self.cred_path = FIREBASE_CRED_PATH
        self.db_url = FIREBASE_DB_URL
        self.enabled = FIREBASE_ENABLED
        self.initialized = False
        self._init_firebase()

    def _init_firebase(self):
        """Initialize Firebase connection if credentials exist and enabled."""
        if not self.enabled:
            return

        _lazy_import_firebase()
        if firebase_admin is None:
            return

        if not os.path.exists(self.cred_path):
            return

        try:
            if not firebase_admin._apps:
                cred = credentials.Certificate(self.cred_path)
                firebase_admin.initialize_app(cred, {"databaseURL": self.db_url})
            self.initialized = True
        except Exception as e:
            st.warning(f"Firebase init warning: {e}")
            self.initialized = False

    def is_available(self) -> bool:
        return self.initialized

    def load_qa_data(self, ref_path: str = "qa_pairs") -> list:
        """Load Q&A pairs from Firebase Realtime Database."""
        if not self.initialized:
            return []

        try:
            ref = db.reference(ref_path)
            data = ref.get()

            if data is None:
                return []

            if isinstance(data, list):
                items = data
            elif isinstance(data, dict):
                items = list(data.values())
            else:
                return []

            dataset = []
            for item in items:
                if item is not None and isinstance(item, dict):
                    input_text = item.get("input", "").replace("**", "")
                    output_text = item.get("output", "").replace("**", "")
                    if input_text and output_text:
                        dataset.append({"input": input_text, "output": output_text})
            return dataset
        except Exception as e:
            st.warning(f"Firebase read error: {e}")
            return []

    def save_chat_history(self, category: str, question: str, answer: str):
        """Save a chat interaction to Firebase (optional)."""
        if not self.initialized:
            return False

        try:
            import datetime
            ref = db.reference(f"chat_history/{category}")
            ref.push({
                "question": question,
                "answer": answer,
                "timestamp": datetime.datetime.now().isoformat(),
            })
            return True
        except Exception:
            return False


def load_local_dataset(file_path: str) -> list:
    """Load Q&A dataset from a local JSON file."""
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except Exception:
        return []
