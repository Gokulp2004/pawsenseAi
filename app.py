"""
PawSense AI Streamlit application entry point.
Uses local JSON datasets by default and falls back gracefully when
Firebase or the finetuned checkpoint are unavailable.
"""
import streamlit as st

from config import APP_SUBTITLE, APP_TITLE, CATTLE_CARE_DATA, PET_CARE_DATA
from models.model_manager import ModelManager
from search.semantic_search import SemanticSearchEngine
from services.firebase_service import FirebaseService
from services.rag_service import RAGService
from ui.chat_history_page import render_chat_history_page
from ui.cattle_care_page import render_cattle_care_page
from ui.home_page import render_home_page
from ui.pet_care_page import render_pet_care_page
from ui.styles import get_custom_css


st.set_page_config(page_title=APP_TITLE, page_icon="🐾", layout="wide", initial_sidebar_state="expanded")
st.markdown(get_custom_css(), unsafe_allow_html=True)


@st.cache_resource
def initialize_runtime():
    """Initialize services once per session."""
    firebase_service = FirebaseService()

    search_engine = SemanticSearchEngine()
    search_engine.initialize_all(
        {
            "pet_care": PET_CARE_DATA,
            "cattle_care": CATTLE_CARE_DATA,
        },
        force_rebuild=False,
    )

    model_manager = ModelManager()
    model_manager.load()

    rag_service = RAGService(search_engine, model_manager)
    return firebase_service, search_engine, model_manager, rag_service


firebase_service, search_engine, model_manager, rag_service = initialize_runtime()
st.session_state.setdefault("current_page", "Home")
st.session_state["model_info"] = model_manager.get_model_info()


with st.sidebar:
    st.markdown("<div class='sidebar-brand'>🐾 PawSense AI</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='sidebar-tagline'>{APP_SUBTITLE}</div>", unsafe_allow_html=True)
    st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

    pages = ["Home", "Pet Care", "Cattle Care", "Chat History"]
    current_index = pages.index(st.session_state.get("current_page", "Home"))
    selected_page = st.selectbox("Navigate", pages, index=current_index, key="page_nav")
    if selected_page != st.session_state.get("current_page"):
        st.session_state.current_page = selected_page

    st.markdown("<div class='styled-divider'></div>", unsafe_allow_html=True)

    model_info = st.session_state.get("model_info", {})
    if model_info.get("loaded"):
        source = model_info.get("source", "unknown")
        label = "Finetuned FLAN-T5" if source == "finetuned" else "Base FLAN-T5"
        st.success(f"Model ready: {label}")
    else:
        st.warning("Model not loaded")

    if firebase_service.is_available():
        st.success("Firebase enabled")
    else:
        st.info("Using local datasets")


page = st.session_state.get("current_page", "Home")

if page == "Home":
    render_home_page()
elif page == "Pet Care":
    render_pet_care_page(rag_service)
elif page == "Cattle Care":
    render_cattle_care_page(rag_service)
elif page == "Chat History":
    render_chat_history_page()
else:
    st.session_state.current_page = "Home"
    render_home_page()
