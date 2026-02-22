# Design Log: Website Redesign to Tufte-Grade Standards

**Date:** 2026-02-22
**Files modified:** `book_v2.html`, `index_v2.html`
**Design standard:** Economist-meets-Tufte, Swiss typography

---

## Design Principles Applied

| Principle | Implementation |
|-----------|---------------|
| Maximum content-ink ratio | Removed all decorative backgrounds, box-shadows, gradients, rounded corners |
| Zero decoration | Every visual element serves communication; no border-radius anywhere |
| Clear hierarchy | Consistent heading scale, proper whitespace rhythm between sections |
| Swiss typography | Source Serif 4 at 19px/1.8 for body; IBM Plex Sans for UI chrome |
| Restrained palette | `#1a1a2e` ink, `#E3120B` accent (sparingly), `#f7f7f5` background |
| Thin rules | All borders standardized to `1px solid #e5e5e5` |
| Generous whitespace | Tufte-style margins; reading column at 680px max-width |
| Mobile-first responsive | Breakpoints at 768px and 480px |

---

## book_v2.html Changes

### Typography
- Body text: 19px Source Serif 4, line-height 1.8 (unchanged, confirmed correct)
- Reading column: reduced from 720px to **680px** for optimal line length (~66 characters)
- Font size controls: `small` (17px), `normal` (19px), `large` (21px)

### Progress Bar
- **Before:** 3px height
- **After:** 2px height -- thinner, more refined

### Header
- **Before:** `padding: 16px 0`
- **After:** `padding: 8px 0` -- more compact, less intrusive sticky bar
- Title font reduced to 0.89rem for subtlety
- Hamburger lines reduced from 2px to 1px weight

### Table of Contents
- **Before:** Boxed with `background: white; border: 1px solid; border-radius: 2px; padding` -- card-like
- **After:** Open layout with top/bottom rules only, no box. Part labels separated by light horizontal rules. TOC items in serif font for warmth. No bullets (list-style: none was already set)

### Part Dividers
- **Before:** `border-top: 3px solid var(--color-ink); border-bottom: 1px solid` -- heavy top rule
- **After:** `border-top: 1px solid var(--color-ink)` -- single rule, centered text. Reduced title size from 2rem to 1.8rem

### Chapter Headers
- **Before:** Had `border-bottom: 1px solid` underneath
- **After:** Clean, no bottom border. Part label reduced to 0.61rem. More vertical padding above for breathing room

### Chapter Preview (In This Chapter)
- **Before:** Background fill + border + border-radius -- card-like
- **After:** No background, no border, just a subtle bottom rule separator. Minimal label + text

### Key Takeaway Boxes
- **Before:** Full 2px border around all four sides (accent color) -- heavy box
- **After:** `border-left: 2px solid accent` only + light warm background. Left-border-only pattern per Tufte margin note style

### Pull Quotes
- **Before:** Centered text with top/bottom border rules, bold weight (600), 1.4rem
- **After:** Left-aligned with `border-left: 2px solid accent`, italic, **font-weight: 300** (lighter), 1.25rem. This follows the Tufte principle that quotes should be distinguished by style (italic) not by visual weight

### Deep Dive Sections
- **Before:** Background fill + border + border-radius, separate toggle button text
- **After:** Top/bottom border rules only, no fill, no radius. CSS `::before` pseudo-element provides a minimal disclosure triangle (unicode `\25B6`) that rotates on open. Toggle button hidden; the triangle is the indicator

### Glossary Tooltips
- **Before:** Dark background (`var(--color-ink)`), light text, border-radius: 4px -- like a dark tooltip popup
- **After:** Light background (`var(--color-surface)`), dark text, `border: 1px solid` -- thin border, no shadow, no radius. Cleaner and more readable

### Graphic Embeds
- **Before:** Background fill + border + border-radius: 2px, negative margins to bleed wider
- **After:** `border: 1px solid`, no radius, no negative margin on desktop (clean inline). On mobile, bleeds full-width with no left/right border for edge-to-edge

### Sidenote System (New)
- Added CSS for Tufte-style margin notes (`.sidenote` class) that float into the right margin on desktop and collapse to inline on mobile

### Search Modal
- **Before:** border-radius: 8px, box-shadow: `0 20px 60px rgba(0,0,0,0.3)` -- heavy
- **After:** No radius, no shadow, thin 1px border. Overlay opacity reduced from 0.6 to 0.5

### Embed Modal
- **Before:** border-radius: 4px, box-shadow
- **After:** No radius, no shadow, thin border

### Dark Mode
- **Before:** `--color-ink: #e8e8e0` (cool)
- **After:** `--color-ink: #e0ddd5` (warm text per spec)
- **Before:** `--color-bg: #0d0d1a`
- **After:** Same `#0d0d1a` (true dark per spec)
- Surface color adjusted to `#16162a` for slightly less contrast

### Toast Notifications
- **Before:** border-radius: 4px
- **After:** No radius

### Print Styles
- Added `container { max-width: 100%; padding: 0 }` for full-width text in print
- Graphic embeds: added descriptive text color (#666) and kept 1px border

### CC License
- **Before:** Background + border + border-radius -- boxed
- **After:** Top border rule only, no box. More integrated into the page flow

### Footer
- **Before:** Standard padding
- **After:** Reduced padding, smaller font (0.67rem), tighter single-line layout

---

## index_v2.html Changes

### Hero Section
- **Before:** Dark ink-colored background (`#1a1a2e`), colored text (`#f0e6d3`), complex equation styling with colored border and tinted background, book cover image with box-shadow
- **After:** No background color. Clean white/bg-colored section with 1px bottom border. All text in ink color. Book cover image with thin 1px border only, no shadow. Equation in simple 1px bordered box. Hero pitch border-left with accent instead of complex left-border + background

### CTA Buttons
- **Before:** border-radius: 2px (minor but present)
- **After:** No border-radius at all. Solid accent for primary, solid ink border for secondary. Text is uppercase at 0.78rem for authority

### Five Pillars
- **Before:** CSS Grid with 1px gap trick creating a card grid with filled backgrounds
- **After:** Vertical numbered list with horizontal rules. Each pillar is a row with large serif number (1-5) on the left and content on the right. More like a book's numbered argument structure than a dashboard of cards. Narrowed to content-width (680px) instead of wide-width for readability

### Glance Stats
- **Before:** Background + border + border-radius -- boxed card, accent-colored numbers
- **After:** No box. Top/bottom border rules only. Numbers in ink color (not accent) -- data should be quiet. 5-column grid instead of auto-fill

### Abstract
- **Before:** Background + border + border-radius -- boxed
- **After:** Top border only, no box, natural page flow

### Parts Grid (Contents)
- **Before:** CSS Grid with 1px gap trick creating filled cards with hover states
- **After:** Simple vertical list with horizontal rule separators. Each part is a row with top border. Narrowed to content-width. Cleaner chapter info line

### Endorsements/Blurbs
- **Before:** Cards with background + border + border-radius
- **After:** No containers at all. Just italic text + author attribution, separated by grid gap. Minimal

### Graphics Gallery Filters
- **Before:** Pill-shaped buttons (border-radius: 20px), filled active state
- **After:** Text-only tabs with bottom border indicator when active. No background fills, no radius. Filter bar has subtle bottom rule

### Graphics Grid
- **Before:** Same as pillars -- filled card grid
- **After:** Thin 1px border around entire grid, 1px gap separators. Cards have reduced padding, smaller figure numbers. Hover reveals accent color on title only

### Newsletter
- **Before:** Dark background (ink color), dark inputs, border-radius
- **After:** Light warm background with left accent border (matching the pull-quote/key-takeaway pattern). White input fields with ink text. No radius anywhere

### Footer
- **Before:** 4-column grid footer with section titles, link lists, about text
- **After:** Single horizontal line: copyright, separator dots, inline links. All in one row at 0.67rem. Matches the "minimal, single line copyright + links" specification exactly

### CC License
- **Before:** Background + border + border-radius
- **After:** Top border only, clean inline

### Dark Mode
- Same warm text treatment as book_v2.html (`#e0ddd5`)

---

## Design Consistency Between Files

Both files now share these exact values:

| Token | Value |
|-------|-------|
| `--color-border` | `#e5e5e5` |
| `--color-ink` (dark) | `#e0ddd5` (warm) |
| `--color-bg` (dark) | `#0d0d1a` (true dark) |
| Content width | `680px` |
| Header padding | `8px 0` |
| Header title | `0.89rem` |
| Body text | `19px / 1.8` |
| Section labels | `0.67rem, 600, 0.15em tracking, uppercase` |
| All border-radius | `0` (none) |
| All box-shadow | `0` (none) |
| All gradients | `0` (none) |
| Accent usage | Left borders, filter indicators, CTA primary, labels only |

---

## What Was Removed (Decoration Audit)

| Element | Removed |
|---------|---------|
| `border-radius` | All instances (was 2px, 3px, 4px, 8px, 20px in various places) |
| `box-shadow` | Hero image shadow, modal shadows, toast shadow |
| Background fills | TOC box, chapter preview, key takeaway full-border, abstract box, blurb cards, newsletter dark bg |
| Heavy borders | Part divider 3px top, key takeaway 2px all-sides, chapter header bottom |
| Color on data | Glance stat numbers (was accent red, now ink) |
| Multi-column footer | 4-column grid replaced with single centered line |
| Dark hero | Replaced with clean light section |
| Pill buttons | Filter buttons lost border-radius: 20px |

---

## Remaining Opportunities

- Sidenote system is CSS-ready but needs HTML content (margin notes for chapters 2-15)
- Figure numbering in graphic embeds could use a `<figcaption>` counter if preferred
- Print stylesheet could be further refined with page-break rules
- A proper Tufte-CSS sidenote toggle for mobile (show/hide with checkbox hack) could replace the current responsive collapse
