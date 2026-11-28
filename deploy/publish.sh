#!/usr/bin/env bash
# Rebuild the website with the content saved in MongoDB and switch the live site over to the new build.
#
#   bash deploy/publish.sh
#
# The admin panel's Publish button runs this same script. It builds into a new folder under releases/
# and only then points the "live" link at it, so a failed build never changes what visitors see.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RELEASES="${RELEASES_DIR:-$ROOT/releases}"      # every build is kept here for a while
LIVE="${LIVE_LINK:-$ROOT/live}"                 # nginx serves this (a link to the newest build)
KEEP="${KEEP_RELEASES:-2}"                      # how many builds to keep
export API_URL="${API_URL:-http://127.0.0.1:8000/api}"
export REQUIRE_API=1                            # never publish with old content: stop if the backend is not answering

command -v node >/dev/null 2>&1 || { echo "Node.js is not installed on this server. It is needed to build the website."; exit 1; }

cd "$ROOT/frontend"
[ -d node_modules ] || npm ci --no-audit --no-fund
npm run build
[ -f out/index.html ] || { echo "The build finished without a home page, so nothing was published."; exit 1; }

PAGES="$(find out -name index.html -not -path 'out/admin/*' -not -path 'out/404/*' -not -path 'out/_not-found/*' | wc -l | tr -d ' ')"
STAMP="$(date +%Y%m%d-%H%M%S)"
mkdir -p "$RELEASES"
mv out "$RELEASES/$STAMP"
ln -sfn "$RELEASES/$STAMP" "$LIVE.new"
mv -Tf "$LIVE.new" "$LIVE"                      # the switch happens in one step

# keep the newest builds, remove the rest
ls -1dt "$RELEASES"/*/ | tail -n +"$((KEEP + 1))" | xargs -r rm -rf

echo "PUBLISHED $PAGES pages"
