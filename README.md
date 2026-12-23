<h1 align="center">📚 Study Copilot</h1>
<h3 align="center"><em>Turn dense lecture notes and confusing code into simple explanations, instant quizzes, and downloadable flashcards — powered by Gemma 4.</em></h3>

---

## 💡 Inspiration

Every student knows the feeling: it's late at night, you're staring at a dense textbook paragraph or lecture slide, and you spend hours rewriting notes into flashcards instead of actually learning. As a solo beginner building for 305 CodeFest (Session B — Virtual) and the Build with Gemma Challenge, I wanted to build a simple, zero-setup tool that lets any student paste confusing text and immediately start studying in three different ways.

---

## ⚡ What It Does

Drop in your messy notes, textbook paragraph, or a confusing code snippet → Study Copilot reads it using Google's Gemma 4 model → and hands you back:

1. **Plain-English Explanation:** Tailored to your chosen level (*Beginner*, *Intermediate*, or *Exam-Ready*), complete with 3 key takeaways and a real-world analogy.
2. **Instant 3-Question Quiz:** Multiple-choice questions with an answer key and 1-sentence explanations so you can test yourself right away.
3. **5 Downloadable Flashcards:** Clean Q&A study cards you can export as a `.txt` file.
4. **One-Click Sample Notes:** Judges and first-time users can click **Try Sample Notes** to test the entire app in seconds.

*(Add a screenshot or demo GIF here once recorded!)*

---

## 🔧 How I Built It

- **Frontend / UI:** Python + **Streamlit** — provides a clean web interface with tabs (`Explain`, `Quiz`, `Flashcards`), sidebar settings, and file download buttons without needing separate frontend code.
- **AI Model:** Google **Gemma 4** (`gemma-4-31b-it` and `gemma-4-26b-a4b-it`) via the `google-genai` SDK (`v1beta` endpoint) — powers all explanations, quizzes, and flashcards.
- **Config & Security:** `python-dotenv` + `.gitignore` — keeps `GEMINI_API_KEY` safely stored locally in `.env` and out of GitHub.
---

## 🧗 Challenges I Ran Into

- **Model Not Found (404):** My first call to `gemma-3-27b-it` failed with a `404 NOT_FOUND` error on the default `v1` endpoint. I wrote a quick diagnostic script to list available models on `v1beta`, discovered `gemma-4-26b-a4b-it` and `gemma-4-31b-it`, and updated the app to use them.
- **Server Disconnections & 503 Overloads:** Free-tier requests occasionally hit `RemoteProtocolError` or `503` when one model was busy. I added a 60-second timeout, automatic retry logic, and a fallback that switches between the two Gemma 4 models so the app stays reliable during demos.

---

## 🏅 Accomplishments I'm Proud Of

- Built and shipped a working end-to-end AI web app completely solo as a beginner.
- Successfully connected Python + Streamlit to Google's Gemma 4 models with built-in retry/fallback resilience.
- Added one-click sample data and downloadable outputs so anyone can test and keep their study materials.

---

## 📚 What I Learned

- **Technical:** How API versioning (`v1` vs. `v1beta`), model discovery, environment variables (`.env` / `.gitignore`), and defensive error handling work in real-world AI apps.
- **Workflow:** Committing small, working checkpoints with Git (`git status`, `git add`, `git commit`, `git push`) and keeping scope small enough to finish cleanly.

---

## 🔮 What's Next

Expand it into a complete multi-subject study hub with saved flashcard decks and spaced repetition.

---

## 👥 Team Members

| Name | Role | Owned | Find me |
|------|------|-------|---------|
| Diya | Solo Developer | Full-stack Python app, Gemma 4 integration, docs & demo | [GitHub](https://github.com/diyad05) |

---

## 🏃 Quick Setup (Run Locally)

1. Clone this repository:
   In the terminal paste - 
   git clone [https://github.com/diyad05/starter-hackathon-project.git](https://github.com/diyad05/starter-hackathon-project.git)
   
   cd starter-hackathon-project

2. Install dependencies:
    pip install -r requirements.txt

3. Create a .env file in the root folder with your free Google AI Studio key:
    GEMINI_API_KEY=your_api_key_here

4. Run the app:
    python -m streamlit run app.py

    Open http://localhost:8501 in your browser.