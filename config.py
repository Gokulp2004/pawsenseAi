"""
PawSense AI — Central Configuration
Loads settings from environment variables with sensible defaults.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ---------- Paths ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "Finetuned FLAN T5 Model")
FAISS_INDEX_DIR = os.path.join(BASE_DIR, "search", "faiss_indexes")

# ---------- Model Settings ----------
BASE_MODEL_NAME = os.getenv("BASE_MODEL_NAME", "google/flan-t5-base")
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "all-MiniLM-L6-v2")
MAX_INPUT_LENGTH = int(os.getenv("MAX_INPUT_LENGTH", "512"))
MAX_OUTPUT_LENGTH = int(os.getenv("MAX_OUTPUT_LENGTH", "256"))
NUM_BEAMS = int(os.getenv("NUM_BEAMS", "4"))
TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", "3"))

# ---------- Firebase ----------
FIREBASE_CRED_PATH = os.getenv(
    "FIREBASE_CRED_PATH",
    os.path.join(BASE_DIR, "pawsense-ai-firebase-adminsdk-fbsvc-a7956019c9.json"),
)
FIREBASE_DB_URL = os.getenv(
    "FIREBASE_DB_URL",
    "https://pawsense-ai-default-rtdb.firebaseio.com/",
)
FIREBASE_ENABLED = os.getenv("FIREBASE_ENABLED", "false").lower() == "true"

# ---------- Dataset Files ----------
PET_CARE_DATA = os.path.join(DATA_DIR, "pet_care_qa.json")
CATTLE_CARE_DATA = os.path.join(DATA_DIR, "cattle_care_qa.json")

# ---------- Training ----------
TRAINING_EPOCHS = int(os.getenv("TRAINING_EPOCHS", "5"))
TRAINING_BATCH_SIZE = int(os.getenv("TRAINING_BATCH_SIZE", "8"))
LEARNING_RATE = float(os.getenv("LEARNING_RATE", "3e-5"))

# ---------- App ----------
APP_TITLE = "🐾 PawSense AI"
APP_SUBTITLE = "AI-Powered Pet & Cattle Health Assistant"
