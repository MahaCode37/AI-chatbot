# AI Chatbot (Gemini API)

A command-line chatbot built with Python and the Google Gemini API.

## Features
- Chat with an AI model from the terminal
- API key stored securely in a `.env` file
- Retry logic with exponential backoff for server errors (503)

## Setup
1. Clone the repository
2. Create and activate a virtual environment
3. Install packages: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your Gemini API key
5. Run: `python main.py`

Type `exit` to quit.

## Tech
Python, google-genai, python-dotenv