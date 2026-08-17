from mcp_client.client import MCPClient


class MCPService:

    def __init__(self):

        self.client = MCPClient()

    async def execute(
        self,
        tool: str,
        function: str,
        arguments: dict
    ):

        return await self.client.invoke(
            tool,
            function,
            arguments
        )