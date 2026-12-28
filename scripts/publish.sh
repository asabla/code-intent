#!/bin/sh
# Publish the committed docs tree without switching branches or force-pushing.
set -eu
cd "$(dirname "$0")/.."
git fetch origin website-source gh-pages
source_commit=$(git rev-parse origin/website-source)
if [ "$(git rev-parse HEAD)" != "$source_commit" ] || [ -n "$(git status --porcelain)" ]; then
    echo "Commit and push your changes, then run this from a clean checkout of origin/website-source." >&2
    exit 1
fi

python3 scripts/build-policies.py
if [ -n "$(git status --porcelain -- docs)" ]; then
    echo "The build changed docs/. Commit and push the rebuilt files before publishing." >&2
    exit 1
fi

previous=$(git rev-parse origin/gh-pages)
tree=$(git rev-parse "$source_commit:docs")
if [ "$tree" = "$(git rev-parse "$previous^{tree}")" ]; then
    echo "GitHub Pages already has this build."
    exit 0
fi
release=$(git commit-tree "$tree" -p "$previous" -m "Publish docs from $source_commit")
git push origin "$release:refs/heads/gh-pages"
