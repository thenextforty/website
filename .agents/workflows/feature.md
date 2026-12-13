# Start a feature

Run this workflow only when the contributor requests a feature branch. If the name is missing, ask what they want to call the feature and wait for their answer before running a Git command.

From the repository root, run `python3 .agents/workflows/website.py feature -- "feature name"` with the supplied name passed as one literal shell argument. Report the created branch and tell the contributor they can describe the first edit. If Git reports a collision, pending work, or an unavailable base, explain the blocker and preserve the current checkout.
