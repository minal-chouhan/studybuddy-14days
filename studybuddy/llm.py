
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from .env
load_dotenv()


def get_llm(temperature: float = 0.3):
    """
    Create and return a Groq chat model.

    Args:
        temperature: Controls response randomness.
                     0 = more consistent
                     1 = more varied

    Returns:
        ChatGroq model instance.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found. Check your .env file.")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature,
        max_tokens=512,
        api_key=api_key
    )

    return llm
