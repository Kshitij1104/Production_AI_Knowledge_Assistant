import asyncio

from mcp_client.client import MCPClient

from parsers.sql_parser import SQLParser


async def main():

    client = MCPClient()

    request = SQLParser.parse(

        "Show all employees"

    )

    result = await client.invoke(

        request["tool"],

        request["function"],

        request["arguments"]

    )

    print(result)


asyncio.run(main())