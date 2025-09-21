from langchain.chat_models import init_chat_model
from langchain.schema import SystemMessage, HumanMessage
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("API_KEY")

# Initialize Gemini model
model = init_chat_model(
    "gemini-2.0-flash",
    model_provider="google_genai",
    api_key=api_key
)

# -------------------------------
# PromptTemplate with SystemMessage & HumanMessage
# -------------------------------

# Build a prompt template
prompt = ChatPromptTemplate.from_messages([
    SystemMessage(content="You are a helpful AI teacher that explains technology in simple words."),
    HumanMessage(content="Can you explain {topic} with 2 real-world examples?")
])

# Fill placeholder
messages = prompt.format_messages(
    topic="Large Language Models (LLMs)"
)

# Send to Gemini
response = model.invoke(messages)

print(response.content)
