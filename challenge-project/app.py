from pathlib import Path
from studybuddy.loaders import load_all
import streamlit as st

from studybuddy.chains import build_chains, make_flashcards, summarise
from studybuddy.chat import chat
from studybuddy.llm import get_llm

st.set_page_config(page_title="StudyBuddy", page_icon="📘")
state = st.session_state
state.setdefault("history", [])
state.setdefault("result", None)
st.sidebar.title("StudyBuddy")
st.sidebar.caption("PYTHON   /   LEARNING LAB")
topic = st.sidebar.text_input("Topic", "Python recursion").strip()
level = st.sidebar.selectbox("Learner level", ["school", "college", "professional"], index=1)
explain = st.sidebar.button("Explain", type="primary", disabled=not topic)
cards = st.sidebar.button("Flashcards", disabled=not topic)
notes_button = st.sidebar.button("Summarise my notes")
if st.sidebar.button("Chat"):
    state.result = None
if st.sidebar.button("Clear session"):
    state.history = []
    state.result = None
st.sidebar.caption("Use synthetic examples only. Your configured model receives your input.")


def show_error():
    st.error("Request failed. Check .env, model availability, rate limits or response format. "
             "Your previous session is unchanged.")


if explain or cards or notes_button:
    try:
        if notes_button:
            docs = load_all(Path(__file__).parent / "data")
            state.result = ("summary", "My notes", summarise(docs, "map-reduce"))
        elif explain:
            _, _, study_chain = build_chains(get_llm())
            notes = study_chain.invoke({"topic": topic, "level": level})
            state.result = ("notes", topic, notes)
        else:
            state.result = ("cards", topic, make_flashcards(topic).cards)
    except Exception:
        show_error()

if state.result:
    mode, title, result = state.result
    st.header(title)
    if mode == "summary":
        st.write(result)
    elif mode == "notes":
        st.caption("Three revision points")
        st.write(result)
    else:
        for card in result:
            with st.expander(card.question):
                st.write(card.answer)
else:
    st.title("What are you working on?")
    st.write("Ask a Python question, turn a topic into revision notes or practise with five flashcards.")
    if not state.history:
        st.info("Try this  ·  How do I know when a recursive function will stop?")
    for msg in state.history:
        if msg.type != "system":
            st.chat_message("user" if msg.type == "human" else "assistant").write(msg.content)
    if text := st.chat_input("Ask StudyBuddy about Python"):
        try:
            _, state.history = chat(state.history, text)
        except Exception:
            show_error()
        else:
            st.rerun()
