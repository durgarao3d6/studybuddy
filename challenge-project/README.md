# StudyBuddy · Python study lab

This standalone challenge app uses the notes in [challenge](../challenge/). The separate mentoring pilot has its own roadmap. Run everything below from challenge-project with Python 3.11 or 3.12.

1. Run `python -m venv .venv`. Activate with `.venv\Scripts\activate.bat` in Windows Command Prompt, `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux.
2. Run `python -m pip install -r requirements.txt`.
3. Copy .env.example to .env here. Set GROQ_API_KEY from [Groq Console](https://console.groq.com/keys). Keep it private. The default model is openai/gpt-oss-20b. Alternatively set LLM_PROVIDER=ollama after running ollama pull llama3.2:3b. Structured output needs a compatible model. No automatic fallback.
4. Run `python -m streamlit run app.py`. Chat retains four previous messages. Explain produces three revision points. Flashcards generates five cards.
5. Run `python -m unittest discover -s tests` for offline checks. No API key needed. Use synthetic, non-confidential material only. Cloud inputs leave your computer.

![Day 7 StudyBuddy v0.1 browser capture](docs/day07.png)

| Day | Run or inspect |
|---|---|
| 1 | Read the problem statement in the repository README |
| 2 | python demo.py |
| 3 | Set the provider in .env and restart |
| 4 | python day04_demo.py |
| 5 | python quiz.py |
| 6 | python -m studybuddy.chat or python -m studybuddy.chat --full |
| 7 | python -m streamlit run app.py |
