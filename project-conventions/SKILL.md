---
name: project-conventions
description: Use when the user wants to set up, view or change a project's conventions file (the CLAUDE.md in a multi-repo project root) — branch names, commit messages, ticket system and ticket links, pull request target branch, or ignored local files to copy into worktrees — or when a workflow needs project conventions and the project root has no CLAUDE.md.
---

# Project Conventions

Write the conventions of a multi-repo project to `<root>/CLAUDE.md`. Claude Code loads that file in every session in any repository of the project and in its worktrees (`<root>/.worktrees/<repo>/<branch>`), and the `herdr-workflow` skill reads it for branch names, commit messages, tickets, pull requests and worktree setup.

## Steps

### 1. Find the project root

1. Read every `~/.config/dev/projects/*.yml` and take its `root` (`/snap/bin/yq -r .root < <file>`, expand `~`). If the current folder is inside one of those roots, use that root and project name.
2. Otherwise use the folder above the current repository's main checkout: `dirname "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")"`. This also works from a worktree.
3. Confirm the root with the user before going on.

### 2. Inspect before asking

Use read-only commands only. Never check out, fetch or change anything in the user's repositories.

1. Repositories: the direct subfolders of the root that contain a `.git`.
2. For each repository:
   - Host, from `git -C <repo> remote get-url origin`: Azure DevOps (`dev.azure.com`, `visualstudio.com`), GitHub, GitLab or other. Resolve SSH host aliases with `ssh -G <alias> | grep '^hostname'`.
   - Trunk: `git -C <repo> symbolic-ref --short refs/remotes/origin/HEAD`; if that fails, `origin/main` or `origin/master` from `git -C <repo> show-ref`.
   - Candidate local files: run `git -C <repo> ls-files --others --ignored --exclude-standard --directory` and keep config-like names that an app needs to run, such as `.env`, `.env.*`, `appsettings.*.json`, `local.settings.json`, `*.local.*` and `secrets.*`. Skip build output and dependency folders (`node_modules`, `bin`, `obj`, `dist`). Never print or read the contents of these files; they may hold secrets.
3. An existing `<root>/CLAUDE.md`: read it and keep what is already set.
4. Hints for the ticket system, without assuming: ticket ids in recent branch names (`git -C <repo> branch -r`), and the host (Azure DevOps often goes with Boards).

### 3. Ask the user

Ask in one batch with the AskUserQuestion tool when available, otherwise as one numbered list. Put the recommended default first; the user can always type something else. AskUserQuestion takes at most 4 questions per call, so ask the rest in a second call right after.

1. Ticket system. Default: Jira. Others: Azure DevOps Boards, GitLab issues, GitHub issues, or none. Then the details it needs: Jira site URL and project key; Azure DevOps organization and project; GitLab or GitHub group/owner and project; and an example ticket id.
2. Branch structure: which branch new work starts from and which branch pull requests target. Default: feature branches start from the trunk (`main`) and merge back into it through a pull request. Other common shapes: a `develop` integration branch (feature branches from and into `develop`, releases into `main`), or release branches.
3. Branch convention. Default: `<type>/<ticket_id>-<short_description>`.
4. Commit convention. Default: `<type>(<ticket_id | misc>): <description>`, with `misc` when there is no ticket.
5. Which detected local files to copy into new worktrees (multi-select; default none).

`<type>` is a conventional commit type: feat, fix, refactor, chore, docs, test, perf, build, ci, style or revert.

### 4. Write `<root>/CLAUDE.md`

1. Fill in the template below. Use the project's real ticket format in the examples. Keep it short: it is loaded into every session.
2. If the file already exists, show the user what would change and ask before overwriting it. Keep any sections the template does not have.
3. Write the file. Do not commit it: the root is not a Git repository.

Ticket system lines to use in the template:

| System | Read a ticket with | Link |
| --- | --- | --- |
| Jira | Atlassian MCP (`getJiraIssue`) | `https://<site>.atlassian.net/browse/<ticket_id>` |
| Azure DevOps Boards | `azure-devops-workflows` skill | `https://dev.azure.com/<org>/<project>/_workitems/edit/<ticket_id>` |
| GitLab issues | `glab issue view <ticket_id> -R <group>/<project>` | `https://<gitlab-host>/<group>/<project>/-/issues/<ticket_id>` |
| GitHub issues | `gh issue view <ticket_id> -R <owner>/<repo>` | `https://github.com/<owner>/<repo>/issues/<ticket_id>` |
| None | Ask the user | none |

When the Jira site and project key are not known yet, replace the Tickets bullets with these, and use `ABC-123` as the example id:

```markdown
- System: Jira. Site and project key not set yet; run the `project-conventions` skill to set them.
- Until then, read tickets through the Atlassian MCP (`getJiraIssue`) and ask the user for the ticket link. `ABC-123` below is a placeholder id.
```

### 5. Finish

Tell the user the file was written. If the root is a `dev` project (found in step 1), say that their `dotsync` command backs it up, because it backs up the `CLAUDE.md` in the root of every `dev` project. If the root is not a `dev` project yet, suggest creating one with `dev new <root>` so the file gets backed up.

## Template

````markdown
# <Project> project conventions

Conventions for every repository in this folder and for agent worktrees in `.worktrees/`. Change them with the `project-conventions` skill.

## Repositories

- Host: <Azure DevOps `<org>/<project>` | GitHub `<owner>` | GitLab `<group>` | other>
- Trunk (`origin/HEAD`): `<main>`<, except `<repo>` (`<branch>`), ...>
- Repositories: `<repo>`, `<repo>`, ...

## Branch structure

- <Feature branches start from the trunk and merge back into it through a pull request. | the project's structure>
- New branches start from: `origin/<base>` (<each repository's trunk, see Repositories | branch>)
- Pull requests target: <the same branch | branch>

## Tickets

- System: <Jira | Azure DevOps Boards | GitLab issues | GitHub issues | none>
- Where: <site URL, organization/project, or group/project; project key>
- Ticket id: <format>, e.g. `<example id>`
- Read a ticket with: <tool>
- Link: `<link pattern with <ticket_id>>`

## Branches

- `<type>/<ticket_id>-<short_description>`, e.g. `feat/<example id>-add-login-page`.
- Without a ticket: `<type>/<short_description>`.
- `<type>` is a conventional commit type: feat, fix, refactor, chore, docs, test, perf, build, ci, style, revert.
- `<short_description>` is a few lowercase words joined by `-`.

## Commits

- `<type>(<ticket_id | misc>): <description>`, e.g. `feat(<example id>): add login page`, or `chore(misc): update dependencies` without a ticket.
- The ticket id goes in the scope on purpose. This overrides the `conventional-commit` skill's advice not to use a ticket number as the scope; its other rules (imperative description, body, breaking changes) still apply.

## Pull requests

- Target: see Branch structure, unless the user names another base.
- Title: same format as a commit message. Put the ticket link in the description.

## Worktrees

Copy these ignored local files from `<root>/<repo>` into a new worktree when they exist:

- <`<repo>/<path>`, ... | None set yet.>
````
