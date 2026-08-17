import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    params = StdioServerParameters(
        command="python",
        args=[
            "-m",
            "mcp_client.servers.weather_server"
        ],
    )

    print("Starting weather MCP server...")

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

            print("\nCalling weather tool...")

            result = await session.call_tool(
                "get_weather",
                {
                    "city": "Pune"
                }
            )

            print("\nWeather result:")
            print(result)


if __name__ == "__main__":
    asyncio.run(main())