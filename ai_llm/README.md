# Personal AI tools

My personal baseline AI toolset.

- [Skills](skills/)
- [Agents](agents/)
- [Rules](rules/) use [Cursor frontmatter in Markdown](../docs/decisions/2026-05-31-cursor-format-canonical-rules.md). Select rules explicitly.
- [Jujutsu approval guard](guards/jj-approval/) to avoid running jj commands without approval

I recommend linking to `~/.agents` when possible. For Claude Code, use `~/.claude/` instead.

## Working on rules

Edit `rules/*.md`, then run `python3 ai_llm/sync-rules.py`. It updates only the rules selected for this repository. Commit the generated files alongside the sources. [AI rule sync](../.github/workflows/ai-rules.yml) runs `python3 ai_llm/sync-rules.py --check` on relevant pushes and pull requests.
