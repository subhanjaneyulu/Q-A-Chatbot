# AI Chatbot using Google Gemini & LangChain

An AI-powered chatbot built using Google Gemini API and LangChain. The application accepts user queries and generates intelligent, context-aware responses through a simple Streamlit interface.

## Features

- AI-powered conversational chatbot
- Google Gemini API integration
- LangChain framework
- Interactive Streamlit UI
- Prompt-based response generation
- Clean and user-friendly interface

## Tech Stack

- Python
- LangChain
- Google Gemini API
- Streamlit
- Python Dotenv

## Project Structure

```
project/
│── app.py
│── requirements.txt
│── .env
│── README.md
```

## Installation

```bash
git clone <your-github-repository-url>
cd project-name
```

Install dependencies:

```bash
uv add -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
streamlit run app.py
```
