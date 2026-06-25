"""
Home Page — Dashboard with service cards and feature highlights.
"""
import streamlit as st


def render_home_page():
    """Render the home/dashboard page."""

    # Hero Section
    st.markdown("""
    <div class="hero-container">
        <div class="hero-title">🐾 PawSense AI</div>
        <div class="hero-subtitle">
            Your AI-powered veterinary assistant for pet and cattle care.<br>
            Powered by FLAN-T5, MiniLM semantic search, and RAG technology.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Stats Row
    pet_count = len(st.session_state.get("pet_chat_history", []))
    cattle_count = len(st.session_state.get("cattle_chat_history", []))
    total = pet_count + cattle_count

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{total}</div>
            <div class="stat-label">Total Queries</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{pet_count}</div>
            <div class="stat-label">Pet Care Chats</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{cattle_count}</div>
            <div class="stat-label">Cattle Care Chats</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Service Cards
    st.markdown('<div class="page-header">Choose a Service</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="service-card pet-card">
            <span class="card-icon">🐶</span>
            <div class="card-title">Pet Care</div>
            <div class="card-desc">
                Expert guidance for dogs, cats, birds, rabbits, and more.
                Ask about health, nutrition, behavior, grooming, and first aid.
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Pet Care →", key="home_pet_btn", use_container_width=True):
            st.session_state.current_page = "Pet Care"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="service-card cattle-card">
            <span class="card-icon">🐄</span>
            <div class="card-title">Cattle Care</div>
            <div class="card-desc">
                Support for dairy cows, beef cattle, poultry, goats, and sheep.
                Covers health, nutrition, breeding, and management.
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Cattle Care →", key="home_cattle_btn", use_container_width=True):
            st.session_state.current_page = "Cattle Care"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Features Grid
    st.markdown('<div class="page-header">✨ Key Features</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-item">
            <div class="feature-icon">🧠</div>
            <div class="feature-title">RAG Pipeline</div>
            <div class="feature-desc">
                Retrieval-Augmented Generation using FAISS semantic search
                with FLAN-T5 for context-aware, accurate answers.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-item">
            <div class="feature-icon">🔊</div>
            <div class="feature-title">Voice Support</div>
            <div class="feature-desc">
                Text-to-speech audio output for every answer.
                Upload audio files for speech-to-text input.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-item">
            <div class="feature-icon">🔍</div>
            <div class="feature-title">Semantic Search</div>
            <div class="feature-desc">
                MiniLM embeddings with FAISS indexing for fast, 
                relevant context retrieval from vet Q&A databases.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-item">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Chat History</div>
            <div class="feature-desc">
                Full session history with category filtering.
                Review and learn from past interactions.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-item">
            <div class="feature-icon">🤖</div>
            <div class="feature-title">FLAN-T5 Model</div>
            <div class="feature-desc">
                Fine-tuned on 6000+ veterinary Q&A pairs.
                Falls back to base model if finetuned unavailable.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-item">
            <div class="feature-icon">🔥</div>
            <div class="feature-title">Firebase Ready</div>
            <div class="feature-desc">
                Optional Firebase integration for cloud-based
                Q&A storage and chat history persistence.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Model Status
    st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

    model_info = st.session_state.get("model_info", {})
    if model_info.get("loaded"):
        source = model_info.get("source", "unknown")
        emoji = "🟢" if source == "finetuned" else "🟡"
        label = "Fine-tuned Model" if source == "finetuned" else "Base Model (google/flan-t5-base)"
        st.markdown(f"""
        <div class="model-badge">{emoji} Model: {label}</div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="model-badge">🔴 Model: Not loaded</div>
        """, unsafe_allow_html=True)
