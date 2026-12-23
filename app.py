import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="Study Copilot", page_icon="📚", layout="centered")

st.title("📚 Study Copilot (Powered by Gemma)")
st.caption("Turn dense notes or code into simple explanations, quizzes, and flashcards.")

if not api_key:
    st.error("API key not found! Add GEMINI_API_KEY=your_key to your .env file.")
    st.stop()

client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})

# Sidebar controls
with st.sidebar:
    st.header("⚙️ Settings")
    model_choice = st.selectbox(
        "Gemma Model",
        ["gemma-4-31b-it", "gemma-4-26b-a4b-it"],
        index=0,
    )
    difficulty = st.selectbox(
        "Difficulty Level",
        ["Beginner (Simple English)", "Intermediate", "Exam-Ready"],
        index=0,
    )
    st.markdown("---")
    st.markdown("**Built for 305 CodeFest (Session B)**\n\nBuild with Gemma Challenge")

import time

client = genai.Client(
    api_key=api_key,
    http_options={"api_version": "v1beta", "timeout": 60000},
)

def ask_gemma(prompt: str) -> str:
    models_to_try = [model_choice] + [
        m for m in ["gemma-4-26b-a4b-it", "gemma-4-31b-it"] if m != model_choice
    ]
    for m in models_to_try:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=m,
                    contents=prompt,
                )
                return response.text
            except Exception as e:
                if attempt == 0:
                    time.sleep(2)
                else:
                    last_err = e
    return f"⚠️ Both Gemma models are temporarily busy (503). Please click Generate again in a moment! ({last_err})"

SAMPLE_NOTES = (
    "Entropy is a measure of disorder or randomness in a thermodynamic system. "
    "According to the second law of thermodynamics, the total entropy of an isolated "
    "system can never decrease over time; natural processes always tend to move toward "
    "a state of maximum entropy."
)

if "notes" not in st.session_state:
    st.session_state.notes = ""

if st.button("✨ Try Sample Notes"):
    st.session_state.notes = SAMPLE_NOTES

notes = st.text_area(
    "Paste your notes, textbook paragraph, or code snippet:",
    value=st.session_state.notes,
    height=150,
    placeholder="Paste anything confusing here...",
)
st.session_state.notes = notes

tab1, tab2, tab3 = st.tabs(["📖 Explain", "📝 Quiz", "🗂️ Flashcards"])

with tab1:
    if st.button("Generate Explanation", key="btn_explain"):
        if not notes.strip():
            st.warning("Please paste some notes first (or click 'Try Sample Notes').")
        else:
            with st.spinner("Gemma is breaking it down..."):
                output = ask_gemma(
                    f"You are a helpful tutor. Explain the following text at a '{difficulty}' level. "
                    f"Include:\n1. A clear plain-English explanation\n2. 3 key takeaways\n3. One real-world analogy.\n\nText:\n{notes}"
                )
            st.markdown(output)
            st.download_button("⬇️ Download Explanation", output, file_name="explanation.txt")

with tab2:
    if st.button("Generate 3-Question Quiz", key="btn_quiz"):
        if not notes.strip():
            st.warning("Please paste some notes first (or click 'Try Sample Notes').")
        else:
            with st.spinner("Creating your quiz..."):
                output = ask_gemma(
                    f"Create 3 multiple-choice questions (A, B, C, D) based on the text below at a '{difficulty}' level. "
                    f"Put the Answer Key with 1-sentence explanations at the bottom.\n\nText:\n{notes}"
                )
            st.markdown(output)
            st.download_button("⬇️ Download Quiz", output, file_name="quiz.txt")

with tab3:
    if st.button("Generate Flashcards", key="btn_flashcards"):
        if not notes.strip():
            st.warning("Please paste some notes first (or click 'Try Sample Notes').")
        else:
            with st.spinner("Building flashcards..."):
                output = ask_gemma(
                    f"Create 5 concise Q&A study flashcards based on the text below at a '{difficulty}' level. "
                    f"Format each clearly as:\n**Card X**\n- **Q:** ...\n- **A:** ...\n\nText:\n{notes}"
                )
            st.markdown(output)
            st.download_button("⬇️ Download Flashcards", output, file_name="flashcards.txt")