import os
from dotenv import load_dotenv
from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

def make_gemini_llm(api_key: str = None, model_name: str = "gemini-1.5-pro", temperature: float = 0.3):
    """Create a Gemini LLM instance"""
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
    elif not os.environ.get("GOOGLE_API_KEY"):
        os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY", "")
    
    return ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        google_api_key=os.environ.get("GOOGLE_API_KEY")
    )


def marketing_specialist_agent(llm_config: dict, verbose: bool = True):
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
        llm=llm_config,
        allow_delegation=False,
        verbose=verbose,
    )
