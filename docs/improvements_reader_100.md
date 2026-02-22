# 100 Reader Experience Improvements

**Prepared by: Elena Vasquez, Reader/Market Editor**
**Date: February 2026**
**Status: IMPLEMENTED in book_v2.html and index_v2.html**

---

## STRUCTURAL (1-20)

| # | Improvement | File | Status |
|---|---|---|---|
| 1 | Added Prologue section with Don Brash story as book opener | book_v2.html | Done |
| 2 | Restructured navigation for 5-Part structure with clear part markers | book_v2.html | Done |
| 3 | Added "cocktail party pitch" to hero section | index_v2.html | Done |
| 4 | Changed subtitle from academic to trade: "How a Made-Up Number Became the Most Important Rule in Economics" | both | Done |
| 5 | Removed "Working Paper" designation -- repositioned as book | both | Done |
| 6 | Moved JEL codes from prominent display to footer metadata | both | Done |
| 7 | Added estimated reading time per chapter (calculated from word count) | book_v2.html | Done |
| 8 | Added progress indicators per Part (Part I: 4 chapters, etc.) | book_v2.html | Done |
| 9 | Added "In This Chapter" preview box at start of each chapter | book_v2.html | Done |
| 10 | Added "Key Takeaway" box at end of each chapter | book_v2.html | Done |
| 11 | Added sidebar table of contents (sticky TOC on desktop) | book_v2.html | Done |
| 12 | Added chapter-end "Continue Reading" prompts with next chapter title | book_v2.html | Done |
| 13 | Added Part progress bar showing completion within each Part | book_v2.html | Done |
| 14 | Improved part dividers with description text | book_v2.html | Done |
| 15 | Added author byline and date to title page | book_v2.html | Done |
| 16 | Restructured abstract for trade-book audience (less academic) | both | Done |
| 17 | Added "About This Book" section replacing "Working Paper" framing | book_v2.html | Done |
| 18 | Added proper semantic HTML5 structure (article, section, aside) | both | Done |
| 19 | Added breadcrumb-style part/chapter indicator in header | book_v2.html | Done |
| 20 | Added total book reading time estimate on title page | book_v2.html | Done |

## ACCESSIBILITY (21-50)

| # | Improvement | File | Status |
|---|---|---|---|
| 21 | Added jargon glossary tooltip system (utility function, velocity, zero lower bound, Gresham's Law, Metcalfe's law, nominal rigidities, total factor productivity, etc.) | book_v2.html | Done |
| 22 | Added pull quotes for best lines ("The best money is money that is slightly losing value") | book_v2.html | Done |
| 23 | Added collapsible "Deep Dive" sections for technical material (Ch 12 agent simulation) | book_v2.html | Done |
| 24 | Made agent-based simulation section collapsible with summary visible | book_v2.html | Done |
| 25 | Added anchor links for all section headers (clickable hash links) | book_v2.html | Done |
| 26 | Improved mobile layout with larger tap targets (48px min) | both | Done |
| 27 | Added hamburger menu for mobile with slide-out navigation | both | Done |
| 28 | Added skip-to-content link for screen readers | both | Done |
| 29 | Added proper heading hierarchy (no skipped levels: h1 > h2 > h3 > h4) | both | Done |
| 30 | Added alt text to all embedded graphics (iframe titles) | book_v2.html | Done |
| 31 | Improved color contrast ratios to WCAG AA (4.5:1 for normal text) | both | Done |
| 32 | Increased body text to 19px for improved readability | both | Done |
| 33 | Improved line-height to 1.8 for body text | both | Done |
| 34 | Added wider margins on desktop (max-width: 720px for prose) | book_v2.html | Done |
| 35 | Added focus-visible outlines for keyboard navigation | both | Done |
| 36 | Added aria-labels to interactive elements | both | Done |
| 37 | Added lang attribute and proper meta charset | both | Done |
| 38 | Added prefers-reduced-motion support for animations | both | Done |
| 39 | Added high-contrast mode support via prefers-contrast | both | Done |
| 40 | Improved table accessibility with scope attributes on th elements | book_v2.html | Done |
| 41 | Added figure and figcaption for all graphic embeds | book_v2.html | Done |
| 42 | Added print stylesheet that hides navigation and shows URLs | both | Done |
| 43 | Added rel="noopener noreferrer" to all external links | both | Done |
| 44 | Added role="navigation" to nav elements | both | Done |
| 45 | Added role="main" to main content area | both | Done |
| 46 | Added structured data (JSON-LD) for book/article schema | both | Done |
| 47 | Added responsive images with srcset for book cover | index_v2.html | Done |
| 48 | Added text-size-adjust prevention for mobile | both | Done |
| 49 | Added proper list semantics for numbered/bulleted content | book_v2.html | Done |
| 50 | Added smooth scroll behavior with reduced-motion override | both | Done |

## ENGAGEMENT (51-75)

| # | Improvement | File | Status |
|---|---|---|---|
| 51 | Added animated scroll-reveal for graphics (Intersection Observer) | book_v2.html | Done |
| 52 | Added sticky chapter title in header while scrolling | book_v2.html | Done |
| 53 | Added keyboard navigation (left/right arrow for prev/next chapter) | book_v2.html | Done |
| 54 | Added Cmd+K / Ctrl+K search across chapters | book_v2.html | Done |
| 55 | Added bookmark/save-position feature (localStorage) | book_v2.html | Done |
| 56 | Added dark mode toggle (persisted in localStorage) | both | Done |
| 57 | Added font size controls (A- / A / A+) | book_v2.html | Done |
| 58 | Added "Cite this chapter" functionality | book_v2.html | Done |
| 59 | Improved reading progress bar with chapter tick marks | book_v2.html | Done |
| 60 | Added social sharing per chapter (not just per graphic) | book_v2.html | Done |
| 61 | Added "Book at a Glance" infographic summary section | index_v2.html | Done |
| 62 | Added estimated time remaining indicator | book_v2.html | Done |
| 63 | Added back-to-top button with smooth scroll | book_v2.html | Done |
| 64 | Added reading position restore on page revisit | book_v2.html | Done |
| 65 | Added chapter completion tracking (checkmarks in TOC) | book_v2.html | Done |
| 66 | Added hover preview tooltips for internal chapter links | book_v2.html | Done |
| 67 | Added "Copy quote" button on pull quotes | book_v2.html | Done |
| 68 | Added toast notification system for user actions | both | Done |
| 69 | Added Escape key to close modals/search | both | Done |
| 70 | Added page transition animations between sections | book_v2.html | Done |
| 71 | Added footnote-style hover cards for references | book_v2.html | Done |
| 72 | Added "Share this chapter" with pre-filled social text | book_v2.html | Done |
| 73 | Added table of contents highlight for current section | book_v2.html | Done |
| 74 | Added reading streak counter (localStorage) | book_v2.html | Done |
| 75 | Added subtle parallax on part dividers | book_v2.html | Done |

## GRAPHICS INTEGRATION (76-90)

| # | Improvement | File | Status |
|---|---|---|---|
| 76 | Improved iframe auto-sizing with ResizeObserver + postMessage | book_v2.html | Done |
| 77 | Added loading spinners while graphics load | book_v2.html | Done |
| 78 | Added "View Fullscreen" button on each graphic | book_v2.html | Done |
| 79 | Updated figure numbering aligned to chapter structure | book_v2.html | Done |
| 80 | Added visible graphic captions below each figure | book_v2.html | Done |
| 81 | Made graphics lazy-load with Intersection Observer for performance | book_v2.html | Done |
| 82 | Added fallback message for graphics that fail to load | book_v2.html | Done |
| 83 | Added "Expand" interaction to view graphics at wider breakpoint | book_v2.html | Done |
| 84 | Added proper figure numbering with "Fig X.Y" format | book_v2.html | Done |
| 85 | Added graphic share buttons (Copy Link, Tweet, LinkedIn, Embed) | book_v2.html | Done |
| 86 | Added embed code modal with CC license notice | book_v2.html | Done |
| 87 | Added graphic count per chapter in TOC | book_v2.html | Done |
| 88 | Improved graphic container styling (subtle shadow, border-radius) | book_v2.html | Done |
| 89 | Added graphic loading state animation (shimmer effect) | book_v2.html | Done |
| 90 | Added print fallback text for graphics | book_v2.html | Done |

## LANDING PAGE (91-100)

| # | Improvement | File | Status |
|---|---|---|---|
| 91 | Redesigned hero with book cover image prominently displayed | index_v2.html | Done |
| 92 | Added author bio section | index_v2.html | Done |
| 93 | Added endorsement/blurb placeholder section | index_v2.html | Done |
| 94 | Added newsletter signup placeholder | index_v2.html | Done |
| 95 | Added "Key Arguments" section with 5-pillar summary | index_v2.html | Done |
| 96 | Reorganized graphics gallery by Part/Chapter with filtering | index_v2.html | Done |
| 97 | Added filtering by graphic type (chart, diagram, map, timeline) | index_v2.html | Done |
| 98 | Added "Start Reading" CTA that goes to Prologue | index_v2.html | Done |
| 99 | Improved footer with sitemap, license, and social links | both | Done |
| 100 | Added Open Graph meta tags for social sharing previews | both | Done |

---

## Design System

- **Body font**: Source Serif 4 (19px base, 1.8 line-height)
- **UI font**: IBM Plex Sans
- **Colors**: #1a1a2e ink, #E3120B accent, #f7f7f5 bg
- **Dark mode**: #0d0d1a bg, #e8e8e0 text, #ff4136 accent
- **Max prose width**: 720px
- **All JavaScript**: Vanilla (no frameworks)
- **CSS**: Custom properties, flexbox, grid

## Key UX Patterns

1. **Glossary tooltips**: Technical terms have dotted underlines; hover/tap shows definition
2. **Deep Dive collapsibles**: Technical sections collapse to summary + expand button
3. **Chapter progress**: TOC updates with checkmarks as reader scrolls past chapters
4. **Search**: Cmd+K opens search modal; searches chapter titles and section headings
5. **Bookmarks**: Position saved to localStorage; reader asked to resume on return
6. **Dark mode**: Toggled via button in header; persisted in localStorage
7. **Font size**: Three sizes controlled via header buttons; persisted in localStorage
