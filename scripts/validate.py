"""Fail on missing assets, stale copies, corrupt archives or broken local links."""
import json
import re
from pathlib import Path
from zipfile import ZipFile
from planning import validate_state

ROOT = Path(__file__).resolve().parents[1]
def check(condition, message):
    if not condition:
        raise ValueError(message)

def validate():
    for name in ['README.md', 'MASTER_PROMPT.md', 'AGENTS.md', 'LICENSE', 'CHANGELOG.md',
                 'docs/INSTALL.md', 'docs/BEHAVIORAL-TESTS.md', 'docs/RELEASE-CHECKLIST.md',
                 '.github/workflows/validate.yml', 'assets/banner.svg']:
        check((ROOT/name).is_file(), f"Missing {name}")
    skill = ROOT / "ai-engineer-os"
    meta = (skill / "SKILL.md").read_text().split("---", 2)
    check(len(meta) == 3 and re.search(r"^name: ai-engineer-os$", meta[1], re.M), "Invalid skill name")
    check(bool(re.search(r"^description: .+\S", meta[1], re.M)), "Missing description")
    check((ROOT/'MASTER_PROMPT.md').read_bytes() == (skill/'references/mentor-protocol.md').read_bytes(), "Stale mentor protocol")
    state = ROOT/'templates/learner-state.json'
    check(state.read_bytes() == (skill/'references/learner-state.json').read_bytes(), "Stale state template")
    validate_state(json.loads(state.read_text()))
    phase_hours = re.findall(r"^\| \d+ \| (\d+) \|", (ROOT/'MASTER_PROMPT.md').read_text(), re.M)
    check(len(phase_hours) == 10 and sum(map(int, phase_hours)) == 360, "Incorrect curriculum total")
    expected = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    with ZipFile(ROOT/'skill.zip') as z:
        check(z.testzip() is None, "Corrupt skill archive")
        check(len(z.namelist()) == len(expected) and set(z.namelist()) == set(expected), "Archive file mismatch")
        for name, data in expected.items():
            check(z.read(name) == data, f"Stale archive: {name}")
    for p in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)\s]+)\)", p.read_text()):
            if target.startswith(("https://", "http://", "#", "mailto:")):
                continue
            check((p.parent / target.split("#")[0]).exists(), f"Broken local link {p.name}: {target}")
    print("PASS: required files, skill metadata, synchronized copies, curriculum, state, ZIP, local links")

if __name__ == "__main__":
    validate()
