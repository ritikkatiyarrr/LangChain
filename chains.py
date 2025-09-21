"""
Function---Process--Action---task    #everything is Runnable
"""

from langchain.chat_models import init_chat_model
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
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
# Build the Chain
# -------------------------------

# 1. Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a movie expert that recommends movies."),
    ("human", "Suggest me a {genre} movie from {year} with a short explanation.")
])

# 2. Output parser (to extract just text)
parser = StrOutputParser()

# 3. Create the chain (prompt → model → parser)
movie_chain = prompt | model | parser

# -------------------------------
# Use the chain
# -------------------------------
response = movie_chain.invoke({
    "genre": "sci-fi",
    "year": "2023"
})

print(response)
