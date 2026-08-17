from config.paths import VECTOR_STORE_DIR

from services.model_strategy import ModelStrategy

from graph.nodes import GraphNodes

from services.rag_service import RAGService
from services.mcp_service import MCPService
from services.memory_service import MemoryService


class KnowledgeAssistant:

    def __init__(self):

        # ====================================================
        # MODEL
        # ====================================================

        self.model_strategy = ModelStrategy()

        # Keep backward compatibility.
        # Existing GraphNodes / RAG code can continue
        # accessing assistant.llm.

        self.llm = self.model_strategy.model

        # ====================================================
        # RAG
        # ====================================================

        self.rag = RAGService(
            vector_store_path=VECTOR_STORE_DIR,
            llm=self.llm
        )

        # ====================================================
        # MCP
        # ====================================================

        self.mcp = MCPService()

        # ====================================================
        # MEMORY
        # ====================================================

        self.memory = MemoryService()

        # ====================================================
        # GRAPH NODES
        # ====================================================

        self.nodes = GraphNodes(self)