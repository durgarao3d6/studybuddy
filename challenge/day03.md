# Day 3 | Choosing a model for StudyBuddy

Groq cloud only. One timed call per prompt after a warm-up. Each cell shows full-response latency in seconds and my quality score out of 5 (accuracy, clarity and instruction following).

| Task | GPT-OSS 120B | GPT-OSS 20B |
|---|---:|---:|
| Explain recursion to a beginner in 50 words or fewer. | 0.672 s / 3.00 | 0.821 s / 4.00 |
| Trace factorial(4) down to factorial(0). Show the result. | 1.251 s / 3.00 | 0.954 s / 4.00 |
| Ask one quiz question about recursion. Do not give the answer. | 0.662 s / 5.00 | 0.516 s / 4.00 |
| Mean | 0.862 s / 3.67 | 0.764 s / 4.00 |

## Recommended default: openai/gpt-oss-20b

20B scored 4/5 on every task. The nesting doll analogy helped explain recursion. Both models returned 24 and withheld the quiz answer. I preferred 120B’s quiz because it required tracing an unfamiliar recurrence. The 20B trace could label caller and callee more clearly.

These six observations do not establish general speed or accuracy. Ollama, cost and token usage were not measured. Set LLM_PROVIDER=groq and GROQ_MODEL=openai/gpt-oss-20b in .env. Keep secrets out of Git.

## What changed when switching providers?

Open weights can be downloaded under the model licence. Closed weights stay with their provider. Either way, hosting is a separate choice. Groq processes prompts remotely under account limits. Local Ollama uses device resources and can work offline after download. Check context length, cost and account quotas for the chosen model before a larger run.

langchain-core defines the interface. Integration packages provide clients. LangChain helps build agents, LangGraph manages stateful workflows and LangSmith supports tracing. The factory isolates provider selection so a prompt does not need to know where inference runs.

**Self-check.** Why would this two-model comparison be insufficient evidence to claim that one provider is faster?
