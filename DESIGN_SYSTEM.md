# ULA Project Archive Design System

## Purpose

This document locks the visual direction for `ULA Project Archive` so the UI stops drifting between:
- architecture portfolio
- SaaS dashboard
- metro/dark theme
- experimental archive tool

The product should read as:
`an architecture-studio archive with a refined workspace underneath`

## Core Principle

One dominant identity only:
- `Black` is the base
- `White` is the main reading color
- `Vivid red` is the primary accent
- `Orange` and `amber` are secondary highlights only

Anything outside this palette is considered off-system unless intentionally tied to imagery.

## Canonical Palette

Taken from the ULA WordPress theme tokens:

- `--wp--preset--color--black: #000000`
- `--wp--preset--color--white: #ffffff`
- `--wp--preset--color--vivid-red: #cf2e2e`
- `--wp--preset--color--luminous-vivid-orange: #ff6900`
- `--wp--preset--color--luminous-vivid-amber: #fcb900`
- `--wp--preset--color--cyan-bluish-gray: #abb8c3`

### Usage Rules

- `Black`:
  Main background, footer, deep sections, image captions.

- `White`:
  Main typography, high-contrast cards, form text, key layout separation.

- `Vivid red`:
  Eyebrows, active states, hover accents, separators, emphasis.

- `Orange`:
  Secondary highlight only. Use sparingly on buttons, micro labels, or hover transitions.

- `Amber`:
  Rare accent for emphasis. Never use as a full section background.

- `Cyan-bluish-gray`:
  Optional support tone for metadata or quiet dividers. Not a hero color.

## Anti-Colors

Do not introduce:
- beige card systems
- warm cream page backgrounds
- purple accents
- green accents
- random gradients unrelated to the ULA palette

Those immediately break brand consistency.

## Visual Identity

The product has two coordinated layers:

### 1. Studio Layer

This is the upper portion of the site.

Use for:
- hero
- featured references
- stats
- services
- portfolio grid
- testimonial

Characteristics:
- bold typography
- image-led composition
- asymmetrical rhythm
- strong whitespace
- black background dominance
- thin borders

### 2. Workspace Layer

This is the lower archive area.

Use for:
- create project
- upload assets
- review metadata
- analysis results

Characteristics:
- calmer utility layout
- simpler spacing
- fewer decorative gestures
- still on-brand, but more pragmatic

The workspace should never visually overpower the studio layer.

## Typography

### Headings

- Large, compressed, bold, high-contrast.
- Short lines only.
- Prefer `max-width` constraints so headlines wrap intentionally.

### Body

- Neutral sans-serif.
- Medium line-height.
- Slightly muted white or light gray on dark sections.

### Labels

- Uppercase.
- Wide letter spacing.
- Use red or orange, not beige/gold unless explicitly approved.

## Layout Rules

### Hero

- Left: oversized message
- Right: image or structured visual block
- Keep one dominant message only

### Portfolio Grid

- Image-first
- Use varying card heights
- At least one oversized anchor card
- Text should support imagery, not replace it

### Stats Row

- Simple numeric statements
- No extra ornament
- Strong contrast and clean spacing

### Services

- 3 cards max in a row
- Short headline
- One-paragraph body

### Testimonial

- One large quote
- One author block
- No clutter

## Component Rules

### Buttons

- Primary:
  dark red/orange accent fill or strong dark fill with red accent edge

- Secondary:
  transparent or black surface with white text and red border/hover

### Cards

- Use thin borders
- Avoid muddy shadows
- Keep padding generous

### Forms

- Dark surfaces
- White input text
- Visible focus states using red or orange

### Status Pills

- Small
- restrained
- never use bright rainbow colors

## Imagery

Images are not decoration; they are a core part of the composition.

Rules:
- use strong crops
- avoid washed-out placeholders
- keep aspect ratios intentional
- use black overlays or caption bars where needed
- do not overuse tiny thumbnails above the fold

## Motion

If motion is added later:
- subtle fade/slide
- hover lift on cards
- avoid playful bounce or generic micro-animations

## What Good Looks Like

The site should feel like:
- an architecture portfolio first
- an archive tool second

It should not feel like:
- a startup admin dashboard
- a Notion clone
- a random dark mode template
- a generic AI tool landing page

## Implementation Order

When redesigning:

1. lock color tokens
2. lock section order
3. lock type scale
4. lock card/image rhythm
5. only then style forms/workspace

## Naming

Product name:
- `ULA Project Archive`

Do not use the troll/internal placeholder name in any user-facing copy.
