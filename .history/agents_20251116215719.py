import os
from dotenv import load_dotenv
from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

def make_gemini_llm(model_name: str = "gemini-2.5-flash", temperature: float = 0.3):
    """Create a Gemini LLM instance using the API key from .env"""
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in .env file")
    
    # Use ChatGoogleGenerativeAI with explicit model name
    llm = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        google_api_key=api_key,
        convert_system_message_to_human=True
    )
    return llm


def marketing_specialist_agent(llm, verbose: bool = True):
    """Create a marketing specialist agent"""
    return Agent(
        role="Marketing Specialist",
        goal=(
            "Devise data-driven marketing strategies, actionable campaigns, and content plans that "
            "drive measurable growth and ROI."
        ),
        backstory=(
            "A senior marketing strategist experienced in market research, positioning, GTM, "
            "and integrated campaigns across digital channels."
        ),
        llm=llm,
        allow_delegation=False,
        verbose=verbose,
    )
