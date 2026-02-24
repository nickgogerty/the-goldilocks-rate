#!/usr/bin/env python3
"""
Convert the Goldilocks Rate manuscript from Markdown to LaTeX body content.

Input:  docs/goldilocks_complete_v2.md
Output: prepress/body.tex

The script handles:
  - Front matter skip (title through Key Equations Reference)
  - Part dividers
  - Chapter headings with intro paragraphs
  - Section / subsection / subsubsection headings
  - Inline formatting (bold, italic, em-dash, escaping)
  - Lists (itemize, enumerate)
  - Tables (markdown pipe-delimited and whitespace-delimited)
  - Code blocks -> equation or verbatim environments
  - Figure placeholders from .meta files
  - Back matter (glossary, further reading, references, acknowledgments)
"""

from __future__ import annotations

import re
import os
from pathlib import Path
from typing import Optional


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

BASE = Path("/Users/nickgogerty/Desktop/Network economics goldilocks/the-goldilocks-rate")
INPUT_MD = BASE / "docs" / "goldilocks_complete_v2.md"
OUTPUT_TEX = BASE / "prepress" / "body.tex"
GRAPHICS_DIR = BASE / "assets" / "graphics-pdf"


# ---------------------------------------------------------------------------
# Figure-to-chapter mapping
# ---------------------------------------------------------------------------

FIGURE_CHAPTER_MAP: dict[int, list[str]] = {
    1:  [],  # figs 01-06  + nothing special
    2:  [],  # figs 07 + G_search_*
    3:  [],  # figs 08-11
    4:  [],  # figs 12-16
    5:  [],  # figs 17-19
    6:  [],  # figs 20-25
    7:  [],  # figs 26-28
    8:  [],  # figs 29-31, G_type_*
    9:  [],  # figs 32-37
    10: [],  # figs 38-41
    11: [],  # figs 42-44
    12: [],  # G_credit_*
    13: [],  # G_credit_* (shared)
    14: [],  # figs 45-47
    15: [],  # figs 48-52
    16: [],  # figs 53-55
    17: [],  # figs 56-58, G_ch17_*
    18: [],  # figs 59-60
    19: [],  # none
}


def assign_figure_to_chapter(stem: str) -> Optional[int]:
    """Return the chapter number for a given figure filename stem."""
    # Numbered figures: 01_name -> number -> chapter
    m = re.match(r'^(\d+)_', stem)
    if m:
        num = int(m.group(1))
        if 1 <= num <= 6:
            return 1
        if num == 7:
            return 2
        if 8 <= num <= 11:
            return 3
        if 12 <= num <= 16:
            return 4
        if 17 <= num <= 19:
            return 5
        if 20 <= num <= 25:
            return 6
        if 26 <= num <= 28:
            return 7
        if 29 <= num <= 31:
            return 8
        if 32 <= num <= 37:
            return 9
        if 38 <= num <= 41:
            return 10
        if 42 <= num <= 44:
            return 11
        if 45 <= num <= 47:
            return 14
        if 48 <= num <= 52:
            return 15
        if 53 <= num <= 55:
            return 16
        if 56 <= num <= 58:
            return 17
        if 59 <= num <= 60:
            return 18
        return None

    # Named prefix figures
    if stem.startswith('G_search_'):
        return 2
    if stem.startswith('G_type_'):
        return 8
    if stem.startswith('G_credit_'):
        return 12  # will also add to 13
    if stem.startswith('G_ch17_'):
        return 17
    return None


def load_figure_data() -> dict[int, list[tuple[str, str]]]:
    """Load figure metadata and organise by chapter.

    Returns dict[chapter_num] -> [(filename_stem, caption), ...]
    """
    chapter_figs: dict[int, list[tuple[str, str]]] = {i: [] for i in range(1, 20)}

    meta_files = sorted(GRAPHICS_DIR.glob("*.meta"))
    for meta_path in meta_files:
        stem = meta_path.stem  # e.g. "01_atomic_transaction"
        # Read caption from .meta file
        caption = ""
        title = ""
        with open(meta_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("caption:"):
                    caption = line[len("caption:"):].strip()
                elif line.startswith("title:"):
                    title = line[len("title:"):].strip()

        display_caption = title if title else caption
        if not display_caption:
            display_caption = stem.replace("_", " ").title()

        ch = assign_figure_to_chapter(stem)
        if ch is not None:
            chapter_figs[ch].append((stem, display_caption))
            # G_credit figures go to both 12 and 13
            if stem.startswith('G_credit_') and ch == 12:
                chapter_figs[13].append((stem, display_caption))

    return chapter_figs


# ---------------------------------------------------------------------------
# LaTeX escaping
# ---------------------------------------------------------------------------

# Characters that must be escaped in LaTeX body text
_LATEX_SPECIAL = re.compile(r'([&%#_{}])')


def escape_latex(text: str) -> str:
    """Escape LaTeX special characters in plain body text."""
    # Normalise markdown-escaped dollar signs: \$ -> $
    text = text.replace('\\$', '$')
    # Handle tilde
    text = text.replace('~', r'\textasciitilde{}')
    # Escape all dollar signs (they are currency, not math)
    text = text.replace('$', r'\$')
    # Escape special chars: & % # _ { }
    text = _LATEX_SPECIAL.sub(r'\\\1', text)
    return text


def convert_inline(text: str) -> str:
    """Convert inline markdown formatting to LaTeX.

    Handles bold, italic, smart quotes, em-dashes, apostrophes.
    """
    # Fix markdown escaped apostrophes: \' -> '
    text = text.replace("\\'", "'")

    # Convert em-dashes (markdown --- in body text)
    # But be careful: standalone --- on its own line = horizontal rule (handled separately)
    # In running text: word---word or word --- word -> word---word (LaTeX em-dash)
    # Already correct for LaTeX, so leave triple dashes in text alone

    # Escape LaTeX special characters first, before adding our own LaTeX commands
    text = escape_latex(text)

    # Bold+italic: ***text*** -> \textbf{\textit{text}}
    text = re.sub(
        r'\*\*\*(.+?)\*\*\*',
        r'\\textbf{\\textit{\1}}',
        text
    )

    # Bold: **text** -> \textbf{text}
    text = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', text)

    # Italic: *text* -> \textit{text}
    text = re.sub(r'\*(.+?)\*', r'\\textit{\1}', text)

    return text


# ---------------------------------------------------------------------------
# Part divider data
# ---------------------------------------------------------------------------

PART_DATA = {
    "I": ("The Nature of Money",
          "What is money? Not what does it look like, or how is it printed, or who controls it --- but what is it, fundamentally? The five chapters in this part strip currency to its essence. Money is a search function optimiser: the technology that converts an unsolvable coordination problem into a trivial one. It exists in three states determined by inflation. It has two separable traits --- a protocol and a medium --- that evolve independently. Understanding these foundations is necessary before we can ask the question that motivates the entire book: at what rate should the protocol depreciate?"),
    "II": ("The Dimensions of Currency",
           "Every currency medium occupies a point in a ten-dimensional design space. This part maps that space, identifies the optimal state of each dimension, and explains why the long arc of monetary history bends toward media with zero intrinsic value and maximum network effects. The critical insight: stability --- the rate at which the protocol depreciates --- is not a property of the medium. It is the one dimension controlled entirely by the protocol. And it is the dimension that determines survival."),
    "III": ("When Protocols Die",
            "Currency protocols are mortal. The average lifespan is 27 years. Death comes overwhelmingly through hyperinflation --- the wasting state --- when trust collapses and the network abandons the protocol. But before hyperinflation kills a currency, credit crises often weaken it. This part examines both: the catastrophic failures that end protocols, and the credit cycles that stress-test them. Five hyperinflation case studies establish the pattern. Two new chapters on credit reveal how temporal bridging --- the ability to make forward claims on future network flow --- is both the economy's greatest accelerant and its greatest vulnerability."),
    "IV": ("The Goldilocks Rate",
           "Why 2\\%? Not 0\\%, which seems like true price stability. Not 4\\%, which gives more room for stimulus. Not any other number. This part derives the answer from first principles. The optimal inflation rate equals real productivity growth plus a small buffer: $\\pi^* = g + \\varepsilon$. For developed economies with $g$ of approximately 2\\%, this yields $\\pi^*$ of approximately 2--2.5\\%. The derivation uses the flow maximisation model, the agent-based simulation, and the asymmetric costs of deflation versus mild inflation. The number that a New Zealand finance minister plucked from the air in 1988 turns out to be the equilibrium that maximises currency network flow."),
    "V": ("Implications and Futures",
          "If 2\\% is an attractor, not a target, what does that mean for the future? This part examines Bitcoin (right diagnosis, wrong prescription), stablecoins (new media, old protocols), artificial intelligence (could raise $g$), demographic decline (could lower $g$), and CBDCs (medium upgrade, protocol unchanged). The concluding argument: the Goldilocks Rate is the wisdom of the crowd, crystallised into policy, discovered by accident, and validated by two millennia of monetary evolution."),
}


# ---------------------------------------------------------------------------
# Main conversion
# ---------------------------------------------------------------------------

class MarkdownToLatex:
    """Stateful converter from the Goldilocks manuscript MD to LaTeX body."""

    def __init__(self, lines: list[str], chapter_figures: dict[int, list[tuple[str, str]]]):
        self.lines = lines
        self.n = len(lines)
        self.pos = 0
        self.output: list[str] = []
        self.chapter_figures = chapter_figures
        self.current_chapter = 0
        self.first_section_done = False  # track if first section of chapter completed
        self.figures_inserted = False  # track if figures inserted for current chapter
        self.in_back_matter = False

    # -- helpers --

    def peek(self, offset: int = 0) -> str:
        idx = self.pos + offset
        if 0 <= idx < self.n:
            return self.lines[idx]
        return ""

    def advance(self, count: int = 1) -> None:
        self.pos += count

    def emit(self, text: str) -> None:
        self.output.append(text)

    def emit_blank(self) -> None:
        # Avoid double blank lines
        if self.output and self.output[-1].strip() == "":
            return
        self.output.append("")

    def current_line(self) -> str:
        return self.lines[self.pos] if self.pos < self.n else ""

    def skip_blank_lines(self) -> None:
        while self.pos < self.n and self.lines[self.pos].strip() == "":
            self.pos += 1

    # -- front matter skip --

    def skip_front_matter(self) -> None:
        """Skip everything up to the first # PART I."""
        while self.pos < self.n:
            line = self.current_line().strip()
            if line == "# PART I":
                return
            self.advance()

    # -- insert figure placeholders --

    def insert_figures_for_chapter(self) -> None:
        """Insert figure placeholders at the end of the first section of a chapter."""
        if self.figures_inserted or self.current_chapter == 0:
            return
        figs = self.chapter_figures.get(self.current_chapter, [])
        if not figs:
            self.figures_inserted = True
            return

        self.emit_blank()
        self.emit(f"% --- Figures for Chapter {self.current_chapter} ---")
        for stem, caption in figs:
            safe_caption = convert_inline(caption)
            label = stem.replace(" ", "_")
            self.emit(f"\\bookfigure{{{stem}}}{{{safe_caption}}}{{fig:{label}}}")
        self.emit(f"% --- End figures for Chapter {self.current_chapter} ---")
        self.emit_blank()
        self.figures_inserted = True

    # -- table conversion --

    def convert_pipe_table(self) -> None:
        """Convert a markdown pipe-delimited table to LaTeX tabular."""
        table_lines: list[str] = []
        while self.pos < self.n:
            line = self.current_line()
            if line.strip().startswith("|"):
                table_lines.append(line.strip())
                self.advance()
            else:
                break

        if len(table_lines) < 2:
            # Not really a table, just emit as text
            for tl in table_lines:
                self.emit(convert_inline(tl))
            return

        # Parse cells
        rows: list[list[str]] = []
        separator_idx = -1
        for i, tl in enumerate(table_lines):
            cells = [c.strip() for c in tl.split("|")]
            # Remove empty first/last from leading/trailing |
            if cells and cells[0] == "":
                cells = cells[1:]
            if cells and cells[-1] == "":
                cells = cells[:-1]
            # Check if separator row
            if all(re.match(r'^[-:]+$', c) for c in cells):
                separator_idx = i
                continue
            rows.append(cells)

        if not rows:
            return

        ncols = max(len(r) for r in rows)
        col_spec = "l" * ncols

        self.emit_blank()
        self.emit("\\begin{table}[htbp]")
        self.emit("\\centering")
        self.emit("\\small")
        self.emit(f"\\begin{{tabular}}{{{col_spec}}}")
        self.emit("\\toprule")

        for i, row in enumerate(rows):
            # Pad short rows
            while len(row) < ncols:
                row.append("")
            cells_tex = [convert_inline(c) for c in row]
            self.emit(" & ".join(cells_tex) + " \\\\")
            if i == 0:
                self.emit("\\midrule")

        self.emit("\\bottomrule")
        self.emit("\\end{tabular}")
        self.emit("\\end{table}")
        self.emit_blank()

    def convert_whitespace_table(self) -> None:
        """Convert whitespace-delimited table (with --- separator lines) to LaTeX."""
        # Collect lines between the separator lines
        table_lines: list[str] = []
        # First line should be the --- separator
        self.advance()  # skip opening ---

        while self.pos < self.n:
            line = self.current_line()
            stripped = line.strip()
            if stripped.startswith("---"):
                self.advance()  # skip closing ---
                break
            table_lines.append(line)
            self.advance()

        if not table_lines:
            return

        # These are typically multi-line cell tables; just emit as a simplified table
        self.emit_blank()
        self.emit("\\begin{table}[htbp]")
        self.emit("\\centering")
        self.emit("\\small")
        self.emit("\\begin{tabular}{llll}")
        self.emit("\\toprule")

        for tl in table_lines:
            if tl.strip() == "":
                continue
            self.emit(convert_inline(tl.strip()) + " \\\\")

        self.emit("\\bottomrule")
        self.emit("\\end{tabular}")
        self.emit("\\end{table}")
        self.emit_blank()

    # -- list conversion --

    def convert_list(self, ordered: bool = False) -> None:
        """Convert a bullet or numbered list to LaTeX."""
        env = "enumerate" if ordered else "itemize"
        pat = re.compile(r'^\d+\.\s+' if ordered else r'^-\s+')

        self.emit(f"\\begin{{{env}}}")
        while self.pos < self.n:
            line = self.current_line().strip()
            m = pat.match(line)
            if m:
                item_text = pat.sub("", line)
                self.emit(f"  \\item {convert_inline(item_text)}")
                self.advance()
            elif line == "":
                # Check if next non-blank line is still a list item
                self.skip_blank_lines()
                if self.pos < self.n:
                    next_line = self.current_line().strip()
                    if not pat.match(next_line):
                        break
                else:
                    break
            else:
                break
        self.emit(f"\\end{{{env}}}")
        self.emit_blank()

    # -- code block conversion --

    def convert_code_block(self) -> None:
        """Convert a fenced code block to equation or verbatim environment."""
        self.advance()  # skip opening ```
        code_lines: list[str] = []
        while self.pos < self.n:
            line = self.current_line()
            if line.strip().startswith("```"):
                self.advance()
                break
            code_lines.append(line)
            self.advance()

        content = "\n".join(code_lines).strip()

        # Check if it looks like an equation (contains =, +, -, *, /, or common math tokens)
        math_indicators = ['=', 'pi', 'epsilon', 'N(', 'N-1', 'M0', 'M2',
                           'RHC', 'F(', 'MAX[', 'S_', 'inverted']
        is_math = any(ind in content for ind in math_indicators)

        if is_math:
            self.emit_blank()
            self.emit("\\begin{equation}")
            # Simple math formatting
            formatted = content
            # Convert common tokens to LaTeX math
            formatted = formatted.replace("pi*", "\\pi^*")
            formatted = formatted.replace("pi", "\\pi")
            formatted = formatted.replace("epsilon", "\\varepsilon")
            formatted = formatted.replace("approximately", "\\approx")
            formatted = formatted.replace("~", "\\sim")
            self.emit(f"  {formatted}")
            self.emit("\\end{equation}")
            self.emit_blank()
        else:
            self.emit_blank()
            self.emit("\\begin{verbatim}")
            for cl in code_lines:
                self.emit(cl)
            self.emit("\\end{verbatim}")
            self.emit_blank()

    # -- back matter --

    def convert_back_matter(self) -> None:
        """Convert glossary, further reading, references, acknowledgments."""
        self.in_back_matter = True
        while self.pos < self.n:
            line = self.current_line().strip()

            if line == "# Glossary of Key Terms":
                self.advance()
                self.emit_blank()
                self.emit("\\backmatterGlossary")
                self.emit_blank()
                self.skip_blank_lines()
                # Convert glossary entries: **Term.** Definition
                while self.pos < self.n:
                    gline = self.current_line().strip()
                    if gline.startswith("# ") or gline.startswith("---"):
                        if gline == "---":
                            self.advance()
                            self.skip_blank_lines()
                            continue
                        break
                    if gline == "":
                        self.emit_blank()
                        self.advance()
                        continue
                    # Glossary entries: **Term.** Definition text
                    gm = re.match(r'^\*\*(.+?)\.\*\*\s*(.*)', gline)
                    if gm:
                        term = gm.group(1)
                        definition = gm.group(2)
                        self.emit(f"\\glossaryentry{{{escape_latex(term)}}}{{{convert_inline(definition)}}}")
                    else:
                        self.emit(convert_inline(gline))
                    self.advance()
                continue

            if line == "# Further Reading":
                self.advance()
                self.emit_blank()
                self.emit("\\backmatterFurtherReading")
                self.emit_blank()
                self.skip_blank_lines()
                while self.pos < self.n:
                    frline = self.current_line().strip()
                    if frline.startswith("# ") and not frline.startswith("### "):
                        break
                    if frline == "---":
                        self.advance()
                        self.skip_blank_lines()
                        continue
                    if frline == "":
                        self.emit_blank()
                        self.advance()
                        continue
                    if frline.startswith("### "):
                        part_title = frline[4:]
                        self.emit(f"\\subsection*{{{convert_inline(part_title)}}}")
                        self.advance()
                        continue
                    if frline.startswith("- "):
                        # Reading list items
                        self.emit(f"\\readingitem{{{convert_inline(frline[2:])}}}")
                        self.advance()
                        continue
                    self.emit(convert_inline(frline))
                    self.advance()
                continue

            if line == "# References":
                self.advance()
                self.emit_blank()
                self.emit("\\backmatterReferences")
                self.emit_blank()
                self.skip_blank_lines()
                while self.pos < self.n:
                    rline = self.current_line().strip()
                    if rline.startswith("# "):
                        break
                    if rline == "---":
                        self.emit_blank()
                        self.advance()
                        self.skip_blank_lines()
                        continue
                    if rline == "":
                        self.emit_blank()
                        self.advance()
                        continue
                    if rline.startswith("## "):
                        section_title = rline[3:]
                        self.emit(f"\\refsection{{{convert_inline(section_title)}}}")
                        self.advance()
                        continue
                    # Reference entries
                    self.emit(f"\\referenceitem{{{convert_inline(rline)}}}")
                    self.advance()
                continue

            if line == "# Acknowledgments":
                self.advance()
                self.emit_blank()
                self.emit("\\backmatterAcknowledgments")
                self.emit_blank()
                self.skip_blank_lines()
                while self.pos < self.n:
                    aline = self.current_line().strip()
                    if aline.startswith("# "):
                        break
                    if aline == "---":
                        self.advance()
                        self.skip_blank_lines()
                        continue
                    if aline == "":
                        self.emit_blank()
                        self.advance()
                        continue
                    self.emit(convert_inline(aline))
                    self.emit_blank()
                    self.advance()
                continue

            # Fallthrough: skip unknown top-level headers or stray content
            self.advance()

    # -- main body --

    def is_part_header(self, line: str) -> Optional[str]:
        """Check if line is a part header like '# PART I'. Return roman numeral or None."""
        m = re.match(r'^#\s+PART\s+(I{1,3}V?|IV|V)$', line.strip())
        if m:
            return m.group(1)
        return None

    def is_chapter_heading(self, line: str) -> Optional[tuple[int, str]]:
        """Check for **Chapter N: Title** pattern. Return (number, title) or None."""
        m = re.match(r'^\*\*Chapter\s+(\d+):\s*(.+?)\*\*$', line.strip())
        if m:
            return (int(m.group(1)), m.group(2))
        return None

    def is_section_heading(self, line: str) -> Optional[str]:
        """Check for **N.N Title** pattern (not sub-sub). Return title or None."""
        m = re.match(r'^\*\*(\d+\.\d+)\s+(.+?)\*\*$', line.strip())
        if m:
            return m.group(2)
        return None

    def is_subsub_heading(self, line: str) -> Optional[str]:
        """Check for **N.N.N Title** pattern. Return title or None."""
        m = re.match(r'^\*\*(\d+\.\d+\.\d+)\s+(.+?)\*\*$', line.strip())
        if m:
            return m.group(2)
        return None

    def is_subsection_h3(self, line: str) -> Optional[str]:
        """Check for ### Title pattern. Return title or None."""
        m = re.match(r'^###\s+(.+)$', line.strip())
        if m:
            return m.group(1)
        return None

    def is_chapter_intro(self, line: str) -> Optional[str]:
        """Check for *italic intro paragraph* pattern (whole line italic)."""
        stripped = line.strip()
        if (stripped.startswith("*") and not stripped.startswith("**")
                and stripped.endswith("*") and not stripped.endswith("**")
                and len(stripped) > 20):
            # Extract content without the asterisks
            return stripped[1:-1]
        return None

    def is_graphic_placeholder(self, line: str) -> bool:
        """Check for **[GRAPHIC ...** pattern."""
        return bool(re.match(r'^\*\*\[GRAPHIC', line.strip()))

    def convert_body(self) -> None:
        """Convert the main body content between front matter and back matter."""
        while self.pos < self.n:
            line = self.current_line()
            stripped = line.strip()

            # Back matter starts at glossary
            if stripped == "# Glossary of Key Terms":
                # Insert any remaining chapter figures
                if not self.figures_inserted and self.current_chapter > 0:
                    self.insert_figures_for_chapter()
                self.convert_back_matter()
                return

            # Empty line
            if stripped == "":
                self.emit_blank()
                self.advance()
                continue

            # Horizontal rule: standalone ---
            if stripped == "---":
                self.emit("% ---")
                self.advance()
                continue

            # Part header
            part_num = self.is_part_header(stripped)
            if part_num is not None:
                # Insert figures for previous chapter if not yet done
                if not self.figures_inserted and self.current_chapter > 0:
                    self.insert_figures_for_chapter()

                self.advance()
                self.skip_blank_lines()

                # Next line should be the part title (# TITLE)
                title_line = self.current_line().strip()
                part_title = ""
                if title_line.startswith("# "):
                    part_title = title_line[2:]
                    self.advance()

                # Skip --- and blank lines
                self.skip_blank_lines()
                while self.pos < self.n and self.current_line().strip() == "---":
                    self.advance()
                    self.skip_blank_lines()

                # Read the italic description paragraph
                description = ""
                if self.pos < self.n:
                    desc_line = self.current_line().strip()
                    if desc_line.startswith("*") and not desc_line.startswith("**"):
                        # May span multiple lines until closing *
                        desc_parts = []
                        while self.pos < self.n:
                            dl = self.current_line().strip()
                            if dl == "":
                                break
                            desc_parts.append(dl)
                            self.advance()
                        full_desc = " ".join(desc_parts)
                        if full_desc.startswith("*"):
                            full_desc = full_desc[1:]
                        if full_desc.endswith("*"):
                            full_desc = full_desc[:-1]
                        description = full_desc

                # Use pre-written description from PART_DATA if available
                if part_num in PART_DATA:
                    pt, desc = PART_DATA[part_num]
                    # Clean the description for LaTeX
                    desc_clean = desc.replace("\\'", "'")
                    self.emit_blank()
                    self.emit(f"\\partdivider{{{part_num}}}{{{pt}}}{{{desc_clean}}}")
                    self.emit_blank()
                else:
                    self.emit_blank()
                    self.emit(f"\\partdivider{{{part_num}}}{{{convert_inline(part_title)}}}{{{convert_inline(description)}}}")
                    self.emit_blank()

                # Skip any trailing --- or blank lines after part divider
                self.skip_blank_lines()
                while self.pos < self.n and self.current_line().strip() == "---":
                    self.advance()
                    self.skip_blank_lines()
                continue

            # Chapter heading
            ch = self.is_chapter_heading(stripped)
            if ch is not None:
                # Insert figures for previous chapter
                if not self.figures_inserted and self.current_chapter > 0:
                    self.insert_figures_for_chapter()

                ch_num, ch_title = ch
                self.current_chapter = ch_num
                self.first_section_done = False
                self.figures_inserted = False

                self.emit_blank()
                self.emit(f"\\chapter{{{convert_inline(ch_title)}}}")
                self.advance()
                self.skip_blank_lines()

                # Check for chapter intro (italic paragraph)
                if self.pos < self.n:
                    intro = self.is_chapter_intro(self.current_line())
                    if intro is not None:
                        self.emit(f"\\chapterintro{{{convert_inline(intro)}}}")
                        self.advance()
                        self.skip_blank_lines()
                continue

            # Subsubsection heading: **N.N.N Title**  (check before section)
            subsub = self.is_subsub_heading(stripped)
            if subsub is not None:
                self.emit_blank()
                self.emit(f"\\subsection{{{convert_inline(subsub)}}}")
                self.advance()
                continue

            # Section heading: **N.N Title**
            sec = self.is_section_heading(stripped)
            if sec is not None:
                # If first section is done and figures not inserted, insert them
                if self.first_section_done and not self.figures_inserted:
                    self.insert_figures_for_chapter()
                self.emit_blank()
                self.emit(f"\\section{{{convert_inline(sec)}}}")
                self.advance()
                self.first_section_done = True
                continue

            # Subsection heading: ### Title
            sub_h3 = self.is_subsection_h3(stripped)
            if sub_h3 is not None:
                self.emit_blank()
                self.emit(f"\\subsection{{{convert_inline(sub_h3)}}}")
                self.advance()
                continue

            # Graphic placeholder: **[GRAPHIC ...]**
            if self.is_graphic_placeholder(stripped):
                # Extract graphic name
                gm = re.match(r'^\*\*\[GRAPHIC\s+([^:\]]+)[:\]].*\*\*$', stripped)
                label = gm.group(1).strip() if gm else "UNKNOWN"
                self.emit(f"% GRAPHIC PLACEHOLDER: {label}")
                self.advance()
                # Skip the italic caption line that often follows
                self.skip_blank_lines()
                if self.pos < self.n:
                    next_stripped = self.current_line().strip()
                    if (next_stripped.startswith("*") and not next_stripped.startswith("**")
                            and next_stripped.endswith("*")):
                        cap_text = next_stripped[1:-1]
                        self.emit(f"% Caption: {cap_text}")
                        self.advance()
                continue

            # Code block
            if stripped.startswith("```"):
                self.convert_code_block()
                continue

            # Pipe-delimited table
            if stripped.startswith("|"):
                self.convert_pipe_table()
                continue

            # Whitespace-delimited table (starts with multi-dash separator)
            if re.match(r'^\s*-{5,}', stripped) and not stripped == "---":
                self.convert_whitespace_table()
                continue

            # Unordered list
            if stripped.startswith("- "):
                self.convert_list(ordered=False)
                continue

            # Ordered list
            if re.match(r'^\d+\.\s+', stripped):
                self.convert_list(ordered=True)
                continue

            # Table caption line (italic after table, starting with *Table)
            if stripped.startswith("*Table") and stripped.endswith("*"):
                cap = stripped[1:-1]
                self.emit(f"\\tablecaption{{{convert_inline(cap)}}}")
                self.advance()
                continue

            # Bold paragraph that doesn't match our structural patterns
            # These are typically inline emphasis paragraphs (e.g. **Condition 1:** ...)
            # Just convert as normal text
            self.emit(convert_inline(stripped))
            self.emit_blank()
            self.advance()

    def convert(self) -> str:
        """Run the full conversion pipeline."""
        # Header comment
        self.emit("% body.tex — Auto-generated from goldilocks_complete_v2.md")
        self.emit(f"% Generated by md_to_latex.py")
        self.emit("% Do not edit by hand; re-run the script instead.")
        self.emit("")

        # Skip front matter
        self.skip_front_matter()

        # Convert body
        self.convert_body()

        # Join output
        return "\n".join(self.output)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    print(f"Reading: {INPUT_MD}")
    md_text = INPUT_MD.read_text(encoding="utf-8")
    lines = md_text.split("\n")

    print(f"Loading figure metadata from: {GRAPHICS_DIR}")
    chapter_figures = load_figure_data()
    for ch in sorted(chapter_figures.keys()):
        figs = chapter_figures[ch]
        if figs:
            print(f"  Chapter {ch:2d}: {len(figs)} figures")

    converter = MarkdownToLatex(lines, chapter_figures)
    tex = converter.convert()

    OUTPUT_TEX.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_TEX.write_text(tex, encoding="utf-8")
    print(f"\nOutput written: {OUTPUT_TEX}")
    print(f"  Lines: {tex.count(chr(10)) + 1}")
    print(f"  Size:  {len(tex.encode('utf-8')):,} bytes")

    # Quick sanity checks
    assert "\\partdivider{" in tex, "Missing part dividers"
    assert "\\chapter{" in tex, "Missing chapter headings"
    assert "\\section{" in tex, "Missing section headings"
    assert "\\bookfigure{" in tex, "Missing figure placeholders"
    assert "\\backmatterGlossary" in tex, "Missing glossary"
    assert "\\backmatterReferences" in tex, "Missing references"
    print("\nSanity checks passed.")


if __name__ == "__main__":
    main()
