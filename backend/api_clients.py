import requests

NOMINATIM_BASE_URL = "https://nominatim.openstreetmap.org/search"
OPEN_METEO_BASE_URL = "https://api.open-meteo.com/v1/forecast"
OVERPASS_BASE_URL = "https://overpass-api.de/api/interpreter"

async def get_coordinates(place_name: str):
    """
    Uses Nominatim API to get geographical coordinates (latitude, longitude) for a given place name.
    """
    params = {
        "q": place_name,
        "format": "json",
        "limit": 1
    }
    headers = {
        "User-Agent": "TourismAI/1.0"  # Nominatim requires a User-Agent
    }
    try:
        response = requests.get(NOMINATIM_BASE_URL, params=params, headers=headers)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
        data = response.json()
        if data:
            # Return the first result's latitude and longitude
            return float(data[0].get("lat")), float(data[0].get("lon"))
        return None, None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching coordinates for {place_name}: {e}")
        return None, None

async def get_weather_forecast(latitude: float, longitude: float):
    """
    Uses Open-Meteo API to get current weather and a short forecast for given coordinates.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True,
        "hourly": "temperature_2m,precipitation_probability,weather_code",
        "forecast_days": 1 # Get today's forecast
    }
    try:
        response = requests.get(OPEN_METEO_BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather for {latitude}, {longitude}: {e}")
        return None

async def get_tourist_attractions(latitude: float, longitude: float, radius: int = 20000):
    """
    Uses Overpass API to find tourist attractions within a given radius of coordinates.
    Radius is in meters.
    """
    # Overpass QL query to find tourist attractions
    # Find nodes (points of interest) with tourism tag within the radius
    overpass_query = f"""
    [out:json];
    (
      node["tourism"](around:{radius},{latitude},{longitude});
      way["tourism"](around:{radius},{latitude},{longitude});
      relation["tourism"](around:{radius},{latitude},{longitude});
    );
    out center tags;
    """
    params = {
        "data": overpass_query
    }
    try:
        response = requests.get(OVERPASS_BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        attractions = []
        for element in data.get("elements", []):
            if element.get("tags", {}).get("name"):
                attractions.append(element["tags"]["name"])
        return attractions
    except requests.exceptions.RequestException as e:
        print(f"Error fetching tourist attractions for {latitude}, {longitude}: {e}")
        return []
