# Intelligent HR Assistant Chatbot

**Project Context:** Student Hackathon (EFREI x Microsoft)
**Topic:** Intelligent HR Chatbot with Contextual Understanding and RAG (Retrieval-Augmented Generation).

## Overview

This project is a Python-based HR Chatbot designed to assist employees and managers with Human Resources inquiries. It utilizes Azure OpenAI (GPT-4/GPT-3.5) and Azure AI Search to provide accurate answers based on internal documents (RAG Architecture).

The chatbot features a strict Privacy & Security layer:
- Employees can only see their own private data (salary, remaining leave, etc.).
- Managers can see their own data and limited data regarding their direct reports.
- General questions (HR policy, laws) are answered using indexed documents.

## Tech Stack

* Language: Python 3.x
* LLM: Azure OpenAI (GPT-4)
* Vector Search / RAG: Azure AI Search
* Backend API: FastAPI
* WSGI Server: Gunicorn / Uvicorn
* Data Format: JSON & CSV

## Project Structure

* api_backend.py: The FastAPI application entry point. Handles HTTP requests from the frontend.
* main.py: A CLI (Command Line Interface) version of the bot for local testing.
* chatbot_gpt.py: Manages the connection to Azure OpenAI API.
* retriever.py: Handles semantic search queries to Azure AI Search to retrieve relevant documents.
* prompt_builder.py: The core logic for context injection. It assembles the prompt, enforces privacy rules, and injects retrieved documents.
* cleaned_hr_dataset.json: A database of employee profiles.
* .env: Configuration file for API keys (Not included in repo).

## Installation & Setup

### 1. Clone the repository
git clone https://github.com/Adelllllllll/Azure-HR-Chatbot

cd Azure-HR-Chatbot

### 2. Create a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Configuration (.env)
Create a .env file at the root of the project. Do not commit this file.
Add your Azure credentials:

AZURE_SEARCH_ENDPOINT=https://your-search-service.search.windows.net
AZURE_SEARCH_KEY=your_azure_search_key
AZURE_SEARCH_INDEX=your_index_name

AZURE_OPENAI_ENDPOINT=https://your-openai-service.openai.azure.com/
AZURE_OPENAI_KEY=your_openai_key

## Usage

### Option A: Run the API (Backend)
To start the server for the web interface:
uvicorn api_backend:app --reload

The API will be available at http://127.0.0.1:8000

### Option B: Run the CLI (Terminal Mode)
To chat with the bot directly in your terminal:
python main.py

## Privacy & Logic
The logic in prompt_builder.py ensures that:
1. If a user asks about their own salary/leave -> Allowed.
2. If a user asks about someone else -> Blocked (unless requesting public info like email/role).
3. The model is instructed to cite sources for every answer.

## Credits
* Partner: Microsoft
* School: EFREI Paris
* Dev : Adel ZAIRI