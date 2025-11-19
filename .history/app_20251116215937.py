import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Marketing Specialist Agent", page_icon="📈", layout="wide")

st.title("Marketing Specialist Agent")
st.caption("Powered by Google Gemini 2.5 Flash")

with st.sidebar:
    st.subheader("Model Settings")
    st.info("✅ API Key loaded from .env file\n🤖 Using: Gemini 2.5 Flash")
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
    try:
        # Configure Gemini API
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            st.error("GOOGLE_API_KEY not found in .env file")
            st.stop()
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        # Create the prompt
        prompt = f"""You will craft a complete marketing strategy and campaign plan for the following brief.

Company/Product: {product}
Objective: {objective}
Target audience: {audience}
Brand tone/voice: {tone}
Primary channels: {', '.join(channels) if channels else 'Not specified'}
Budget: {budget if budget else 'Not specified'}
Timeline: {timeline}
Key markets: {markets if markets else 'Not specified'}

Requirements:
- Summarize market landscape and customer insights.
- Define ICP and 2-3 buyer personas with pains, gains, and jobs-to-be-done.
- Provide positioning, value props, and messaging pillars.
- Recommend a channel mix with rationale and budget split (if budget given).
- Deliver a 30-day content plan (titles, hooks, CTAs) where relevant.
- Propose a flagship campaign concept with sample ad copy for 2 channels.
- Specify KPIs, measurement plan, and simple experiment roadmap.
- List risks/assumptions and clear next steps.

Please provide a structured Markdown document with top-level sections in this order:
1. Market Summary & Insights
2. ICP & Buyer Personas
3. Positioning & Messaging
4. Channel Mix & Budget Recommendation
5. 30-Day Content Plan
6. Campaign Concept & Sample Copy
7. KPIs, Measurement & Experiments
8. Risks, Assumptions & Next Steps"""
        
        with st.spinner("Generating plan..."):
            response = model.generate_content(prompt)
            output_text = response.text
        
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
