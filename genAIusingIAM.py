import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load .env file
load_dotenv()

# Path to your service account JSON file
service_account_path = os.getenv("API_KEY")

# Set environment variable (needed for google auth)
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = service_account_path

# Initialize Gemini model (IAM method)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)

messages = [
    (
        "system",
        "You are a helpful assistant that translates English to French. Translate the user sentence.",
    ),
    ("human", "I love programming."),
]

ai_msg = llm.invoke(messages)
print(ai_msg)
