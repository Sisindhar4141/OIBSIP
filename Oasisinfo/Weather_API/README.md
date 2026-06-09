# Weather API Application

A Python application that fetches real-time weather information for any location using the OpenWeatherMap API.

## Description

This application takes a location as input and retrieves current weather information including temperature, humidity, wind speed, and weather conditions. It uses the OpenWeatherMap API to fetch real-time weather data.

## Features

- Real-time weather data retrieval
- Location-based weather search
- Displays:
  - Current weather condition
  - Temperature in Celsius
  - Humidity percentage
  - Wind speed in m/s
- Error handling for invalid locations
- API key management through environment variables

## Requirements

- Python 3.x
- `requests` library
- OpenWeatherMap API key
- Built-in libraries: `json`, `time`, `os`

## Installation

1. Install the required library:
```bash
pip install requests
```

2. Get an API key from OpenWeatherMap:
   - Visit https://openweathermap.org/api
   - Sign up for a free account
   - Generate an API key

3. Set the API key as an environment variable:
   - **On Windows (PowerShell)**:
     ```powershell
     $env:weather_API="your_api_key_here"
     ```
   - **On Windows (Command Prompt)**:
     ```cmd
     set weather_API=your_api_key_here
     ```
   - **On Linux/Mac**:
     ```bash
     export weather_API="your_api_key_here"
     ```

## Usage

```bash
python weather_api.py
```

When prompted, enter the location name (city or coordinates):
```
Enter the location : London
The weather is fetching from API....

The weather at London is : Cloudy
The temperature is : 15°C.
The humidity is : 72%
The wind speed is: 5.2m/s
```

## Example Locations

- City names: London, New York, Tokyo, Paris
- Multiple word cities: New York, Los Angeles, San Francisco

## Error Handling

- If an invalid location is entered, the API returns an error
- API key validation is performed at startup
- Network errors are handled gracefully

## Environment Variables

- `weather_API`: Your OpenWeatherMap API key (required)

## Dependencies

```
requests>=2.25.0
```

## Notes

- The application uses metric units (Celsius, m/s)
- There's a 2-second delay for fetching data to display a loading message
- Free API tier from OpenWeatherMap has rate limitations

## Author

Created as part of OIBSIP internship project

## License

Open source project

## References

- OpenWeatherMap API: https://openweathermap.org/api
- OpenWeatherMap Documentation: https://openweathermap.org/current
