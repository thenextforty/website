# Proposal

## Why

Website contributors need the same repository guidance in Codex and Claude Code and a way to make routine changes without knowing Git commands. GitHub Pages publishes directly from the root of `main`, so the workflow needs a clear checkpoint before a change goes live.

## What Changes

- Add a shared repository guide covering the site structure, bilingual content, external services, and GitHub Pages publishing. Add a Claude Code import and a contributor quick start.
- Give both assistants four project skills. `feature` starts a named branch, `preview` opens the current checkout locally, `publish` pushes the feature branch and returns a pull request for review, and `deploy` merges the approved revision and checks its Pages deployment.
- Preserve contributors’ local work when a Git operation cannot proceed safely. Keep the production merge behind explicit approval, and document the recommended GitHub rule requiring pull requests for `main`.

## Capabilities

### New Capabilities

- `website-contributor-workflow` — Repository guidance and assistant-driven workflows for branching, local preview, review, and production deployment.

### Modified Capabilities

## Impact

The change adds repository documentation and tool-specific skill entry points backed by shared workflow instructions. Contributors need Git, a local static HTTP server, and a browser. Publishing and deploying also require authenticated access to `thenextforty/website`, with permission to perform the requested operation. The site continues to use the existing Pages source and custom domain.
