AutoStream Conversational AI Agent
--- Developed by Kavya Devisetty

## Overview

I built this conversational AI Agent as part of an AI assignment to simulate a real - world SaaS assistant, which provides automated video editing tools for content creators.

The agent can:

- Answer product-related queries using a knowledge base (RAG)
- Detect user intent (greeting, query, high-intent)
- Identify high-intent users
- Capture leads via a mock API function

 ## Features

✅ Intent Detection

Classifies user input into:

- Greeting
- Product/Pricing Query
- High-Intent Lead

✅ RAG (Retrieval-Augmented Generation)

The agent retrieves answers from a local knowledge base (JSON) instead of hardcoding.
Includes:
- Pricing plans (Basic & Pro)
- Features
- Company policies

✅ Lead Capture System

When a user shows high intent, the agent:
1. Asks for:
   - Name
   - Email
   - Platform (YouTube, Instagram, etc.)
2. Calls a mock function:
def mock_lead_capture(name, email, platform):
    print(f"Lead captured successfully: {name}, {email}, {platform}")

✅ Conversation Memory

The agent retains context across multiple turns (5–6 turns) using memory buffers.

## Architecture
The system follows a modular pipeline:
User Input → Intent Detection → Decision Flow
  ↳ Query → RAG → Response
  ↳ High Intent → Lead Collection → API Call

Why LangChain?
LangChain was chosen for:
- Easy integration with LLMs
- Built-in memory management
- Simple RAG pipeline setup

## Tech Stack
- Language: Python 3.9+
- Framework: LangChain
- LLM: GPT-4o-mini
- Data Storage: JSON (local knowledge base)

## Project Structure
project/
│── main.py
│── intent.py
│── rag.py
│── lead_capture.py
│── data.json
│── requirements.txt
│── README.md

 ## How to Run
1. Clone the repository
git clone <your-repo-link>
cd project
2. Install dependencies
pip install -r requirements.txt
3. Run the project
python main.py

Sample Flow
User: Hi
Agent: Hello! How can I help you?

User: What is your pricing?
Agent: (Fetches from knowledge base)

User: I want to try the Pro plan
Agent: (Detects high intent)

Agent:
- What’s your name?
- Your email?
- Which platform do you create on?

→ Calls lead capture function

## Deliverables
- Conversational AI Agent
- RAG-based knowledge retrieval
- Intent classification
- Lead capture system

## Future Improvements

- WhatsApp integration using webhooks
- Database-based lead storage
- Advanced intent classification using ML models
- UI interface (Streamlit / Web App)

## My Approach

I focused on building a simple and clean architecture rather than overcomplicating the solution.  
The project separates intent detection, knowledge retrieval, and lead capture into modular components for better readability and scalability.

I prioritized:
- Clear conversation flow
- Correct intent handling
- Realistic lead capture logic

## Demo link 
 https://drive.google.com/file/d/1WP2DtQOLSAUrvR0Y7lzroPrxO94n4Zfm/view?usp=sharing
