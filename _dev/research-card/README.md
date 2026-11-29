# Research card (source for `images/research-overview.webp`)

The figure on the front page is a screenshot of an HTML card, not a hand-drawn
image. This folder keeps the source so it can be edited and re-rendered.

- `research-card-embed.html` — the card itself: a `<style>` block plus one
  `<div class="rc">`. Self-contained apart from the frames in `images/`.
- `images/*.jpg` — the video frames the card shows (768x576 each):
  the original clip, its encrypted version, both before and after H.264, and
  the decrypted results for the earlier method and for ours.
- `render.sh` — screenshots the card with headless Chrome and writes
  `images/research-overview.webp` at the repo root.

## Re-rendering

```sh
./render.sh
```

Needs Google Chrome and `cwebp` (`brew install webp`). The card is laid out at
860 CSS px wide and rendered at 2x, so the published file is 1720x1786 and
stays sharp on retina screens; `_pages/about.md` displays it at 860 px.

If you edit the card and the output is clipped or has a white band at the
bottom, change `HEIGHT` in `render.sh` to the new content height (in CSS px).

This folder starts with `_`, so Jekyll leaves it out of the built site.
