# Code with intent

[Read the reference edition](https://asabla.github.io/code-intent/)

This guide covers source-code readability, the research behind the recommendations, and how to apply them in a repository. It includes interactive examples, 21 language guides, and downloadable Markdown instructions.

## Edit the guide

| File | Contents |
| --- | --- |
| `content/page.html` | Page template and general procedures |
| `content/evidence.json` | Research findings, limitations, and references |
| `content/policies.json` | Language guides, tool settings, and commands |
| `content/popularity.json` | Archived TIOBE selection snapshot for October 2026 |
| `content/general-instructions.md` | Shared text for all generated instructions |
| `content/procedures.json` | Procedures for new and existing repositories |
| `content/examples.json` | Code examples and explanations |

The October 2026 ranking determines which 20 entries the guide covers. TypeScript is included with JavaScript, Visual Basic refers to .NET, and HTML/CSS is supplementary. Check tool settings against the versions pinned in your project.

## Build and preview

Run these commands from the repository root with Python 3. The generator uses the standard library.

```sh
python3 scripts/build-policies.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [the local guide](http://127.0.0.1:8000/). The example controls and instruction selector fetch files over HTTP.

The build updates `docs/index.html`, `docs/guide-data.json`, and 22 files in `docs/prompts/`. Edit the source files in `content/` to change those outputs. The stylesheet, JavaScript, favicon, and original documents (`generalized.md` and `go-specific.md`) live directly in `docs/` and are preserved by the build.

## Publish

Commit the source changes and the rebuilt files together. GitHub Pages serves `/docs` from `main`. Keep `docs/.nojekyll` so GitHub serves the Markdown downloads unchanged.
