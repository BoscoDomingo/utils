---
name: use-jj-workspaces
description: Create a fresh Jujutsu workspace for isolated or parallel work, or reuse one only on explicit request. Use for workspace isolation or the jj equivalent of a Git worktree.
compatibility: Requires jj and filesystem inspection tools. Check installed help for version-dependent options.
metadata:
  author: "@BoscoDomingo"
---

# Use jj Workspaces

Workspaces isolate files, not history: all workspaces share commits, bookmarks,
and the operation log. Read the repository's instructions and the jj-help skill
first. Use `jj workspace`; do not rely on local aliases such as `jj w`.

## Safety

- Follow the active approval policy for jj writes. A session grant covers
  command execution, not the choice of base, destination, what to commit or
  which workspace to remove. Confirm those decisions with the user and show
  the exact commands. If the user only asked for a plan, change nothing.
- Never remove or forget workspaces on your own.
- Don't modify the source workspace or shared history as setup or cleanup: no
  `jj new`, `edit`, `reset`, `restore`, `fetch`, `rebase`, `abandon`, or
  bookmark moves. The one exception is an approved commit of current work
  (step 2).
- Both `jj commit` and `jj workspace add` snapshot the source working copy and
  can automatically recover it if stale. Pass
  `--config snapshot.auto-update-stale=false` to both. If the source is stale,
  stop and ask; recovery needs separate approval.

## Workflow

1. **Inspect without changing anything:** run `jj --at-op=@ workspace root` and
   `jj --at-op=@ workspace list`, and check sibling paths on disk. Stop and ask
   if the operation log has concurrent heads, the checkout is a Git worktree
   with no jj workspace, or repository, harness, or user rules conflict with
   this workflow.
2. **Pick the base.** Use the base the user named. Otherwise, ask whether to
   include current work or start from a named revision. Never use the source's
   live `@` as BASE: jj rewrites it whenever the source changes, which rebases
   the new workspace and leaves it stale. To include current work, ask approval
   to commit it (`jj commit --config snapshot.auto-update-stale=false -m "<message>"`)
   and use the resulting `@-`. Record exactly one full commit ID as BASE, and
   stop if the revision matches more than one:
   `jj --at-op=@ log --no-graph -r '<revision>' -T 'commit_id ++ "\n"'`.
3. **Choose a fresh name and path,** even if an existing workspace looks
   reusable. Use the lowest N ≥ 1 where no workspace is named `copy-N` and
   nothing exists at the sibling path `<source-name>-copy-N`. Build an
   absolute, quoted path from the source root, not the current directory.
4. **Mention cleanup when it's warranted.** If existing workspaces are very
   outdated or there are more than a handful, recommend trimming them; if
   unsure, ask whether the user is fine with that many. Use judgement; there
   is no fixed limit.
5. **Create it.** Ask approval for BASE, name, path, and this command, run from
   the source workspace:

   ```sh
   jj workspace add --config snapshot.auto-update-stale=false --name "copy-N" -r "<BASE>" "<absolute-sibling-path>"
   ```

   Just before running it, check the name and path are still free. If not,
   pick the next N that passes step 3 and confirm again; never overwrite.
   The explicit `-r` pins the workspace to BASE; without it, jj uses the
   source `@`'s parents at run time, which may not be BASE. Pass no colocation
   or sparse-pattern flags unless the user approved a change, so configuration
   and inheritance apply.
6. **Verify and report.** Confirm the new workspace's root and that its `@`'s
   parent is BASE, then run tools there. Report the name, path, and BASE.
   Leave files and workspace registration in place at the end and after any
   failure; explain how to recover instead of fixing it yourself.

## Reuse Only on Request

Reuse an existing workspace only when the user asks, and never reuse the source.
Before reusing, confirm all of the following. If anything fails or is unclear,
stop and ask; don't repair or move it, and don't silently switch to another or
a fresh workspace.

- Nobody, including background jobs, is using it. Ask the user; if they say
  yes or aren't sure, stop.
- Its root, repository, sparse patterns, and colocation match the task.
- You've checked for work outside jj's record: unsnapshotted edits and
  untracked or ignored files. The recorded `@` alone can't prove it's clean.
  Any snapshot needs approval; run it with
  `--config snapshot.auto-update-stale=false`.
- Its `@` is empty, has no description or conflicts, sits directly on BASE, and
  has no bookmarks, descendants, or other workspace pointing at it.
- It is not stale.
