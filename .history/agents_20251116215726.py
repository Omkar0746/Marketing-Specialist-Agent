import os
from dotenv import load_dotenv
from crewai import Agent
import google.generativeai as genai
from langchain.chat_models.base import BaseChatModel
from langchain_core.messages import BaseMessage
from langchain_core.outputs.chat_generation import ChatGeneration
from langchain_core.outputs.llm_result import LLMResult

# Load environment variables
load_dotenv()

class GeminiChat(BaseChatModel):
    """Custom Gemini Chat Model for CrewAI"""
    api_key: str
    model: str = "gemini-2.5-flash"
    temperature: float = 0.3
    
    def __init__(self, api_key: str = None, model: str = "gemini-2.5-flash", temperature: float = 0.3):
        super().__init__()
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        self.model = model
        self.temperature = temperature
        genai.configure(api_key=self.api_key)
    
    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        """Generate response from Gemini"""
        gemini_model = genai.GenerativeModel(self.model)
        
        # Format messages for Gemini
        text_content = ""
        for msg in messages:
            if hasattr(msg, 'content'):
                text_content += msg.content + "\n"
        
        response = gemini_model.generate_content(text_content)
        
        # Return LLMResult
        return LLMResult(
            generations=[[ChatGeneration(message=BaseMessage(content=response.text))]]
        )
    
    @property
    def _llm_type(self) -> str:
        return "gemini"

def make_gemini_llm(model_name: str = "gemini-2.5-flash", temperature: float = 0.3):
    """Create a Gemini LLM instance using the API key from .env"""
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in .env file")
    
    return GeminiChat(api_key=api_key, model=model_name, temperature=temperature)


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
