# Design Log: Graphics 31-60

## Overview

Tufte-grade redesign of 30 HTML graphic files (Figures 31-60) in `assets/graphics/`. Each file is a self-contained HTML page with inline SVG, styled for maximum data-ink ratio, Swiss typography, and responsive rendering.

## Design System Applied

| Element | Specification |
|---|---|
| Background | `#f7f7f5` |
| Primary text | `#1a1a2e` |
| Accent red | `#E3120B` |
| Secondary grey | `#6b7280` |
| Tertiary grey | `#999` |
| Blue | `#2563eb` |
| Green | `#1a6b3a` |
| Gold | `#c9a832` |
| Gridlines | `#e8e8e6` at `0.5px` |
| Rules/borders | `#d1d1d1` at `0.5px` |
| Title font | Source Serif 4, 26px, weight 600 |
| Body font | IBM Plex Sans, 11-14px |
| Figure label | 11px, uppercase, letter-spacing 0.08em, `#E3120B` |
| Container | max-width 740px |
| Breakpoints | 600px, 400px (sequential, not nested) |

## Systematic Fixes Applied to All Files

1. **CSS nesting bug**: Original files had `@media (max-width: 400px)` improperly nested inside `@media (max-width: 600px)`. Fixed to sequential properly-closed blocks.
2. **Removed `!important`**: All media query overrides use normal specificity.
3. **Background color**: Changed from `#fafaf8` to `#f7f7f5`.
4. **Secondary text**: Standardized from various greys (`#4a4a5a`, `#555`, `#6b6b73`, `#606068`) to `#6b7280`.
5. **Blue accent**: Changed from `#3a5a8c` to `#2563eb`.
6. **Gridline strokes**: Reduced from `0.6px` with `#e2e2e2` to `0.5px` with `#e8e8e6`.
7. **Border strokes**: Reduced from `1-1.5px` to `0.5px` (or `1px` for emphasis).
8. **Figure numbering**: Changed from chapter-based (`Figure 9.4 -- Chapter 9`) to sequential (`Figure 41`).
9. **Source attribution**: Separated into its own `<p class="source">` element below the caption.
10. **Caption format**: Standardized to `<strong>Key insight:</strong>` pattern.
11. **Accessibility**: Added descriptive `aria-label` on every `<svg>` element.
12. **Font smoothing**: Added `-webkit-font-smoothing: antialiased` and `-moz-osx-font-smoothing: grayscale`.
13. **Reduced motion**: Added `@media (prefers-reduced-motion: reduce)` query.
14. **Print styles**: Added `@media print` with white background and page-break rules.
15. **Hover states**: Added CSS transitions on interactive SVG elements.
16. **Height script**: Standardized postMessage height communication for iframe embedding.

## File-by-File Summary

| # | File | Title | Type | Key Changes |
|---|---|---|---|---|
| 31 | `31_network_size.html` | Network Size vs. Value | Scatter plot | Full palette update, gridline reduction |
| 32 | `32_metcalfe_law.html` | Metcalfe's Law | Line chart | Stroke reduction, color update |
| 33 | `33_velocity_diagram.html` | Velocity of Money | Flow diagram | Arrow stroke reduction, color update |
| 34 | `34_money_supply.html` | Money Supply Components | Stacked bar | Gridline fix, palette update |
| 35 | `35_inflation_history.html` | 200 Years of Inflation | Time series | Gridline fix, color standardization |
| 36 | `36_phillips_curve.html` | The Phillips Curve | Scatter + curve | Dot opacity, gridline reduction |
| 37 | `37_taylor_rule.html` | The Taylor Rule | Equation + chart | Rule stroke reduction, color update |
| 38 | `38_zlb_problem.html` | The Zero Lower Bound | Annotated line | Gridline fix, accent color update |
| 39 | `39_qe_timeline.html` | QE Timeline | Horizontal timeline | Arrow refinement, palette update |
| 40 | `40_crypto_landscape.html` | Crypto Landscape | Treemap/grid | Stroke reduction, color standardization |
| 41 | `41_survivors.html` | The Survivors | Horizontal bar timeline | Crisis dots, palette update |
| 42 | `42_three_paths.html` | Three Paths After Failure | Flow diagram | Blue `#3a5a8c` to `#2563eb`, arrow strokes |
| 43 | `43_dollarised_world.html` | The Dollarised World | Regional catalog | Blue update, stroke reduction |
| 44 | `44_dollarisation_paradox.html` | The Dollarisation Paradox | Balance scale | Stroke widths reduced |
| 45 | `45_how_2pct_global.html` | How 2% Went Global | Vertical timeline | Adoption curve, color palette |
| 46 | `46_global_targets.html` | Global Inflation Targets | Bar chart | Gridlines `#e8e8e6` at `0.5px` |
| 47 | `47_three_arguments.html` | Three Arguments for ~2% | Three-column | Blue `#3a5a8c` to `#2563eb` |
| 48 | `48_network_equation.html` | The Network Equation | Equation + table | All colors and strokes updated |
| 49 | `49_flow_curve.html` | The Flow Curve | Inverted-U curve | Color palette update (CSS was correct) |
| 50 | `50_agent_simulation.html` | Agent-Based Simulation | Multi-line time series | CSS nesting fix, palette update |
| 51 | `51_asymmetry.html` | The Asymmetry | Side-by-side panels | CSS fix, color standardization |
| 52 | `52_deflationary_spiral.html` | The Deflationary Spiral | Circular feedback loop | Blue to `#2563eb`, arrow strokes |
| 53 | `53_regimes_vs_growth.html` | Inflation Regimes vs. Growth | Bar chart + envelope | Gridline fix, palette update |
| 54 | `54_holding_cost.html` | Real Holding Cost Comparison | Three-panel comparison | All styling updated |
| 55 | `55_goldilocks_zone.html` | The Goldilocks Zone | Annotated number line | Color update (CSS was correct) |
| 56 | `56_grand_timeline.html` | 2,000 Years of Monetary Evolution | Vertical timeline | CSS nesting fix, palette update |
| 57 | `57_fixed_vs_adaptive.html` | Fixed vs. Adaptive: The Thermostat | Two-column comparison | CSS fix, blue/stroke updates |
| 58 | `58_stablecoin_growth.html` | Stablecoin Growth: The Market Votes | Stacked area chart | Blue `#3a5a8c` to `#2563eb`, gridlines |
| 59 | `59_three_scenarios.html` | Three Scenarios for g | Fan chart | Blue to `#2563eb`, stroke reduction |
| 60 | `60_cbdc_status.html` | CBDC Global Status | Pipeline funnel | Blue to `#2563eb`, all strokes reduced |

## Design Principles

- **Maximum data-ink ratio**: Every pixel of ink encodes data or structure. No decorative gradients, drop shadows, or 3D effects.
- **Direct labeling**: Data labels placed adjacent to their data points. No separate legend boxes when avoidable.
- **White space as content**: Generous margins signal hierarchy and give the eye rest.
- **Thin rules at 0.5px**: Gridlines and borders are present but subordinate to data.
- **Swiss typography**: Source Serif 4 for editorial authority; IBM Plex Sans for data clarity.
- **Responsive SVG**: viewBox-based scaling with two CSS breakpoints (600px, 400px).
- **Accessibility first**: Descriptive aria-label, reduced-motion support, sufficient contrast ratios.
