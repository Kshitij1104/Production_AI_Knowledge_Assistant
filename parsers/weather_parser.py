import re


class WeatherParser:

    @staticmethod
    def parse(question: str):

        question = question.lower().strip()

        city = None

        patterns = [
            r"weather\s+in\s+([a-zA-Z\s]+?)(?:\s+today|\s+now|\s+currently|\s+tomorrow|\?|$)",

            r"temperature\s+in\s+([a-zA-Z\s]+?)(?:\s+today|\s+now|\s+currently|\s+tomorrow|\?|$)",

            r"forecast\s+for\s+([a-zA-Z\s]+?)(?:\s+today|\s+now|\s+currently|\s+tomorrow|\?|$)",
        ]

        for pattern in patterns:

            match = re.search(pattern, question)

            if match:

                city = match.group(1).strip()

                break

        if city is None:

            raise ValueError(
                "City not found in weather question."
            )

        return {
            "tool": "weather",
            "function": "get_weather",
            "arguments": {
                "city": city
            }
        }