# Production AI Knowledge Assistant - System Design

## High-Level Request Flow

User
    │
    ▼
Streamlit UI
    │
    ▼
LangGraph Workflow
    │
    ▼
Intent Router
    │
    ├───────────────┐
    │               │
    ▼               ▼
RAG Search      MCP Tool
    │               │
    └──────┬────────┘
           ▼
     Prompt Builder
           ▼
          LLM
           ▼
 Structured Output
           ▼
 Answer + Citations
           ▼
      Streamlit UI

------------------------------------------------------------

## Main Components

### 1. Streamlit Frontend

Responsibilities

- Chat interface
- File upload
- Chat history
- Display citations
- Show tool usage
- Display logs/errors

------------------------------------------------------------

### 2. Document Processing

Responsibilities

- Read uploaded documents
- Clean text
- Split into chunks
- Generate metadata

Output

Document Chunks

------------------------------------------------------------

### 3. Embedding Service

Responsibilities

- Convert chunks into embeddings
- Store embeddings
- Search similar chunks

Output

Relevant document chunks

------------------------------------------------------------

### 4. LangGraph Agent

Responsibilities

- Maintain workflow state
- Route requests
- Retry failed steps
- Decide whether to call RAG or MCP
- Merge outputs

------------------------------------------------------------

### 5. MCP Tool Layer

Responsibilities

- Calculator
- Weather
- SQL

Future additions

- Email
- Calendar
- Web Search
- Jira
- GitHub

------------------------------------------------------------

### 6. Prompt Layer

Responsibilities

- Build prompts
- Add retrieved context
- Add tool results
- Force structured responses

------------------------------------------------------------

### 7. Response Formatter

Responsibilities

- Answer formatting
- Citations
- Confidence
- Metadata

------------------------------------------------------------

### 8. Logging

Responsibilities

- User query
- Retrieved chunks
- Tool usage
- Errors
- Runtime

------------------------------------------------------------

## Guiding Principles

- Modular
- Testable
- Replaceable
- Production Ready
- Scalable