# Quick Start Guide

## 🚀 Getting Started

### Step 1: Verify Installation
All required packages have been installed:
```
✅ crewai>=1.4.1
✅ crewai-tools>=1.4.1
✅ litellm>=1.79.0
✅ python-dotenv>=1.0.0
✅ streamlit>=1.32.0
```

### Step 2: Check Your Setup
```bash
# Verify Python environment
C:\Users\omkar\Downloads\Agent\.venv\Scripts\python.exe --version

# Verify packages
C:\Users\omkar\Downloads\Agent\.venv\Scripts\python.exe -m pip list | grep -E "crewai|litellm|streamlit"
```

### Step 3: Run the Application
```bash
# Windows PowerShell
cd C:\Users\omkar\Downloads\Agent
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Or simply:
```bash
streamlit run app.py
```

The app will open at: `http://localhost:8501`

## 📋 API Key Configuration

Your Google Gemini API key is already configured in `.env`:
```
GOOGLE_API_KEY=AIzaSyB54mOOKeWDQqzdhxHoQKi928P4id68H-U
```

**The app will use this automatically** unless you override it in the Streamlit sidebar.

## 🎯 First Time Usage

1. **Open the app** → `streamlit run app.py`
2. **Fill the marketing brief** with your:
   - Product/Company description
   - Target audience
   - Marketing objective
   - Preferred channels
3. **Click "Generate Marketing Plan"**
4. **Download the result** as Markdown

## 📦 Project Files

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit interface |
| `agents.py` | CrewAI agent definition |
| `tasks.py` | Marketing plan task definition |
| `requirements.txt` | Python dependencies |
| `.env` | API keys and config |
| `README.md` | Full documentation |

## ⚙️ Python Environment

- **Type**: Virtual Environment (venv)
- **Python Version**: 3.11.9
- **Location**: `.\.venv\`
- **Activation**: Automatic when running `streamlit run app.py`

## 🔧 Configuration Options

In the Streamlit sidebar, you can adjust:
- **API Key**: Override the .env value
- **Model**: Choose between gemini-1.5-pro, gemini-1.5-flash, or gemini-2.0-flash
- **Temperature**: 0.0 (deterministic) to 1.0 (creative)

## 📞 Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Clear Cache
```bash
streamlit cache clear
```

### Reinstall Dependencies
```bash
pip install -r requirements.txt --force-reinstall
```

## 🎓 Learn More

- **CrewAI**: https://docs.crewai.com
- **Google Gemini**: https://ai.google.dev
- **Streamlit**: https://docs.streamlit.io
- **LiteLLM**: https://docs.litellm.ai

---

**Happy marketing plan generation!** 🎉
