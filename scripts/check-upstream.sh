#!/usr/bin/env bash
# Compare each upstream that this plugin vendors with the upstream's latest release.
# NOTICE names each upstream as "https://github.com/<owner>/<repo> (version <X>)".
# Prints one "<owner/repo> <vendored> -> <latest>" line per upstream that is behind.
# With --open-issues, also opens one GitHub issue per new release, unless that issue is already open.
set -euo pipefail
cd "$(dirname "$0")/.."

open_issues=false
[ "${1:-}" = "--open-issues" ] && open_issues=true
UPSTREAM_LINE='s#.*https://github\.com/([^ /]+/[^ /]+) \(version ([^)]+)\).*#\1 \2#p'

[ -f NOTICE ] || { echo "NOTICE not found in $(pwd)" >&2; exit 1; }
upstreams=$(sed -nE "$UPSTREAM_LINE" NOTICE)
[ -n "$upstreams" ] || { echo "NOTICE names no upstream" >&2; exit 1; }

while read -r repo vendored; do
  latest=$(gh release view -R "$repo" --json tagName -q .tagName)
  latest=${latest#v}
  [ "$latest" = "${vendored#v}" ] && continue
  echo "$repo $vendored -> $latest"
  $open_issues || continue

  title="$repo $latest is out (vendored $vendored)"
  if gh issue list --state open --limit 200 --json title -q '.[].title' | grep -Fxq "$title"; then
    continue
  fi
  gh issue create --title "$title" --body "NOTICE vendors $repo $vendored. Upstream released $latest: https://github.com/$repo/releases/tag/$latest

Run \`/sync-upstream\` in this repo to review the changes and sync them."
done <<< "$upstreams"
