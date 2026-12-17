import logging
import os
import time
import requests



os.makedirs("logs", exist_ok=True)



logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/agent.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def get_weather(city):
    """
    Fetch weather information for a city.
    """

    logger.info(f"Fetching weather data for {city}")

    url = "https://wttr.in"
    params = {
        "format": "j1"
    }

    for attempt in range(1, 4):

        try:
            logger.info(f"Weather API attempt {attempt}")

            response = requests.get(
                f"{url}/{city}",
                params=params,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            logger.info("Weather API response received")

            return data

        except requests.RequestException as error:

            logger.error(
                f"Weather API request failed: {error}"
            )

            if attempt < 3:
                logger.info("Retrying...")
                time.sleep(2)

    return None


def validate_weather(data):
    """
    Validate the weather API response.
    """

    if not data:
        logger.error("Weather data is empty")
        return False

    if "current_condition" not in data:
        logger.error("Invalid weather response")
        return False

    if not data["current_condition"]:
        logger.error("Current weather information is missing")
        return False

    logger.info("Weather data validated successfully")

    return True


def make_decision(data):
    """
    Make a simple weather-based decision.
    """

    current = data["current_condition"][0]

    temperature = int(current["temp_C"])
    humidity = int(current["humidity"])

    print("\nWeather Information")
    print("-------------------")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")

    if temperature >= 15 and temperature <= 35 and humidity < 80:

        decision = "Weather is suitable for outdoor activities."

    else:

        decision = "Weather is not suitable for outdoor activities."

    print(f"Decision: {decision}")

    logger.info(f"Weather decision: {decision}")


def main():

    logger.info("Weather Agent Started")

    city = "London"

    weather_data = get_weather(city)

    if weather_data and validate_weather(weather_data):

        make_decision(weather_data)

    else:

        print("\nUnable to fetch valid weather data.")
        logger.error("Weather Agent could not process weather data")

    logger.info("Weather Agent Stopped")


if __name__ == "__main__":
    main()
