import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    params = StdioServerParameters(
        command="python",
        args=[
            "-m",
            "mcp_client.servers.sql_server"
        ],
    )

    print("Starting SQL MCP server...")

    async with stdio_client(params) as (read, write):

        print("Creating MCP session...")

        async with ClientSession(read, write) as session:

            print("Initializing MCP session...")

            await session.initialize()

            print("MCP initialization successful!")

            tools = await session.list_tools()

            print("\nAvailable tools:")

            for tool in tools.tools:
                print("-", tool.name)

            print("\nCalling SQL tool...")

            result = await session.call_tool(
                "execute",
                {
                    "query": """
                    SELECT *
                    FROM employees
                    """
                }
            )

            print("\nSQL result:")
            print(result)


if __name__ == "__main__":
    asyncio.run(main())