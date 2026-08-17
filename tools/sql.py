from tools.base import BaseTool


class SQLTool(BaseTool):

    @property
    def name(self):
        return "sql"

    def execute(self, query):

        return {
            "answer": f"SQL placeholder: {query}",
            "citations": []
        }