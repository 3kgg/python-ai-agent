import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key == None:
    raise RuntimeError("environment variable not found")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
from call_function import call_function
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]


for i in range (20):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions
    )

    if response.usage == None:
        raise RuntimeError("likely failed API request")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    message = response.choices[0].message
    messages.append(message)
    if response.choices[0].message.tool_calls:
        for tool_call in response.choices[0].message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            messages.append(result_message)
            if result_message["content"] == "":
                raise Exception("empty content")
            if args.verbose == True:
                print(f"-> {result_message['content']}")
            else:
                print(result_message)
    else:
        print(response.choices[0].message.content)
        break
else:
    print("Time out and no response")
    sys.exit(1)
    