#!/usr/bin/env bash
# Launch real Google Chrome with remote debugging for Notion auth + crawl.
# Google OAuth works here because this is your actual Chrome binary, not Playwright automation.
#
# Usage:
#   ./tools/notion-crawl/start_chrome_for_notion.sh
#   # Log in to Notion (Google, SSO, etc.) in the window that opens
#   .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --connect-cdp --save-session --crawl

set -euo pipefail

PORT="${NOTION_CDP_PORT:-9222}"
PROFILE_DIR="${NOTION_CHROME_PROFILE:-$HOME/.covalence-notion-chrome-profile}"
ENTRY_URL="https://app.notion.com/p/covalenceteam/Notes-Wiki-5ad57a7bec994487ace4961379e4acd1"

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if [[ ! -x "$CHROME" ]]; then
  echo "Google Chrome not found at $CHROME" >&2
  exit 1
fi

mkdir -p "$PROFILE_DIR"

# Kill existing debug Chrome on same port only if NOTION_CDP_RESTART=1
if [[ "${NOTION_CDP_RESTART:-0}" == "1" ]]; then
  pkill -f "remote-debugging-port=${PORT}" 2>/dev/null || true
  sleep 1
fi

echo "Starting Chrome (profile: $PROFILE_DIR, debug port: $PORT)"
echo "Log in to Notion, then run:"
echo ""
echo "  cd $(cd "$(dirname "$0")/../.." && pwd)"
echo "  .venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --connect-cdp --save-session --crawl"
echo ""

exec "$CHROME" \
  --remote-debugging-port="$PORT" \
  --user-data-dir="$PROFILE_DIR" \
  "$ENTRY_URL"
