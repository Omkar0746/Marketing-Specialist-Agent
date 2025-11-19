import os
import streamlit as st
from dotenv import load_dotenv
from crewai import Crew, Process
from agents import make_gemini_llm, marketing_specialist_agent
from tasks import marketing_plan_task

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Marketing Specialist Agent", page_icon="📈", layout="wide")

st.title("Marketing Specialist Agent")
st.caption("Powered by CrewAI + Google Gemini")

with st.sidebar:
    st.subheader("Model Settings")
    api_key = st.text_input("Google Gemini API Key", type="password", help="Set GOOGLE_API_KEY here for this session")
    if not api_key:
        api_key = os.getenv("GOOGLE_API_KEY")
    
    model = st.selectbox(
        "Gemini Model",
        [
            "gemini-1.5-pro",
            "gemini-1.5-flash",
            "gemini-2.0-flash",
        ],
        index=0,
    )
    temperature = st.slider("Temperature", 0.0, 1.0, 0.3, 0.1)

st.markdown("---")

with st.form("marketing_brief"):
    st.subheader("Brief")
    col1, col2 = st.columns(2)
    with col1:
        product = st.text_area("Company / Product", placeholder="Describe the product, value, differentiation")
        audience = st.text_area("Target Audience", placeholder="Describe ICP, segments, or personas")
        tone = st.text_input("Brand Tone / Voice", value="Pragmatic, helpful, confident")
        timeline = st.text_input("Timeline", placeholder="e.g., Next quarter, 6 weeks, etc.")
    with col2:
        objective = st.text_area("Objective", placeholder="Primary outcome to achieve")
        channels = st.multiselect(
            "Primary Channels",
            [
                "SEO",
                "Content Marketing",
                "Email",
                "LinkedIn",
                "X/Twitter",
                "Instagram",
                "YouTube",
                "Paid Search",
                "Paid Social",
                "Influencer",
                "Community",
                "Partnerships",
                "Events/Webinars",
            ],
            default=["Content Marketing", "LinkedIn"],
        )
        budget = st.text_input("Budget (optional)", placeholder="e.g., $10k/month")
        markets = st.text_input("Key Markets (optional)", placeholder="e.g., US, India, EU")

    submitted = st.form_submit_button("Generate Marketing Plan", use_container_width=True)

if submitted:
    if not api_key:
        st.error("Please provide a Google Gemini API key in the sidebar or set GOOGLE_API_KEY environment variable.")
        st.stop()

    try:
        llm_config = make_gemini_llm(api_key=api_key, model_name=model, temperature=temperature)
        agent = marketing_specialist_agent(llm_config=llm_config)
        task = marketing_plan_task(agent)
        crew = Crew(
            agents=[agent],
            tasks=[task],
            process=Process.sequential,
            verbose=True,
        )

        inputs = {
            "objective": objective.strip(),
            "product": product.strip(),
            "audience": audience.strip(),
            "tone": tone.strip(),
            "channels": ", ".join(channels) if channels else "",
            "budget": budget.strip(),
            "timeline": timeline.strip(),
            "markets": markets.strip(),
        }

        with st.spinner("Generating plan..."):
            result = crew.kickoff(inputs=inputs)

        if hasattr(result, "raw"):
            output_text = result.raw
        else:
            output_text = str(result)

        st.success("Plan generated")
        st.markdown(output_text)
        st.download_button(
            label="Download as Markdown",
            data=output_text,
            file_name="marketing_plan.md",
            mime="text/markdown",
        )
    except Exception as e:
        st.error(f"Failed to generate plan: {e}")
