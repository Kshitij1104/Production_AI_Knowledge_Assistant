import asyncio

from graph.state import GraphState
from graph.router import Router

from parsers import ToolParser
from utils.tool_response_formatter import ToolResponseFormatter


class GraphNodes:

    def __init__(self, assistant):

        self.assistant = assistant

    def router(self, state: GraphState):

        self.assistant.memory.save_user(
            state["question"]
        )

        state["history"] = (
            self.assistant.memory.formatted_history()
        )

        state["route"] = Router.route(
            state
        )

        return state

    def retrieve(self, state: GraphState):

        documents = self.assistant.rag.retrieve(
            state["question"]
        )

        state["retrieved_docs"] = documents

        return state

    def generate(self, state: GraphState):

        response = self.assistant.rag.generate(
            question=state["question"],
            documents=state["retrieved_docs"],
            history=state.get("history", "")
        )

        state["answer"] = response.answer
        state["citations"] = response.citations
        state["confidence"] = response.confidence

        return state

    def tool(self, state: GraphState):

        route = state["route"]
        question = state["question"]

        # ========================================================
        # PARSE TOOL REQUEST
        # ========================================================

        try:

            tool_request = ToolParser.parse(
                route,
                question
            )

        except ValueError as e:

            print(
                f"TOOL INPUT ERROR [{route}]: {e}"
            )

            if route == "calculator":

                state["answer"] = (
                    "I couldn't identify two valid numbers "
                    "in your calculation."
                )

            elif route == "weather":

                state["answer"] = (
                    "I couldn't identify a city in your "
                    "weather question."
                )

            else:

                state["answer"] = str(e)

            state["citations"] = []
            state["confidence"] = 0.0

            return state

        # ========================================================
        # EXECUTE MCP TOOL
        # ========================================================

        try:

            result = asyncio.run(
                self.assistant.mcp.execute(
                    tool_request["tool"],
                    tool_request["function"],
                    tool_request["arguments"]
                )
            )

            # ====================================================
            # FORMAT TOOL RESPONSE
            # ====================================================

            state["answer"] = ToolResponseFormatter.format(
                route,
                result
            )

            state["citations"] = []
            state["confidence"] = 1.0

        # ========================================================
        # MCP ERROR
        # ========================================================

        except Exception as e:

            print(
                f"MCP TOOL ERROR [{route}]: {e}"
            )

            state["answer"] = (
                "The requested tool is temporarily unavailable. "
                "Please try again."
            )

            state["citations"] = []
            state["confidence"] = 0.0

        return state

    def finalize(self, state: GraphState):

        self.assistant.memory.save_assistant(
            state["answer"]
        )

        state["history"] = (
            self.assistant.memory.history()
        )

        return state