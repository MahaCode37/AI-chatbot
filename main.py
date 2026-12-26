import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(api_version="v1beta"),
)

chat = client.chats.create(model="gemini-flash-latest")


def ask(message, retries=4):
    for attempt in range(retries):
        try:
            return chat.send_message(message).text
        except errors.ServerError:
            wait = 2 ** (attempt + 1)
            print(f"Server busy, retrying in {wait} seconds...")
            time.sleep(wait)
    return "Sorry, the model is too busy right now. Please try again later."

while True:
    user = input("You: ")
    if user.lower() == "exit":
        break
    print("Bot:", ask(user))