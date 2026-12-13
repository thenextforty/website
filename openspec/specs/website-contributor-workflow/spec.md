# website-contributor-workflow Specification

## Purpose

Give contributors a consistent way to edit, preview, review, and deploy the website using either Codex or Claude Code.

## Requirements

### Requirement: Repository guidance and skill discovery

The repository SHALL provide shared site and workflow guidance and expose the four contributor skills in both Codex and Claude Code.

#### Scenario: Contributor opens the repository in either assistant

- **WHEN** a contributor starts a project session in Codex or Claude Code
- **THEN** they can invoke feature, preview, publish, and deploy and find a quick start that explains which action makes changes live
- **AND** the repository guidance identifies the page sources, language conventions, external integrations, and GitHub Pages publishing source

### Requirement: Start a named feature branch

The feature skill SHALL create and switch to a new named branch from the latest GitHub main branch while preserving existing work.

#### Scenario: Feature name is missing

- **WHEN** the contributor invokes feature without a name
- **THEN** the assistant asks for a name before creating a branch

#### Scenario: Name is available and the checkout is clean

- **WHEN** the contributor supplies a usable name and no local or remote branch matches the resulting branch name
- **THEN** the skill creates the branch from the current origin/main and reports its name

#### Scenario: Branch creation is blocked

- **WHEN** the working tree contains pending changes, a Git operation is in progress, the normalized name is taken, or the current remote base cannot be verified
- **THEN** the skill preserves local changes and avoids switching branches and explains the blocker

### Requirement: Preview the current checkout

The preview skill SHALL serve the repository root locally and open the preview URL in a browser, including uncommitted site edits.

#### Scenario: Contributor previews a page

- **WHEN** the contributor invokes preview from a local checkout
- **THEN** the skill opens the homepage or requested site route on a loopback URL and reports the URL
- **AND** root-relative links and assets resolve against the local site

#### Scenario: Contributor previews the intake page

- **WHEN** the skill opens or checks /aplicar/
- **THEN** it identifies the external form endpoint as live and leaves the form unsubmitted during preview

### Requirement: Publish a feature branch for review

The publish skill SHALL push the intended feature revision to GitHub with a normal branch push and return a pull request targeting main.

#### Scenario: Feature changes are ready for review

- **WHEN** a contributor explicitly invokes publish for a feature branch
- **THEN** the skill identifies the files and changes to be published, commits only agreed edits if needed, and pushes the branch
- **AND** it creates or reuses the matching pull request and returns its URL without merging it

#### Scenario: Publishing is blocked

- **WHEN** the checkout is on main or detached, the intended edits are unclear, or the remote rejects the push
- **THEN** the skill preserves local work, avoids a direct push to main or a force push, and explains the blocker

### Requirement: Deploy an explicitly approved revision

The deploy skill SHALL merge only the explicitly approved feature revision through its pull request into production main and report the corresponding GitHub Pages outcome.

#### Scenario: Approved revision is ready to deploy

- **WHEN** the contributor explicitly approves the displayed pull request and revision and GitHub permits the merge
- **THEN** the skill merges with the reviewed head commit as a precondition and reports the Pages result for the resulting production commit
- **AND** it reports the public URL when deployment succeeds

#### Scenario: Production merge is blocked

- **WHEN** the target repository or base does not match, the checkout contains unpublished changes, the pull request head changed after approval, or GitHub blocks the merge
- **THEN** the skill stops before merging and explains what needs attention

#### Scenario: Pages has not confirmed success

- **WHEN** the merge succeeds but the corresponding Pages deployment is pending, fails, or cannot be verified
- **THEN** the skill reports the merge and Pages status separately and links to the relevant run or GitHub Actions page
