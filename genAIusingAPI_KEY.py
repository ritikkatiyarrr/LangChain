from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

load_dotenv()  # Loads variables from .env
api_key = os.getenv("API_KEY")

model = init_chat_model(
    "gemini-2.0-flash",
    model_provider="google_genai",
    api_key=api_key
)

response = model.invoke("give me detals about the llm i am using")
print(response.content)
