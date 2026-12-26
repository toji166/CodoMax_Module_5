
import requests

from database import (
    save_task,
    get_tasks,
    complete_task
)


# ===================================
# TOOL 1: CALCULATOR
# ===================================

def calculator(a, b, operation):

    if operation == "add":
        result = a + b

    elif operation == "subtract":
        result = a - b

    elif operation == "multiply":
        result = a * b

    elif operation == "divide":

        if b == 0:
            raise ValueError("Cannot divide by zero.")

        result = a / b

    else:
        raise ValueError("Unsupported operation.")

    return {
        "operation": operation,
        "result": result
    }


# ===================================
# TOOL 2: WEATHER API
# ===================================

def get_weather(city):

    geo_response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        },
        timeout=15
    )

    geo_response.raise_for_status()

    locations = geo_response.json().get("results", [])

    if not locations:
        return {"error": "City not found"}

    location = locations[0]

    weather_response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "precipitation,"
                "weather_code"
            ),
            "timezone": "auto"
        },
        timeout=15
    )

    weather_response.raise_for_status()

    current = weather_response.json()["current"]

    return {
        "city": location["name"],
        "temperature_celsius": current["temperature_2m"],
        "humidity_percent": current["relative_humidity_2m"],
        "precipitation_mm": current["precipitation"],
        "weather_code": current["weather_code"]
    }


# ===================================
# TOOL 3: SAVE TASK
# ===================================

def create_task(task_name):

    return save_task(task_name)


# ===================================
# TOOL 4: VIEW TASKS
# ===================================

def view_tasks():

    return get_tasks()


# ===================================
# TOOL 5: COMPLETE TASK
# ===================================

def finish_task(task_id):

    return complete_task(task_id)


# ===================================
# AVAILABLE TOOL FUNCTIONS
# ===================================

AVAILABLE_FUNCTIONS = {
    "calculator": calculator,
    "get_weather": get_weather,
    "create_task": create_task,
    "view_tasks": view_tasks,
    "finish_task": finish_task
}


# ===================================
# TOOL DEFINITIONS FOR THE LLM
# ===================================

TOOLS = [

    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform basic arithmetic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "operation": {
                        "type": "string",
                        "enum": [
                            "add",
                            "subtract",
                            "multiply",
                            "divide"
                        ]
                    }
                },
                "required": ["a", "b", "operation"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"}
                },
                "required": ["city"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "create_task",
            "description": "Save a new task in the task database.",
            "parameters": {
                "type": "object",
                "properties": {
                    "task_name": {"type": "string"}
                },
                "required": ["task_name"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "view_tasks",
            "description": "Retrieve all saved tasks.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "finish_task",
            "description": "Mark an existing task as completed using its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "task_id": {"type": "integer"}
                },
                "required": ["task_id"]
            }
        }
    }

]
