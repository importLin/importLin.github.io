#!/bin/bash
# Export the card as a single flat image (2x, retina), for slides or anywhere
# the live HTML cannot go. The site itself does NOT use this file: the front
# page embeds the card as HTML, via publish.sh, so that it reflows on phones.
#
#   ./render.sh            -> writes research-overview.webp next to this script
#   SCALE=1 ./render.sh    -> 1x render, for checking layout quickly
#   QUALITY=92 ./render.sh -> less WebP compression (bigger file)
#
# Needs Google Chrome (headless screenshot) and cwebp (brew install webp).
#
# The card is laid out at 860 CSS px wide; HEIGHT is the content height at that
# width. If you edit the card and the bottom gets clipped or a white band
# appears, adjust HEIGHT here.
set -euo pipefail

cd "$(dirname "$0")"

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTH=860
HEIGHT="${HEIGHT:-893}"
SCALE="${SCALE:-2}"
OUT="${OUT:-research-overview.webp}"
QUALITY="${QUALITY:-85}"
TMP=".render-tmp.html"
TMP_PNG=".render-tmp.png"

# The card inherits its font from the page, so the wrapper reproduces the
# theme's stack ($sans-serif in _sass/_themes.scss).
{
  cat <<'HTML'
<!DOCTYPE html>
<meta charset="utf-8">
<style>
  html, body { margin: 0; padding: 0; background: #fff; }
  body { font-family: -apple-system, ".SFNSText-Regular", "San Francisco", "Roboto",
         "Segoe UI", "Helvetica Neue", "Lucida Grande", Arial, sans-serif; }
  .rc { margin: 0 auto !important; }
</style>
HTML
  cat research-card-embed.html
} > "$TMP"

trap 'rm -f "$TMP" "$TMP_PNG"' EXIT

"$CHROME" --headless --disable-gpu --hide-scrollbars \
  --force-device-scale-factor="$SCALE" \
  --window-size="$WIDTH,$HEIGHT" \
  --screenshot="$TMP_PNG" \
  --virtual-time-budget=4000 \
  "$TMP" 2>/dev/null

# The card is mostly flat UI plus a few noisy frames; at q85 WebP the text
# stays crisp at a reasonable file size.
cwebp -quiet -q "$QUALITY" -m 6 "$TMP_PNG" -o "$OUT"

echo "wrote $OUT ($(du -h "$OUT" | cut -f1))"
sips -g pixelWidth -g pixelHeight "$OUT" | tail -2
