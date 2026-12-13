# Design

## Context

The four pages are plain HTML with inline CSS and JavaScript. The homepage also uses Tailwind from a CDN. Several routes switch languages in browser JavaScript, so copy changes can affect both the visible text and the English and Spanish attributes. The intake page calls a live Google Apps Script endpoint and several links go to Systeme.io. GitHub Pages serves the root of main at https://thenextforty.co/. The repository has used pull requests for previous merges, and main currently has no branch protection.

## Goals and scope

Keep the same site and release instructions in both assistants and give each command a clear stopping point. Installing the guide and skills requires repository changes. Enforcing the pull request rule requires a separate GitHub settings change by a repository administrator.

## Decisions

### Share the guide and workflow instructions

Use root AGENTS.md as the guide and import it from CLAUDE.md for compatibility with Claude Code sessions that only load CLAUDE.md. Put small skill entry points in .agents/skills and .claude/skills. Have each pair read one shared, checked-in workflow; use regular files so the setup works across platforms and with branch-based Pages publishing. A short README lists the commands, prerequisites, and the distinction between sending a branch for review and making changes live.

### Base new work on GitHub main

Normalize the feature name to a validated lowercase, hyphenated branch name and show the result. Check the working tree for staged, unstaged, and untracked changes and look for an in-progress merge or rebase before switching. Fetch origin, verify the base and branch name availability, and create the branch directly from origin/main. This avoids relying on a potentially stale local main. Stop and explain what to do if a name collides or existing changes need attention. Avoid automatic stashing, resets, rebases, and cleanup.

### Serve the site from its root

Start a loopback-only static server using Python 3 where available, verify that it is serving the active checkout, and open the requested route in the browser. Serving the root keeps paths such as /assets/ and /aplicar/ working. Report the URL if the environment cannot open a browser. The quick start should mention that external assets can require internet access and that the intake page can send real data even in local preview.

### Use GitHub pull requests as the release boundary

Verify that origin points to thenextforty/website before remote writes. On publish, inspect the working tree and feature diff and stage only edits within the agreed scope. Set upstream tracking with a normal push of the active feature branch. Use the authenticated GitHub CLI to find or open a same-repository pull request to main. Reuse an existing matching pull request on retry, including after a successful push followed by a pull request creation failure.

On deploy, check for unpublished changes, verify the pull request's repository, base, and head, and show its URL, revision, and change summary. Ask for explicit approval to merge that revision into the live branch. Recheck the state and pass the approved head SHA to the GitHub merge operation so a concurrent push cannot slip into production. Respect GitHub's checks and approval requirements without bypassing them. Follow the Pages run for the resulting main commit and report its status and link. A live homepage returning HTTP 200 alone cannot identify which revision Pages is serving.

### Document enforcement and recovery

Recommend a GitHub rule requiring a pull request for main. The rule protects the production branch even when someone uses Git directly. If a deployed change needs to be undone, open and review a pull request that reverts the production change, then verify the new Pages run. Use the same process to remove or revise the contributor tooling once it lands.

## Risks and trade-offs

- A generic skill name may also exist in a contributor's personal configuration. The quick start should explain how to verify the project skill is selected.
- A preview port may already be in use. Choose an available loopback port or reuse a server only after verifying its checkout.
- Git and GitHub CLI authentication can differ. Report which operation failed and preserve any successful earlier steps so the contributor can retry.
- Pages deploys asynchronously. If the run cannot be confirmed, report the merge and the last observed deployment status with a link.
