from mcp.server.fastmcp import FastMCP

from mcp_client.services.sql_service import SQLService


mcp = FastMCP("SQL")


@mcp.tool()
def execute(query: str):
    """
    Execute a SQL query against the employee database.
    """

    return str(
        SQLService.execute(query)
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")