#!/usr/bin/env bash
# Article pipeline: brief -> write -> fact-check -> edit/link -> PR.
# Each stage is a separate Claude session, so the fact-checker never sees the writer's reasoning.
#   scripts/pipeline.sh            # highest-score backlog keyword
#   scripts/pipeline.sh 7          # keyword row id 7
#   scripts/pipeline.sh refresh    # top row of queue/refresh.csv
set -euo pipefail
export PATH="$HOME/.npm-global/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
[ -f "$HOME/.config/qmp/env" ] && . "$HOME/.config/qmp/env"
cd "$(dirname "$0")/.."
exec 9>/tmp/qmp-agents.lock
flock -n 9 || { echo "another agent run in progress, skipping"; exit 0; }

ARG="${1:-next}"
if [ "$ARG" = refresh ] && [ "$(grep -cv '^[[:space:]]*$' queue/refresh.csv 2>/dev/null || echo 0)" -le 1 ]; then
  echo "refresh queue is empty, nothing to do"; exit 0
fi
KIND="pipeline-$([ "$ARG" = refresh ] && echo refresh || echo next)"
RUN_ID="$(date +%Y%m%d-%H%M%S)-pipeline-${ARG}"
mkdir -p state logs
trap 'rm -f state/current.json; git switch -q -C main origin/main >/dev/null 2>&1 || true' EXIT

git stash push -u -m "abandoned before $RUN_ID" >/dev/null 2>&1 || true
git fetch -q origin main
BRANCH="agent/article/$(date +%Y%m%d-%H%M)-${ARG}"
git switch -q -C "$BRANCH" origin/main   # always start from the latest main

stage () {
  local AGENT="$1"; local NOTE="$2"
  bash scripts/agent-exec.sh "$RUN_ID" "$KIND" "$AGENT" "You are running unattended. Today is $(date +%Y-%m-%d).
Follow CLAUDE.md and agents/${AGENT}.md. Target: ${ARG} (keyword id, 'next' = highest score
backlog row, 'refresh' = top row of queue/refresh.csv and update the existing article).
You are on branch ${BRANCH}. ${NOTE}"
}

# History line written by this script (not by Claude): checks between stages and the final PR.
record () {
  python3 -c 'import json,sys,time
r,k,s,b,ok,summary,pr=sys.argv[1:]; t=int(time.time())
print(json.dumps({"run_id":r,"kind":k,"stage":s,"branch":b,"started":t,"ended":t,"exit":0 if ok=="1" else 1,
 "ok":ok=="1","cost":0,"turns":0,"pr":pr or None,"summary":summary}))' \
    "$RUN_ID" "$KIND" "$1" "$BRANCH" "$2" "$3" "${4:-}" >> state/history.jsonl
}
tidy () { git add -A -- site briefs reports data queue 2>/dev/null || true; git diff --cached --quiet || git commit -qm "$1" || true; }
changed () { [ -n "$(git diff --name-only origin/main..HEAD -- "$@")" ]; }
fail () { record "check" 0 "$1"; echo "pipeline stopped: $1"; exit 1; }

stage 02-research-brief "Commit the brief. Do NOT open a PR. Print the slug and market on the last line."
tidy "Brief (committed by pipeline)"
changed briefs || fail "The research stage committed no brief, so the run stopped before writing. See its summary."

stage 03-writer         "Use the brief committed on this branch. Commit. Do NOT open a PR."
tidy "Draft (committed by pipeline)"
changed site/src/content/articles || fail "The writer committed no article, so the run stopped. See its summary."

stage 04-fact-check     "Check the article committed on this branch. Commit fixes and the report. Do NOT open a PR."
tidy "Fact-check (committed by pipeline)"

stage 05-editor-linker  "Finish, build and commit. The pipeline script pushes the branch and opens the PR after you finish; do not worry if you cannot push."
# Social cards and example images (Playwright, from the live quote maker). Never blocks the PR.
bash scripts/make-images >> "logs/runs/$RUN_ID/images.out" 2>&1 || echo "make-images failed (see logs/runs/$RUN_ID/images.out)"
tidy "Images (made by pipeline)"
# Title the PR after the article this run created. The editor-linker also touches other articles
# (one-line link edits), so "first modified file" picked the wrong title. Refresh runs only modify.
ART=$(git diff --name-only --diff-filter=A origin/main..HEAD -- site/src/content/articles | head -1) || true
[ -n "$ART" ] || ART=$(git diff --name-only --diff-filter=M origin/main..HEAD -- site/src/content/articles | head -1) || true
T=$(sed -n 's/^title: *//p' "$ART" 2>/dev/null | head -1 | tr -d '"') || true
M=$(basename "$(dirname "${ART:-x/x}")")
RC=0; OUT=$(bash scripts/finalize-branch.sh "Article: ${T:-$ART} ($M)" 2>&1) || RC=$?
echo "$OUT"
PR=$(grep -oE 'https://github\.com/[^ ]+/pull/[0-9]+' <<<"$OUT" | tail -1) || true
if [ $RC -eq 0 ]; then record "finalize" 1 "$(tail -1 <<<"$OUT")" "$PR"
else fail "Could not push or open the PR: $(tail -1 <<<"$OUT")"; fi
