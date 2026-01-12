import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Verify required API keys are set
required_keys = ["OPENAI_API_KEY", "TAVILY_API_KEY"]
missing_keys = [key for key in required_keys if not os.getenv(key)]

if missing_keys:
    raise ValueError(
        f"Missing required environment variables: {', '.join(missing_keys)}\n"
        "Please create a .env file with your API keys. See .env.example for reference."
    )
