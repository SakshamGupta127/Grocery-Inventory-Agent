# Grocery Inventory Agent

An AI-powered SQL agent that answers questions about grocery inventory data using natural language. Built with LangChain, Ollama (Mistral), and Streamlit.

## Overview

This project uses a ReAct-based LangChain SQL agent to query a SQLite database containing grocery inventory data. Users can ask questions in plain English through a Streamlit web interface, and the agent will fetch data, perform calculations, and return answers.

## Features

- Natural language querying of grocery inventory data
- Automatic SQL generation and execution
- Custom tool for revenue/sales calculations
- Streamlit-based web UI
- Powered by a local Mistral model via Ollama

## Project Structure

| File | Description |
|------|-------------|
| `agent.py` | Sets up the LangChain SQL agent with Ollama LLM, toolkit, and custom tools |
| `custom_tools.py` | Defines custom LangChain tools (e.g., `calculate_max_revenue`) |
| `prompt.py` | Contains the system prompt with schema info, rules, and examples |
| `user_input.py` | Streamlit app providing the chat interface |
| `load_excel.py` | Utility to load `grocery_data.xlsx` into the SQLite database |
| `grocery_data.xlsx` | Source Excel file with inventory data |
| `grocery_data.db` | SQLite database used by the agent |

## Prerequisites

- Python 3.9+
- [Ollama](https://ollama.com/) installed and running with the `mistral` model pulled

## Installation

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd <repo-folder>
   ```

2. Install dependencies:
   ```bash
   pip install langchain langchain-community langchain-ollama streamlit pandas openpyxl
   ```

3. Pull the Mistral model in Ollama:
   ```bash
   ollama pull mistral
   ```

4. Load the Excel data into SQLite (if starting fresh):
   ```bash
   python load_excel.py
   ```

## Usage

Run the Streamlit app:

```bash
streamlit run user_input.py
```

Then open the provided URL in your browser and ask questions like:

- "What is the inventory for SKU-3?"
- "What is the maximum revenue for SKU-2?"
- "Which SKU has the highest potential sales?"

## Database Schema

**Table:** `report`

| Column | Type | Description |
|--------|------|-------------|
| SKU | string | Product identifier (format: SKU-X) |
| Inventory | integer | Current stock quantity |
| daily_order_qty | integer | Daily order quantity |
| expiry_date | date | Product expiry date |
| unit_price | integer | Price per unit |
| re_order_time | integer | Reorder lead time |
| safety_stock | integer | Minimum safety stock level |

## How It Works

1. User submits a question via the Streamlit interface
2. The LangChain SQL agent interprets the question
3. The agent queries the SQLite database using generated SQL
4. If calculations are needed, the agent calls custom tools (e.g., revenue = inventory × unit_price)
5. The final answer is displayed in the UI
