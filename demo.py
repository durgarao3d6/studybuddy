from studybuddy.llm import get_llm


def main():
    question = "Explain what an LLM is in three short lines."
    roles = ["a patient teacher", "a strict examiner", "a friend using cricket analogies"]
    for role, temp in [(r, 0) for r in roles] + [(roles[-1], 1)]:
        reply = get_llm(temperature=temp).invoke([
            ("system", f"You are {role}."), ("human", question)
        ])
        print(role, temp, reply.content, sep="\n")


if __name__ == "__main__":
    main()
