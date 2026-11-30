#!/usr/bin/env bash
# finalize-branch.sh "PR title"
# Runs after an agent finishes, outside Claude, so a permission prompt can never strand work:
# commits anything left uncommitted, pushes the agent branch and opens a PR if the agent didn't.
# Articles that are still `published: false` go up as a draft PR (auto-merge skips drafts).
# Exit codes: 0 ok, 3 nothing to publish, 4 push/PR failed.
set -uo pipefail
cd "$(dirname "$0")/.."
TITLE="${1:-Agent update}"
BR=$(git branch --show-current)
case "$BR" in agent/*) ;; *) echo "finalize: not on an agent branch ($BR)"; exit 3 ;; esac

git add -A -- site briefs reports data queue fastlane 2>/dev/null || true
git diff --cached --quiet || git commit -qm "Agent leftovers on $BR" || true

if [ "$(git rev-list --count origin/main..HEAD)" -eq 0 ]; then
  echo "finalize: no commits on $BR, nothing to push"; exit 3
fi
git push -q -u origin "HEAD:refs/heads/$BR" || { echo "finalize: push failed"; exit 4; }

URL=$(gh pr list --head "$BR" --state open --json url -q '.[0].url' 2>/dev/null)
if [ -n "$URL" ]; then echo "finalize: PR already open $URL"; exit 0; fi

DRAFT=()
if git diff origin/main..HEAD -- site/src/content/articles | grep -q '^+published: false'; then
  DRAFT=(--draft); TITLE="[Needs review] $TITLE"
fi
REPORTS=$(git diff --name-only origin/main..HEAD -- reports | sed 's/^/- `/; s/$/`/')
COMMITS=$(git log --format='- %s' origin/main..HEAD)
BODY=$(printf 'Opened by the pipeline script after the agent finished.\n\n**Commits**\n%s\n\n**Reports**\n%s\n\nOpen questions for Sankar are in the reports above.\n' "$COMMITS" "${REPORTS:-none}")
URL=$(gh pr create "${DRAFT[@]}" --base main --head "$BR" --title "$TITLE" --body "$BODY") || { echo "finalize: gh pr create failed"; exit 4; }
echo "finalize: opened $URL"
