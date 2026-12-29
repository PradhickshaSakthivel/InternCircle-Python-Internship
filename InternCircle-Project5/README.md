# Weather App

A Python-based Weather App that fetches real-time weather information using the OpenWeather API.

## Technologies Used
- Python
- Requests
- OpenWeather API
- python-dotenv

## Features
- Search weather by city name
- Display temperature and feels-like temperature
- Show humidity, weather description, and wind speed
- Search multiple cities without restarting
- Handle invalid city names
- Handle network errors and timeouts
- Keep API key secure using a .env file

## Setup Instructions

1. Clone or download this project.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install the required packages:

   pip install requests python-dotenv

5. Create a `.env` file and add your API key:

   OPENWEATHER_API_KEY=your_api_key_here

6. Run the application:

   python weather.py

## Usage

Enter a city name to view its weather information.

Type `exit` to close the application.

## Security

Never share your API key or upload your `.env` file to GitHub.