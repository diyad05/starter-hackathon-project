import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="Study Copilot", page_icon="📚")
st.title("📚 Study Copilot (Powered by Gemma)")
st.write("Paste any confusing notes below and let Gemma explain them, quiz you, or make flashcards.")

if not api_key:
    st.error("API key not found! Check that your .env file has GEMINI_API_KEY=...")
    st.stop()

client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})

notes = st.text_area("Paste your notes or topic here:", height=150)

if st.button("Explain This") and notes.strip():
    with st.spinner("Thinking with Gemma..."):
        response = client.models.generate_content(
            model="gemma-4-31b-it",
            contents=f"Explain this clearly for a beginner in simple English with 3 bullet-point takeaways:\n\n{notes}",
        )
    st.markdown(response.text)