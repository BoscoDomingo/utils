---
name: deslop
description: Cut AI slop from code diffs and from any writing (docs, comments, commit and PR messages, replies). Must always apply to prose.
metadata:
  author: "@Cursor, @poteto"
  original-urls:
    - https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/deslop/SKILL.md
    - https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md
---

# Deslop

Remove AI tells. Take the branch that matches the input; a branch diff with docs or comments takes both.

## Code

Check the diff against main and remove AI-generated slop introduced in the branch.

### Focus areas

- Extra comments that are unnecessary or inconsistent with local style
- Defensive checks or try/catch blocks that are abnormal for trusted code paths
- Casts to `any` used only to bypass type issues
- Deeply nested code that should be simplified with early returns
- Other patterns inconsistent with the file and surrounding codebase

### Guardrails

- Keep behavior unchanged unless fixing a clear bug.
- Prefer minimal, focused edits over broad rewrites.
- Keep the final summary concise (1-3 sentences).

## Prose

Edit text to remove AI patterns and add human voice.

1. Scan for every pattern in [prose-patterns.md](references/prose-patterns.md).
2. Rewrite. Preserve meaning, match intended tone.
3. Add soul (see [Adding soul](references/prose-patterns.md#adding-soul)).
4. Self-audit: "What makes this obviously AI generated?" Fix remaining tells.
