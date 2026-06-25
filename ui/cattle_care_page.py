"""
Cattle Care Chatbot Page — Interactive Q&A with RAG, TTS, and STT.
"""
import streamlit as st
from services.speech_service import text_to_speech, render_audio_player, render_speech_input


def render_cattle_care_page(rag_service):
    """Render the Cattle Care chatbot page."""

    st.markdown("""
    <div class="page-header">🐄 Cattle Care Chatbot</div>
    <div class="page-description">
        Expert support for dairy cows, beef cattle, poultry, goats, and sheep.
        Covers health, nutrition, breeding, and management.
    </div>
    """, unsafe_allow_html=True)

    # Initialize chat history
    if "cattle_chat_history" not in st.session_state:
        st.session_state.cattle_chat_history = []

    # Input Section
    col_input, col_audio = st.columns([3, 1])

    with col_input:
        cattle_question = st.text_input(
            "Ask your question:",
            placeholder="e.g., What are the signs of mastitis in dairy cows?",
            key="cattle_question_input",
        )

    with col_audio:
        st.markdown("<br>", unsafe_allow_html=True)
        audio_text = render_speech_input()
        if audio_text:
            cattle_question = audio_text

    # Submit button
    if st.button("🔍 Get Answer", key="cattle_answer_btn", use_container_width=True):
        if cattle_question and cattle_question.strip():
            with st.spinner("🧠 Thinking... Searching knowledge base and generating answer..."):
                try:
                    result = rag_service.answer("cattle_care", cattle_question.strip())
                    answer = result["answer"]
                    context = result["context"]
                    model_source = result["model_source"]

                    # Store in history
                    st.session_state.cattle_chat_history.append({
                        "question": cattle_question.strip(),
                        "answer": answer,
                        "context": context,
                        "model_source": model_source,
                    })
                except Exception as e:
                    st.error(f"Error generating answer: {e}")
        else:
            st.warning("Please enter a question.")

    st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

    # Chat History Display
    if st.session_state.cattle_chat_history:
        for i, chat in enumerate(reversed(st.session_state.cattle_chat_history)):
            idx = len(st.session_state.cattle_chat_history) - 1 - i

            # User message
            st.markdown(f"""
            <div class="chat-message chat-user">
                <div class="chat-role chat-role-user">🙋 You</div>
                <div class="chat-content">{chat['question']}</div>
            </div>
            """, unsafe_allow_html=True)

            # Bot response
            st.markdown(f"""
            <div class="chat-message chat-bot">
                <div class="chat-role chat-role-bot">🐾 PawSense AI</div>
                <div class="chat-content">{chat['answer']}</div>
            </div>
            """, unsafe_allow_html=True)

            # Model badge
            source = chat.get("model_source", "unknown")
            badge_text = "Fine-tuned" if source == "finetuned" else "Base Model"
            st.markdown(f'<div class="model-badge">⚡ {badge_text}</div>', unsafe_allow_html=True)

            # Audio output
            audio_bytes = text_to_speech(chat["answer"])
            render_audio_player(audio_bytes, f"🔊 Listen to answer #{idx + 1}")

            # Retrieved context
            context = chat.get("context", [])
            if context:
                with st.expander(f"📚 Retrieved context ({len(context)} sources)", expanded=False):
                    for j, ctx in enumerate(context):
                        data = ctx.get("data", {})
                        score = ctx.get("score", 0)
                        st.markdown(f"""
                        <div class="context-panel">
                            <div class="context-title">Source {j+1} (score: {score:.3f})</div>
                            <strong>Q:</strong> {data.get('input', 'N/A')}<br>
                            <strong>A:</strong> {data.get('output', 'N/A')[:200]}...
                        </div>
                        """, unsafe_allow_html=True)

            st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)
    else:
        st.info("💡 Ask a question about cattle, poultry, goats, or sheep to get started!")
