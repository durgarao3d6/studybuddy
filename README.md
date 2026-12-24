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

## Scope for v0.1

| Build first | Defer until we have evidence of need |
| --- | --- |
| One assignment, a learner level and a small sanitized snippet | Repository ingestion, Jira and code execution |
| Task-specific explanations and three revision points | General-purpose tutoring and large document search |
| Guided questions, evidence checks and a mentor summary | Automated performance grading and analytics |
| Local Streamlit interface and minimal SQLite state | Hosted multi-user access and enterprise sign-in |
| Groq with one configurable model | Automatic routing, fallback, Claude CLI, Ollama and multi-agent orchestration |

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
