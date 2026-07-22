import streamlit as st
import pandas as pd
from services.chat_service import ChatService
from services.export_service import ExportService
from config.settings import settings
import os

st.set_page_config(page_title="Chat History", page_icon="📜", layout="wide")

st.title("📜 Conversation History")
st.markdown("Review past conversations with customers.")

# Get all chats
chats = ChatService.get_chat_history()

if not chats:
    st.info("No chat history available.")
else:
    # Sidebar selection for chats
    st.sidebar.subheader("Select a Conversation")
    
    chat_options = {chat.session_id: f"{chat.title} ({chat.created_at.split('T')[0]})" for chat in chats}
    selected_session = st.sidebar.radio(
        "Recent Chats",
        options=list(chat_options.keys()),
        format_func=lambda x: chat_options[x]
    )

    if selected_session:
        st.subheader(f"Session Details")
        st.caption(f"Session ID: {selected_session}")
        
        # Export button
        export_path = os.path.join(settings.BASE_DIR, "data", f"export_{selected_session[:8]}.csv")
        if st.button("Export to CSV"):
            ExportService.export_chat_history_to_csv(selected_session, export_path)
            st.success(f"Exported to {export_path}")
            
        st.divider()
        
        # Load messages
        messages = ChatService.get_messages(selected_session)
        
        if not messages:
            st.info("No messages in this session.")
        else:
            for msg in messages:
                with st.chat_message(msg.role):
                    st.markdown(msg.content)
                    if msg.role == 'assistant':
                        st.caption(f"Intent: {msg.intent} | Sentiment: {msg.sentiment} | Confidence: {msg.confidence_score}")
