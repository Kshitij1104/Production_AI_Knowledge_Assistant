from graph.state import GraphState


class Router:

    @staticmethod
    def route(state: GraphState):

        question = state["question"].lower()

        calculator_keywords = [
            "calculate",
            "add",
            "subtract",
            "multiply",
            "divide",
            "+",
            "-",
            "*",
            "/"
        ]

        weather_keywords = [
            "weather",
            "temperature",
            "forecast",
            "rain"
        ]

        sql_keywords = [
            "database",
            "sql",
            "employee",
            "salary",
            "table"
        ]

        if any(word in question for word in calculator_keywords):
            return "calculator"

        if any(word in question for word in weather_keywords):
            return "weather"

        if any(word in question for word in sql_keywords):
            return "sql"

        return "rag"