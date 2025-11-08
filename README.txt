# FastAPI Weather API ASSIGNMENT

A simple FastAPI-based application that provides **current weather details** for a given city name or pincode using the **WeatherAPI.com** service.

This project was created as part of a **Python Developer assignment**, demonstrating FastAPI skills, API integration, and clean JSON data handling.

---

## Features

- Fetches **current temperature**, **humidity**, and **weather description**.  
- Accepts **city name or pincode** as input.  
- Uses **WeatherAPI** (free public API).  
- Built using **FastAPI** and **Requests** library.  
- Clean, minimal JSON output suitable for UI integration.

---

## API Endpoint

**Base URL:**  
http://127.0.0.1:8000


## Example Request
GET http://127.0.0.1:8000/weather?location=Bengaluru



### Example Response
```json
{
  "location": "Bengaluru",
  "country": "India",
  "temperature": 25.4,
  "humidity": 64,
  "description": "Partly cloudy"
}