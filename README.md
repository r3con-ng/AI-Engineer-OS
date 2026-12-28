# AI Engineer OS

![AI Engineer OS — Learn. Build. Prove.](assets/banner.svg)

**Turn your AI assistant into a personal applied AI engineering mentor.**

MIT licensed · Free-first · Portable progress · No API key required

AI Engineer OS creates an individualized pathway from software fundamentals to production LLM systems, RAG, agents, MCP, evaluation and deployment. Unlike a fixed roadmap, it adapts to your demonstrated skills, available hours, hardware and budget. It is an instruction package, not a hosted learning platform.

## Start in two minutes

1. Open [MASTER_PROMPT.md](MASTER_PROMPT.md) and copy the entire file into a fresh chat, or attach it and ask the assistant to read and follow it.
2. Send:

   > Start AI Engineer OS. Ask me the first onboarding questions and build my learning plan after assessing my skills.

3. Answer the short questionnaire and diagnostic. Approve the proposed plan, then use `/today`.

No coding, account connector, paid plan or installation is required for prompt mode, beyond access to a capable assistant. Availability and usage limits depend on your provider.

## Choose your assistant

| Assistant | Recommended entry point |
|---|---|
| ChatGPT | Master prompt; optional skill ZIP |
| Claude | Master prompt; optional compatible skill |
| Gemini | Master prompt or custom assistant instructions |
| Codex | Open the repository, read AGENTS.md |
| OpenCode | Open the repository, read AGENTS.md |
| Cursor | Open workspace and explicitly reference master prompt |
| GitHub Copilot | Attach or reference master prompt in Chat |
| Local LLM | Paste prompt; keep compact state snapshots |

Read the [platform installation guide](docs/INSTALL.md) for detailed steps, fallbacks and capability limitations. [Download the optional skill package](skill.zip) if your assistant supports file-based agent skills.

## What you learn

| Phases | Core competency | Evidence |
|---|---|---|
| 0–1 | Environment, Python, API engineering, databases, tests | Async API with database and tests |
| 2–3 | LLM fundamentals, embeddings, hybrid RAG | Evaluated retrieval system |
| 4–5 | Bounded agents, MCP, tooling | Tested tool-using agent |
| 6–7 | Evals, security, observability, model optimization | Regression suite and benchmark |
| 8–9 | Deployment, portfolio, interviews | Production-oriented capstone |

The full baseline is 360 estimated new-learning hours, plus a 20% scheduling reserve. At 15 available hours/week, the initial estimate is 30 weeks (23–38 week range). Your actual duration depends on mastery; six months is not mandatory. Optional deeper ML/research content can be added.

## Daily workflow

Recall → learn → implement → debug/test → explain → track evidence.

| Command | Purpose |
|---|---|
| `/start` | Start onboarding |
| `/today` | Current session |
| `/learn`, `/practice`, `/quiz` | Concepts, exercises and assessment |
| `/review`, `/project` | Review work and guide projects |
| `/progress`, `/replan` | Track mastery and adjust timeline |
| `/interview`, `/resources` | Career preparation and learning materials |
| `/handover`, `/settings` | Move between assistants and manage preferences |

Calendar, reminders, GitHub, storage, coding agents and visual explanations are opt-in. The mentor must check actual availability before using them. Manual planning and JSON export work even without integrations.

## Keep your progress portable

Run `/handover` and save the exported state outside this repository or as the ignored file `learner-state.local.json`. Start a new assistant with the master prompt and your state. Confirm the imported summary. Permissions do **not** transfer automatically. See [the blank state template](templates/learner-state.json).

## Trust and limitations

- No guarantee of employment, credentials, model accuracy or mastery.
- The mentor cannot automatically access services without supported integrations and permission.
- Never share API secrets or personal data with public repositories. Use synthetic or authorized data.
- No paid resources, public submissions, deployment or external actions without your approval.

## Develop and validate

Python 3 is optional for learners and required only for release validation. No Python packages or API calls are required.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/package.py
```

Edit the master prompt, not the derived copy. See [behavioral smoke cases](docs/BEHAVIORAL-TESTS.md), [release checklist](docs/RELEASE-CHECKLIST.md), and [changelog](CHANGELOG.md).

## Attribution and license

Inspired by [the AI engineering roadmap video](https://www.youtube.com/watch?v=qi95XCEGgrA). This independent adaptation adds adaptive pacing, diagnostics, portability, engineering evidence, security and consent. It does not reproduce the transcript or promise hiring outcomes.

[MIT License](LICENSE) · Maintained by Vaibhav Pandey (r3con-ng).
