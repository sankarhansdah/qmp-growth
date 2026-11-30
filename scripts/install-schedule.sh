#!/usr/bin/env bash
# Installs the weekly schedule into your user crontab (macOS/Linux). Mac must be awake.
# Times are local. Re-running replaces the previous QMP block.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
CLAUDE_BIN="$(command -v claude || echo $HOME/.npm-global/bin/claude)"; GUM_BIN="$(command -v gum || echo $HOME/.local/bin/gum)"
PATH_LINE="PATH=$(dirname "$CLAUDE_BIN"):$(dirname "$GUM_BIN"):/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin"

BLOCK="# >>> QMP growth agents >>>
$PATH_LINE
0 9 * * 1   cd $REPO && scripts/run-agent.sh 06-search-console-monitor >> logs/cron.log 2>&1
0 10 * * 2  cd $REPO && scripts/pipeline.sh next >> logs/cron.log 2>&1
0 10 * * 3  cd $REPO && scripts/pipeline.sh refresh >> logs/cron.log 2>&1
0 10 * * 5  cd $REPO && scripts/pipeline.sh next >> logs/cron.log 2>&1
0 8 1 * *   cd $REPO && scripts/run-agent.sh 01-keyword-research >> logs/cron.log 2>&1
0 8 15 * *  cd $REPO && scripts/run-agent.sh 07-aso >> logs/cron.log 2>&1
*/30 * * * * cd $REPO && python3 scripts/auto-merge.py >> logs/auto-merge.log 2>&1
@reboot     sleep 240 && cd $REPO && python3 scripts/catch-up.py >> logs/cron.log 2>&1
# <<< QMP growth agents <<<"

( { crontab -l 2>/dev/null || true; } | sed '/# >>> QMP growth agents >>>/,/# <<< QMP growth agents <<</d'; echo "$BLOCK" ) | crontab -
mkdir -p "$REPO/logs"
echo "Installed:"; crontab -l | sed -n '/QMP growth/,/QMP growth/p'
