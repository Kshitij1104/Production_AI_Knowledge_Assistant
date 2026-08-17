from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from mcp_client.registry import SERVERS


class MCPClient:

    async def invoke(
        self,
        server_name: str,
        tool_name: str,
        arguments: dict,
    ):

        if server_name not in SERVERS:
            raise ValueError(
                f"Unknown MCP server: {server_name}"
            )

        server = SERVERS[server_name]

        params = StdioServerParameters(
            command=server["command"],
            args=server["args"],
        )

        async with stdio_client(params) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                result = await session.call_tool(
                    tool_name,
                    arguments,
                )

                if hasattr(result, "content"):

                    if len(result.content):

                        return result.content[0].text

                return result