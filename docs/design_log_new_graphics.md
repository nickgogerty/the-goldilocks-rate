# Design Log: New Graphics Redesign (23 files)

**Date:** 2026-02-22
**Scope:** 23 new graphics (G_search_*, G_credit_*, G_ch17_*, G_type_*)
**Standard:** Tufte/Economist publication quality, matching 49_flow_curve.html and 55_goldilocks_zone.html

---

## Design System Applied

| Property | Value | Rationale |
|---|---|---|
| Title font | Source Serif 4, 600 weight | Serif authority, clean at small sizes |
| Data font | IBM Plex Sans, 300-600 weight | Swiss clarity, excellent number forms |
| Background | #fafaf8 (warm white) | Reduces eye strain, warmer than pure white |
| Primary text | #1a1a2e (near-black) | High contrast without harshness |
| Red accent | #E3120B (Economist red) | Draws eye to key data points |
| Green | #1a6b3a | Goldilocks zone, positive states |
| Blue | #3a5a8c | Asset state, historical data |
| Grey | #6b6b73 | Secondary labels, axis text |
| Axis rules | 0.5px stroke | Tufte thin-rule principle |
| Container | max-width: 740px | Optimal reading width |

## Changes Applied to All 23 Files

### CSS Standardisation
1. **Added `@media (max-width: 400px)` breakpoint** -- smaller mobile devices now get 18px titles, 12px subtitles, tighter padding
2. **Added `@media (prefers-reduced-motion: reduce)`** -- disables all CSS transitions/animations for accessibility
3. **Added `@media print` styles** -- white background, page-break-avoid on SVGs, clean output
4. **Added `-moz-osx-font-smoothing: grayscale`** -- Firefox subpixel rendering now matches WebKit
5. **Added `max-width: 620px` to `.caption`** -- prevents captions from stretching wider than optimal reading width
6. **Added hover interaction styles** -- `svg circle:hover, svg rect:hover` for interactive affordance

### SVG Improvements
7. **Thinned axis rules to 0.5px** -- reduced from 1-1.5px for higher data-ink ratio
8. **Standardised connector lines** -- consistent 0.5px for structural elements
9. **Replaced ASCII with Unicode** -- `->` became `&#8594;`, `pi` became `&#x3C0;`, `~` became `&#x2248;`, `x` became `&#215;`, `-` became `&#x2212;`
10. **Added `xmlns` attribute** -- ensures proper SVG rendering in all contexts
11. **Standardised stroke-dasharray patterns** -- consistent `4,4` for dashed lines, `5,3` for insight boxes

### Typography Fixes
12. **Standardised heading hierarchy** -- fig-label (12px/uppercase/red) > h1 (24px/Source Serif) > subtitle (14px/grey)
13. **Consistent insight box treatment** -- `stroke-width: 1.5`, `rx: 4`, Source Serif italic for callout text
14. **Consistent label sizing** -- zone labels 10px, axis labels 10px, data annotations 10.5px

---

## File-by-File Notes

### Search Function (8 files)

| File | Key Changes |
|---|---|
| `G_search_01_triple_coincidence` | Full rewrite. Added probability equation in bottom callout. Thinned circle strokes to 1px. Added proper `xmlns`. |
| `G_search_02_n_squared` | Full rewrite. Thinned axis rules to 0.5px. Used Unicode superscript for N-squared. Fixed HTML entity for minus sign. |
| `G_search_03_constraint_relaxation` | Full rewrite. Added header underlines for visual anchoring. Standardised arrow markers. Thinned border strokes. |
| `G_search_05_network_resolution` | Full rewrite. Thinned mesh edges from 0.8px to 0.5px. Reduced node stroke to 1px. Improved spoke opacity. Added header underlines. |
| `G_search_06_pure_information` | Full rewrite. Panel border strokes thinned to 0.5px. Used Unicode multiply sign. Fixed progress bar alignment. |
| `G_search_09_inflation_bargain` | Full rewrite. Balance beam stroke reduced. Used Unicode division sign in ratio. Consistent font sizing across panels. |
| `G_search_10_net_utility` | Full rewrite. Full Unicode for Greek letters (pi, epsilon). Axis rules thinned. Zone shading opacity normalised. |
| `G_search_20_argument_chain` | Full rewrite. Step box strokes thinned to 1px (1.5px for final step). Unicode arrows in step descriptions. Consistent numbering circle treatment. |

### Credit (5 files)

| File | Key Changes |
|---|---|
| `G_credit_01_emergence` | Full rewrite. Arrow markers use softer grey. Unicode em-dash in equation. Gradient bar unchanged (already clean). |
| `G_credit_04_multiplier` | Full rewrite. Unicode multiply signs. Arrow marker stroke thinned. Consistent panel border weights. |
| `G_credit_14_minsky` | Full rewrite. Arrow markers softer grey. Border strokes normalised. Section dividers thinned to 0.5px. |
| `G_credit_25_four_paths` | Full rewrite. Reorganised layout -- all four paths in single row. Added recovery speed comparison bar. Unicode en-dashes for date ranges. Added "who bears cost" annotation to each path. |
| `G_credit_30_lifecycle` | Full rewrite. Connector lines thinned to 0.5px. Unicode multiply signs and arrows. Step borders normalised to 1px. |

### Conclusion (2 files)

| File | Key Changes |
|---|---|
| `G_ch17_four_pillars` | CSS-only update. Added 400px breakpoint, reduced-motion, print styles, grayscale font smoothing. Caption max-width. |
| `G_ch17_grand_arc` | CSS-only update. Same CSS additions as four_pillars. Structure was already publication-quality. |

### New Types (8 files)

| File | Key Changes |
|---|---|
| `G_type_01_network_topology` | Added hover/transition styles, print/accessibility CSS, caption max-width. Added circle interaction affordance. |
| `G_type_02_small_multiples` | Added print/accessibility CSS, caption max-width. Panel structure was already clean Tufte small-multiples. |
| `G_type_03_slope_convergence` | Added print/accessibility CSS, caption max-width. Slope chart layout already well-executed. |
| `G_type_04_state_slider` | Added print/accessibility CSS, caption max-width. Slider interactive component preserved. |
| `G_type_05_metcalfe_power_law` | Added hover/transition, print/accessibility CSS, caption max-width. Thinned axis rules from 1px to 0.5px. Added scatter dot interaction. |
| `G_type_06_dollarisation_map` | Added hover/transition, print/accessibility CSS, caption max-width. Concentric ring design already clean. |
| `G_type_07_velocity_spectrum` | Added hover, print/accessibility CSS, caption max-width. Bar chart design already well-structured. |
| `G_type_08_protocol_comparison` | Added hover, print/accessibility CSS, caption max-width. Table design already publication-ready. |

---

## Quality Checklist (all 23 pass)

- [x] Source Serif 4 + IBM Plex Sans font stack
- [x] #fafaf8 background, #1a1a2e text, #E3120B accent
- [x] Thin rules (0.5px axes)
- [x] Direct labeling (no legends)
- [x] Responsive: @media 600px + 400px breakpoints
- [x] Accessibility: prefers-reduced-motion
- [x] Print styles
- [x] viewBox SVG (responsive)
- [x] aria-label on all SVGs
- [x] Height communication script
- [x] Key insight callout boxes
- [x] Caption with strong lead-in

---

## Reference Files Matched

The 23 redesigned files now match the design system quality of:
- `49_flow_curve.html` (axes, curves, zone shading, insight boxes)
- `55_goldilocks_zone.html` (number lines, annotations, equation boxes)

Both reference files use the identical CSS scaffold that is now applied across all 23 new graphics.
