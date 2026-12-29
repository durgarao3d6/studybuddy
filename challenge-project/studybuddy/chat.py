"""Message state belongs to the calling terminal or Streamlit session."""
from langchain_core.messages import HumanMessage, SystemMessage

from .llm import get_llm

PERSONA = ("You are StudyBuddy, a friendly, encouraging Python mentor. "
           "Stay on task, distinguish assumptions from evidence and never invent "
           "missing personal details. End explanations with one check-your-understanding question.")


def chat(history, user_text, *, keep=4, model=None):
    """Keep complete prior turns. None enables the full-history experiment."""
    if not user_text.strip():
        raise ValueError("Enter a question")
    if keep is not None and (keep < 2 or keep % 2):
        raise ValueError("Keep a positive number of complete message pairs")
    context = [m for m in history if m.type != "system"]
    if keep is not None:
        context = context[-keep:]
    system = SystemMessage(content=PERSONA)
    context.append(HumanMessage(content=user_text.strip()))
    reply = (model if model is not None else get_llm()).invoke([system, *context])
    context.append(reply)
    return reply.content, [system, *(context if keep is None else context[-keep:])]


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    history = []
    while True:
        text = input("You: ").strip()
        if text.lower() in {"exit", "quit"}:
            break
        if text:
            answer, history = chat(history, text, keep=None if args.full else 4)
            print("StudyBuddy:", answer)
