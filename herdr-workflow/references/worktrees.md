# Worktrees

Every code change happens in a Git worktree inside the project folder, never in the user's own checkout of a repository.

## Project root and conventions

- The project root is the folder that contains the project's repositories (`<root>/<repo>`). For a repository, it is the folder above its main checkout.
- Read `<root>/CLAUDE.md` for the project's branch structure, branch, commit message, ticket and local-file conventions. If it is missing, ask the user for the conventions you need, and suggest setting them up with the `project-conventions` skill.

## Creating a worktree

1. Run `git -C <root>/<repo> fetch origin`. Never check out, switch, pull, reset or rebase in the user's checkout at `<root>/<repo>`.
2. Base the branch on the branch the project's branch structure names (`origin/<base>`). Without one, use the trunk (`origin/main`, or `origin/master`). A base the user names wins.
3. Name the branch after the project's branch convention.
4. The worktree goes in `<root>/.worktrees/<repo>/<branch>`, with every `/` in the branch name replaced by `-`.
5. Before creating it, make sure the `.worktrees` folder cannot end up in a repository: if `git -C <root> rev-parse --is-inside-work-tree` succeeds, then `git -C <root> check-ignore -q .worktrees/probe` must succeed too. If it does not, stop and ask the user; suggest adding `.worktrees/` to that repository's `.git/info/exclude`. Do not edit a `.gitignore` yourself.
6. If the branch or the worktree folder already exists, reuse it only when it is the same branch for the same request; otherwise stop and report.
7. Create it: `git -C <root>/<repo> worktree add -b <branch> <root>/.worktrees/<repo>/<branch-folder> <base>`.
8. Copy the ignored local files listed in the project's `CLAUDE.md` (such as `.env` files) from `<root>/<repo>` into the worktree when they exist, and report which ones were copied.
9. Make the worktree run-ready with the project's existing setup and frozen lockfiles where available (`npm ci`, `dotnet restore`, ...). Do not add dependencies.

## Removing

Remove a worktree only when the user asks: `git -C <root>/<repo> worktree remove <path>`. Never delete branches.
