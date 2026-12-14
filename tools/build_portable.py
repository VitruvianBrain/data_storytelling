"""Build the standalone and upload editions from the Agent Skills folder."""

import argparse
import io
import re
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "data-storytelling"
OUTPUT = ROOT / "portable"
REFERENCE_LINK = re.compile(r"\[([^\]\n]+)\]\(references/([a-z0-9-]+\.md)\)")
LOCAL_LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")


def build():
    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    _, metadata, body = skill.split("---\n", 2)
    if "name: data-storytelling" not in metadata.splitlines():
        raise ValueError("The skill name does not match the skill directory.")

    workflow, index = body.strip().split("\n## Open the references you need\n", 1)
    entries = REFERENCE_LINK.findall(index)
    paths = [name for _, name in entries]
    reference_dir = SKILL / "references"
    if not paths or len(paths) != len(set(paths)) or set(paths) != {p.name for p in reference_dir.iterdir()}:
        raise ValueError("The skill index must list each reference exactly once.")
    if not (SKILL / "SKILL.md").is_file() or any(not (reference_dir / name).is_file() for name in paths):
        raise ValueError("The skill and its references must be files.")

    intro = (
        "Use this workflow for the user's chart, slide deck, report, or data presentation. "
        "Work with the evidence and tools actually available. If you cannot inspect or render a visual, "
        "say so and provide a specification or storyboard; do not claim to have generated or checked it. "
        "No external files or integrations are required to apply these instructions."
    )

    def standalone(title):
        _, text = workflow.split("\n", 1)
        return f"# Data storytelling — {title}\n\n{intro}\n{text.rstrip()}\n"

    quick = standalone("quick prompt")

    def internal_link(match):
        label, target = match.groups()
        if target.startswith("references/"):
            target = target.split("/", 1)[1]
        if target in paths:
            return f"[{label}](#reference-{Path(target).stem})"
        if target.startswith(("https://", "http://", "#")):
            return match.group()
        raise ValueError(f"Unresolved link in a standalone reference: {target}")

    full_index = LOCAL_LINK.sub(internal_link, index)
    sections = []
    for name in paths:
        text = (reference_dir / name).read_text(encoding="utf-8").strip()
        text = LOCAL_LINK.sub(internal_link, text)
        text = re.sub(r"^(#{1,4})(?= )", r"##\1", text, flags=re.MULTILINE)
        sections.append(f"## Reference {Path(name).stem}\n\n{text}")
    full = f"{standalone('full guide')}\n## References\n{full_index.rstrip()}\n\n" + "\n\n".join(sections) + "\n"

    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as bundle:
        for path in ["SKILL.md", *(f"references/{name}" for name in paths)]:
            file = SKILL / path
            if file.is_symlink() or file.parent.is_symlink():
                raise ValueError(f"Not packaging a symlink: {path}")
            entry = zipfile.ZipInfo(f"data-storytelling/{path}")
            entry.create_system = 3  # Unix file mode, independent of the build machine
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, file.read_bytes())

    return {
        "QUICK-PROMPT.md": quick.encode("utf-8"),
        "FULL-GUIDE.md": full.encode("utf-8"),
        "data-storytelling.zip": archive.getvalue(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if any generated file is missing or stale.")
    options = parser.parse_args()
    outputs = build()
    if options.check:
        stale = [name for name, contents in outputs.items()
                 if not (OUTPUT / name).is_file() or (OUTPUT / name).read_bytes() != contents]
        if stale:
            print("Regenerate: " + ", ".join(stale), file=sys.stderr)
            return 1
        print("Portable Markdown and skill archive match the canonical skill.")
    else:
        OUTPUT.mkdir(exist_ok=True)
        for name, contents in outputs.items():
            (OUTPUT / name).write_bytes(contents)
            print(f"Wrote portable/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
