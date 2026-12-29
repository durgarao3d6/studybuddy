# Day 4 · Reusable prompt chains

A workflow follows steps chosen by the developer, while an agent can choose its next action at runtime.

A template fills topic and level into the messages. The system instruction sets teaching rules. LCEL uses the pipe operator to pass output to the next component. StrOutputParser extracts text. A separate validator checks the number and shape of bullets.

```mermaid
flowchart TD
A[Topic and level] --> B[Explain with the model]
B --> C[Extract the lesson text]
C --> D[Generate revision points]
D --> E[Check three bullets]
```

Run python day04_demo.py in challenge-project. Three inputs through two model stages require six calls before retries. The example limits concurrency to one. Capture live replies when credentials are available.

**Design decision.** If a lesson already exists, call the revision chain with that lesson instead of generating a second explanation. If learners always want both outputs, compare against a one-call baseline.

**Self-check.** Which step detects a fourth bullet? Can it detect an incorrect explanation?
