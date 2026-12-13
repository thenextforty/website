# The Next Forty website

The live site is [thenextforty.co](https://thenextforty.co/). GitHub Pages publishes the root of `main` from [thenextforty/website](https://github.com/thenextforty/website).

## Make a change with Codex or Claude Code

Open the repository folder in your assistant. Use Git, Python 3, and a browser for local work. Publishing and deploying also require the GitHub CLI (`gh auth login`) and permission to push a branch or merge a pull request. Git needs working SSH or HTTPS credentials for the configured `origin`.

| Step | Codex | Claude Code | What happens |
| --- | --- | --- | --- |
| Start | `$feature update homepage` | `/feature update homepage` | Creates a separate branch for your change. If you leave off the name, the assistant asks for one. |
| Edit | Describe the edit | Describe the edit | Work stays on your feature branch. |
| Check | `$preview` | `/preview` | Opens the current files in a local browser. Add a route such as `/servicios-emprendedoras/` to open that page. |
| Share | `$publish` | `/publish` | Pushes the feature branch to GitHub and gives you a pull request link to review. |
| Go live | `$deploy` | `/deploy` | Asks you to approve the pull request revision, then merges it into `main` and checks GitHub Pages. |

Start a new session after adding the project skills if the menus have not refreshed. If a personal skill has the same name, select the repository skill when your tool offers a choice. If a personal skill takes precedence, ask the assistant to use the matching project workflow under `.agents/workflows/` explicitly.

Preview uses your current files, including edits you have yet to commit. External fonts and styles can require internet access. The application page uses a live Google Apps Script endpoint, so leave the form unsubmitted during preview.

See [AGENTS.md](AGENTS.md) for the site map and editing conventions.

## Protect the live site

A repository administrator or someone with the **Edit repository rules** permission can enforce the pull request workflow for `main`. In the repository's **Settings → Rules → Rulesets**, create a branch ruleset targeting `main`, enable **Require a pull request before merging**, and set enforcement to **Active**. Keep bypass access limited so direct pushes are blocked for contributors. [GitHub ruleset instructions](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)

To undo a live change, open the original merged pull request on GitHub and use **Revert** to create a new pull request targeting `main`. When GitHub cannot create the revert automatically, ask a maintainer to prepare it on a separate branch. A contributor with write access can prepare the revert pull request. Have a maintainer with merge permission review and merge it through the same production approval process, then check the Pages run and the affected live routes. [GitHub revert instructions](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request)
