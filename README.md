# Data Storytelling

An [Agent Skills](https://agentskills.io/specification) workflow for choosing charts, improving data presentations, and turning analysis into a clear takeaway or decision. Use it as an installed skill or as plain instructions in an AI chat.

The [skill](skills/data-storytelling/SKILL.md) follows six steps: understand the context, choose a visual, remove clutter, focus attention, design for use, and tell the story. Its [references](skills/data-storytelling/references/) explain the techniques and include practice checks for common chart and presentation tasks.

## Use in any AI chat

- **Just paste a prompt:** Copy the [quick prompt](portable/QUICK-PROMPT.md) into a chat, then give the AI your task and data. This works without a skills menu, file upload, or repository access.
- **Attach the full guide:** Download the [full guide](portable/FULL-GUIDE.md) and attach it, or paste the sections you need. It contains the six steps and all 12 reference files in one document. Try: “Use the attached Data Storytelling guide. Review this chart for a live briefing, recommend the most useful change, and flag anything the data does not support.”
- **Upload as a native skill:** Download [data-storytelling.zip](portable/data-storytelling.zip?raw=1) if your app accepts skill uploads. In eligible [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) workspaces, open **Plugins → Skills → Add → Upload from your computer**. In [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), use its skill upload flow. If upload or skills are unavailable, paste the quick prompt.

The paste and attachment options do not install a global skill. An AI can follow the workflow without chart tools; drawing charts, editing slides, and checking an actual render depend on what the app can do and the data you provide.

## Install in a tool that supports Agent Skills

Clone or download this repository and copy the whole [data-storytelling folder](skills/data-storytelling/) into your tool's skill directory. Keep `SKILL.md` and `references/` together. These directories are examples; their availability can depend on the app, version, or where the agent runs.

| Tool | Personal skill directory | Project skill directory |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/` | `.agents/skills/` |
| [Grok Build](https://cursor.com/docs/context/skills) | `~/.agents/skills/` (Agents Window and Terminal UI) | `.agents/skills/` (Agents Window), `.grok/skills/` (Terminal UI) |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` or `~/.gemini/skills/` | `.agents/skills/` or `.gemini/skills/` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `~/.agents/skills/` or `~/.copilot/skills/` on supported local surfaces | `.github/skills/` on supported project surfaces |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` |

For Codex, Grok Build, Gemini CLI and supported local Copilot clients on the same machine, one copy at `~/.agents/skills/data-storytelling/` can serve all four. For other Agent Skills clients, use their documented path and install the same folder. Start a new session if needed, then ask it to “Use the `data-storytelling` skill” or select the skill in the tool's menu.

### Install in Claude Code

On macOS or Linux, run this from the cloned or downloaded repository root. To use the shared personal location described above instead, set `skill_dir="$HOME/.agents/skills/data-storytelling"` in the first line.

```sh
skill_dir="$HOME/.claude/skills/data-storytelling"
if [ -e "$skill_dir" ] || [ -L "$skill_dir" ]; then
  printf '%s\n' "The skill is already installed. No files were replaced."
else
  mkdir -p "${skill_dir%/*}" && cp -R skills/data-storytelling "$skill_dir"
fi
```

In a new Claude Code session, type `/data-storytelling`. For a project-only installation, copy `skills/data-storytelling` into that project's `.claude/skills/` folder. If an older copy already exists, review it before replacing it; the command above leaves it unchanged.

## Try it

- “Review this chart for a live executive briefing. What should the audience notice first?”
- “Turn these findings into a five-minute presentation for the decision maker.”
- “Suggest a chart for these before-and-after survey results. Keep the limits of the evidence clear.”

## Source

Based on Cole Nussbaumer Knaflic's *Storytelling with Data: A Data Visualization Guide for Business Professionals* (Wiley). The references summarize the design guidance and point to figures by number and PDF page; the source book, extracted text, and original artwork are not included. Practice checks are labeled separately from the book's examples.

## Maintain the portable files

Edit the canonical files in `skills/data-storytelling/`, then run `python3 tools/build_portable.py`. Run `python3 tools/build_portable.py --check` to verify that the standalone files and ZIP match. Python is only needed to regenerate these files; the skill itself is Markdown.
