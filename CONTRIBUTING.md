# Building StudyBuddy one branch at a time

Use the [pilot roadmap](README.md) to choose one small behaviour. Keep one active task. The first commit and ignore rules are in place. You can skip the older repository initialization instructions.

## First branch

If you already cloned the repo, open that folder and skip the first two commands. If you have uncommitted work, save it on its own branch before switching.

```bash
git clone https://github.com/durgarao3d6/studybuddy.git
cd studybuddy
git switch main
git pull --ff-only
git switch -c feature/groq-connection
python -m venv .venv
```

Activate the environment using one command for your terminal.

- PowerShell — `.\.venv\Scripts\Activate.ps1`
- Windows Command Prompt — `.venv\Scripts\activate.bat`
- macOS or Linux — `source .venv/bin/activate` (use python3 for environment creation if necessary)

### First task — one working call

1. Create `requirements.txt` with langchain-core, langchain-groq and python-dotenv on separate lines. Run `python -m pip install -r requirements.txt`.
2. Create `.env.example` with an empty `GROQ_API_KEY=` and `GROQ_MODEL=openai/gpt-oss-20b`. Copy to `.env` and add your key only there. Check `git check-ignore .env` prints .env.
3. Create an empty `studybuddy/__init__.py`. In `studybuddy/llm.py`, load settings with dotenv, check for a missing key and return a configured ChatGroq client from `get_llm()`. Importing the module must not send a request. Reuse earlier code where it helps.
4. Create `demo.py` at the root. Inside a main guard, get the client, call invoke with “Explain database pagination in one sentence” and print the returned message content. [ChatGroq reference](https://docs.langchain.com/oss/python/integrations/chat/groq).
5. Run `python demo.py` from the root. Expect a non-empty explanation. Test missing credentials by temporarily clearing the local key in a fresh process with no exported key. Expect a readable error naming the setting without exposing its value. Restore the key. Never post it in a PR.
6. If imports fail, check `python -m pip show langchain-groq` in the activated environment. For a 401 check the local key. For a 429 wait for the quota reset. Report blocked tests honestly.

**Stop here.** No UI, second provider or routing in this branch. Be ready to explain where the network call happens.

## Grow the project one branch at a time

Add only the files needed for the current behaviour. Each path below is relative to the repository root. A slash means a folder. Do not pre-create empty layers or future branches. Start each new branch from the latest merged main.

| Step and suggested branch | Files to add or extend | Stop when you can demonstrate |
| --- | --- | --- |
| 1 · `feature/groq-connection` | `requirements.txt`, `.env.example`, `studybuddy/__init__.py`, `studybuddy/llm.py`, `demo.py` | Foundation. A synthetic prompt returns text and a missing key produces a clear error. Follow the steps above. |
| 2 · `feature/assignment` | `studybuddy/assignment.py`, `tests/test_assignment.py` | P1–P2. Reject blank input. Record a task, learning level and essential versus optional topics. |
| 3 · `feature/study-chains` | `studybuddy/prompts.py`, `studybuddy/chains.py`, `tests/test_chains.py` | P2. Explain the task and return three revision points including a check the learner can perform. |
| 4 · `feature/learner-ui` | `app.py`, extend `requirements.txt` | P1–P2. Run `python -m streamlit run app.py`. Enter a task and see its explanation. Keep prompts and model setup out of the UI. |
| 5 · `feature/task-context` | `studybuddy/session.py`, `tests/test_session.py` | P3. Ask a follow-up, explore a tangent, then resume. A new session must not inherit the previous task. |
| 6 · `feature/code-evidence` | `studybuddy/review.py`, `tests/test_review.py` | P4–P5. Paste the README example and distinguish visible operations from unverified database behaviour. |
| 7 · `feature/practice-review` | Extend `studybuddy/review.py`, `studybuddy/session.py` and their tests | P6. Ask one question, wait for an attempt and give feedback tied to the response. |
| 8 · `feature/mentor-summary` | `studybuddy/summary.py`, `studybuddy/storage.py`, `tests/test_summary.py`, `tests/test_storage.py` | P7. Summarize evidence and unknowns. Save, reopen and delete a synthetic review in local SQLite. |
| 9 · `test/pilot-walkthrough` | `tests/test_walkthrough.py`, `docs/pilot-checklist.md` | P1–P7. Repeat the README scenario. Record failures separately from observations about learner understanding. |
| 10 · `docs/pilot-release` | Update `README.md` and `docs/pilot-checklist.md` | A new user can reproduce the walkthrough. Document remaining limitations and the release decision. |

At step 2, add pytest to the development dependencies. Run `python -m pytest -q` from the root. Start with a blank task and a valid task. For later model-dependent tests, pass a fake model with a known reply so tests can run without a real key. Keep live model checks separate. Update the UI and dependencies as each step needs them.

## Submit your work

```bash
git status --short
git add requirements.txt .env.example studybuddy/__init__.py studybuddy/llm.py demo.py
git diff --cached
git commit -m "Connect StudyBuddy to Groq for one mentoring question"
git push -u origin feature/groq-connection
```

Review the staged diff before committing. Press q to leave the diff viewer. For future branches change the branch name and stage only the relevant files. Open [a pull request](https://github.com/durgarao3d6/studybuddy/compare) against main and share the link or branch name in the mentoring chat. A push alone does not start an automated review.

### PR notes to copy

- Current scope — foundation or P1–P7 IDs, the learner problem and the exact behaviour this branch promises\n- Future scope — deferred requests, what evidence would justify them, or none
- What I changed and why
- How to reproduce, including exact test commands and results
- One failure case and what remains unverified
- What I am unsure about
- Related issue, if applicable

## Scope check for every review

Refer to [the pilot scope](README.md#current-scope--studybuddy-v01). Record both sections in the review, even if one is empty.

1. **Current scope.** Identify the branch goal and relevant pilot IDs. State the expected behaviour, actual evidence, missing checks and any blocking fixes. Evaluate foundation work on its own acceptance criteria. A later pilot feature is not due early.
2. **Future scope.** List optional improvements and explicitly excluded features separately. Explain why they can wait and what would justify revisiting them. Do not lower the assessment for omitted future features. If the branch introduces one prematurely, propose the smallest way to isolate or remove it.

Example for the first branch: a missing key that exposes configuration details needs fixing now. A second provider is a future option. Neither the UI nor the final mentor summary is required for this branch.

## Review agreement

1. **Evaluate the original submission first.** Record the branch head commit and compare it with main. Use the checks below. For each finding, identify the file, observed behaviour, impact and a concrete test or fix.
2. **Explain the reasoning.** Separate defects from optional improvements. Ask a short question about the implementation and let the author explain or correct it.
3. **Make corrections traceable.** When a rewrite is useful, put it in a separate follow-up commit on the working branch. Preserve the original submission. Avoid history rewrites, unrelated cleanup and new patterns without a concrete benefit. If the branch changed, review the latest diff first.
4. **Verify the change.** Run the relevant tests where possible and report any missing credentials or skipped checks. Distinguish original results from results after assistance. The author reviews the changes before merging.

| Check | Evidence to look for |
| --- | --- |
| Behaviour | The stated acceptance case works and failures are handled. |
| Understanding | The author can trace the input, the model call and the output, and explain a small variation. |
| Design | Each part has a clear responsibility. Added abstractions solve an observed problem. |
| Verification | Reproducible checks cover the normal path and a meaningful failure. |
| Data handling | No secrets, personal data or confidential examples appear in code, logs or attachments. |

Mark each check **met**, **needs work** or **unverified**. Record what would resolve each gap. A code diff alone cannot establish the author's understanding.
