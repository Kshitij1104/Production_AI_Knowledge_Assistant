from tools.base import BaseTool


class WeatherTool(BaseTool):

    @property
    def name(self):
        return "weather"

    def execute(self, query):

        return {
            "answer": f"Weather placeholder: {query}",
            "citations": []
        }