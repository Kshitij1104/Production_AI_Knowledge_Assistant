import asyncio

from mcp_client.client import MCPClient


async def main():

    client = MCPClient()

    result = await client.invoke(

        "weather",

        "weather",

        {

            "city": "Pune"

        }

    )

    print(result)


asyncio.run(main())