from parsers.weather_parser import WeatherParser

tests = [

    "Weather in Pune",

    "Temperature in Mumbai",

    "Forecast for Delhi"

]

for question in tests:

    print(

        WeatherParser.parse(question)

    )