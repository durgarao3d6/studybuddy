# Day 7 · StudyBuddy v0.1

Run python -m streamlit run app.py. Streamlit reruns Python on interactions. Session state keeps the current chat and last result so opening a card or changing a field does not send a new request. It is not durable storage.

Try a synthetic Python question, ask a follow-up, request revision points using Explain and open the five Flashcards expanders. Return to Chat to check continuity. Clear session before sharing a screen. A browser refresh can start a new session.

For a demo, show the topic first, then a follow-up, the three points and a card reveal. Keep the API key out of frame. If a request fails, check provider access and model capabilities. Verify the model outputs before relying on them.

[Streamlit chat tutorial](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps)
