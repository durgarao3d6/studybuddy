from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from .prompts import EXPLAIN, REVISE, SUMMARY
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


def summarise_chain(model=None):
    """Build lazily so loading documents needs no credentials."""
    return SUMMARY | (model if model is not None else get_llm()) | StrOutputParser()


def summarise(docs, method="stuff", *, model=None):
    parts = [d.page_content.strip() for d in docs]
    if not parts or not all(parts):
        raise ValueError("Missing text. Check files or run OCR before summarising.")
    if method not in {"stuff", "map-reduce"}:
        raise ValueError("Use stuff or map-reduce")
    if any(len(p) > 8000 for p in parts):
        raise ValueError("Split long pages into smaller parts first.")
    chain = summarise_chain(model)
    if method == "map-reduce":
        parts = chain.batch([{"text": p} for p in parts], config={"max_concurrency": 1})
    text = "\n\n".join(parts)
    if len(text) > 8000:
        raise ValueError("Use smaller inputs or another reduction pass.")
    return chain.invoke({"text": text})
