import streamlit as st
import os
from services.document_service import DocumentService
from config.settings import settings
import pandas as pd

st.set_page_config(page_title="Knowledge Base", page_icon="📚", layout="wide")

st.title("📚 Knowledge Base Management")
st.markdown("Upload and manage documents for the AI to use as context.")

tab1, tab2 = st.tabs(["Upload Documents", "Manage Documents"])

with tab1:
    st.subheader("Upload New Knowledge")
    uploaded_file = st.file_uploader("Choose a PDF, DOCX, or TXT file", type=["pdf", "docx", "txt"])
    
    if uploaded_file is not None:
        if st.button("Process and Add to Vector Store"):
            with st.spinner("Processing document... (This may take a minute depending on file size)"):
                # Save file temporarily to disk
                temp_path = os.path.join(settings.UPLOAD_FOLDER, uploaded_file.name)
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Process
                success, message = DocumentService.upload_document(temp_path)
                
                if success:
                    st.success(message)
                else:
                    st.error(f"Error processing document: {message}")

with tab2:
    st.subheader("Indexed Documents")
    docs = DocumentService.get_all_documents()
    
    if not docs:
        st.info("No documents have been indexed yet.")
    else:
        # Create a dataframe for display
        doc_data = []
        for doc in docs:
            doc_data.append({
                "ID": doc.id,
                "Filename": doc.filename,
                "Type": doc.file_type,
                "Chunks": doc.chunk_count,
                "Added On": doc.created_at
            })
            
        df = pd.DataFrame(doc_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        st.subheader("Delete Document")
        doc_to_delete = st.selectbox("Select document to delete (Warning: This removes it from DB but NOT the vector store yet in this simple version)", 
                                     options=[d.id for d in docs], 
                                     format_func=lambda x: next(d.filename for d in docs if d.id == x))
        
        if st.button("Delete Selected Document", type="primary"):
            if DocumentService.delete_document(doc_to_delete):
                st.success("Document deleted from database.")
                st.rerun()
            else:
                st.error("Failed to delete document.")
