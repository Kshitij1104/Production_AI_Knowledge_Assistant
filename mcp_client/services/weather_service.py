import requests


class WeatherService:

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

    WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

    @staticmethod
    def get_coordinates(city: str):

        response = requests.get(
            WeatherService.GEOCODING_URL,
            params={
                "name": city,
                "count": 1
            },
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if "results" not in data:
            raise ValueError(
                f"City '{city}' not found."
            )

        location = data["results"][0]

        return (
            location["latitude"],
            location["longitude"],
            location["name"],
            location.get("country", "")
        )

    @staticmethod
    def get_weather(city: str):

        lat, lon, name, country = \
            WeatherService.get_coordinates(city)

        response = requests.get(

            WeatherService.WEATHER_URL,

            params={

                "latitude": lat,

                "longitude": lon,

                "current": [
                    "temperature_2m",
                    "wind_speed_10m"
                ]

            },

            timeout=10

        )

        response.raise_for_status()

        weather = response.json()["current"]

        return {

            "city": name,

            "country": country,

            "temperature": weather["temperature_2m"],

            "wind_speed": weather["wind_speed_10m"]

        }