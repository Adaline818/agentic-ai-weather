# Weather Info Agent

A small Python agent that **fetches live weather** for a city from a public API, **validates** the response, **decides** whether the weather suits outdoor activities, and **logs** every step. It is built to keep working when the API is slow or fails.

## How it works

```
City ("London")
      │
      ▼
get_weather ──► wttr.in JSON API   (up to 3 attempts, 10 s timeout, 2 s wait between tries)
      │
      ▼
validate_weather ──► response present? has current conditions?
      │
      ▼
make_decision ──► temperature 15–35 °C and humidity below 80 %?
      │
      ▼
"Suitable" or "Not suitable" for outdoor activities  +  log entry
```

## Features

- **Live data** from the free [wttr.in](https://wttr.in) weather API (no API key needed)
- **Retries:** up to 3 attempts with a 10-second timeout and a 2-second pause between tries
- **Response validation:** rejects empty responses and responses without current weather data
- **Rule-based decision:** reports temperature and humidity, then decides if the weather suits outdoor activities
- **Logging** to both the console and `logs/agent.log` (the folder is created automatically)
- **Graceful failure:** if all attempts fail, the agent reports it and exits cleanly instead of crashing

The decision step uses simple rules, not a language model.

## Example output

```
Weather Information
-------------------
Temperature: 22°C
Humidity: 60%
Decision: Weather is suitable for outdoor activities.
```

## Project structure

```text
agentic-ai-weather/
├── src/
│   └── agent.py        # fetch, validate, decide, log
├── requirements.txt
└── .gitignore
```

## Tech stack

`Python` · `requests` · `REST API` · `JSON` · `logging`

## Setup

```bash
pip install -r requirements.txt
python src/agent.py
```

## Possible improvements

- Let the user enter the city instead of using a fixed one
- Use an LLM to give a short natural-language recommendation based on the weather
- Add more conditions, such as rain or wind speed, to the decision
