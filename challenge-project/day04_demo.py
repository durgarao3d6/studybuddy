from studybuddy.chains import build_chains
from studybuddy.llm import get_llm


def main():
    explain_chain, revision_chain, study_chain = build_chains(get_llm())
    topics = ["prompt templates", "output parsers", "prompt chaining"]
    inputs = [dict(level="college", topic=t) for t in topics]
    results = study_chain.batch(inputs, config={"max_concurrency": 1})
    for topic, notes in zip(topics, results):
        print(f"## {topic}\n\n{notes}\n")


if __name__ == "__main__":
    main()
