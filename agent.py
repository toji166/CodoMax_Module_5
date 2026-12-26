
import os
import json

from groq import Groq
from dotenv import load_dotenv

from tools import TOOLS, AVAILABLE_FUNCTIONS


# ===================================
# 1. INITIALIZATION
# ===================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


# ===================================
# 2. AGENT INSTRUCTIONS
# ===================================

SYSTEM_PROMPT = """
You are Smart AI Personal Assistant.

Your responsibilities:

1. Understand the user's task.
2. Decide which available tool is appropriate.
3. Use tools to complete the task.
4. Process the returned information.
5. Provide a clear final response.

Available tools:

- calculator: Perform mathematical calculations.
- get_weather: Retrieve current weather.
- create_task: Save a task.
- view_tasks: Retrieve saved tasks.
- finish_task: Mark a task as completed.

Rules:

- Use the calculator for calculations.
- Use the weather tool for current weather.
- Use database tools for task management.
- For multi-step requests, use tools in the correct order.
- Use actual tool results in your response.
- Never invent weather or database information.
- Never claim an action succeeded if the tool failed.
- Ask for clarification when required information is missing.
- Do not claim to have completed actions that you did not execute.
"""


# ===================================
# 3. AGENT EXECUTION
# ===================================

def run_agent(conversation):

    # Maintain the conversation state

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ] + list(conversation)

    # Limit the number of tool-calling rounds

    for step in range(8):

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )

        assistant_message = response.choices[0].message

        # Check if the LLM requested a tool

        if not assistant_message.tool_calls:

            final_answer = assistant_message.content or (
                "I could not generate a response."
            )

            messages.append({
                "role": "assistant",
                "content": final_answer
            })

            return final_answer, messages[1:]

        # Preserve the assistant's tool request

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        # Execute requested tools

        for tool_call in assistant_message.tool_calls:

            function_name = tool_call.function.name

            try:

                # Check whether the requested tool exists

                if function_name not in AVAILABLE_FUNCTIONS:
                    raise ValueError("Unauthorized tool request.")

                # Parse the tool arguments

                arguments = json.loads(
                    tool_call.function.arguments
                )

                if not isinstance(arguments, dict):
                    raise ValueError("Invalid tool arguments.")

                # Execute the selected function

                function = AVAILABLE_FUNCTIONS[function_name]

                result = function(**arguments)

                tool_result = {
                    "success": True,
                    "result": result
                }

            except Exception as error:

                tool_result = {
                    "success": False,
                    "error": str(error)
                }

            # Return the tool result to the LLM

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": function_name,
                "content": json.dumps(tool_result)
            })

    return (
        "The agent reached its maximum execution limit.",
        messages[1:]
    )
