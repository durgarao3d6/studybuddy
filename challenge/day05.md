# Day 5 · What can a schema guarantee?

A free-text response may change headings or omit choices. The quiz needs a predictable contract. A Pydantic model defines the fields and checks values. Field descriptions also tell the model what to generate. The chain binds this schema with with_structured_output and returns an object that the UI can read directly.

- FlashcardSet has a topic and five cards. Each card has a nonblank question and answer.
- Quiz contains three questions with four distinct choices each. The correct index is an integer from 0 through 3. The UI shows 1 through 4, so subtract one before scoring.
- A structurally valid answer may still be false. For example, accepting index 0 for “2+2?” with choices 1, 2, 3, 4 would pass the range check. This is an illustrative error, not a model observation.

Run python quiz.py. Enter Python recursion, answer three questions and independently verify the answer key. For flashcards run the sidebar action. Offline tests reject invalid indices and verify scoring. A live model mistake and screenshot have not been recorded.

[LangChain structured output](https://docs.langchain.com/oss/python/langchain/structured-output) · [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)
