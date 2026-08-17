# System Architecture

User

↓

Streamlit UI

↓

LangGraph Agent

↓

Decision Router

↓

+-----------------------+
|                       |
|  Need Documents?      |
|        ↓              |
|      RAG              |
|                       |
|  Need Tool?           |
|        ↓              |
|      MCP              |
|                       |
+-----------------------+

↓

LLM

↓

Structured Output

↓

Answer + Citations