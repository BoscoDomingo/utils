# 2026-12-22 Keep AI tools independent of installation

Decision: Develop personal AI tools in `ai_llm/`. Keep machine setup, updates and the choice of which tools to enable outside this repository.

## Context

I want to edit tools in one checkout and use them from several coding assistants. Someone else should be able to pick up a single skill without adopting my environment.

## Options considered

1. Maintain the tools alongside machine configuration.
2. Keep the sources here and let each environment select and install them.
3. Publish a separate toolkit with its own installer.

## Rationale for decision

An editable checkout works with ordinary links and requires no release process. Tool-specific adapters, tests and examples belong beside the source. Repository-local instructions can consume those sources without making them global defaults.
