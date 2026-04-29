# agent.py

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load env
load_dotenv()

# LLM (Groq)
llm = ChatGroq(
    temperature=0,
    model_name="openai/gpt-oss-120b",
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# Function
def generate_report(topic):
    prompt = f"""
    You are an AI research assistant.

    Create a detailed report on: {topic}

    Include:
    - Introduction
    - Key Points
    - Advantages
    - Challenges
    - Conclusion
    """

    response = llm.invoke(prompt)
    return response.content