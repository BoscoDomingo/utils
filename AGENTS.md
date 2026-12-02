A personal collection of utilities, tools and scripts across various languages and frameworks.

This is NOT a monorepo — there is no unified build system. Each directory is self-contained with its own dependencies and tooling.

Unless told otherwise, additions should be designed as reusable source artifacts that can be adapted across AI coding tools and harnesses.

Keep AI tools, tests and provider adaptations together under [ai_llm](ai_llm/README.md). Keep environment setup and global defaults outside this repo. Edit canonical rules before updating local copies.

Refer to each directory's `AGENTS.md` (where present) for project-specific information. In case of conflict, the directory-specific information takes precedence.

Refer to `./docs/` for further documentation about the project. This information is critical and MUST be kept up to date. It is your job to do that and/or aid the user to do so.

(If present) Refer to `./docs/decisions/` for architectural decisions, including a template for ADRs.

(If present) Refer to `./docs/agents/` for your instructions and sub-agent-specific instructions. Use Sub-agents aggressively to prevent context bloat.
