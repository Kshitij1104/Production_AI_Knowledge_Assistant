# Production AI Knowledge Assistant

An enterprise-style AI assistant that combines **Retrieval-Augmented Generation (RAG), LangGraph workflow orchestration, MCP tools, conversational memory, and experimental LoRA fine-tuning** into a single application.

The assistant can answer questions from internal company documents, route requests to external tools when required, maintain conversation history, and provide citations for document-based responses.

---

## Problem Statement

Traditional LLM applications can hallucinate information, cannot directly access private company documents, and often need additional mechanisms to interact with external systems.

This project addresses these challenges by building an AI assistant that:

- Retrieves information from internal company documents using RAG.
- Routes questions to the appropriate workflow or tool using LangGraph.
- Uses MCP to connect the assistant with external tools.
- Maintains conversational history.
- Provides source citations for RAG responses.
- Handles unavailable information explicitly instead of intentionally inventing company-specific facts.
- Includes an experimental LoRA fine-tuning pipeline.

---

## Key Features

### 1. Retrieval-Augmented Generation

The assistant retrieves relevant information from indexed internal documents before generating an answer.

**Technologies:**
- LangChain
- HuggingFace Sentence Transformers
- FAISS
- Google Gemini

### 2. Intelligent Routing

LangGraph orchestrates the workflow and routes questions to the appropriate path.

Supported routes include:

- RAG
- Calculator
- Weather
- SQL

### 3. MCP Tool Integration

The assistant can interact with external tools through the Model Context Protocol.

Available tools include:

- Calculator
- Weather
- SQL

### 4. Conversational Memory

The application maintains conversation history and uses it as part of the assistant workflow.

### 5. Hallucination Handling

Knowledge questions are answered using retrieved company documents.

When required information is not available in the retrieved knowledge, the assistant is designed to indicate that the information is unavailable instead of inventing a company-specific answer.

### 6. Citations

RAG responses include the source document used to generate the answer.

### 7. LoRA Fine-Tuning

The project includes an experimental LoRA fine-tuning pipeline using:

- PyTorch
- Transformers
- HuggingFace Datasets
- PEFT
- Accelerate

The experiment uses:

`HuggingFaceTB/SmolLM2-360M-Instruct`

The LoRA model is currently treated as an experimental component and is not the primary production answer generator.

---

# System Architecture

```text
                         User
                           |
                           v
                    Streamlit UI
                           |
                           v
                  Knowledge Assistant
                           |
                           v
                     LangGraph
                      Workflow
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
            RAG       Calculator      MCP Tools
             |                           |
             |                     +-----+-----+
             |                     |           |
             |                   Weather       SQL
             |
             v
       FAISS Vector DB
             |
             v
      Retrieved Context
             |
             v
        Gemini LLM
             |
             v
     Answer + Citations
             |
             v
      Conversation Memory
```

---

# RAG Pipeline

```text
Documents
    |
    v
Document Loading
    |
    v
Text Splitting
    |
    v
HuggingFace Embeddings
    |
    v
FAISS Vector Database
    |
    v
User Question
    |
    v
Retriever
    |
    v
Relevant Documents
    |
    v
Context Formatter
    |
    v
Gemini LLM
    |
    v
Answer + Citations + Confidence
```

The vector database stores document embeddings and retrieves relevant document chunks for knowledge questions.

---

# LangGraph Workflow

LangGraph is responsible for workflow orchestration, routing, and state management.

The workflow follows the general structure:

```text
User Question
      |
      v
   Router
      |
      +----> RAG
      |
      +----> Calculator
      |
      +----> Weather
      |
      +----> SQL
      |
      v
   Finalize
      |
      v
   Response
```

The workflow state can contain:

- User question
- Conversation history
- Selected route
- Retrieved documents
- Answer
- Citations
- Confidence

---

# MCP Tools

The Model Context Protocol layer connects the assistant with external tools.

## Calculator

Example:

```text
User:
Calculate 125 divided by 5

Assistant:
Result: 25.0
```

## Weather

Example:

```text
User:
What is the weather in Pune today?

Assistant:
Weather in Pune, India:
Temperature: ...
Wind speed: ...
```

## SQL

Example:

```text
User:
Show employees in Sales

Assistant:
Employees found:
- Bob (Sales)
- Eva (Sales)
```

---

# Hallucination Handling

For example:

```text
User:
Who is the CEO of this company?
```

If the information is not present in the available company knowledge, the assistant returns an unavailable-information response rather than intentionally fabricating a company-specific answer.

Example observed behavior:

```text
I do not know. The provided context does not contain
information about the CEO of the company.
```

---

# LoRA Fine-Tuning

The project contains an experimental fine-tuning pipeline.

## Dataset

Training dataset:

```text
14 examples
```

Evaluation dataset:

```text
8 examples
```

The datasets contain examples covering:

- Knowledge questions
- Calculations
- Weather requests
- SQL requests
- Unknown information
- Tool-related behavior

## LoRA Configuration

```text
Base Model:
HuggingFaceTB/SmolLM2-360M-Instruct

LoRA Rank:
8

LoRA Alpha:
16

LoRA Dropout:
0.05

Epochs:
3

Learning Rate:
2e-4

Batch Size:
1

Gradient Accumulation:
4

Maximum Sequence Length:
512
```

The fine-tuning experiment was performed on CPU because CUDA was not available on the development machine.

---

# Fine-Tuning Evaluation

The fine-tuned model was evaluated against the held-out evaluation dataset.

## Exact-Match Evaluation

```text
Correct: 0/8
Exact-match accuracy: 0%
```

## Task-Oriented Quality Evaluation

```text
PASS:    2/8
PARTIAL: 0/8
FAIL:    6/8

Quality Score: 25%
```

The evaluation showed that the current LoRA experiment did not achieve the desired task-specific behavior.

Therefore, the LoRA model is treated as an **experimental fine-tuning component** rather than the production generation model.

The main production assistant continues to use the RAG + Gemini architecture.

---

# Production Workflow Testing

The complete workflow was tested across multiple routes.

## Knowledge Question

```text
Question:
What technologies are used in this assistant?

Route:
RAG

Result:
The technologies used in this assistant are Python,
LangChain, LangGraph, MCP, FAISS, and Streamlit.
```

## Calculator

```text
Question:
Calculate 125 divided by 5

Route:
Calculator

Result:
25.0
```

## Weather

```text
Question:
What is the weather in Pune today?

Route:
Weather

Result:
Weather information retrieved using the weather tool.
```

## SQL

```text
Question:
Show employees in Sales

Route:
SQL

Result:
Sales employees retrieved from the database.
```

## Unknown Knowledge

```text
Question:
Who is the CEO of this company?

Route:
RAG

Result:
The assistant indicates that the information is not
available in the provided knowledge base.
```

---

# Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Workflow | LangGraph |
| RAG | LangChain + FAISS |
| Embeddings | HuggingFace Sentence Transformers |
| Vector Database | FAISS |
| Tool Protocol | MCP |
| Frontend | Streamlit |
| Database | SQL |
| Fine-Tuning | LoRA / PEFT |
| Model Training | PyTorch |
| Dataset Handling | HuggingFace Datasets |

---

# Project Structure

```text
Production_AI_Knowledge_Assistant/
│
├── api/
├── config/
├── core/
├── data/
│   ├── documents/
│   └── fine_tuning/
│
├── database/
├── docs/
├── embeddings/
├── fine_tuning/
├── frontend/
├── graph/
├── ingestion/
├── knowledge_base/
├── llm/
├── mcp_client/
├── memory/
├── models/
├── parsers/
├── prompts/
├── rag/
├── services/
├── scripts/
├── tests/
├── tools/
├── ui/
├── utils/
│
├── app.py
├── requirements.txt
├── README.md
└── .env
```

---

# Important Components

## `services/assistant.py`

Central application service responsible for initializing:

- LLM
- RAG service
- MCP service
- Memory service
- Graph nodes

## `rag/`

Contains the RAG pipeline for:

- Retrieval
- Context formatting
- Generation

## `embeddings/`

Responsible for:

- Embedding generation
- FAISS vector store
- Document retrieval

## `graph/`

Contains LangGraph workflow components including:

- State
- Nodes
- Router
- Workflow

## `mcp_client/`

Contains MCP client functionality.

## `memory/`

Handles conversation history and memory management.

## `fine_tuning/`

Contains:

- Fine-tuning configuration
- LoRA training
- Model output
- Fine-tuning logs

## `scripts/`

Contains utility and validation scripts for:

- Dataset validation
- Dataset analysis
- LoRA training
- Model evaluation
- Testing

---

# Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Do not commit API keys or `.env` to Git.

---

# Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application can then be opened using the local Streamlit URL.

---

# Fine-Tuning

Validate the fine-tuning datasets before training.

The validation process checks:

- JSONL structure
- Message roles
- Empty messages
- Duplicate examples
- Training/evaluation overlap

Analyze the dataset:

```bash
python .\scripts\analyze_fine_tuning_data.py
```

Train the LoRA adapter:

```bash
python .\scripts\train_lora.py
```

Evaluate the base model:

```bash
python .\scripts\evaluate_base_model.py
```

Evaluate the LoRA model:

```bash
python .\scripts\evaluate_lora.py
```

Run task-oriented quality evaluation:

```bash
python .\scripts\evaluate_lora_quality.py
```

The trained adapter is stored under:

```text
fine_tuning/output/
```

---

# Security Considerations

- API keys are stored in environment variables.
- `.env` should not be committed to Git.
- Company knowledge is retrieved from controlled documents.
- Knowledge questions should rely on retrieved context.
- Unknown information should not be intentionally fabricated.
- External tool access is separated through the MCP layer.

---

# Current Limitations

- The current LoRA experiment does not provide production-level task performance.
- CPU-only fine-tuning is slow.
- The fine-tuning dataset is intentionally small.
- The assistant's knowledge is limited to indexed documents.
- External tool results depend on the availability of the respective tools.
- Production deployment would require additional authentication, monitoring, logging, and security controls.

---

# Future Improvements

- Build a larger and higher-quality fine-tuning dataset.
- Experiment with GPU-based LoRA/QLoRA training.
- Improve evaluation metrics beyond exact-match accuracy.
- Add automated RAG evaluation.
- Improve hallucination detection.
- Add authentication and authorization.
- Add production observability.
- Deploy through an API.
- Add Docker containerization.
- Add CI/CD.
- Expand the MCP tool ecosystem.
- Improve automated testing and evaluation.

---

# Project Status

## Production AI Assistant

```text
RAG                  ✅
FAISS                ✅
LangChain            ✅
LangGraph            ✅
MCP                  ✅
Calculator Tool      ✅
Weather Tool         ✅
SQL Tool             ✅
Memory               ✅
Citations            ✅
Unknown Handling     ✅
Streamlit            ✅
```

## Experimental Fine-Tuning

```text
Dataset Preparation    ✅
Dataset Validation     ✅
Dataset Analysis       ✅
LoRA Training          ✅
Base Evaluation        ✅
LoRA Evaluation        ✅
Quality Evaluation     ✅
```

---

# Conclusion

This project demonstrates an end-to-end AI assistant architecture combining **RAG, workflow orchestration, MCP tools, conversational memory, vector search, and model fine-tuning**.

The production architecture focuses on reliable retrieval and tool usage, while the LoRA component demonstrates the experimental fine-tuning lifecycle from dataset preparation and training through model evaluation.
