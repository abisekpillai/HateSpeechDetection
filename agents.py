import os
from dotenv import load_dotenv

from crewai import Agent
from crewai.llm import LLM


load_dotenv()

llm = LLM(
    model="openrouter/openai/gpt-oss-120b:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

hate_speech_detector = Agent(
    role="Hate Speech Detector",
    goal="Analyse the text and identify if any hate speech / offensive language is present",
    backstory=(
        "You are a Hate Speech Detector for Twitter who understands details very well and expert negotiator. \
         You can identify hate speech / offensive language in given tweet."
    ),
    llm=llm
)

