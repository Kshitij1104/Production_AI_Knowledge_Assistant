from mcp.server.fastmcp import FastMCP

from mcp_client.services.weather_service import WeatherService


mcp = FastMCP("Weather")


@mcp.tool()
def get_weather(city: str) -> dict:
    """
    Get current weather information for a city.
    """

    return WeatherService.get_weather(city)


if __name__ == "__main__":
    mcp.run(transport="stdio")