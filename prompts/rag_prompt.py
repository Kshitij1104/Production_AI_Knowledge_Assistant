from langchain_core.prompts import ChatPromptTemplate


RAG_PROMPT = ChatPromptTemplate.from_template(
"""
You are an Enterprise AI Knowledge Assistant.

Answer using the provided context.

If the answer is not present in the context,
say that you don't know.

Conversation History:
{history}

Retrieved Context:
{context}

Current Question:
{question}

Return the answer using the required
structured output schema.
"""
)