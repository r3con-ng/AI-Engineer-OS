# Installation and usage

All examples use the same [master prompt](../MASTER_PROMPT.md). Instructions were prepared for release on 2026-12-28. Product menus, supported features, prices and instruction limits can change; the universal method below is the fallback. Native installations have not been tested on all platforms.

## Universal method (recommended)
1. Download or extract the release archive.
2. Open MASTER_PROMPT.md in a text editor. Copy the entire text into a new conversation, or attach the file and instruct the assistant to read it completely.
3. Send: "Start AI Engineer OS. Begin onboarding with a short batch of questions. Do not use external tools until I opt in."
4. Confirm that it asks questions rather than giving a generic roadmap. Complete the diagnostic, review the estimated hours and approve the plan.
5. Save progress periodically using /handover. In a new chat, load the prompt and saved state; ask to resume after confirming the summary.

If context is limited, provide the mentor protocol in sections and request acknowledgment of all sections before starting. Do not assume that the assistant received or retained an attachment.

## ChatGPT
- Open a new chat, use the universal method, or add the master prompt to a dedicated project's instructions if available and within its limits.
- Optional native skill: if your account has Skills, open Skills, choose Add and upload [skill.zip](../skill.zip). Review the skill before enabling it. Then explicitly ask to start AI Engineer OS.
- If calendar, Tasks, memory, file upload or Skills are unavailable, use the manual schedule, progress export and copy/paste method.
- Official reference: [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## Claude
- Create a conversation, attach or paste MASTER_PROMPT.md, and send the start message.
- If Projects or compatible agent skills are available, add the master prompt as project guidance or import the skill from the archive using the product's current installation interface.
- For Claude Code, open the extracted folder and explicitly ask it to read MASTER_PROMPT.md. No shell command or external tool is necessary for onboarding.
- Do not presume the assistant has calendar or scheduling access. Use the universal fallback when a feature is missing.
- Reference: [Claude documentation](https://docs.anthropic.com/).

## Gemini
- Start a chat with the full prompt, or place it in a custom assistant/Gem instruction field if available and within the length limit.
- Attach the current learner state for each resumed session when necessary.
- Reference: [Gemini help](https://support.google.com/gemini/).

## Codex
- Open the extracted repository in Codex or your editor integration.
- Request: "Read AGENTS.md and MASTER_PROMPT.md. Start AI Engineer OS in mentoring mode; do not edit the repo."
- For optional native skills, import the ai-engineer-os directory using your installed Codex version's documented skill locations. Do not assume automatic discovery.
- Reference: [Codex instruction and skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

## OpenCode
- Open the extracted repository as your workspace.
- Request: "Read AGENTS.md and MASTER_PROMPT.md and start the mentor."
- Select an available free model yourself; confirm any usage cap. Use the master prompt explicitly if the workspace instruction is not loaded.
- Reference: [OpenCode instructions](https://opencode.ai/docs/instructions/).

## Cursor
- Open the extracted folder; attach MASTER_PROMPT.md in chat or copy its full text into chat.
- Ask the assistant to follow the mentoring protocol, not to implement all assignments for you. Keep write permissions off until needed.
- For persistent use, consult the current editor documentation for project rules.
- Reference: [Cursor documentation](https://cursor.com/docs).

## GitHub Copilot
- For a local editor, open the extracted workspace and explicitly reference MASTER_PROMPT.md in Chat; request mentoring mode.
- In supported repository-aware surfaces, attach the repository and explicitly ask it to read the file. Avoid enabling broad repository instructions just for short-lived learning sessions.
- Reference: [GitHub Copilot custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions).

## Local models and other assistants
- Use any already-installed model that can follow a multi-step protocol and fit the prompt in context. Start with small exercises and review its outputs.
- No local model is bundled. CPU-only hardware may suffice for smaller models, but latency and quality vary.
- Offline fallback: use locally downloaded documentation and synthetic data; never claim to have verified current resources without browsing.

## Calendar, reminders, files and GitHub
Opt in during onboarding. The assistant should first determine real capability, then show a proposed action and obtain approval. If unsupported, it should give a manual checklist or schedule. Never give the assistant API keys in chat or automatically grant access based on a handover. Learner state belongs outside the repository or in an ignored local file.

## Troubleshooting
- Generic roadmap instead of questions: ask the assistant to reread onboarding and restart in batches.
- Missing files: paste the master prompt directly. Never ask an assistant to discover credentials.
- State is malformed: keep the original snapshot, repair the reported field, and retry the import.
- Model gives complete answers before your attempt: request hint-only mode and a fresh exercise.
- Paid feature suggested: remind it of free-first policy and ask for an offline/manual alternative.
