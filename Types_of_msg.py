from langchain.chat_models import init_chat_model
from langchain.schema import SystemMessage, HumanMessage
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()
api_key = os.getenv("API_KEY")

# Initialize Gemini model
model = init_chat_model(
    "gemini-2.0-flash",
    model_provider="google_genai",
    api_key=api_key
)

# Create messages manually
messages = [
    SystemMessage(content="You are a helpful assistant that explains AI concepts simply."),
    HumanMessage(content="Explain what an LLM is with examples."),
]

# Send messages to Gemini
response = model.invoke(messages)
print(response.content)
