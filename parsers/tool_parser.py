from parsers.calculator_parser import CalculatorParser
from parsers.weather_parser import WeatherParser
from parsers.sql_parser import SQLParser


class ToolParser:

    @staticmethod
    def parse(route, question):

        if route == "calculator":
            return CalculatorParser.parse(question)

        if route == "weather":
            return WeatherParser.parse(question)

        if route == "sql":
            return SQLParser.parse(question)

        raise ValueError(
            f"No parser found for route '{route}'"
        )