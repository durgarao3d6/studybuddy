# Day 2 · Make an LLM call

**Goal.** Change teaching style while holding the learner question fixed.

A virtual environment isolates dependencies. The local .env file supplies credentials and a model ID. The provider client sends messages to a remote API when invoke runs. The system message sets teaching rules, the human message carries the question and the AI message contains the reply.

Run python demo.py from challenge-project. It asks for a three-line explanation using teacher, examiner and cricket roles. It repeats the cricket prompt at temperature 1 after temperature 0. Higher temperature can increase variation. Neither setting guarantees accuracy or identical wording. A maximum token setting caps generation length and may truncate an answer.

**Check.** Compare whether the analogy helped without changing the facts. Never include credentials in screenshots. If a call fails, distinguish missing credentials, unavailable models and rate limits before changing prompts.
