import streamlit as st
from services.chat_service import ChatService

st.set_page_config(page_title="AI Chatbot", page_icon="💬", layout="wide")

st.title("💬 AI Customer Support Chatbot")
st.markdown("Chat with the AI assistant. It will answer based on the knowledge base.")

# Initialize session state
if "session_id" not in st.session_state:
    st.session_state.session_id = ChatService.start_new_chat("Web Chat Session")
    st.session_state.messages = []

from embeddings.embedding_model import get_embedding_model

@st.cache_resource(show_spinner="Waking up the AI... (This takes a few seconds)")
def preload_models():
    get_embedding_model()

preload_models()

# Top controls
col1, col2 = st.columns([8, 1])
with col2:
    if st.button("Clear Chat"):
        st.session_state.session_id = ChatService.start_new_chat("Web Chat Session")
        st.session_state.messages = []
        st.rerun()

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and "metadata" in message:
            with st.expander("Message Details", expanded=False):
                st.caption(f"**Intent:** {message['metadata'].get('intent')}")
                st.caption(f"**Sentiment:** {message['metadata'].get('sentiment')}")
                st.caption(f"**Confidence:** {message['metadata'].get('confidence')}")

suggested_prompt = None
if len(st.session_state.messages) == 0:
    st.markdown("<p style='color: #64748B; font-size: 0.9rem; margin-bottom: 0.5rem; margin-top: 2rem;'>Suggested Questions</p>", unsafe_allow_html=True)
    scol1, scol2, scol3 = st.columns(3)
    if scol1.button("🎟️ How to book a ticket?", use_container_width=True):
        suggested_prompt = "How do I book a bus ticket on Kickstack Bus?"
    if scol2.button("❌ Cancellation policy", use_container_width=True):
        suggested_prompt = "What is the cancellation and refund policy?"
    if scol3.button("📞 Contact support", use_container_width=True):
        suggested_prompt = "How can I contact Kickstack Bus customer support?"
        
# Chat input
prompt = st.chat_input("Ask a question...")
if suggested_prompt:
    prompt = suggested_prompt

if prompt:
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Process and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response_data = ChatService.process_message(st.session_state.session_id, prompt)
            st.markdown(response_data["response"])
            
            # Show metadata in expander
            with st.expander("Message Details", expanded=False):
                st.caption(f"**Intent Detected:** {response_data['intent']}")
                st.caption(f"**Sentiment:** {response_data['sentiment']}")
                st.caption(f"**Confidence Score:** {response_data['confidence']}")
                if response_data.get("citations"):
                    st.caption("**Sources Used:** " + ", ".join(response_data["citations"]))
            
    # Add to session state
    st.session_state.messages.append({
        "role": "assistant", 
        "content": response_data["response"],
        "metadata": response_data
    })
