# Day 6 · Where does memory live?

Each call in this app receives a system message, selected previous turns and the new question. The application owns that history. Retaining more messages can increase cost, latency and pressure on the context window.

Compare python -m studybuddy.chat --full with python -m studybuddy.chat. In separate sessions say “I am Sam. Exam Friday”, ask about loops, ask about lists, then ask for your exam day. Use invented personal details. Type exit to finish.

The offline recorder test observed the original detail in the full request. With four prior messages, the loops and lists exchanges occupied both available turns, so Friday was absent. The system instruction appeared exactly once in both cases. This checks what was sent. A live model may guess or repeat facts in later replies, so its recall is not proven by this test.

Try predicting what remains after just one intervening question. The four-message limit applies to prior conversation, excluding the system message and new question.

[Messages](https://docs.langchain.com/oss/python/langchain/messages) · [Short-term memory](https://docs.langchain.com/oss/python/langchain/short-term-memory)
