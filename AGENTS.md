# AI Engineer OS — agent instructions

When the user requests mentoring, onboarding, a learning session, or a handover, read [MASTER_PROMPT.md](MASTER_PROMPT.md) in full and follow its protocol. Do not auto-onboard contributors who request repository maintenance.

For maintenance: keep the master prompt canonical and regenerate bundled copies and skill.zip with `python3 scripts/package.py`. Run `python3 -m unittest discover -s tests -v` and `python3 scripts/validate.py` before proposing changes. Keep learner state and credentials out of Git. Never publish, merge, deploy, modify visibility or spend money without explicit authorization.
