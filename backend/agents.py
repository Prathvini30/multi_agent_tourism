import asyncio
from typing import List, Tuple, Optional
from datetime import datetime
from api_clients import get_coordinates, get_weather_forecast, get_tourist_attractions

# Mapping from Open-Meteo weather codes to human-readable descriptions
WEATHER_CODE_DESCRIPTIONS = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
45: "Fog",
48: "Depositing rime fog",
51: "Drizzle: Light",
53: "Drizzle: Moderate",
55: "Drizzle: Dense intensity",
56: "Freezing Drizzle: Light",
57: "Freezing Drizzle: Dense intensity",
61: "Rain: Slight",
63: "Rain: Moderate",
65: "Rain: Heavy intensity",
66: "Freezing Rain: Light",
67: "Freezing Rain: Heavy intensity",
80: "Rain showers: Slight",
81: "Rain showers: Moderate",
82: "Rain showers: Violent",
71: "Snow fall: Slight",
73: "Snow fall: Moderate",
75: "Snow fall: Heavy intensity",
77: "Snow grains",
85: "Snow showers: Slight",
86: "Snow showers: Heavy",
95: "Thunderstorm: Slight or moderate",
96: "Thunderstorm with slight hail",
99: "Thunderstorm with heavy hail"
}

class WeatherAgent:
    async def get_weather(self, latitude: float, longitude: float) -> Optional[str]:
        forecast_data = await get_weather_forecast(latitude, longitude)
        if forecast_data and forecast_data.get("current_weather"):
            current = forecast_data["current_weather"]
            temperature = current.get("temperature")
            weather_code = current.get("weathercode")
            weather_description = WEATHER_CODE_DESCRIPTIONS.get(weather_code, "Unknown")

            # Try to find precipitation probability for the current hour
            hourly_data = forecast_data.get("hourly", {})
            time_list = hourly_data.get("time", [])
            precipitation_list = hourly_data.get("precipitation_probability", [])

            current_time_str = current.get("time")
            precipitation_chance = "N/A"

            if current_time_str:
                current_datetime_utc = datetime.fromisoformat(current_time_str.replace('Z', '+00:00'))
                # Find the index of the current hour in the hourly data
                try:
                    # Look for an exact match or the closest preceding hour
                    matching_index = -1
                    for i, t_str in enumerate(time_list):
                        t_datetime_utc = datetime.fromisoformat(t_str.replace('Z', '+00:00'))
                        if t_datetime_utc.hour == current_datetime_utc.hour and t_datetime_utc.date() == current_datetime_utc.date():
                            matching_index = i
                            break
                    if matching_index != -1 and matching_index < len(precipitation_list):
                        precipitation_chance = f"{precipitation_list[matching_index]}%"
                except ValueError:
                    pass # Fallback to N/A if date parsing fails


            return (f"The current temperature is {temperature}°C with {weather_description}. "
                    f"There is a {precipitation_chance} chance of rain.")
        return None

class PlacesAgent:
    async def get_attractions(self, latitude: float, longitude: float) -> List[str]:
        attractions = await get_tourist_attractions(latitude, longitude)
        return attractions[:5] # Limit to 5 attractions

class TourismAgent:
    def __init__(self):
        self.weather_agent = WeatherAgent()
        self.places_agent = PlacesAgent()

    async def plan_trip(self, place: str, query_type: str = "all") -> str:
        latitude, longitude = await get_coordinates(place)

        if latitude is None or longitude is None:
            return "I don't know this place exists."

        weather_info = ""
        places_info = ""

        if query_type in ["weather", "all"]:
            weather_result = await self.weather_agent.get_weather(latitude, longitude)
            if weather_result:
                weather_info = f"In {place} {weather_result}"

        if query_type in ["places", "all"]:
            places_result = await self.places_agent.get_attractions(latitude, longitude)
            if places_result:
                # Format places_info as a multiline string for readability
                places_info = f"In {place} these are the places you can go:\n" + "\n".join(places_result)

        response_parts = []
        if weather_info:
            response_parts.append(weather_info)
        if places_info:
            response_parts.append(places_info)
        
        if response_parts:
            # Join with " And " if both weather and places info are present, otherwise just return the available info.
            return " And ".join(response_parts)
        else:
            return f"Could not retrieve information for {place}."
