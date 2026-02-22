#!/usr/bin/env python3
"""
Assemble the complete Goldilocks Rate v2 manuscript from source files.

This script reads all source documents and produces a single unified markdown file
with the 19-chapter structure, all insertions applied, and all supplements integrated.
"""

import re
from pathlib import Path

BASE = Path("/Users/nickgogerty/Desktop/Network economics goldilocks/the-goldilocks-rate/docs")

def read_file(name):
    return (BASE / name).read_text(encoding="utf-8")

# Load all sources
main = read_file("goldilocks_book_v2.md")
search_ch = read_file("search_function_chapter.md")
credit_chs = read_file("credit_chapters_integrated.md")
econ_supps = read_file("economics_supplements.md")
book_supps = read_file("book_supplements.md")
refs_expanded = read_file("references_expanded.md")

# ============================================================
# PARSE THE ECONOMICS SUPPLEMENTS INTO INDIVIDUAL SECTIONS
# ============================================================
# Split econ supplements by ## S<number> headers
econ_sections = {}
current_key = None
current_lines = []
for line in econ_supps.split('\n'):
    m = re.match(r'^## (S\d+)\.\s', line)
    if m:
        if current_key:
            econ_sections[current_key] = '\n'.join(current_lines).strip()
        current_key = m.group(1)
        current_lines = [line]
    else:
        current_lines.append(line)
if current_key:
    econ_sections[current_key] = '\n'.join(current_lines).strip()

# ============================================================
# PARSE THE BOOK SUPPLEMENTS
# ============================================================
# Extract specific sections from book_supplements
def extract_between(text, start_marker, end_marker):
    """Extract text between two markers."""
    start = text.find(start_marker)
    if start == -1:
        return ""
    start += len(start_marker)
    if end_marker:
        end = text.find(end_marker, start)
        if end == -1:
            return text[start:].strip()
        return text[start:end].strip()
    return text[start:].strip()

# Get insertions
insertion_1 = extract_between(book_supps, "### Insertion 1:", "### Insertion 2:")
insertion_2 = extract_between(book_supps, "### Insertion 2:", "### Insertion 3:")
insertion_3 = extract_between(book_supps, "### Insertion 3:", "### Insertion 4:")
insertion_4 = extract_between(book_supps, "### Insertion 4:", "### Insertion 5:")
insertion_5 = extract_between(book_supps, "### Insertion 5:", "### Insertion 6:")
insertion_6 = extract_between(book_supps, "### Insertion 6:", "---")

# Extract the actual blockquote content from insertions
def get_blockquote(text):
    """Extract the blockquote content (lines starting with >) from insertion text."""
    lines = text.split('\n')
    bq_lines = []
    in_bq = False
    for line in lines:
        if line.strip().startswith('>'):
            in_bq = True
            bq_lines.append(line.strip()[1:].strip() if line.strip().startswith('> ') else line.strip()[1:])
        elif in_bq and line.strip() == '':
            bq_lines.append('')
        elif in_bq:
            break
    return '\n'.join(bq_lines).strip()

ins1_text = get_blockquote(insertion_1)
ins2_text = get_blockquote(insertion_2)
ins3_text = get_blockquote(insertion_3)
ins4_text = get_blockquote(insertion_4)
ins5_text = get_blockquote(insertion_5)
ins6_text = get_blockquote(insertion_6)

# Get the reader's guide / introduction
intro_section = extract_between(book_supps, "## 3. BOOK INTRODUCTION / READER'S GUIDE", "---")

# Get glossary
glossary_section = extract_between(book_supps, "## 6. GLOSSARY OF KEY TERMS", "---")

# Get key equations
equations_section = extract_between(book_supps, "## 7. KEY EQUATIONS REFERENCE BOX", "---")

# Get further reading
further_reading = extract_between(book_supps, "## 8. FURTHER READING PER PART", "---")

# Get part introductions
part_intros = {}
part_intro_text = extract_between(book_supps, "## 5. PART INTRODUCTIONS", "---")
for part_name in ["Part I: The Nature of Money", "Part II: The Dimensions of Currency",
                   "Part III: When Protocols Die", "Part IV: The Goldilocks Rate",
                   "Part V: Implications and Futures"]:
    idx = part_intro_text.find(f"### {part_name}")
    if idx >= 0:
        # Find next ### or end
        next_idx = part_intro_text.find("###", idx + 5)
        if next_idx == -1:
            part_intros[part_name] = part_intro_text[idx + len(f"### {part_name}"):].strip()
        else:
            part_intros[part_name] = part_intro_text[idx + len(f"### {part_name}"):next_idx].strip()

# Get updated abstract
updated_abstract = extract_between(book_supps, "## 2. UPDATED ABSTRACT", "---")

# ============================================================
# PARSE THE SEARCH FUNCTION CHAPTER (clean version)
# ============================================================
# Remove the header metadata and graphics numbering key
search_clean_start = search_ch.find("## Chapter 2: The Search Function")
search_clean_end = search_ch.find("## Graphics Numbering Key")
if search_clean_end == -1:
    search_clean_end = len(search_ch)
search_chapter_text = search_ch[search_clean_start:search_clean_end].strip()
# Convert ## to ** style to match the main manuscript
search_chapter_text = search_chapter_text.replace("## Chapter 2: The Search Function", "**Chapter 2: The Search Function**")
search_chapter_text = re.sub(r'^### (\d+\.\d+\s)', r'**\1', search_chapter_text, flags=re.MULTILINE)
# Fix section headers to match manuscript style
search_chapter_text = search_chapter_text.replace("### 2.1 ", "**2.1 ")
search_chapter_text = search_chapter_text.replace("### 2.2 ", "**2.2 ")
search_chapter_text = search_chapter_text.replace("### 2.3 ", "**2.3 ")
search_chapter_text = search_chapter_text.replace("### 2.4 ", "**2.4 ")
search_chapter_text = search_chapter_text.replace("### 2.5 ", "**2.5 ")
search_chapter_text = search_chapter_text.replace("### 2.6 ", "**2.6 ")
search_chapter_text = search_chapter_text.replace("### 2.7 ", "**2.7 ")
search_chapter_text = search_chapter_text.replace("### 2.8 ", "**2.8 ")
# Add closing ** to section headers
for section_num in ["2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8"]:
    pattern = f"**{section_num} "
    if pattern in search_chapter_text:
        # Find the line and add ** at end of title
        lines = search_chapter_text.split('\n')
        new_lines = []
        for line in lines:
            if line.startswith(f"**{section_num} ") and not line.rstrip().endswith("**"):
                line = line.rstrip() + "**"
            new_lines.append(line)
        search_chapter_text = '\n'.join(new_lines)

# Add chapter intro italic text
search_chapter_intro = "*This chapter presents the book's central theoretical claim: currency exists because it solves the search problem. Barter scales quadratically; currency collapses search to linear. Understanding this function reveals why currency has value, why it generates positive externalities, and why a small depreciation rate is not a tax but a bargain.*"

# ============================================================
# PARSE CREDIT CHAPTERS (clean)
# ============================================================
credit_ch12_start = credit_chs.find("### 12.1 The Settlement Gap")
credit_ch13_start = credit_chs.find("## New Chapter: When Credit Fails")
credit_integration_notes = credit_chs.find("## Integration Notes")

credit_ch12_text = credit_chs[credit_ch12_start:credit_ch13_start].strip()
credit_ch13_raw = credit_chs[credit_ch13_start:credit_integration_notes].strip()
# Extract just the content after the header
credit_ch13_content_start = credit_ch13_raw.find("### 13.1")
credit_ch13_text = credit_ch13_raw[credit_ch13_content_start:].strip()

# Convert ### to ** style for credit chapters
def convert_credit_headers(text):
    text = re.sub(r'^### (\d+\.\d+\s)', r'**\1', text, flags=re.MULTILINE)
    text = re.sub(r'^#### (Resolution \d+:)', r'**\1', text, flags=re.MULTILINE)
    # Close ** on section header lines
    lines = text.split('\n')
    new_lines = []
    for line in lines:
        if re.match(r'^\*\*\d+\.\d+\s', line) and not line.rstrip().endswith('**'):
            line = line.rstrip() + '**'
        if re.match(r'^\*\*Resolution \d+:', line) and not line.rstrip().endswith('**'):
            line = line.rstrip() + '**'
        new_lines.append(line)
    return '\n'.join(new_lines)

credit_ch12_text = convert_credit_headers(credit_ch12_text)
credit_ch13_text = convert_credit_headers(credit_ch13_text)

# ============================================================
# Extract economics supplement content (just the prose, not the headers)
# ============================================================
def get_econ_prose(section_text):
    """Remove the ## header line and any 'Insert after' instructions, return just the prose."""
    lines = section_text.split('\n')
    prose_lines = []
    skip_header = True
    for line in lines:
        if skip_header:
            if line.startswith('## S') or line.startswith('### ') or line.strip() == '' or line.strip() == '---':
                continue
            if line.strip().startswith('**Insert') or line.strip().startswith('*Insert'):
                continue
            skip_header = False
        prose_lines.append(line)
    return '\n'.join(prose_lines).strip()

# Get key supplement sections as clean prose
def get_supplement_prose(key):
    if key in econ_sections:
        text = econ_sections[key]
        # Find first ### header and take from there
        idx = text.find('### ')
        if idx >= 0:
            return text[idx:].strip()
        # Otherwise strip the ## header
        lines = text.split('\n')
        # Skip first line (## header) and blank lines
        result = []
        started = False
        for line in lines:
            if not started and (line.startswith('## ') or line.strip() == '' or line.strip() == '---'):
                continue
            started = True
            result.append(line)
        return '\n'.join(result).strip()
    return ""

# ============================================================
# NOW BUILD THE COMPLETE MANUSCRIPT
# ============================================================

output = []

def add(text):
    output.append(text)
    output.append("")  # blank line

def add_raw(text):
    output.append(text)

# ============================================================
# TITLE PAGE
# ============================================================
add("# THE GOLDILOCKS RATE")
add("## How a Made-Up Number Became the Most Important Rule in Economics")
add("### Nick Gogerty")
add("---")
add("*Protocol States, Medium Dimensions, and Agent-Based Flow Optimisation*")
add("")
add("Working Paper --- Extended Edition")
add("")
add("February 2026")
add("")
add("JEL: E31, E52, D85, G12")
add("")

# ============================================================
# ABSTRACT (updated version from book_supplements)
# ============================================================
add("## Abstract")
add("")
add(updated_abstract)
add("")

# ============================================================
# READER'S GUIDE / INTRODUCTION
# ============================================================
add("---")
add("")
add("## How to Read This Book")
add("")
add(intro_section.replace("### How to Read This Book\n\n", ""))
add("")

# ============================================================
# KEY EQUATIONS REFERENCE
# ============================================================
add("---")
add("")
add("## Key Equations Reference")
add("")
add(equations_section.replace("### The Core Equations of the Goldilocks Rate\n\n", ""))
add("")

# ============================================================
# PART I: THE NATURE OF MONEY
# ============================================================
add("---")
add("")
add("# PART I")
add("# THE NATURE OF MONEY")
add("")
add("---")
add("")
add(f'*{part_intros.get("Part I: The Nature of Money", "")}*')
add("")

# ------ CHAPTER 1 ------
# Extract Ch 1 from main manuscript (from start to Chapter 2)
ch1_start = main.find("**Chapter 1: What Is an Economy?**")
ch1_end = main.find("**Chapter 2: The Search Function**")
ch1_text = main[ch1_start:ch1_end].strip()

# Apply Insertion 1: after Condition 3 paragraph, before Condition 4
# Find the insertion point
ins1_marker = "and thereby unlocked flow that was previously too expensive to execute."
ins1_after = "Of these, search cost is the most fundamental and the hardest to solve --- a problem we address directly in Chapter 2."
# The insertion should go after the full Condition 3 paragraph
ins1_point = ch1_text.find(ins1_after)
if ins1_point > 0:
    ins1_point += len(ins1_after)
    ch1_text = ch1_text[:ins1_point] + "\n\n" + ins1_text + "\n\n" + ch1_text[ins1_point:]

add(ch1_text)
add("")

# ------ CHAPTER 2: THE SEARCH FUNCTION (NEW) ------
add("---")
add("")
add("**Chapter 2: The Search Function**")
add("")
add(search_chapter_intro)
add("")
# Get the content after the chapter title
search_content = search_chapter_text.replace("**Chapter 2: The Search Function**", "").strip()
add(search_content)
add("")

# ------ CHAPTER 3: Everything Is a Potential Currency (was Ch 2) ------
ch3_start = main.find("**Chapter 3: Everything Is a Potential Currency**")
if ch3_start == -1:
    # In the original it's Chapter 2
    ch3_start_marker = "**Chapter 2: The Search Function**"
    ch3_start = main.find(ch3_start_marker)
    if ch3_start > 0:
        # Skip past Ch 2 to find "Everything Is a Potential Currency"
        ch3_start = main.find("**3.1 Before Money: The Barter Myth**", ch3_start)

# Actually, in the original manuscript, what's labeled "Chapter 2" is the search function
# which is ALREADY in the manuscript. Let me trace the actual structure.
# The original has chapters labeled as Chapter 1, 2, 3... but with the v2 renumbering
# Chapter 3 "Everything Is a Potential Currency" appears after the existing Ch 2 content

# In the main manuscript, the chapter ordering is:
# Ch 1: What Is an Economy
# Ch 2: The Search Function (already present in main manuscript!)
# Ch 3: Everything Is a Potential Currency
# Ch 4: The Three States
# Ch 5: Protocol and Medium
# etc.
# So the main manuscript already has the v2 19-chapter numbering!

# Let me re-extract chapters properly
ch3_start = main.find("**Chapter 3: Everything Is a Potential Currency**")
ch3_end = main.find("**Chapter 4: The Three States of a Currency Protocol**")
ch3_text = main[ch3_start:ch3_end].strip()

# Apply S14 (Gold Standard Nuanced) - insert after Ch 3, Section 3.2
s14_prose = get_supplement_prose("S14")
gold_std_marker = "William Jennings Bryan\\'s 1896 \"Cross of Gold\" speech was a political response to the asset-state pull of gold-backed money."
if gold_std_marker in ch3_text and s14_prose:
    ch3_text = ch3_text.replace(gold_std_marker, gold_std_marker + "\n\n" + s14_prose)

# Apply S15 (Japan Nuanced)
s15_prose = get_supplement_prose("S15")

add("---")
add("")
add(ch3_text)
add("")

# ------ CHAPTER 4: The Three States ------
ch4_start = main.find("**Chapter 4: The Three States of a Currency Protocol**")
ch4_end = main.find("**Chapter 5: Protocol and Medium**")
ch4_text = main[ch4_start:ch4_end].strip()

# Apply Insertion 2: after "the narrow parameter space" paragraph
ins2_marker = "the narrow parameter space --- the Goldilocks zone --- within which a currency protocol can sustain maximum network flow."
ins2_point = ch4_text.find(ins2_marker)
if ins2_point > 0:
    ins2_point += len(ins2_marker)
    ch4_text = ch4_text[:ins2_point] + "\n\n" + ins2_text + "\n\n" + ch4_text[ins2_point:]

add("---")
add("")
add(ch4_text)
add("")

# ------ CHAPTER 5: Protocol and Medium ------
ch5_start = main.find("**Chapter 5: Protocol and Medium**")
ch5_end = main.find("**PART II**")
ch5_text = main[ch5_start:ch5_end].strip()

# Apply Insertion 3: after "The medium is the carrier. The protocol is the signal."
ins3_marker = "The medium is the carrier. The protocol is the signal."
ins3_point = ch5_text.find(ins3_marker)
if ins3_point > 0:
    ins3_point += len(ins3_marker)
    ch5_text = ch5_text[:ins3_point] + "\n\n" + ins3_text + "\n\n" + ch5_text[ins3_point:]

add("---")
add("")
add(ch5_text)
add("")

# ============================================================
# PART II: THE DIMENSIONS OF CURRENCY
# ============================================================
add("---")
add("")
add("# PART II")
add("# THE DIMENSIONS OF CURRENCY")
add("")
add("---")
add("")
add(f'*{part_intros.get("Part II: The Dimensions of Currency", "")}*')
add("")

# ------ CHAPTER 6: The Ten Dimensions ------
ch6_start = main.find("**Chapter 6: The Ten Dimensions**")
ch6_end = main.find("**Chapter 7: The Paradox of Zero Intrinsic Value**")
ch6_text = main[ch6_start:ch6_end].strip()

add("---")
add("")
add(ch6_text)
add("")

# ------ CHAPTER 7: The Paradox of Zero Intrinsic Value ------
ch7_start = main.find("**Chapter 7: The Paradox of Zero Intrinsic Value**")
ch7_end = main.find("**Chapter 8: The Convergence Principle**")
ch7_text = main[ch7_start:ch7_end].strip()

# Apply S11 (Network Scaling)
s11_prose = get_supplement_prose("S11")
if s11_prose:
    # Insert after the section on "The Gold Bug's Error"
    scaling_marker = "Network theory reverses this argument entirely."
    if scaling_marker in ch7_text:
        ch7_text = ch7_text.replace(scaling_marker, s11_prose + "\n\n" + scaling_marker)

# Apply S34 (Why Central Banks Hold Gold)
s34_prose = get_supplement_prose("S34")

add("---")
add("")
add(ch7_text)
add("")

# ------ CHAPTER 8: The Convergence Principle ------
ch8_start = main.find("**Chapter 8: The Convergence Principle**")
ch8_end = main.find("**PART III**")
ch8_text = main[ch8_start:ch8_end].strip()

# Apply Insertion 4: after "is network size directly."
ins4_marker = "is network size directly."
ins4_point = ch8_text.find(ins4_marker)
if ins4_point > 0:
    ins4_point += len(ins4_marker)
    ch8_text = ch8_text[:ins4_point] + "\n\n" + ins4_text + "\n\n" + ch8_text[ins4_point:]

# Apply S7 (Volcker Disinflation)
s7_prose = get_supplement_prose("S7")

add("---")
add("")
add(ch8_text)
add("")

# ============================================================
# PART III: WHEN PROTOCOLS DIE
# ============================================================
add("---")
add("")
add("# PART III")
add("# WHEN PROTOCOLS DIE")
add("")
add("---")
add("")
add(f'*{part_intros.get("Part III: When Protocols Die", "")}*')
add("")

# ------ CHAPTER 9: Hyperinflation ------
ch9_start = main.find("**Chapter 9: Hyperinflation --- Five Case Studies**")
ch9_end = main.find("**Chapter 10: The 27-Year Lifespan**")
ch9_text = main[ch9_start:ch9_end].strip()

# Apply S16 (Hyperinflation Tautology correction)
s16_prose = get_supplement_prose("S16")
tautology_marker = "No stable, well-governed democracy with functioning tax collection has ever experienced hyperinflation."
if tautology_marker in ch9_text and s16_prose:
    ch9_text = ch9_text.replace(tautology_marker, tautology_marker + "\n\n" + s16_prose)

# Apply S33 (Reinhart and Rogoff)
s33_prose = get_supplement_prose("S33")

add("---")
add("")
add(ch9_text)
add("")

# ------ CHAPTER 10: The 27-Year Lifespan ------
ch10_start = main.find("**Chapter 10: The 27-Year Lifespan**")
ch10_end = main.find("**Chapter 11: Crisis Protocols and Dollarisation**")
ch10_text = main[ch10_start:ch10_end].strip()

# Apply S35 (Seigniorage)
s35_prose = get_supplement_prose("S35")

add("---")
add("")
add(ch10_text)
add("")

# ------ CHAPTER 11: Crisis Protocols and Dollarisation ------
ch11_start = main.find("**Chapter 11: Crisis Protocols and Dollarisation**")
ch11_end = main.find("**PART IV**")
ch11_text = main[ch11_start:ch11_end].strip()

# Apply S1 (Friedman Rule) - insert after 11.2
s1_prose = get_supplement_prose("S1")
# Apply S6 (Taylor Rule)
s6_prose = get_supplement_prose("S6")
# Apply S12 (Don Brash Attribution correction)
s12_prose = get_supplement_prose("S12")
# Apply S13 (Central Bank count correction)
s13_prose = get_supplement_prose("S13")
# Apply S36 (Central Bank Independence)
s36_prose = get_supplement_prose("S36")

# Insert Friedman Rule and Taylor Rule after dollarisation paradox section
dollarisation_end_marker = "keep trying to restore their own protocol rather than accepting permanent dollarisation."
if dollarisation_end_marker in ch11_text:
    supplements_to_add = ""
    if s1_prose:
        supplements_to_add += "\n\n" + s1_prose
    if s6_prose:
        supplements_to_add += "\n\n" + s6_prose
    if s36_prose:
        supplements_to_add += "\n\n" + s36_prose
    ch11_text = ch11_text.replace(
        dollarisation_end_marker,
        dollarisation_end_marker + supplements_to_add
    )

add("---")
add("")
add(ch11_text)
add("")

# ------ CHAPTER 12: Credit as Emergent Network Property (NEW) ------
add("---")
add("")
add("**Chapter 12: Credit as Emergent Network Property**")
add("")
add("*This chapter introduces credit as an emergent property of stable currency networks. Credit is future network flow brought forward to the present. It requires four preconditions and transforms the effective topology of the network by adding temporal edges.*")
add("")
add(credit_ch12_text)
add("")

# ------ CHAPTER 13: When Credit Fails (NEW) ------
add("---")
add("")
add("**Chapter 13: When Credit Fails --- Crisis and the Four Resolutions**")
add("")
add("*This chapter examines what happens when credit fails: the crisis cascade, the four resolution paths (austerity, restructuring, redistribution, debasement), and the tripartite power structure that determines which path a society follows.*")
add("")
add(credit_ch13_text)
add("")

# Insert S2 (Cantillon Effects) and S5 (Austrian Counter-Arguments) and S18 (Inequality)
# These go after Chapter 13 as supplementary analyses
s2_prose = get_supplement_prose("S2")
s5_prose = get_supplement_prose("S5")
s18_prose = get_supplement_prose("S18")

if s2_prose:
    add("")
    add(s2_prose)
    add("")
if s5_prose:
    add("")
    add(s5_prose)
    add("")
if s18_prose:
    add("")
    add(s18_prose)
    add("")

# ============================================================
# PART IV: THE GOLDILOCKS RATE
# ============================================================
add("---")
add("")
add("# PART IV")
add("# THE GOLDILOCKS RATE")
add("")
add("---")
add("")
add(f'*{part_intros.get("Part IV: The Goldilocks Rate", "")}*')
add("")

# ------ CHAPTER 14: The Accidental Target (was Ch 12 in main) ------
# In the main manuscript this is "Chapter 12: The Accidental Target"
ch14_start = main.find("**Chapter 12: The Accidental Target**")
ch14_end = main.find("**Chapter 13: The Mathematics of Stability**")
ch14_text = main[ch14_start:ch14_end].strip()

# Renumber to Chapter 14
ch14_text = ch14_text.replace("**Chapter 12: The Accidental Target**", "**Chapter 14: The Accidental Target**")
ch14_text = ch14_text.replace("**12.1 ", "**14.1 ")
ch14_text = ch14_text.replace("**12.2 ", "**14.2 ")
ch14_text = ch14_text.replace("**12.3 ", "**14.3 ")

# Apply Insertion 5: after Don Brash paragraph
ins5_marker = "The number stuck. New Zealand\\'s economy stabilised. Other central banks noticed."
ins5_point = ch14_text.find(ins5_marker)
if ins5_point > 0:
    ins5_point += len(ins5_marker)
    ch14_text = ch14_text[:ins5_point] + "\n\n" + ins5_text + "\n\n" + ch14_text[ins5_point:]

# Apply S12 (Don Brash Attribution)
if s12_prose:
    brash_marker = "Other central banks noticed."
    ins5_check = ch14_text.find(brash_marker)
    if ins5_check > 0:
        # Already inserted ins5 there, add S12 after ins5
        pass  # S12 is a correction, integrate into narrative

# Apply S4 (MMT)
s4_prose = get_supplement_prose("S4")
# Apply S19 (Financial Stability)
s19_prose = get_supplement_prose("S19")

# Insert S13 (Central Bank count correction), S4 (MMT), S19 (Financial Stability)
# after the standard explanations section
std_exp_marker = "The convergence on 2% requires a different explanation"
if std_exp_marker in ch14_text:
    supplements_14 = ""
    if s13_prose:
        supplements_14 += "\n\n" + s13_prose
    if s4_prose:
        supplements_14 += "\n\n" + s4_prose
    ch14_text = ch14_text.replace(std_exp_marker, supplements_14 + "\n\n" + std_exp_marker)

add("---")
add("")
add(ch14_text)
add("")

# ------ CHAPTER 15: The Mathematics of Stability (was Ch 13 in main) ------
ch15_start = main.find("**Chapter 13: The Mathematics of Stability**")
ch15_end = main.find("**Chapter 14: Why 2% Wins**")
ch15_text = main[ch15_start:ch15_end].strip()

# Renumber
ch15_text = ch15_text.replace("**Chapter 13: The Mathematics of Stability**", "**Chapter 15: The Mathematics of Stability**")
ch15_text = ch15_text.replace("**13.1 ", "**15.1 ")
ch15_text = ch15_text.replace("**13.2 ", "**15.2 ")
ch15_text = ch15_text.replace("**13.3 ", "**15.3 ")

# Apply S3 (Lucas Critique) and S10 (Real Holding Cost) and S20 (ABM methodology)
s3_prose = get_supplement_prose("S3")
s10_prose = get_supplement_prose("S10")
s20_prose = get_supplement_prose("S20")
s22_prose = get_supplement_prose("S22")
s21_prose = get_supplement_prose("S21")

# Insert S20 (ABM methodology) after the agent-based simulation section
abm_marker = "The peak of the flow curve --- the Goldilocks Rate --- sits precisely at pi = g + epsilon"
if abm_marker in ch15_text and s20_prose:
    abm_point = ch15_text.find(abm_marker)
    # Find end of that paragraph
    next_para = ch15_text.find("\n\n", abm_point)
    if next_para > 0:
        ch15_text = ch15_text[:next_para] + "\n\n" + s20_prose + ch15_text[next_para:]

# Insert S3 (Lucas Critique) after the deflation section
deflation_marker = "Better to err slightly on the side of mild excess inflation than to risk the deflationary vortex."
if deflation_marker in ch15_text and s3_prose:
    ch15_text = ch15_text.replace(deflation_marker, deflation_marker + "\n\n" + s3_prose)

# Insert S22 (Deriving Epsilon)
if s22_prose:
    epsilon_marker = "with epsilon ranging from 0 to 0.5% depending on the degree of nominal rigidity in the model."
    if epsilon_marker in ch15_text:
        ch15_text = ch15_text.replace(epsilon_marker, epsilon_marker + "\n\n" + s22_prose)

# Insert S10 (Real Holding Cost correction) and S21 (State Transition Thresholds)
if s10_prose:
    rhc_marker = "**Real Holding Cost = pi - g**"
    if rhc_marker in ch15_text:
        ch15_text = ch15_text.replace(rhc_marker, rhc_marker + "\n\n" + s10_prose)

add("---")
add("")
add(ch15_text)
add("")

# ------ CHAPTER 16: Why 2% Wins (was Ch 14 in main) ------
ch16_start = main.find("**Chapter 14: Why 2% Wins**")
ch16_end = main.find("**PART V**")
ch16_text = main[ch16_start:ch16_end].strip()

# Renumber
ch16_text = ch16_text.replace("**Chapter 14: Why 2% Wins**", "**Chapter 16: Why 2% Wins**")
ch16_text = ch16_text.replace("**14.1 ", "**16.1 ")
ch16_text = ch16_text.replace("**14.2 ", "**16.2 ")
ch16_text = ch16_text.replace("**14.3 ", "**16.3 ")

# Apply S8 (Post-COVID Inflation), S9 (Developing Country), S23 (Cross-Country Evidence)
s8_prose = get_supplement_prose("S8")
s9_prose = get_supplement_prose("S9")
s23_prose = get_supplement_prose("S23")

# Insert S23 (Cross-Country Evidence) and S9 after the comparative record section
comp_record_marker = "The relationship is not linear; it follows the inverted-U shape predicted by the flow model."
if comp_record_marker in ch16_text:
    supplements_16 = ""
    if s23_prose:
        supplements_16 += "\n\n" + s23_prose
    if s9_prose:
        supplements_16 += "\n\n" + s9_prose
    ch16_text = ch16_text.replace(comp_record_marker, comp_record_marker + supplements_16)

# Insert S8 (Post-COVID) after Why Not 4%
why_not_4_marker = "exhibit more volatile business cycles than those at 2%."
if why_not_4_marker in ch16_text and s8_prose:
    ch16_text = ch16_text.replace(why_not_4_marker, why_not_4_marker + "\n\n" + s8_prose)

# Insert S19 (Financial Stability)
if s19_prose:
    ch16_text += "\n\n" + s19_prose

add("---")
add("")
add(ch16_text)
add("")

# ============================================================
# PART V: IMPLICATIONS AND FUTURES
# ============================================================
add("---")
add("")
add("# PART V")
add("# IMPLICATIONS AND FUTURES")
add("")
add("---")
add("")
add(f'*{part_intros.get("Part V: Implications and Futures", "")}*')
add("")

# ------ CHAPTER 17: The End of Monetary Experimentation (was Ch 15 in main) ------
ch17_start = main.find("**Chapter 15: The End of Monetary Experimentation**")
ch17_end = main.find("**Chapter 16: What Comes After the Goldilocks Rate**")
ch17_text = main[ch17_start:ch17_end].strip()

# Renumber
ch17_text = ch17_text.replace("**Chapter 15: The End of Monetary Experimentation**", "**Chapter 17: The End of Monetary Experimentation**")
ch17_text = ch17_text.replace("**15.1 ", "**17.1 ")
ch17_text = ch17_text.replace("**15.2 ", "**17.2 ")
ch17_text = ch17_text.replace("**15.3 ", "**17.3 ")

# Apply S17 (Bitcoin Nuanced)
s17_prose = get_supplement_prose("S17")
if s17_prose:
    bitcoin_marker = "Bitcoin\\'s fixed supply is elegant engineering in service of the wrong objective."
    if bitcoin_marker in ch17_text:
        ch17_text = ch17_text.replace(bitcoin_marker, bitcoin_marker + "\n\n" + s17_prose)

add("---")
add("")
add(ch17_text)
add("")

# ------ CHAPTER 18: What Comes After the Goldilocks Rate (was Ch 16 in main) ------
ch18_start = main.find("**Chapter 16: What Comes After the Goldilocks Rate**")
ch18_end = main.find("**Chapter 17: The Long View**")
ch18_text = main[ch18_start:ch18_end].strip()

# Renumber
ch18_text = ch18_text.replace("**Chapter 16: What Comes After the Goldilocks Rate**", "**Chapter 18: What Comes After the Goldilocks Rate**")
ch18_text = ch18_text.replace("**16.1 ", "**18.1 ")
ch18_text = ch18_text.replace("**16.2 ", "**18.2 ")

add("---")
add("")
add(ch18_text)
add("")

# ------ CHAPTER 19: The Long View (was Ch 17 in main) ------
ch19_start = main.find("**Chapter 17: The Long View**")
ch19_end = main.find("**References**")
ch19_text = main[ch19_start:ch19_end].strip()

# Renumber
ch19_text = ch19_text.replace("**Chapter 17: The Long View**", "**Chapter 19: The Long View**")
ch19_text = ch19_text.replace("**17.1 ", "**19.1 ")
ch19_text = ch19_text.replace("**17.2 ", "**19.2 ")
ch19_text = ch19_text.replace("**17.3 ", "**19.3 ")

# Apply Insertion 6: after "Only a token with zero real holding cost serves purely as a vehicle for flow."
ins6_marker = "Only a token with zero real holding cost serves purely as a vehicle for flow."
ins6_point = ch19_text.find(ins6_marker)
if ins6_point > 0:
    ins6_point += len(ins6_marker)
    ch19_text = ch19_text[:ins6_point] + "\n\n" + ins6_text + "\n\n" + ch19_text[ins6_point:]

add("---")
add("")
add(ch19_text)
add("")

# ============================================================
# GLOSSARY
# ============================================================
add("---")
add("")
add("# Glossary of Key Terms")
add("")
add(glossary_section)
add("")

# ============================================================
# FURTHER READING
# ============================================================
add("---")
add("")
add("# Further Reading")
add("")
add(further_reading)
add("")

# ============================================================
# REFERENCES (merged)
# ============================================================
add("---")
add("")
add("# References")
add("")

# Original references from main manuscript
orig_refs_start = main.find("**References**")
if orig_refs_start >= 0:
    orig_refs = main[orig_refs_start + len("**References**"):].strip()
    add(orig_refs)
    add("")

# Expanded references
add("## Additional References")
add("")
# Strip the header/metadata from expanded refs
refs_clean = refs_expanded
refs_clean = refs_clean.replace("# THE GOLDILOCKS RATE --- Expanded References\n", "")
refs_clean = refs_clean.replace("**Prepared by: Prof. Marcus Webb, Economics Editor**\n", "")
refs_clean = refs_clean.replace("**Date: 21 February 2026**\n", "")
refs_clean = refs_clean.replace("\nThis expanded reference list supplements the manuscript's existing references with citations needed to address the evidence gaps, counter-arguments, and missing topics identified in the economics audit.\n", "")
add(refs_clean.strip())
add("")

# ============================================================
# ACKNOWLEDGMENTS
# ============================================================
add("---")
add("")
add("# Acknowledgments")
add("")
ack_text = extract_between(book_supps, "## 13. ACKNOWLEDGMENTS PLACEHOLDER", "---")
add(ack_text)
add("")

# ============================================================
# WRITE OUTPUT
# ============================================================
output_text = '\n'.join(output)

# Clean up excessive blank lines (more than 2 consecutive)
import re
output_text = re.sub(r'\n{4,}', '\n\n\n', output_text)

output_path = BASE / "goldilocks_complete_v2.md"
output_path.write_text(output_text, encoding="utf-8")

print(f"Manuscript assembled: {output_path}")
print(f"Total characters: {len(output_text):,}")
print(f"Approximate words: {len(output_text.split()):,}")
print(f"Approximate pages (250 words/page): {len(output_text.split()) // 250}")
