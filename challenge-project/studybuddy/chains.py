from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from .prompts import EXPLAIN, REVISE
from .llm import get_llm
from .schemas import FlashcardSet, Quiz


def validate_points(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) != 3 or not all(line.startswith("- ") for line in lines):
        raise ValueError("Expected three revision bullets beginning with '- '.")
    return "\n".join(lines)


def build_chains(model):
    explain_chain = EXPLAIN | model | StrOutputParser()
    revision_chain = REVISE | model | StrOutputParser() | RunnableLambda(validate_points)
    study_chain = explain_chain | (lambda lesson: {"text": lesson}) | revision_chain
    return explain_chain, revision_chain, study_chain


def _generate(topic, schema, instruction):
    if not topic.strip():
        raise ValueError("Enter a topic")
    maker = get_llm().with_structured_output(schema, method="json_schema")
    return maker.invoke(instruction + "\nTopic: " + topic.strip())


def make_flashcards(topic):
    return _generate(topic, FlashcardSet, "Write exactly five short beginner flashcards.")


def make_quiz(topic):
    return _generate(topic, Quiz, "Write 3 questions with 4 choices each. "
                     "Use a zero-based correct_index (0 through 3).")
