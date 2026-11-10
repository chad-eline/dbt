#!/usr/bin/env bash
# Render a local page with the system's headless browser. The screen check calls this.
#
#   mock/browser.sh dom  <page> <query>          print the page as rendered
#   mock/browser.sh shot <page> <query> <png>    save a screenshot
#
# MOCK_BROWSER names the browser. The default is Edge on Windows, reached from WSL.
set -euo pipefail

mode="$1"
page="$(realpath "$2")"
query="${3:-}"
browser="${MOCK_BROWSER:-/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe}"

to_browser_path() {  # a Windows browser needs Windows paths
  if [[ "$browser" == /mnt/* ]]; then
    echo "$(wslpath -w "$(dirname "$1")")\\$(basename "$1")"
  else
    echo "$1"
  fi
}

if [[ "$browser" == /mnt/* ]]; then
  url="file://wsl.localhost/${WSL_DISTRO_NAME}${page}"
else
  url="file://${page}"
fi
[ -n "$query" ] && url="${url}?${query}"

common=(--headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=5000)
case "$mode" in
  dom)
    "$browser" "${common[@]}" --dump-dom "$url" 2>/dev/null
    ;;
  shot)
    "$browser" "${common[@]}" --window-size=1100,900 \
      --screenshot="$(to_browser_path "$4")" "$url" >/dev/null 2>&1
    ;;
  *)
    echo "usage: browser.sh dom|shot <page> <query> [png]" >&2
    exit 2
    ;;
esac
