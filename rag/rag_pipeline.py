from rag.retriever import retrieve_context
from rag.context_builder import build_context_string
from rag.citation_generator import generate_citations
from llm.llm_factory import LLMFactory
from llm.prompt_builder import build_rag_prompt
from utils.logger import app_logger

class RAGPipeline:
    def __init__(self):
        self.llm = LLMFactory.get_llm()

    def generate_answer(self, question: str, stream: bool = False):
        """Executes the full RAG pipeline."""
        app_logger.info(f"RAG Pipeline starting for query: {question[:50]}...")
        
        # 1. Retrieve
        retrieved_docs = retrieve_context(question)
        
        # 2. Build Context
        context_str = build_context_string(retrieved_docs)
        
        # 3. Build Prompt
        prompt = build_rag_prompt(context=context_str, question=question)
        
        # 4. Generate & return
        citations = generate_citations(retrieved_docs)
        
        if stream:
            return self.llm.generate(prompt, stream=True), citations
        else:
            response = self.llm.generate(prompt, stream=False)
            return response, citations

def get_rag_pipeline():
    return RAGPipeline()
