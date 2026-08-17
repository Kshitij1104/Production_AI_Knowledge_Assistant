from tools.registry import TOOL_REGISTRY


class ToolManager:

    def execute(self, tool_name: str, query: str):

        tool = TOOL_REGISTRY.get(tool_name)

        if tool is None:
            raise ValueError(f"Unknown tool: {tool_name}")

        return tool.execute(query)