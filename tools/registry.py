from tools.calculator import CalculatorTool
from tools.weather import WeatherTool
from tools.sql import SQLTool


TOOL_REGISTRY = {
    "calculator": CalculatorTool(),
    "weather": WeatherTool(),
    "sql": SQLTool(),
}