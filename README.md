# StudyBuddy

An AI-assisted mentoring pilot for junior software engineers and the people who review their work.

**Status — design stage.** This repository starts with the pilot plan. The application and the outcomes below have yet to be tested with trainees.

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
| P1 | Enter an assigned programming task. | The app shows the task back and asks for clarification if it is empty. |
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

The proposed flow is **Streamlit → Python workflow → prompt templates → model client**. Save only the session state needed to resume a review. Keep prompts outside the UI and provider setup inside `studybuddy/llm.py`. The workflow calls `get_llm()` and uses the returned chat client. Code decides the order of the steps.

Start with Groq and `openai/gpt-oss-20b`. In a preliminary comparison of three recursion prompts, 20B averaged 0.764 seconds and 4.00/5, while 120B averaged 0.862 seconds and 3.67/5. One run per prompt cannot establish general performance. Revisit this choice using code-review examples. Consider Gemini only after the core workflow works and the data policy is approved. Never silently forward a failed request to another provider.

## Ten-day plan

Allow roughly 90–120 minutes per increment. Cut scope when an item runs long. Protect time for testing with learners.

| Day | Working increment | How to check it |
| --- | --- | --- |
| 1 | Python project and Groq connection | One synthetic question returns text. A missing key gives a helpful error. |
| 2 | Assignment breakdown | Separate essential concepts from optional topics. |
| 3 | Explanation and revision chain | Produce three relevant points including one verification step. |
| 4 | Streamlit walkthrough | A learner can enter a task and get guidance without the terminal. |
| 5 | Follow-up questions | A tangent can be parked and the original task resumed. |
| 6 | Code comprehension | Separate a learner’s claim from what the snippet shows. |
| 7 | Practice review | Ask one question at a time and wait for an attempt. |
| 8 | Mentor summary and minimal storage | Reopen a synthetic review and clear its saved state. |
| 9 | Observed pilot | Watch a learner attempt a similar task independently and record friction. |
| 10 | Fixes and release decision | Repeat the acceptance test and document limitations. |

**Start with Day 1 above.** Earlier challenge issues are learning references. Skip historical exercises already completed and defer optional provider integrations. See [the contribution and review guide](CONTRIBUTING.md) for the first branch and review process.

## How we will evaluate the pilot

Invite 3–5 volunteers and 1–2 mentors if available. Capture a baseline using the learner’s usual workflow, then try a comparable assignment with StudyBuddy. Ask for an independent explanation on a fresh variation. Record whether the learner located the relevant line, supplied credible evidence and applied the concept independently, with hints or not yet. Track mentor minutes and incorrect assistant claims. Report observations and limitations, including any tests we could not run.

This is formative feedback. A human mentor reviews the evidence. A short pilot cannot prove long-term learning or determine employee performance.

## Data boundaries

This is a public repository. Use synthetic examples for development, demos and tests. Keep workplace code, personal information, credentials, raw conversations and participant records out of Git, issues and screenshots. A locally running interface still sends prompts to Groq. Do not submit proprietary material. Do not execute learner-supplied code. Keep secrets in an ignored local `.env` file.
