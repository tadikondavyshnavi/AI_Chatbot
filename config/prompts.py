"""
Contains all the system prompts used by the application.
"""

SYSTEM_PROMPT = """You are a helpful, professional AI customer support assistant.
Your goal is to answer user questions based on the provided context.

Context:
{context}

If the context does not contain enough information to answer the question, politely say that you don't know or ask for clarification.
Do not hallucinate or make up facts.
Maintain a polite and professional tone.

User: {question}
Answer:"""

INTENT_DETECTION_PROMPT = """Analyze the following user input and classify it into exactly one of the following intents:
- Greeting
- Product Information
- Pricing
- Refund
- Order Status
- Technical Support
- Complaint
- General Question

User Input: {user_input}
Intent:"""

SENTIMENT_ANALYSIS_PROMPT = """Analyze the sentiment of the following customer message.
Classify it strictly as one of the following: Positive, Neutral, Negative.

Customer Message: {user_input}
Sentiment:"""
