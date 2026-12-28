# Code with intent

Three skills for making code easier to follow. Start with a read-only review, request a focused refactor, or set up project checks. Each skill works independently and requires no runtime beyond your agent and the project's own tools.

[Read the guide](https://asabla.github.io/code-intent/) · [Research and sources](research/sources.md) · [Releases](https://github.com/asabla/code-intent/releases)

| Skill | Example request | Scope |
| --- | --- | --- |
| [review-readability](plugins/code-intent/skills/review-readability/SKILL.md) | Review the current diff. Where might a reader miss an error path? | Read-only findings |
| [refactor-readability](plugins/code-intent/skills/refactor-readability/SKILL.md) | Separate parsing from storage in this function and preserve the order of failures. | Handwritten source and relevant tests |
| [configure-readability](plugins/code-intent/skills/configure-readability/SKILL.md) | Add complexity checks to our pinned linter and run them locally and in CI. | Project tooling with [21 language references](plugins/code-intent/skills/configure-readability/references) |

## Install the plugin

Register [asabla/marketplace](https://github.com/asabla/marketplace) once. If you already registered it, replace the first command with `codex plugin marketplace upgrade asabla` or `claude plugin marketplace update asabla`.

### Codex

```sh
codex plugin marketplace add asabla/marketplace
codex plugin add code-intent@asabla
```

Start a new session in your project and try `$code-intent:review-readability Review the current diff.`

### Claude Code

```sh
claude plugin marketplace add asabla/marketplace
claude plugin install code-intent@asabla
```

Start a new session in your project and try `/code-intent:review-readability Review the current diff.`

## Individual skills

Choose one method to install a single skill in your project. Substitute any skill name from the table. With a recent GitHub CLI that supports `gh skill`, you can pin a release.

```sh
gh skill install asabla/code-intent review-readability@v0.1.0 --agent codex
```

Alternatively, use the Skills CLI.

```sh
npx skills add asabla/code-intent --skill review-readability
```

For manual installation, copy the complete skill folder from [plugins/code-intent/skills](plugins/code-intent/skills), including its references and license, to the client's skills directory.

## Project conventions

For persistent coding conventions, adapt [this short snippet](conventions.md) in your project's instructions. Use the skills for specific tasks. The [full guide](https://asabla.github.io/code-intent/#instructions) also offers standalone Markdown downloads that combine the workflows.

## Maintenance

The plugin lives in `plugins/code-intent/`. The [website-source branch](https://github.com/asabla/code-intent/tree/website-source) holds the site generator and editable guide. GitHub Pages serves [gh-pages](https://github.com/asabla/code-intent/tree/gh-pages). See [Contributing](CONTRIBUTING.md) for validation and release steps.

The skills are available under the [MIT license](LICENSE). Linked third-party publications retain their own terms.
