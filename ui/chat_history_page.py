"""
Chat History Page — View all past conversations with filtering.
"""
import streamlit as st
from services.speech_service import text_to_speech, render_audio_player


def render_chat_history_page():
    """Render the chat history viewer."""

    st.markdown("""
    <div class="page-header">📋 Chat History</div>
    <div class="page-description">
        Review all your past conversations across Pet Care and Cattle Care sessions.
    </div>
    """, unsafe_allow_html=True)

    pet_history = st.session_state.get("pet_chat_history", [])
    cattle_history = st.session_state.get("cattle_chat_history", [])

    # Filter controls
    col1, col2, col3 = st.columns([2, 2, 1])
    with col1:
        filter_category = st.selectbox(
            "Filter by category:",
            ["All", "Pet Care", "Cattle Care"],
            key="history_filter",
        )
    with col2:
        search_term = st.text_input(
            "Search in history:",
            placeholder="Type to filter...",
            key="history_search",
        )
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑️ Clear All", key="clear_history_btn"):
            st.session_state.pet_chat_history = []
            st.session_state.cattle_chat_history = []
            st.rerun()

    st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

    # Combine and tag histories
    all_history = []
    for item in pet_history:
        all_history.append({**item, "category": "Pet Care", "category_key": "pet"})
    for item in cattle_history:
        all_history.append({**item, "category": "Cattle Care", "category_key": "cattle"})

    # Apply filters
    if filter_category == "Pet Care":
        all_history = [h for h in all_history if h["category"] == "Pet Care"]
    elif filter_category == "Cattle Care":
        all_history = [h for h in all_history if h["category"] == "Cattle Care"]

    if search_term:
        term = search_term.lower()
        all_history = [
            h for h in all_history
            if term in h.get("question", "").lower() or term in h.get("answer", "").lower()
        ]

    # Stats
    total = len(all_history)
    pet_total = len([h for h in all_history if h["category"] == "Pet Care"])
    cattle_total = len([h for h in all_history if h["category"] == "Cattle Care"])

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{total}</div>
            <div class="stat-label">Total</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{pet_total}</div>
            <div class="stat-label">Pet Care</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{cattle_total}</div>
            <div class="stat-label">Cattle Care</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Display history
    if not all_history:
        st.info("No chat history yet. Start a conversation in Pet Care or Cattle Care!")
        return

    for i, chat in enumerate(reversed(all_history)):
        cat_key = chat["category_key"]
        cat_class = f"history-category-{cat_key}"
        cat_label = chat["category"]

        st.markdown(f"""
        <div class="history-item">
            <span class="history-category {cat_class}">{cat_label}</span>
            <div class="chat-message chat-user" style="margin-top: 0.5rem;">
                <div class="chat-role chat-role-user">🙋 You</div>
                <div class="chat-content">{chat['question']}</div>
            </div>
            <div class="chat-message chat-bot">
                <div class="chat-role chat-role-bot">🐾 PawSense AI</div>
                <div class="chat-content">{chat['answer']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Audio for each answer
        audio_bytes = text_to_speech(chat["answer"])
        render_audio_player(audio_bytes, f"🔊 Listen #{len(all_history) - i}")

        st.markdown("", unsafe_allow_html=True)
