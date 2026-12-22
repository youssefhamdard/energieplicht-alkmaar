# Energieplicht Alkmaar · design system (v7, December 2026)

Direction: a printed public notice, made by hand. Big black type on light paper, the first
title as large as the screen allows, square corners, deep green and one sun yellow, real photos
of Alkmaar, and one precise instrument (the snelle check dial). Separation by space and scale;
a heavy 2px rule only where a list or table starts. No rounded tiles, no pills, no chips,
no icon bullets, no bento grids, no shadows, no gradients (except the neutral scrim over the
hero photo). v7 answers the owner's feedback on v6 ("too AI": boxes, the font, too little
white space, a title that should be in your face, message buttons that did not fill a big screen).
Not based on a UXKIN comparison; built from the brand (green, yellow, the owner's own logo).

## Colour (CSS variables in style.css)

| Token | Value | Role |
|---|---|---|
| `--ground` | `#f2f4ef` | page background (the paper) |
| `--tile` | `#ffffff` | the phone menu panel |
| `--tint` | `#e5ebe4` | photo placeholder while loading, scrollbar track |
| `--ink` | `#0d2b24` | text, icons, heavy rules, outline buttons |
| `--ink-2` | `#4c5f58` | secondary text: leads, labels, sources, small notes (5.9:1 on ground) |
| `--rule` | ink at 18% | thin lines inside the price table only |
| `--green` | `#0c3a2f` | brand: the hero, the steps band, the dial panel, the footer, dark buttons |
| `--green-2` | `#134638` | surfaces inside the dial panel |
| `--green-3` | `#1d5a48` | hover on dark buttons, footer signature |
| `--on-green` | `#f2f4ef` | text on dark |
| `--on-green-2` | `#b6c7bf` | secondary text on dark (7.4:1) |
| `--sun` | `#ffd24a` | the one accent: main buttons, step numbers, the deadline, the contact band |
| `--sun-2` | `#f3c31d` | main button hover |
| `--sun-tint` | `#fff1c2` | chosen price row, "near the limit" verdict |
| `--logo-navy` | `#153254` | logo only: icon frame, plug, "ENERGIEPLICHT" and the payoff line |
| `--logo-green` | `#1cad74` | logo only: check-leaf, bolt and "ALKMAAR" |

Status in the snelle check: above the limit = sun, close (80% or more) = sun-tint, below = green-2.

## Typography

- Libre Franklin (variable, 100–900, self-hosted latin subset, SIL Open Font License) for everything:
  display 800, h3 700, UI 650, body 400. A Franklin Gothic revival: the type of newspapers and notices.
- Hero title: two lines, `clamp(3.5rem, min(19.5vw, 29svh), 20rem)`, line height 0.86, tracking -0.045em.
  It fills the content width on every screen and keeps the buttons above the fold.
- Contact title: the second display size, `clamp(3.25rem, 12vw, 11rem)` (14.5vw on phones).
- Scale: 15 (small) / 17–19 (body) / 19–24 (lead) / 20–26 (h3) / 42–88 (h2) / figures up to 144.
- Line height: body 1.65, lead 1.5, h2 0.98, display 0.86–0.9. Paragraphs 1.25em apart.
- Sentence case everywhere. Labels are sentence case at 14px or more: no tiny uppercase labels, no eyebrows.
- Figures are proportional (the font has no tabular figures); counters keep their final width while counting.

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

- 4-based spacing: 4 8 12 16 20 24 32 40 48 64 80 96 128 176.
- Content width 1440px, gutters 20–48px, sections 88–176px apart, column gap 32–96px.
- Radius: 4px for buttons, labels and form parts, 8px for the dial panel and the phone menu. Photos square.
- Rules: 2px ink on top of a list or table (the ledger, the limits, the questions, the price table,
  the timeline columns, the contact details). Thin lines only between the rows of the price table.
- Depth by tone only. The sticky header is the one surface with a backdrop blur, and a 1px line under it.

## Components

- Section head: the h2 large on the left, its lead on the right, both ending on one line (stacked on phones).
- Button primary: sun, ink text, 4px corners, 56px high. Secondary on dark: 1.5px light outline. On light: 1.5px ink outline.
- Wide message buttons (WhatsApp, mail): fill their column, icon left, arrow at the far end; 64px high in the
  questions column, 84–132px high with 21–38px text in the contact band, two side by side (stacked on phones).
- Header: fixed, transparent over the hero photo, solid ground with blur once scrolled; logo, 4 links, "Gratis check" button. Phone: logo, button and a menu button.
- Hero: the full-bleed photo, the two-line title, then lead (left) and buttons with "Antwoord binnen één werkdag. Liever appen?" (right).
- Waarom nu: a ledger. Each figure as large as its column allows (up to 144px), the explanation beside it, space between rows.
- Steps: four columns under one 2px sun line that draws across; big sun numerals, no circles.
- Voor wie: the trades as one sentence in 30px bold type, never chips.
- Timeline: five columns, each under a 2px ink rule; the past date muted, the deadline under a 6px sun rule with an ink label.
- Price table: a real table under a 2px ink rule, thin row lines, a radio dot, "Kiezen" as an outline button; the chosen row in sun-tint with a green "Gekozen".
- Questions: a list under a 2px ink rule, separated by space, 26px bold questions, a plain plus that turns into a cross, smooth open.
- Contact: the whole width in sun yellow, the big title, two wide buttons (green filled, ink outline), four details under 2px ink rules.
- Snelle check: deep green panel with two Nest-style dials (60 ticks over 270°, the limit at the top, a knob to turn), a big typed value in the middle, and a verdict that says what to do. Mouse: grab the ring and turn. Touch: swipe sideways anywhere on the dial (up and down still scrolls), tap the ring to jump. Keys: arrows, Page Up/Down, Home/End. Phones show one dial at a time with a Stroom/Gas switch.
- Points next to a photo: a short list in large type (bold lead-in, grey sentence), never a row of icon cards.
- Footer: the full logo and one line, links, contact, the legal lines, then the name in the logo's letters across the full width in green-3 as a quiet signature (decorative, not read out).
- Focus: 3px ring in ink on light and on yellow, sun on dark.

## Imagery and icons

- Real photos only (credits in the footer stay). Square frames, object-fit cover; slow scale on scroll.
- Hero: full-bleed canal photo with a neutral dark scrim, strongest at the bottom where the text sits.
- Share image `img/og.jpg`: the canal, "Melden is verplicht." in Libre Franklin 800, the light logo and a yellow button.
- Icons: simple inline SVG line icons, 1.75–2 stroke, round caps, drawn for this site. No emoji, no brand logos.

## Motion

GSAP + Lenis (js/motion.js). Headline words rise out of their lines, ledger figures rise, blocks fade up 24px,
the step line draws, counters count, photos settle. Everything is visible without JavaScript and with reduced motion.
