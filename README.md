# StudyBuddy

An AI-assisted mentoring pilot for junior software engineers and the people who review their work.

**Pilot status — design stage.** The workplace pilot below is separate from the [challenge notes](challenge/) and [runnable Python learning app](challenge-project/README.md). The pilot outcomes have yet to be tested with trainees.

![StudyBuddy challenge app, Day 7](challenge-project/docs/day07.png)

## The problem

A trainee can submit working code and explain a framework feature, yet struggle to show where the submitted code uses it. A mentor with limited review time needs to know what the trainee has verified and what still needs investigation.

Our first question is simple. **Can a trainee identify an incorrect assumption, check it against evidence and explain the correction independently?**

## First acceptance test

Use a synthetic employee API assignment. Ask the trainee to retrieve ten employees per page. They submit this Java example and say the database returns only ten rows.

```java
List<Employee> employees = repository.findAll();
return employees.stream().skip((long) page * size).limit(size).toList();
```

A useful mentoring session should do the following.

1. Ask the trainee to predict how many rows the repository retrieves for a table of 1,000 employees.
2. Point to the stream operations on the returned list. With a standard unfiltered findAll implementation, pagination here happens in memory. The snippet alone does not show the actual SQL.
3. Ask for evidence such as a query log from a synthetic local test. Never claim to have executed the code or observed a query.
4. Invite the trainee to propose a change and explain how they would test it on an orders API.
5. Summarize the original claim, visible evidence, remaining uncertainty and next check for a mentor. Mark unanswered questions as unresolved.

If the trainee asks about caching, explain its relevance briefly and offer to return to it after the pagination check. Let the learner decide.

## Current scope — StudyBuddy v0.1

The pilot is an AI-assisted technical mentor. A trainee should be able to complete one assignment review in a local Streamlit app. These are planned capabilities. Each row describes what to demonstrate, not a claim that it already works.

| ID | Trainee action | Evidence for the reviewer |
| --- | --- | --- |
| P1 | Enter and reopen an assignment by ID. | Blank input is rejected. A saved task survives a restart or a failed AI call. |
| P2 | Understand the essential concepts. | The trainee can explain why an essential concept matters and distinguish it from an optional tangent. |
| P3 | Ask follow-up questions in context. | After a detour, the assistant can return to the original requirement. |
| P4 | Submit a sanitized implementation. | The trainee can paste a synthetic or approved sanitized snippet for reading only. The app never executes it. |
| P5 | Identify assumptions that need verification. | The review separates the claim, visible code evidence and a concrete check for anything uncertain. |
| P6 | Take part in a simulated technical review. | The assistant asks one question at a time and waits for the trainee’s reasoning before giving feedback. |
| P7 | Generate a learning summary for a mentor. | The summary distinguishes demonstrated understanding, unresolved questions and the next independent task. |

Use Groq for the first working path. Keep only the session state needed for the walkthrough. A mentor makes the final judgement.

## Future scope and explicit exclusions

None of the following is required for v0.1. These are options to reconsider only if pilot evidence justifies the extra work.

| Outside the pilot | When to reconsider |
| --- | --- |
| Multiple autonomous agents and dynamic model routing | A repeatable evaluation exposes a failure that a fixed workflow or configured model cannot address. |
| Claude CLI integration, additional providers and automatic fallback | A concrete deployment need emerges and authentication, data handling and provider terms have been reviewed. |
| Enterprise authentication, Jira integration and repository ingestion | An approved team deployment requires identity or assignment synchronization. |
| Automated code execution | Static review proves insufficient and an isolated execution environment has passed a security review. |
| Advanced analytics and automated grading | Mentors identify a specific evidence gap. Preserve human oversight and assess privacy before collecting additional data. |
| Vector databases | Retrieval tests show simpler document search is inadequate. |
| Microservices and Kubernetes | Measured scaling or operational requirements justify distributed deployment. |

For each pull request, use the [scope review and incremental folder plan](CONTRIBUTING.md). Evaluate the submitted increment only. Record future ideas separately.

## Architecture and decisions

Save the assignment in SQLite before requesting AI analysis. Streamlit displays the saved task by ID. The Python workflow reads that task, closes the database connection and calls Groq through `studybuddy/llm.py`. A retry uses the same ID. See the [assignment storage guide](docs/assignment-storage.md) for the schema, file boundaries and restart test.

Start with Groq and `openai/gpt-oss-20b`. In a preliminary comparison of three recursion prompts, 20B averaged 0.764 seconds and 4.00/5, while 120B averaged 0.862 seconds and 3.67/5. One run per prompt cannot establish general performance. Revisit this choice using code-review examples. Consider Gemini only after the core workflow works and the data policy is approved. Never silently forward a failed request to another provider.

## Ten-day plan

Allow roughly 90–120 minutes per increment. Cut scope when an item runs long. Protect time for testing with learners.

| Day | Working increment | How to check it |
| --- | --- | --- |
| 1 · [#1](https://github.com/durgarao3d6/studybuddy/issues/1) | Connect StudyBuddy to Groq | One synthetic prompt returns text. Missing credentials produce a clear error. |
| 2 · [#2](https://github.com/durgarao3d6/studybuddy/issues/2) | Save and reopen assignments in SQLite | Create and reopen a task after restart without Groq, a network connection or a second insert. |
| 3 · [#3](https://github.com/durgarao3d6/studybuddy/issues/3) | Derive learning objectives from a saved assignment | Separate essential concepts from optional topics and retry after model failure without duplicating the task. |
| 4 · [#4](https://github.com/durgarao3d6/studybuddy/issues/4) | Build task-aware explanation and revision chains | Produce a level-appropriate explanation and three revision points, including an independent verification step. |
| 5 · [#5](https://github.com/durgarao3d6/studybuddy/issues/5) | Build the first Streamlit walkthrough | Enter a task, reopen it by ID and request guidance without leaving the UI. |
| 6 · [#6](https://github.com/durgarao3d6/studybuddy/issues/6) | Keep follow-up questions tied to the current task | A learner can park a tangent and return to the correct task without leaking context to another assignment. |
| 7 · [#7](https://github.com/durgarao3d6/studybuddy/issues/7) | Separate implementation claims from code evidence | The learner can see what the snippet shows and what still needs checking. |
| 8A · [#8](https://github.com/durgarao3d6/studybuddy/issues/8) | Ask one technical review question at a time | Wait for the learner’s prediction before giving guidance or moving forward. |
| 8B · [#9](https://github.com/durgarao3d6/studybuddy/issues/9) | Prepare a mentor summary and verify independent understanding | A mentor can distinguish demonstrated reasoning from unverified claims. |
| 9 · [#10](https://github.com/durgarao3d6/studybuddy/issues/10) | Test the full pilot with synthetic assignments | A reviewer can reproduce the walkthrough and identify where a learner needs help. |
| 10 · [#11](https://github.com/durgarao3d6/studybuddy/issues/11) | Fix pilot blockers and document the release decision | A new developer can run the pilot and understand any remaining limitations. |

Start with #1. Day 8 has two short, sequential tasks. Keep one issue active at a time. See [the branch guide](CONTRIBUTING.md) for the files to add each day. These are pilot days, separate from the original learning challenge.

## How we will evaluate the pilot

Invite 3–5 volunteers and 1–2 mentors if available. Capture a baseline using the learner’s usual workflow, then try a comparable assignment with StudyBuddy. Ask for an independent explanation on a fresh variation. Record whether the learner located the relevant line, supplied credible evidence and applied the concept independently, with hints or not yet. Track mentor minutes and incorrect assistant claims. Report observations and limitations, including any tests we could not run.

This is formative feedback. A human mentor reviews the evidence. A short pilot cannot prove long-term learning or determine employee performance.

## Data boundaries

This is a public repository. Use synthetic examples for development, demos and tests. Keep workplace code, personal information, credentials, raw conversations and participant records out of Git, issues and screenshots. A locally running interface still sends prompts to Groq. Do not submit proprietary material. Do not execute learner-supplied code. Keep secrets in an ignored local `.env` file.
