# Optional Jujutsu approval guard

This guard checks agent shell commands. It leaves manual shell use alone.
Inspection commands such as `jj status`, `jj log`, and `jj diff` can run without
approval. Jujutsu may still snapshot the working copy during inspection.

## Installation

Review the allowed aliases in `jj-approval.py` and `providers/opencode.json`
against your local `jj` configuration. Remove any that can write. Back up your
provider settings first: changing OpenCode rules rewrites JSONC without comments.

To opt in, run `python3 install.py` from this directory. Keep the directory in
place: the installer links the helper into `~/.local/bin` and the Cursor rule
into `~/.cursor/rules`. It updates all four providers, creating missing files:

- Cursor (Grok Build) and Claude Code ask before writes through their shell hooks.
- Codex enables hooks and blocks writes until you grant chat approval. Review
  the hook in Codex before use.
- OpenCode uses native `permissions` rules in `~/.config/opencode/opencode.jsonc`.
  The `jj *` rule asks by default, followed by inspection exceptions. Chat
  grants do not apply to OpenCode.

For Windows Codex Desktop only, run the installer from WSL with
`--windows-codex-home <mounted-path-to-.codex> --wsl-distro <name>`.

## Chat approval

One approval covers one operation. To authorize all writes, including pushes,
tell the agent explicitly and confirm the grant prompt. For Codex, run the
command from the hook message yourself in Linux or WSL. Ask the agent to revoke
the grant to restore checks.

Grants persist across resumed chats with the same provider and chat ID.
Use sandbox permissions to protect the grant files under
`${XDG_STATE_HOME:-$HOME/.local/state}/ai-agent-jj-approval` from direct edits.

## Tests

Run `python3 -B -m unittest discover -s tests` here. The tests pass command
strings to the guard without running `jj`.
