# 🐾 PawSense AI

### AI-Powered Pet & Cattle Health Assistance Chatbot

PawSense AI is an NLP-driven conversational system designed to assist pet owners and cattle farmers with health, nutrition, and general care queries. It combines **semantic search** (MiniLM + FAISS) with **transformer-based response generation** (FLAN-T5) through a modern Streamlit web interface.

---

## 📌 Architecture

```
User Question
    ↓
[Speech-to-Text]  (optional audio input)
    ↓
MiniLM Embedding  →  FAISS Index Search  →  Top-K Relevant Q&A Pairs
    ↓                                              ↓
    └──────────── Few-Shot Prompt Construction ─────┘
                         ↓
                  FLAN-T5 Generation
                         ↓
              Context-Aware Answer + TTS Audio
```

### RAG Pipeline
1. User submits a query (text or speech)
2. Query is embedded using **MiniLM** (all-MiniLM-L6-v2)
3. **FAISS** finds the top-3 most similar Q&A pairs from the dataset
4. A **few-shot prompt** is constructed with retrieved context
5. **FLAN-T5** generates a detailed, context-aware answer
6. Answer is displayed and optionally converted to **speech** via gTTS

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Framework** | Streamlit |
| **Language Model** | FLAN-T5 (fine-tuned or base) |
| **Embeddings** | SentenceTransformers (MiniLM) |
| **Vector Search** | FAISS |
| **Database** | Firebase Realtime DB (optional) |
| **Text-to-Speech** | gTTS |
| **Speech-to-Text** | SpeechRecognition |
| **Language** | Python 3.11+ |

---

## 📂 Project Structure

```
PawSense-AI/
├── app.py                        # Main Streamlit application
├── config.py                     # Central configuration
├── data/
│   ├── pet_care_qa.json          # 80+ pet care Q&A pairs
│   └── cattle_care_qa.json       # 45+ cattle care Q&A pairs
├── models/
│   ├── model_manager.py          # Model loading with fallback
│   ├── training_pipeline.py      # FLAN-T5 fine-tuning script
│   └── finetuned_flan_t5/        # Fine-tuned model weights (if available)
├── search/
│   ├── faiss_index.py            # FAISS index management
│   ├── semantic_search.py        # MiniLM + FAISS search engine
│   └── faiss_indexes/            # Persisted FAISS indexes
├── services/
│   ├── firebase_service.py       # Firebase operations with fallback
│   ├── speech_service.py         # TTS and STT services
│   └── rag_service.py            # RAG pipeline orchestrator
├── ui/
│   ├── styles.py                 # Custom CSS theme
│   ├── home_page.py              # Dashboard page
│   ├── pet_care_page.py          # Pet Care chatbot
│   ├── cattle_care_page.py       # Cattle Care chatbot
│   └── chat_history_page.py      # History viewer
├── tests/
│   └── test_app.py               # Test suite
├── requirements.txt
├── .env.example
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## 🖥️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Krishnan0022/PawSense-AI-using-NLP.git
cd PawSense-AI-using-NLP-main
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment
```bash
copy .env.example .env
# Edit .env with your settings (optional)
```

### 5️⃣ Run the Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 🐳 Docker Deployment

```bash
# Build and run
docker-compose up --build

# Or with Docker directly
docker build -t pawsense-ai .
docker run -p 8501:8501 pawsense-ai
```

---

## 🔧 Configuration

All settings are configurable via environment variables (`.env` file):

| Variable | Default | Description |
|----------|---------|-------------|
| `BASE_MODEL_NAME` | `google/flan-t5-base` | HuggingFace model name |
| `EMBEDDING_MODEL_NAME` | `all-MiniLM-L6-v2` | Sentence transformer model |
| `FIREBASE_ENABLED` | `false` | Enable Firebase integration |
| `FIREBASE_CRED_PATH` | `*.json` | Path to Firebase credentials |
| `TOP_K_RESULTS` | `3` | Number of context results to retrieve |

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

---

## 🔬 Fine-Tuning the Model

To fine-tune FLAN-T5 on your own veterinary Q&A data:

```bash
python -m models.training_pipeline
```

This will:
1. Load all JSON datasets from the `data/` directory
2. Split into 90/10 train/validation
3. Fine-tune `google/flan-t5-base` for 5 epochs
4. Save the best model to `models/finetuned_flan_t5/`

---

## 💡 Key Features

- **Multi-species support** — Dogs, cats, birds, rabbits, cattle, poultry, goats, sheep
- **RAG pipeline** — Semantic retrieval + contextual generation
- **FAISS search** — Fast vector similarity with persistent indexes
- **Voice I/O** — Speech-to-text input + text-to-speech output
- **Fallback logic** — Works without Firebase or fine-tuned model
- **Session history** — Full chat tracking with filters and search
- **Modern UI** — Dark theme with gradient accents and animations
- **Docker ready** — One-command deployment

---

## 📊 Dataset

The included datasets contain realistic veterinary Q&A pairs:
- **Pet Care**: 80+ entries covering dogs, cats, birds, rabbits, hamsters, guinea pigs, fish
- **Cattle Care**: 45+ entries covering dairy cows, beef cattle, poultry, goats, sheep

Original training used 6,254 Q&A pairs from public veterinary sources.

---

## 👩‍💻 Contributors

- Krishnan V
- Rufina M
- Mahalakshmi Balan

Guide: Prof. Biji C.L

---

## 📜 License

This project is developed for academic purposes.
