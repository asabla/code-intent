# Contributing

Keep each skill independently installable. Put all required material inside its directory. Link directly to each local reference from SKILL.md and explain when to read it. Keep research summaries in [research/sources.md](research/sources.md).

## Check a change

Run `node scripts/validate.mjs` with Node.js 24 and `gh skill publish --dry-run` with a recent GitHub CLI. Run `claude plugin validate plugins/code-intent --strict` to check the Claude Code manifest. Use [the evaluation cases](evals/README.md) to compare skill selection and results with and without the plugin.

If a language recommendation changes, review the corresponding entry in `content/policies.json` on [website-source](https://github.com/asabla/code-intent/tree/website-source) and follow that branch's publishing instructions. The standalone downloads combine all three tasks. Keep the skills scoped to their own tasks.

## Release

1. Set the same semantic version in both plugin manifests. Confirm the scope, references and licenses of all three skills.
2. Run the checks and review the changes on main. Tag the tested commit with a matching version such as `v0.1.0` and create the GitHub release.
3. Update the release tag for Code with intent in both catalogues in [asabla/marketplace](https://github.com/asabla/marketplace). Run its validation script with Codex and Claude Code before publishing the catalogue change.
