from utils.tool_response_formatter import ToolResponseFormatter


def test_calculator():

    result = ToolResponseFormatter.format(
        "calculator",
        "25.0"
    )

    print(result)


def test_weather():

    result = ToolResponseFormatter.format(
        "weather",
        {
            "city": "Pune",
            "country": "India",
            "temperature": 23.1,
            "wind_speed": 13.8
        }
    )

    print(result)


def test_sql():

    result = ToolResponseFormatter.format(
        "sql",
        [
            {
                "id": 2,
                "name": "Bob",
                "department": "Sales",
                "salary": 62000
            },
            {
                "id": 5,
                "name": "Eva",
                "department": "Sales",
                "salary": 70000
            }
        ]
    )

    print(result)


if __name__ == "__main__":

    test_calculator()
    print()

    test_weather()
    print()

    test_sql()