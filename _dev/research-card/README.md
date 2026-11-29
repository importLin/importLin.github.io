# Research card (source for the figure on the front page)

The figure under *Research* on the front page is live HTML, not a picture, so
it reflows to a single column on phones and its labels stay readable. This
folder holds the source; the published copies are generated from it.

| File | What it is |
| --- | --- |
| `research-card-embed.html` | The card itself: a `<style>` block plus one `<div class="rc">`. **Edit this one.** |
| `images/*.jpg` | The video frames it shows (768x576): the original clip, its encrypted version, both before and after H.264, and the decrypted result for the earlier method and for ours. |
| `publish.sh` | Generates what the site serves. |
| `render.sh` | Exports the card as one flat image, for slides. Not used by the site. |

## After editing the card

```sh
./publish.sh
```

That writes both halves of the published version, and both are committed:

- `images/research-card/*.webp` — the frames, resized to 400 px wide (sharp at
  2x, since the largest a frame is ever shown is ~350 CSS px) and encoded as
  WebP. About 230 KB for all seven.
- `_includes/research-card.html` — the card markup, with the image paths
  rewritten and the `prefers-color-scheme: dark` block stripped out, because
  the site itself is light-only and a dark card would look broken on it.
  `_pages/about.md` pulls it in with `{% include research-card.html %}`.

Do not edit those two by hand; the next `./publish.sh` overwrites them.

Needs `cwebp` (`brew install webp`).

## Exporting a flat image

```sh
./render.sh            # research-overview.webp, 1720x1786, next to this script
SCALE=1 ./render.sh    # 1x, quicker to eyeball
```

Screenshots the card with headless Chrome at 2x. The output is gitignored. If
you edit the card and the export is clipped or has a white band at the bottom,
change `HEIGHT` in `render.sh` to the new content height in CSS px.

This folder starts with `_`, so Jekyll leaves it out of the built site.
