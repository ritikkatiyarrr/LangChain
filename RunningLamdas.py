from langchain.chat_models import init_chat_model
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableLambda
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
# Step 1: Prompt for Movie Suggestion
# -------------------------------
suggest_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a movie expert that suggests movies."),
    ("human", "Suggest me a {genre} movie from {year}. Just give the movie title only.")
])

# -------------------------------
# Step 2: Custom RunnableLambda function to print the title
# -------------------------------
def print_title_func(title: str) -> str:
    print(f"\n🎬 Suggested Movie Title: {title}\n")
    return title  # must return the title so it can flow to next step

Print_Title = RunnableLambda(print_title_func)

# -------------------------------
# Step 3: Prompt for Movie Summary
# -------------------------------
summary_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that summarizes movies."),
    ("human", "Give me a short summary of the movie: {movie_title}")
])

# -------------------------------
# Step 4: Output parser
# -------------------------------
parser = StrOutputParser()

# -------------------------------
# Step 5: Build the Chain
# -------------------------------
movie_chain = (
    suggest_prompt
    | model
    | parser
    | Print_Title          # custom lambda prints the title
    | summary_prompt
    | model
    | parser
)

# -------------------------------
# Step 6: Run the Chain
# -------------------
