"""Regenerate the derived skill assets deterministically, no extra dependencies."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_STORED

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "ai-engineer-os"

def build():
    (SKILL / "references/mentor-protocol.md").write_bytes((ROOT / "MASTER_PROMPT.md").read_bytes())
    (SKILL / "references/learner-state.json").write_bytes((ROOT / "templates/learner-state.json").read_bytes())
    with ZipFile(ROOT / "skill.zip", "w") as z:
        for p in sorted(SKILL.rglob("*")):
            if p.is_file():
                info = ZipInfo(p.relative_to(ROOT).as_posix())
                info.compress_type = ZIP_STORED
                info.external_attr = 0o100644 << 16
                z.writestr(info, p.read_bytes())
if __name__ == "__main__":
    build()
