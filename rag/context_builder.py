def build_context_string(retrieved_docs: list[dict]) -> str:
    """Formats retrieved documents into a single context string."""
    if not retrieved_docs:
        return "No specific context available. Please answer based on general knowledge or state that you don't know."
        
    context_parts = []
    for i, doc in enumerate(retrieved_docs):
        source = doc["metadata"].get("filename", f"Document {i+1}")
        content = doc["content"]
        context_parts.append(f"--- Source: {source} ---\n{content}\n")
        
    return "\n".join(context_parts)
