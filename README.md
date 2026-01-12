# Customer Support Bot

A customer support chatbot for Swiss Airlines built with **LangGraph**.

## Features

- Flight information lookup and updates
- Hotel booking
- Car rental booking
- Excursion recommendations
- Policy lookup with RAG
- Human-in-the-loop approval for sensitive actions

## Architecture

```
Primary Assistant
    ├── Flight Booking Assistant
    ├── Hotel Booking Assistant
    ├── Car Rental Assistant
    └── Excursion Assistant
```

## Setup

1. Install dependencies:
```bash
pip install langgraph langchain-openai langchain-tavily python-dotenv pandas numpy pytz requests
```

2. Create a `.env` file with your API keys:
```bash
cp .env.example .env
# Edit .env with your actual API keys
```

3. Run the bot:
```bash
python -m customer_support.main
```

## Testing

```bash
python -m customer_support.test_bot
```

## Project Structure

```
customer_support/
├── main.py          # Entry point
├── graph.py         # LangGraph definition
├── state.py         # State definitions
├── assistants.py    # Assistant prompts
├── utils.py         # Helper functions
├── db.py            # Database setup
├── config.py        # Configuration
└── tools/
    ├── flights.py
    ├── hotels.py
    ├── cars.py
    ├── excursions.py
    └── policy.py
```

## License

MIT
