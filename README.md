# Mer So Studio

The site for **Mer So Studio** — a design and product studio in San Francisco.

*We create things that make the everyday worth noticing.*

**Live:** [mersostudio.com](https://mersostudio.com)

## What it is

A single-page studio site: a statement, the work, and a way to get in touch. Text-led and quiet by
design — the studio's register is stated in its own canon, and the site is the first place it has to
hold. Hand-written HTML, CSS and a small amount of JavaScript, with no framework and no build step.

## Built with

| | |
|---|---|
| **Markup / styles** | Plain HTML and CSS, design tokens as custom properties on `:root` |
| **Scripts** | `main.js` — no dependencies |
| **Type** | Satoshi (Fontshare) and DM Mono (Google Fonts), with local fallbacks in `fonts/` |
| **Spacing** | A fixed scale (`--space-28`, `--space-40`, `--space-80`…) — never ad-hoc values |
| **Hosting** | Cloudflare Pages (project `mersostudio`) — deploy with `bash scripts/deploy.sh`; DNS on Cloudflare, registered at name.com |

## Layout

```
index.html      # the page
styles.css      # all styles
main.js
fonts/          # local fallbacks
favicon.svg
OG_image_mer-so.png   # 1200×630 social card
scripts/deploy.sh     # copies the public files into .deploy/ and deploys them
scripts/qs-screens.py # builds the Quiet Surface panel's phone screens from the app's captures
wrangler.toml
```

## Running it

Nothing to install, nothing to compile. Open `index.html`, or serve the folder:

```sh
python3 -m http.server 8000
```

## The Quiet Surface panel

Three phones: Weekly surface, Ideas, Patterns. Scrolling through the panel turns them so each comes to the
front in that order. On touch screens a sideways swipe or a tap turns them too.

The screens are stills (`media/qs-surface.jpg`, `qs-ideas.jpg`, `qs-patterns.jpg`) made from the app's
simulator captures, light mode only. When the captures change, run `python3 scripts/qs-screens.py`.

The Weekly surface phone has an empty `<video hidden>` slot for a short muted loop. Encode it H.264 tagged
bt709. The old `qs-clip-*.mp4` files were tagged bt470bg with no transfer, which may be why their screens
looked grey in some browsers (not confirmed; Chrome showed them correctly). Those clips are no longer on
the page.

## Reduced motion

With Reduce Motion on, the circle animation doesn't run. Each section is one still screen and scrolling
snaps from one to the next. The colour changes are scripted too, so anything new that sits on black needs
its own colour set in the `prefers-reduced-motion` block.

## Phone address bar

Everything is laid out for Safari's big address bar. When the bar shrinks, the script sets `--grow` to the
extra height, and the titles ease down to the new foot of the screen while the work stays centered (with
Reduce Motion they move at once). It is 0 on desktop.

Safari paints a solid color behind its bars whenever a fixed or sticky element sits at the screen edge, and
reads that color from the two `.edge` strips. Editions is the exception: its art runs under the bars. So on
touch screens it is held in place by a scroll-linked animation (`ed-pin`) instead of `sticky`, the strips are
removed, and the art reaches `--bleed` past the screen. Don't make it sticky again or the bars go solid.
Browsers without scroll-linked animations get black bars there.

With Reduce Motion the bars show the page itself, so on touch screens each section carries its own color or
art `--bleed` past the screen at both ends.

## Work and Editions

"Work" in the header opens a full screen with every project, name over label. To add a project, add one
line to the `#index` list in `index.html` and its own `.app` section. About and the name at top left jump
under a circle in the destination's color, so the page's slow color fade never shows as a flash.

The Editions panel (Mer So Editions, the riso line) fills the screen with one artwork at a time, held for
nine seconds, then a slow dissolve: `media/ed-marble`, `ed-arch` and `ed-wave` (`.mp4` loops, 864x1080, with
a matching `.jpg` of the first frame). With Reduce Motion on it is the first still. There is no link until
the shop exists; its address goes where "Coming early 2027" is.

## Credit

Design and build by [Jen Murse](https://jenmurse.com). Typefaces are licensed from their foundries
and are not covered by this repository.
