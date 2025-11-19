# Marketing Specialist Agent with CrewAI

A powerful AI-driven marketing strategy generator powered by **CrewAI** and **Google Gemini**, built with modern Python technologies.

## Features

- **AI-Powered Marketing Plans**: Generate comprehensive marketing strategies using advanced LLMs
- **Interactive Streamlit UI**: User-friendly interface for defining marketing briefs
- **CrewAI Agents**: Intelligent agents that work together to analyze and create marketing strategies
- **Multiple Models**: Support for various Gemini models (1.5-pro, 1.5-flash, 2.0-flash)
- **Customizable Parameters**: Adjust temperature and other model settings
- **Export Capabilities**: Download generated plans as Markdown files

## Tech Stack

- **CrewAI** (≥1.4.1): Multi-agent framework for orchestrating AI workflows
- **CrewAI Tools** (≥1.4.1): Extended tools and utilities for agents
- **LiteLLM** (≥1.79.0): Unified interface for multiple LLM providers
- **Streamlit** (≥1.32.0): Web app framework for data science/AI applications
- **Python-dotenv** (≥1.0.0): Environment variable management

## Project Structure

```
├── app.py              # Main Streamlit application
├── agents.py          # CrewAI agent definitions
├── tasks.py           # Task definitions for agents
├── requirements.txt   # Python dependencies
├── .env              # Environment variables (contains API keys)
└── README.md         # This file
```

## Setup Instructions

### 1. Install Dependencies

The virtual environment has been configured and dependencies installed:

```bash
pip install -r requirements.txt
```

Current installed versions:
- crewai==1.5.0
- crewai-tools==1.5.0
- litellm==1.80.0
- python-dotenv==1.2.1
- streamlit==1.51.0

### 2. Configure API Key

Your Google Gemini API key has been added to `.env`:

```
GOOGLE_API_KEY=AIzaSyB54mOOKeWDQqzdhxHoQKi928P4id68H-U
```

The application will:
- First check for API key in the Streamlit sidebar input
- Fall back to the `.env` file if no input is provided
- Use environment variable if available

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501` in your default browser.

## Usage Guide

### 1. Configuration (Sidebar)
- **Gemini API Key**: Enter your API key (or use the .env default)
- **Model Selection**: Choose between:
  - `gemini-1.5-pro` (Most capable)
  - `gemini-1.5-flash` (Balanced)
  - `gemini-2.0-flash` (Latest)
- **Temperature**: Adjust creativity (0.0 = deterministic, 1.0 = creative)

### 2. Marketing Brief Form
Fill in the following details:

**Left Column:**
- **Company/Product**: Describe what you're marketing
- **Target Audience**: Define your ICP and personas
- **Brand Tone/Voice**: e.g., "Pragmatic, helpful, confident"
- **Timeline**: e.g., "Next quarter", "6 weeks"

**Right Column:**
- **Objective**: Primary outcome to achieve
- **Primary Channels**: Select from 13+ marketing channels
- **Budget** (optional): e.g., "$10k/month"
- **Key Markets** (optional): e.g., "US, India, EU"

### 3. Generate Plan
Click "Generate Marketing Plan" to create a comprehensive strategy including:
- Market landscape and customer insights
- ICP and buyer personas
- Positioning and messaging pillars
- Channel mix recommendations
- 30-day content plan
- Campaign concept and sample copy
- KPIs and measurement plan
- Risks and next steps

### 4. Download Results
Download the generated plan as a Markdown file for easy sharing and editing.

## File Descriptions

### app.py
Main Streamlit application that:
- Provides UI for entering marketing briefs
- Manages API key input and validation
- Orchestrates CrewAI crew execution
- Displays and exports results

### agents.py
Defines the marketing specialist agent:
- **Role**: Marketing Specialist
- **Goal**: Create data-driven marketing strategies
- **Capabilities**: Market research, positioning, GTM, campaign planning

### tasks.py
Defines the marketing plan generation task:
- **Input**: Product details, audience, objectives, channels
- **Output**: Structured Markdown marketing plan

## Environment Variables

The `.env` file contains:
```
GOOGLE_API_KEY=AIzaSyB54mOOKeWDQqzdhxHoQKi928P4id68H-U
```

You can also set this via:
- Streamlit sidebar input
- System environment variable
- `.env` file (current setup)

## Troubleshooting

### API Key Issues
- Ensure `GOOGLE_API_KEY` is set in `.env` or provided in the sidebar
- Verify the API key is valid and has appropriate permissions
- Check that Google Gemini API is enabled in your Google Cloud project

### Model Availability
- Verify the selected model is available in your Google Cloud project
- Latest models (gemini-2.0-flash) may require specific project settings

### Performance
- Larger briefs may take longer to process
- Temperature affects processing time and creativity
- Use lower temperature for faster, more deterministic results

### Dependencies
- Ensure all packages are installed: `pip install -r requirements.txt`
- Virtual environment is activated
- Python 3.10+ is recommended

## Advanced Configuration

### Modify Agent Behavior
Edit `agents.py` to adjust:
- Agent role and goals
- Allow/disable delegation
- Verbose output settings

### Customize Task Requirements
Edit `tasks.py` to modify:
- Task description and requirements
- Expected output format
- Specific sections or metrics

### Extend with More Agents
Add new agents to `agents.py` and create corresponding tasks in `tasks.py` to:
- Add content writer agent
- Add social media strategist
- Add data analyst for metrics

## API Quota and Limits

Monitor your Google Gemini API usage:
- Check your quota in Google Cloud Console
- Be aware of rate limits for API calls
- Consider batch processing for large campaigns

## Support & Documentation

- **CrewAI Docs**: https://docs.crewai.com
- **Google Gemini Docs**: https://ai.google.dev/docs
- **LiteLLM Docs**: https://docs.litellm.ai
- **Streamlit Docs**: https://docs.streamlit.io

## License

This project uses open-source libraries. See individual package licenses for details.

---

**Ready to generate marketing plans!** 🚀
