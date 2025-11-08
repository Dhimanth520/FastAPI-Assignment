from fastapi import FastAPI, HTTPException, Query
import requests

app = FastAPI(title="Weather API")

API_KEY = "ac55e3c3322d4a6f89280402250811"
BASE_URL = "https://api.weatherapi.com/v1/current.json"

@app.get("/weather")
def get_weather(location: str = Query(..., description="City name or pincode")):
    params = {
        "key": API_KEY,
        "q": location
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=data.get("error", {}).get("message", "API error")
        )

    weather_info = {
        "location": data["location"]["name"],
        "country": data["location"]["country"],
        "temperature": data["current"]["temp_c"],
        "humidity": data["current"]["humidity"],
        "description": data["current"]["condition"]["text"],
    }

    return weather_info
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)