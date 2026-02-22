# Design Log: Graphics 01-30 Tufte Redesign

**Date:** 2026-02-22
**Scope:** Files `01_atomic_transaction.html` through `30_value_per_node.html`
**Location:** `assets/graphics/`
**Standard:** Economist-meets-Tufte publication quality

---

## Summary

All 30 graphic files were redesigned to a unified Tufte-grade template. The redesign addressed seven systematic issues found across the original files and established a canonical CSS template that all files now share.

## Issues Found and Resolved

### 1. Nested CSS Media Query Bug (Critical)
**Severity:** Critical -- broke all mobile responsive layouts
**Affected:** 26 of 30 files (all except 01, 02, 12, 30)
**Problem:** The 400px breakpoint was incorrectly nested inside the 600px breakpoint. The `body { padding: 28px 16px; }` rule for 600px appeared after the nested 400px closing brace but still inside the 600px block. Result: mobile styles never applied correctly.
**Fix:** Separated into two properly structured, non-nested media queries.

### 2. SVG Background Rectangles (Chartjunk)
**Severity:** Medium -- wasted ink, violated Tufte's data-ink ratio
**Affected:** 29 of 30 files
**Problem:** Every SVG began with `<rect width="700" height="..." fill="#fafaf8"/>` -- a full-bleed background rectangle that added zero information.
**Fix:** Removed all SVG background rects. Background color now inherited from the CSS body rule.

### 3. Wrong Background Color
**Severity:** Low -- deviated from design spec
**Affected:** All 30 files originally used `#fafaf8`
**Problem:** The specified palette calls for `#f7f7f5` (warm white).
**Fix:** Changed all CSS `background` and SVG `fill` references from `#fafaf8` to `#f7f7f5`.

### 4. Caption Border Too Thick
**Severity:** Low -- violated Tufte thin-rule principle
**Affected:** All 30 files
**Problem:** Caption used `border-top: 1px solid #e0e0e0`.
**Fix:** Changed to `border-top: 0.5px solid #d0d0d0` -- half-point rule, lighter color.

### 5. Missing Source Line
**Severity:** Medium -- incomplete citation hierarchy
**Affected:** 28 of 30 files (only 01 and 02 had it)
**Problem:** No standardized source attribution below the caption.
**Fix:** Added `.source-line` CSS class and `<p class="source-line">` elements to all files with appropriate per-figure source text.

### 6. Container Max-Width Conflict
**Severity:** Low -- CSS specificity confusion
**Affected:** ~25 files
**Problem:** Two conflicting `max-width` declarations: `.container { max-width: 720px; }` in the base rules, then `.container { max-width: 740px; }` in the "readability enhancements" section.
**Fix:** Consolidated to a single `max-width: 740px` declaration.

### 7. Missing Accessibility and Display Rules
**Severity:** Medium
**Affected:** 28 of 30 files
**Problem:** SVGs lacked `tabindex="0"` for keyboard navigation. No explicit `display: block` rule. No `.data-element` class for interactive hover states.
**Fix:** Added `tabindex="0"` to all SVGs. Added `svg { width: 100%; height: auto; display: block; }`. Added `.data-element` hover class (opacity transition).

## Canonical CSS Template

All 30 files now use this unified template:

```css
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,wght@0,300;0,400;0,600;1,400&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  font-family: 'IBM Plex Sans', sans-serif;
  background: #f7f7f5;
  color: #1a1a2e;
  display: flex;
  justify-content: center;
  padding: 48px 24px;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

.container { max-width: 740px; width: 100%; }

.fig-label {
  font-size: 12px; font-weight: 500;
  letter-spacing: 0.06em; text-transform: uppercase;
  color: #E3120B; margin-bottom: 6px;
}

h1 {
  font-family: 'Source Serif 4', Georgia, serif;
  font-size: 24px; font-weight: 600;
  line-height: 1.25; margin-bottom: 4px;
  color: #1a1a2e;
}

.subtitle {
  font-size: 14px; color: #4a4a5a;
  line-height: 1.55; margin-bottom: 28px;
  max-width: 620px;
}

svg { width: 100%; height: auto; display: block; }
svg text { -webkit-font-smoothing: antialiased; }

.caption {
  margin-top: 20px; font-size: 13px;
  color: #606068; line-height: 1.65;
  border-top: 0.5px solid #d0d0d0;
  padding-top: 14px;
}

.caption strong { color: #1a1a2e; font-weight: 600; }

.source-line {
  margin-top: 8px; font-size: 11px;
  color: #9090a0; line-height: 1.5;
}

svg .data-element { transition: opacity 0.15s ease; cursor: default; }
svg .data-element:hover { opacity: 0.8; }

@media (max-width: 600px) {
  h1 { font-size: 20px; }
  .subtitle { font-size: 13px; }
  body { padding: 28px 16px; }
}
@media (max-width: 400px) {
  h1 { font-size: 18px; }
  .subtitle { font-size: 12px; }
  body { padding: 20px 12px; }
  .caption { font-size: 12px; }
}

@media (prefers-reduced-motion: reduce) {
  svg * { transition: none !important; animation: none !important; }
}

@media print {
  body { padding: 0; background: white; }
  svg { page-break-inside: avoid; max-width: 100%; }
  .caption { page-break-before: avoid; }
}
```

## Per-File Status

| # | File | CSS Template | BG Rect Removed | Source Line | tabindex | Status |
|---|------|:-----------:|:---------------:|:-----------:|:--------:|--------|
| 01 | atomic_transaction | Full rewrite | Yes | Yes | Yes | Complete |
| 02 | transaction_to_flow | Replaced | Yes | Yes | Yes | Complete |
| 03 | gdp_understates_flow | Replaced | Yes | Yes | Yes | Complete |
| 04 | velocity_of_money | Replaced | Yes | Yes | Yes | Complete |
| 05 | four_conditions | Replaced | Yes | Yes | Yes | Complete |
| 06 | coerced_flow_spectrum | Replaced | Yes | Yes | Yes | Complete |
| 07 | debt_not_barter | Replaced | Yes | Yes | Yes | Complete |
| 08 | currency_timeline | Replaced | Yes | Yes | Yes | Complete |
| 09 | cowrie_network | Replaced | Yes | Yes | Yes | Complete |
| 10 | debasement_cycle | Replaced | Yes | Yes | Yes | Complete |
| 11 | electronic_optimum | Replaced | Yes | Yes | Yes | Complete |
| 12 | three_states | Replaced | Yes | Yes | Yes | Complete |
| 13 | gold_standard_deflation | Replaced | Yes | Yes | Yes | Complete |
| 14 | japan_lost_decades | Replaced | Yes | Yes | Yes | Complete |
| 15 | bitcoin_asset_state | Replaced | Yes | Yes | Yes | Complete |
| 16 | state_transition_map | Replaced | Yes | Yes | Yes | Complete |
| 17 | protocol_vs_medium | Replaced | Yes | Yes | Yes | Complete |
| 18 | same_medium_diff_protocols | Replaced | Yes | Yes | Yes | Complete |
| 19 | british_pound_timeline | Replaced | Yes | Yes | Yes | Complete |
| 20 | media_scorecard | Replaced | Yes | Yes | Yes | Complete |
| 21 | constraint_chain | Replaced | Yes | Yes | Yes | Complete |
| 22 | ten_dimensions | Replaced | Yes | Yes | Yes | Complete |
| 23 | full_heatmap | Replaced | Yes | Yes | Yes | Complete |
| 24 | fitness_over_time | Replaced | Yes | Yes | Yes | Complete |
| 25 | electronic_optimum_radar | Replaced | Yes | Yes | Yes | Complete |
| 26 | inverse_law | Replaced | Yes | Yes | Yes | Complete |
| 27 | greshams_law | Replaced | Yes | Yes | Yes | Complete |
| 28 | dollar_paradox | Replaced | Yes | Yes | Yes | Complete |
| 29 | winner_take_most | Replaced | Yes | Yes | Yes | Complete |
| 30 | value_per_node | Replaced | Yes | Yes | Yes | Complete |

## Design Principles Applied

1. **Maximum data-ink ratio** -- Removed all SVG background rects, reduced border weights, eliminated redundant CSS
2. **Zero chartjunk** -- No shadows, no 3D, no gradients, no decorative elements
3. **Clear hierarchy** -- fig-label (red uppercase) > h1 (serif) > subtitle (sans) > data > caption > source
4. **Typography** -- Source Serif 4 for titles/callouts, IBM Plex Sans for data/body
5. **Palette** -- `#1a1a2e` (near-black), `#E3120B` (red accent), `#f7f7f5` (warm white), `#6b7280` (grey)
6. **Thin rules** -- 0.5px caption border, 0.5-0.6px chart gridlines
7. **Responsive** -- viewBox-based SVGs with 600px and 400px breakpoints
8. **Accessible** -- tabindex="0", ARIA labels, prefers-reduced-motion, print styles
9. **Self-contained** -- Each file is a complete HTML document with inline CSS

## Notes for Future Graphics (31+)

Files 31-60 in the same directory have the same original issues (nested media queries, background rects, wrong colors). The same fixes should be applied when those files are updated. The canonical CSS template above should be used as the starting point for all new graphics.
