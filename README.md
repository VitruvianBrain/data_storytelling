# Data Storytelling

A Claude Code skill for choosing charts, improving data presentations, and turning analysis into a clear takeaway or decision.

The [skill](skills/data-storytelling/SKILL.md) follows six steps: understand the context, choose a visual, remove clutter, focus attention, design for use, and tell the story. Its [references](skills/data-storytelling/references/) explain the techniques and include practice checks for common chart and presentation tasks.

## Install in Claude Code

Clone or download this repository. From its root, run:

```sh
skill_dir="$HOME/.claude/skills/data-storytelling"
if [ -e "$skill_dir" ] || [ -L "$skill_dir" ]; then
  printf '%s\n' "The skill is already installed. No files were replaced."
else
  mkdir -p "${skill_dir%/*}" && cp -R skills/data-storytelling "$skill_dir"
fi
```

In a new Claude Code session, type `/data-storytelling`. For a project-only installation, copy `skills/data-storytelling` into that project's `.claude/skills/` folder.

## Try it

- “Review this chart for a live executive briefing. What should the audience notice first?”
- “Turn these findings into a five-minute presentation for the decision maker.”
- “Suggest a chart for these before-and-after survey results. Keep the limits of the evidence clear.”

## Source

Based on Cole Nussbaumer Knaflic's *Storytelling with Data: A Data Visualization Guide for Business Professionals* (Wiley). The references summarize the design guidance and point to figures by number and PDF page; the source book, extracted text, and original artwork are not included. Practice checks are labeled separately from the book's examples.
