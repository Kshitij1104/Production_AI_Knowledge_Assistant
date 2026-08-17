from langgraph.graph import StateGraph, END

from graph.state import GraphState


class Workflow:

    def __init__(self, assistant):

        self.assistant = assistant

        nodes = assistant.nodes

        graph = StateGraph(GraphState)

        graph.add_node(
            "router",
            nodes.router
        )

        graph.add_node(
            "retrieve",
            nodes.retrieve
        )

        graph.add_node(
            "generate",
            nodes.generate
        )

        graph.add_node(
            "tool",
            nodes.tool
        )

        graph.add_node(
            "finalize",
            nodes.finalize
        )

        graph.set_entry_point(
            "router"
        )

        graph.add_conditional_edges(
            "router",
            lambda state: state["route"],
            {
                "rag": "retrieve",
                "calculator": "tool",
                "weather": "tool",
                "sql": "tool"
            }
        )

        graph.add_edge(
            "retrieve",
            "generate"
        )

        graph.add_edge(
            "generate",
            "finalize"
        )

        graph.add_edge(
            "tool",
            "finalize"
        )

        graph.add_edge(
            "finalize",
            END
        )

        self.workflow = graph.compile()

    def invoke(self, question: str):

        return self.workflow.invoke(
            {
                "question": question
            }
        )