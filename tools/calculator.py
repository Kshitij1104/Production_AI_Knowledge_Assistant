from tools.base import BaseTool


class CalculatorTool(BaseTool):

    @property
    def name(self):
        return "calculator"

    def execute(self, query):

        return {
            "answer": f"Calculator placeholder: {query}",
            "citations": []
        }