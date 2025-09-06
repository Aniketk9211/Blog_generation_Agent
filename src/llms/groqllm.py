import os
import sys
from langchain_groq import ChatGroq
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv()
        self.groq_api_key = os.getenv("GROQ_API_KEY")

    def get_llm(self):
        try:
            os.environ["GROQ_API_KEY"] = self.groq_api_key
            llm = ChatGroq(api_key=self.groq_api_key, model="llama-3.3-70b-versatile")
            return llm
        except Exception as e:
            raise ValueError(f"Error occurred while getting LLM: {e}")

