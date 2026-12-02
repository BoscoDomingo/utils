---
description: Require the battery prefix on user-facing messages.
alwaysApply: true
---

# Context Healthcheck

Every user-facing assistant message must start with the current date and time `[YYYY/MM/DD HH:mm:ss]` or the exact emoji sequence `🔋️` if no way to determine current datetime exists or user prefers only the emoji (expressed in AGENTS.md or similar, don't ask).
