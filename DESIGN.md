# Energieplicht Alkmaar · design system

Direction: calm, premium and local. Flat tiles on a light green-grey ground, deep green
and one sun-yellow accent, large sentence-case type, real photos of Alkmaar in rounded
frames, and one precise instrument (the snelle check dial). No shadows, no gradients
(except the neutral scrim over the hero photo), no thin divider lines: surfaces are
separated by tone and space. Not based on a UXKIN comparison; built from the existing
brand (green, yellow, the owner's own logo) and the owner's feedback.

## Colour (CSS variables in style.css)

| Token | Value | Role |
|---|---|---|
| `--ground` | `#f2f4ef` | page background |
| `--tile` | `#ffffff` | tiles, price table, FAQ items |
| `--tint` | `#e5ebe4` | quiet tiles, secondary buttons, the price band |
| `--ink` | `#0d2b24` | text and icons on light |
| `--ink-2` | `#4c5f58` | secondary text on light (5.9:1 on ground) |
| `--green` | `#0c3a2f` | brand: dark sections, header when solid, dark buttons |
| `--green-2` | `#134638` | tiles on dark sections |
| `--green-3` | `#1d5a48` | hover on dark, dial track |
| `--on-green` | `#f2f4ef` | text on dark |
| `--on-green-2` | `#b6c7bf` | secondary text on dark (7.4:1) |
| `--sun` | `#ffd24a` | the one accent: primary buttons, the limit on the dial, highlights |
| `--sun-2` | `#f3c31d` | primary button hover |
| `--sun-tint` | `#fff1c2` | chosen price row, "near the limit" tile |
| `--mint` | `#d7e8dd` | chips and "below the limit" state |
| `--logo-navy` | `#153254` | logo only: icon frame, plug, "ENERGIEPLICHT" and the payoff line |
| `--logo-green` | `#1cad74` | logo only: check-leaf, bolt and "ALKMAAR" |

Status in the snelle check: above the limit = sun, close (80% or more) = sun-tint, below = mint.

## Typography

- Onest (variable, 100–900, self-hosted) for everything: headings 640, UI 560, body 400.
- Scale: 14 / 16 / 18 (body) / 21 (lead) / 26 (h3) / 36–56 (h2) / 56–128 (h1). Numbers in tiles 44–64.
- Line height: h1 0.95, h2 1.05, h3 1.2, body 1.6. Tracking: h1 -0.045em, h2 -0.035em, h3 -0.02em.
- Sentence case everywhere. No tiny uppercase labels, no eyebrows.

## Logo

- The owner's own logo (December 2026), traced into clean vector paths: `brand/logo.svg` (colour),
  `brand/logo-wit.svg` (light, for dark ground), `brand/logo-icoon.svg` (icon only). Never redraw,
  re-letter or recolour it beyond these two versions.
- On light ground: navy and green. On dark ground (the photo, the footer): navy turns light (`--on-green`), green stays.
- Header: compact version, icon at 68% next to the two-line name, without the payoff line
  "Energiebesparing & melding" (too small to read there). 42px high, 32px on phones, 28 to 30px on the narrowest phones.
- Footer: the full logo with the payoff line, 72 to 92px high (up to 340px wide on phones).
- Footer signature: the name in the logo's own letters across the full width in green-3, decorative.
- Favicon and app icon: the light icon on a deep green tile. `img/logo-512.png` (icon on white) is the logo for search engines.
- Build: `build.py` reads `brand/logo.svg`, puts the paths once per page (hidden) and every logo re-uses them with `<use>`.

## Space, size, shape

- 4-based spacing: 4 8 12 16 20 24 32 40 48 64 80 96 128.
- Content width 1240px, gutters 20–48px, sections 72–136px apart.
- Radius: 14px (small items), 20px (tiles), 28px (big tiles, photos, the dial panel), pill for buttons and chips.
- Depth by tone only. The sticky header is the one surface with a backdrop blur.

## Components

- Button primary: sun, ink text, pill, 52px high. Secondary: tint on light, white 14% on dark. Quiet: text link.
- Header: fixed, transparent over the hero photo, solid ground with blur once scrolled; logo, 4 links, "Gratis check" pill. Phone: logo, pill and a menu button.
- Tiles: flat, radius 20 to 28, padding 24 to 40.
- Chips: mint or white pill, 16px text.
- Price table: one white tile, rows as separate bands with 6px gaps; chosen row in sun-tint with a "Gekozen" pill.
- FAQ: white tiles 8px apart, plus icon in a tint circle, smooth open.
- Snelle check: deep green panel with two Nest-style dials (60 ticks over 270°, the limit at the top, a knob to turn), a big typed value in the middle, and a verdict tile that says what to do. Mouse: grab the ring and turn. Touch: swipe sideways anywhere on the dial (up and down still scrolls), tap the ring to jump. Keys: arrows, Page Up/Down, Home/End. Phones show one dial at a time with a Stroom/Gas switch.
- Points next to a photo: a short list in large type (bold lead-in, grey sentence), never a row of icon cards.
- Footer: the full logo and one line, links, contact, the legal lines, then the name in the logo's letters across the full width in green-3 as a quiet signature (decorative, not read out).
- Focus: 3px ring in ink on light, sun on dark.

## Imagery and icons

- Real photos only (credits in the footer stay). Rounded 28px frames, object-fit cover; slow scale on scroll.
- Hero: full-bleed canal photo with a dark green scrim (darker on the left behind the text on wide screens, from a third down on phones), text bottom left.
- Icons: simple inline SVG line icons, 1.75 stroke, round caps, drawn for this site. No emoji, no brand logos.

## Motion

GSAP + Lenis (js/motion.js). Headline lines rise, tiles fade up 24px, the step line draws, counters count,
photos settle. Everything is visible without JavaScript and with reduced motion.
