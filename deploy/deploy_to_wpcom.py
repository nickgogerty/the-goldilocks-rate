#!/usr/bin/env python3
"""
Deploy The Goldilocks Rate to WordPress.com
============================================

Uses the WordPress.com REST API to push all content, categories,
and media to thegoldilocksrate.wordpress.com.

Setup:
  1. Go to https://developer.wordpress.com/apps/
  2. Create a new application (or use an existing one)
  3. Get your OAuth2 bearer token
  4. Set it: export WPCOM_TOKEN="your_token_here"

  OR use Application Password:
  1. Go to WordPress.com → Security → Application Passwords
  2. Create one, set: export WPCOM_TOKEN="your_app_password"

Usage:
  python3 deploy_to_wpcom.py
"""

import os
import sys
import json
import time
import subprocess
import re
from pathlib import Path
from urllib.parse import quote

# Ensure requests is available
subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'requests', '--break-system-packages', '-q'])
import requests

# ─── CONFIG ────────────────────────────────────────────────
SITE = "thegoldilocksrate.wordpress.com"
API_BASE = f"https://public-api.wordpress.com/rest/v1.1/sites/{SITE}"
WP_V2_BASE = f"https://public-api.wordpress.com/wp/v2/sites/{SITE}"

GRAPHICS_DIR = Path("/sessions/inspiring-quirky-dirac/mnt/Network economics goldilocks/assets/graphics")
COVER_PATH = Path("/sessions/inspiring-quirky-dirac/theme/goldilocks-rate/assets/img/book-cover.png")

TOKEN = os.environ.get("WPCOM_TOKEN", "")

# ─── CONTENT DATA ──────────────────────────────────────────

PARTS = [
    {"name": "Part I — The Nature of Money", "slug": "part-i",
     "description": "What economies are, why everything is a potential currency, the three states of a currency protocol, and the separability of protocol from medium."},
    {"name": "Part II — The Dimensions of Currency", "slug": "part-ii",
     "description": "Ten dimensions that determine fitness, why zero intrinsic value is a feature not a flaw, and the electronic optimum."},
    {"name": "Part III — When Protocols Die", "slug": "part-iii",
     "description": "Winner-take-most dynamics, hyperinflation case studies, the 27-year lifespan, and the dollarisation paradox."},
    {"name": "Part IV — The Goldilocks Rate", "slug": "part-iv",
     "description": "How a TV interview became global policy, the mathematics of stability, and why 2% wins."},
    {"name": "Part V — Implications and Futures", "slug": "part-v",
     "description": "The end of monetary experimentation, stablecoin growth, CBDCs, and three scenarios for what comes after."},
]

# Chapter → Part mapping
CHAPTER_PARTS = {
    1: "part-i", 2: "part-i",
    3: "part-ii", 4: "part-ii", 5: "part-ii", 6: "part-ii",
    7: "part-iii", 8: "part-iii", 9: "part-iii", 10: "part-iii",
    11: "part-iv", 12: "part-iv", 13: "part-iv",
    14: "part-v", 15: "part-v",
}

# Graphics to chapter mapping
CHAPTER_GRAPHICS = {
    1:  ["01_atomic_transaction.html", "02_transaction_to_flow.html", "03_gdp_understates_flow.html",
         "04_velocity_of_money.html", "05_four_conditions.html", "06_coerced_flow_spectrum.html"],
    2:  ["07_debt_not_barter.html", "08_currency_timeline.html", "09_cowrie_network.html",
         "10_debasement_cycle.html", "11_electronic_optimum.html"],
    3:  ["12_three_states.html", "13_gold_standard_deflation.html", "14_japan_lost_decades.html",
         "15_bitcoin_asset_state.html", "16_state_transition_map.html"],
    4:  ["17_protocol_vs_medium.html", "18_same_medium_diff_protocols.html", "19_british_pound_timeline.html",
         "20_media_scorecard.html", "21_constraint_chain.html"],
    5:  ["22_ten_dimensions.html", "23_full_heatmap.html", "24_fitness_over_time.html",
         "25_electronic_optimum_radar.html"],
    6:  ["26_inverse_law.html", "27_greshams_law.html", "28_dollar_paradox.html"],
    7:  ["29_winner_take_most.html", "30_value_per_node.html", "31_network_flywheel.html"],
    8:  ["32_five_step_pattern.html", "33_weimar.html", "34_zimbabwe.html",
         "35_venezuela.html", "36_hungary.html", "37_five_cases_table.html"],
    9:  ["38_lifespan_histogram.html", "39_how_protocols_die.html", "40_survival_curve.html",
         "41_survivors.html"],
    10: ["42_three_paths.html", "43_dollarised_world.html", "44_dollarisation_paradox.html"],
    11: ["45_how_2pct_global.html", "46_global_targets.html", "47_three_arguments.html",
         "48_network_equation.html"],
    12: ["49_flow_curve.html", "50_agent_simulation.html", "51_asymmetry.html",
         "52_deflationary_spiral.html"],
    13: ["53_regimes_vs_growth.html", "54_holding_cost.html", "55_goldilocks_zone.html"],
    14: ["56_grand_timeline.html", "57_fixed_vs_adaptive.html", "58_stablecoin_growth.html"],
    15: ["59_three_scenarios.html", "60_cbdc_status.html"],
}


def headers():
    return {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
    }


def headers_multipart():
    return {
        "Authorization": f"Bearer {TOKEN}",
    }


# ─── API HELPERS ───────────────────────────────────────────

def api_get(endpoint):
    r = requests.get(f"{API_BASE}{endpoint}", headers=headers())
    r.raise_for_status()
    return r.json()


def api_post(endpoint, data):
    r = requests.post(f"{API_BASE}{endpoint}", headers=headers(), json=data)
    if r.status_code >= 400:
        print(f"  ERROR {r.status_code}: {r.text[:200]}")
    r.raise_for_status()
    return r.json()


def wp_v2_get(endpoint, params=None):
    r = requests.get(f"{WP_V2_BASE}{endpoint}", headers=headers(), params=params)
    r.raise_for_status()
    return r.json()


def wp_v2_post(endpoint, data):
    r = requests.post(f"{WP_V2_BASE}{endpoint}", headers=headers(), json=data)
    if r.status_code >= 400:
        print(f"  ERROR {r.status_code}: {r.text[:200]}")
    r.raise_for_status()
    return r.json()


# ─── STEP 1: Create Categories (Parts) ────────────────────

def create_categories():
    """Create categories for each book part."""
    print("\n═══ Step 1: Creating Categories (Book Parts) ═══")
    cat_ids = {}

    # Check existing
    existing = wp_v2_get("/categories", {"per_page": 100})
    existing_map = {c["slug"]: c["id"] for c in existing}

    for part in PARTS:
        if part["slug"] in existing_map:
            cat_ids[part["slug"]] = existing_map[part["slug"]]
            print(f"  ✓ {part['name']} (exists, ID: {cat_ids[part['slug']]})")
        else:
            result = wp_v2_post("/categories", {
                "name": part["name"],
                "slug": part["slug"],
                "description": part["description"],
            })
            cat_ids[part["slug"]] = result["id"]
            print(f"  + {part['name']} (created, ID: {result['id']})")

    return cat_ids


# ─── STEP 2: Upload Media ─────────────────────────────────

def upload_media(filepath, title=""):
    """Upload a file to the WordPress.com media library."""
    if not filepath.exists():
        print(f"  SKIP: {filepath} not found")
        return None

    with open(filepath, "rb") as f:
        files = {"media[]": (filepath.name, f, "image/png" if filepath.suffix == ".png" else "text/html")}
        data = {}
        if title:
            data["attrs[0][title]"] = title

        r = requests.post(
            f"{API_BASE}/media/new",
            headers=headers_multipart(),
            files=files,
            data=data,
        )
        if r.status_code >= 400:
            print(f"  ERROR uploading {filepath.name}: {r.status_code} {r.text[:200]}")
            return None

        result = r.json()
        if "media" in result and len(result["media"]) > 0:
            media = result["media"][0]
            return {"id": media["ID"], "url": media["URL"]}
    return None


def upload_cover():
    """Upload book cover image."""
    print("\n═══ Step 2a: Uploading Book Cover ═══")
    result = upload_media(COVER_PATH, "The Goldilocks Rate — Book Cover")
    if result:
        print(f"  ✓ Cover uploaded: ID {result['id']}, URL: {result['url']}")
    return result


def upload_graphics():
    """Upload all HTML graphics as media (for linking)."""
    print("\n═══ Step 2b: Uploading Graphics ═══")
    media_map = {}

    graphics_files = sorted(GRAPHICS_DIR.glob("*.html"))
    total = len(graphics_files)

    for i, gf in enumerate(graphics_files):
        print(f"  [{i+1}/{total}] {gf.name}...", end=" ")
        result = upload_media(gf, f"Graphic: {gf.stem}")
        if result:
            media_map[gf.name] = result
            print(f"✓ ID {result['id']}")
        else:
            print("✗ Failed")

        # Rate limiting
        if (i + 1) % 5 == 0:
            time.sleep(1)

    return media_map


# ─── STEP 3: Create Chapter Posts ──────────────────────────

def get_chapter_content(num):
    """Read chapter content from the PHP source (already extracted as HTML)."""
    # Content is stored in the chapters dict below
    return CHAPTERS_CONTENT.get(num, f"<p>Chapter {num} content.</p>")


def transform_graphic_refs(content, media_map):
    """Replace [graphic] shortcodes with HTML embeds or iframes."""
    def replace_graphic(match):
        filename = match.group(1)
        caption = match.group(2) if match.group(2) else ""

        if filename in media_map:
            url = media_map[filename]["url"]
            return f'''
<figure class="graphic-embed">
  <iframe src="{url}" width="100%" height="520" frameborder="0" style="border:1px solid #e2e2e2; border-radius:4px;"></iframe>
  <figcaption>{caption}</figcaption>
</figure>'''
        else:
            return f'<p><em>[Graphic: {filename}]</em></p>'

    content = re.sub(
        r'\[graphic file="([^"]+)" caption="([^"]*)" height="(\d+)"\]',
        replace_graphic,
        content
    )
    return content


def create_posts(cat_ids, media_map):
    """Create all 15 chapter posts."""
    print("\n═══ Step 3: Creating Chapter Posts ═══")

    # Check for existing posts
    existing = api_get("/posts/?number=100&type=post")
    existing_slugs = {p["slug"]: p["ID"] for p in existing.get("posts", [])}

    created = 0
    for num in range(1, 16):
        title = CHAPTER_TITLES[num]
        slug = f"chapter-{num}-{title.lower().replace(' ', '-').replace('—', '').replace(',', '').replace('?', '')}"
        slug = re.sub(r'-+', '-', slug).strip('-')[:60]

        content = CHAPTERS_CONTENT.get(num, f"<p>Chapter {num}</p>")
        content = transform_graphic_refs(content, media_map)

        # Add chapter number prefix
        content = f'<p class="chapter-number">Chapter {num}</p>\n{content}'

        # Category
        part_slug = CHAPTER_PARTS.get(num, "part-i")
        cat_id = cat_ids.get(part_slug, 1)

        if slug in existing_slugs:
            # Update existing
            api_post(f"/posts/{existing_slugs[slug]}", {
                "content": content,
                "categories": [cat_id],
            })
            print(f"  ↺ Ch {num}: {title} (updated)")
        else:
            result = api_post("/posts/new", {
                "title": f"Chapter {num}: {title}",
                "slug": slug,
                "content": content,
                "status": "publish",
                "categories": [cat_id],
                "tags": ["goldilocks-rate", f"chapter-{num}"],
                "format": "standard",
            })
            print(f"  + Ch {num}: {title} (ID: {result.get('ID', '?')})")

        created += 1
        time.sleep(0.5)  # Rate limit

    print(f"\n  {created} chapters created/updated.")


# ─── STEP 4: Create Homepage ──────────────────────────────

def create_homepage(cover_result):
    """Create a static page for the homepage."""
    print("\n═══ Step 4: Creating Homepage ═══")

    cover_img = ""
    if cover_result:
        cover_img = f'<img src="{cover_result["url"]}" alt="The Goldilocks Rate — Book Cover" width="400" />'

    homepage_content = f"""
<div style="text-align:center; padding:2em 0;">
  <p style="color:#888; font-size:0.9em; letter-spacing:0.1em; text-transform:uppercase;">Working Paper — Expanded Edition</p>
  <h1 style="font-size:2.4em; color:#1a1a2e; margin:0.3em 0;">The Goldilocks Rate</h1>
  <p style="font-size:1.3em; color:#555;">Why Currency Networks Converge on 2% Inflation</p>
  <p style="color:#888; font-size:0.9em;">Protocol States, Medium Dimensions, and Agent-Based Flow Optimisation · February 2026</p>
  <p style="font-size:1.5em; color:#E3120B; font-family:serif;">π* ≈ g + ε</p>
  {cover_img}
</div>

<hr />

<h2>Abstract</h2>

<p><strong>Bottom line:</strong> The 2% inflation target was plucked from thin air by a New Zealand finance minister in 1988. Yet 60+ countries now use it. We explain why it works using network theory. Currency exists in one of three states—asset, currency, or wasting consumable—determined by the inflation rate relative to real growth. Every currency has two separable traits: protocol (the informational unit) and medium (its physical expression). An agent-based simulation shows the flow-maximising inflation rate equals real productivity growth plus a small buffer: <em>π* ≈ g + ε</em>. For developed economies at <em>g ≈ 2%</em>, this yields <em>π* ≈ 2–2.5%</em>.</p>

<p style="color:#888; font-size:0.9em;">JEL: E31, E52, D85, G12 · 15 Chapters · 60 Interactive Graphics</p>

<hr />

<h2>Contents</h2>

<h3>Part I — The Nature of Money</h3>
<p>What economies are, why everything is a potential currency, the three states of a currency protocol, and the separability of protocol from medium.</p>
<p><em>Chapters 1–2 · 11 graphics</em></p>

<h3>Part II — The Dimensions of Currency</h3>
<p>Ten dimensions that determine fitness, why zero intrinsic value is a feature not a flaw, and the electronic optimum.</p>
<p><em>Chapters 3–6 · 17 graphics</em></p>

<h3>Part III — When Protocols Die</h3>
<p>Winner-take-most dynamics, hyperinflation case studies, the 27-year lifespan, and the dollarisation paradox.</p>
<p><em>Chapters 7–10 · 16 graphics</em></p>

<h3>Part IV — The Goldilocks Rate</h3>
<p>How a TV interview became global policy, the mathematics of stability, and why 2% wins.</p>
<p><em>Chapters 11–13 · 11 graphics</em></p>

<h3>Part V — Implications and Futures</h3>
<p>The end of monetary experimentation, stablecoin growth, CBDCs, and three scenarios for what comes after.</p>
<p><em>Chapters 14–15 · 5 graphics</em></p>
"""

    # Check if homepage exists
    pages = api_get("/posts/?type=page&number=20")
    home_page = None
    for p in pages.get("posts", []):
        if "goldilocks" in p.get("slug", "").lower() or "home" in p.get("slug", "").lower():
            home_page = p
            break

    if home_page:
        api_post(f"/posts/{home_page['ID']}", {
            "content": homepage_content,
        })
        print(f"  ↺ Homepage updated (ID: {home_page['ID']})")
    else:
        result = api_post("/posts/new", {
            "title": "The Goldilocks Rate",
            "slug": "home",
            "content": homepage_content,
            "status": "publish",
            "type": "page",
        })
        print(f"  + Homepage created (ID: {result.get('ID', '?')})")

        # Try to set as front page
        try:
            api_post("/settings", {
                "show_on_front": "page",
                "page_on_front": result.get("ID"),
            })
            print("  ✓ Set as static front page")
        except:
            print("  ⚠ Could not set as front page (set manually in Settings → Reading)")


# ─── CHAPTER TITLES & CONTENT ─────────────────────────────

CHAPTER_TITLES = {
    1: "What Is an Economy?",
    2: "Everything Is a Potential Currency",
    3: "The Three States of Currency Protocol",
    4: "Two Traits — Protocol and Medium",
    5: "The Ten Dimensions",
    6: "The Paradox of Zero Intrinsic Value",
    7: "The Convergence Principle",
    8: "Hyperinflation — Five Cases",
    9: "The 27-Year Lifespan",
    10: "Crisis Protocols and Dollarisation",
    11: "The Accidental Target",
    12: "The Mathematics of Stability",
    13: "Why 2% Wins",
    14: "The End of Monetary Experimentation",
    15: "What Comes After",
}

# Full chapter HTML content (extracted from update-content-v2.php)
CHAPTERS_CONTENT = {
    1: """<h2>1.1 The Simplest Possible Economy</h2>
<p>Before we can understand money, we need to understand what money is for. Money exists to serve an economy. An economy, at its core, is nothing more than a series of transactions between willing parties who each perceive themselves as better off after the exchange.</p>
<p>Consider the simplest possible economy: two people. Alice has apples. Bob has bread. Alice values bread more than she values her marginal apple. Bob values an apple more than he values his marginal loaf. They trade. Both walk away believing they are richer than before. No money is needed. No government is involved. No contract is signed.</p>
<p>This is the atomic unit of economic activity: a voluntary exchange where both sides have different <strong>utility functions</strong> for the goods in question. The trade happens precisely because they disagree about relative value. If they agreed, there would be nothing to trade.</p>
<p><strong>Trade does not require agreement on value. It requires disagreement.</strong> Every successful transaction is proof that two people valued the same objects differently.</p>
[graphic file="01_atomic_transaction.html" caption="Fig 1.1 — The Atomic Transaction" height="520"]
<h2>1.2 From Transactions to Flow</h2>
<p>One transaction is an event. Many transactions create a <strong>flow</strong>. Flow is the aggregate movement of goods, services, and tokens of exchange through a network of participants over time. It is the difference between a single heartbeat and a circulatory system.</p>
[graphic file="02_transaction_to_flow.html" caption="Fig 1.2 — From Transaction to Flow" height="520"]
<p>The global economy in 2024 produced approximately $111 trillion in goods and services, as measured by GDP. But GDP dramatically understates total transactional flow. The global payments industry processed 3.4 trillion individual transactions in 2023, worth an estimated $1.8 quadrillion in gross value — roughly 16 times GDP.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.mckinsey.com/industries/financial-services/our-insights/global-payments-report" target="_blank" rel="noopener">McKinsey Global Payments Report 2024; World Bank GDP data</a></p>
[graphic file="03_gdp_understates_flow.html" caption="Fig 1.3 — GDP Understates Flow" height="480"]
<p>Economists measure this movement with a concept called <strong>velocity</strong> — how many times a unit of currency changes hands in a given period. The velocity of the US dollar (M2) has fluctuated between roughly 1.1 and 2.2 over the past fifty years.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://fred.stlouisfed.org/series/M2V" target="_blank" rel="noopener">Federal Reserve Economic Data (FRED), M2 Velocity series</a></p>
[graphic file="04_velocity_of_money.html" caption="Fig 1.4 — Velocity of Money (M2) 1960–2024" height="520"]
<h2>1.3 The Four Conditions for Flow</h2>
<p>For transactions to occur, four conditions must be met simultaneously:</p>
<p><strong>Condition 1: Willing participants.</strong> Both parties must enter the transaction voluntarily, with the ability to walk away.</p>
<p><strong>Condition 2: Adequate information.</strong> Both parties must have sufficient knowledge of what they are exchanging.</p>
<p><strong>Condition 3: Low transaction costs.</strong> If it costs more to execute the trade than the surplus it generates, the trade will not happen.</p>
<p><strong>Condition 4: A stable medium of exchange.</strong> As networks scale beyond bilateral barter, participants need a shared token.</p>
[graphic file="05_four_conditions.html" caption="Fig 1.5 — The Four Conditions for Flow" height="480"]
<h2>1.4 Induced and Coerced Flow</h2>
<p>Not all economic flow is voluntary. Power — political, military, or criminal — can compel transactions. Taxation is the most widespread form of coerced flow, averaging roughly 34% of GDP across OECD countries.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.oecd.org/tax/tax-policy/revenue-statistics-highlights-brochure.htm" target="_blank" rel="noopener">OECD Revenue Statistics 2024; World Economic Forum corruption estimates</a></p>
[graphic file="06_coerced_flow_spectrum.html" caption="Fig 1.6 — The Coerced Flow Spectrum" height="520"]
<h2>1.5 The Flow Imperative</h2>
<p>The global economy is, at its most fundamental level, a network of 8 billion nodes connected by trillions of daily transactions. Each transaction is a small act of perceived mutual benefit. The aggregate — flow — is what we call economic activity. GDP is its shadow on the wall.</p>
<p><strong>The currency is the circulatory system of the economy. Inflation is its blood pressure. Too low, and the system stagnates. Too high, and the vessels burst.</strong></p>""",

    2: """<h2>2.1 Before Money: The Barter Myth</h2>
<p>The standard economics textbook begins the story of money with barter. Two farmers meet. One has wheat; the other has fish. They trade. The story is clean, intuitive, and almost certainly wrong.</p>
<p>David Graeber, drawing on decades of ethnographic fieldwork, argued that no society has ever operated primarily through barter. Instead, the earliest economies ran on gift exchange and debt — on obligations, not simultaneous swaps.</p>
<p>This matters because it reframes what money actually is. Money did not emerge to solve a logistics problem. It emerged to solve an <strong>information problem</strong>: how to track obligations across time, space, and expanding networks of strangers.</p>
<p class="source-citation"><span class="source-label">Reference:</span> David Graeber, <em>Debt: The First 5,000 Years</em> (Melville House, 2011)</p>
[graphic file="07_debt_not_barter.html" caption="Fig 2.1 — Before Money: Debt, Not Barter" height="520"]
<h2>2.2 10,000 Years of Currency Media</h2>
<p>The physical expression of currency has evolved through distinct eras. Cattle are the oldest form of standardised exchange, dating to at least 9000 BC. The etymological fingerprints remain: <em>pecunia</em> (money) derives from <em>pecus</em> (cattle). "Capital" traces to <em>caput</em> (head of cattle).</p>
[graphic file="08_currency_timeline.html" caption="Fig 2.2 — 10,000 Years of Currency Media" height="520"]
<h2>2.3 Cowrie: The First Network Currency</h2>
<p>Cowrie shells represented a genuine leap in currency technology. First used in China around 1200 BC, cowries eventually circulated from the Maldive Islands through India, China, Southeast Asia, across the Indian Ocean to East Africa.</p>
<p>Critically, they had <strong>near-zero intrinsic value</strong> — their value was entirely derived from the network of people who agreed to accept them. This is the same structure that sustains the US dollar today.</p>
[graphic file="09_cowrie_network.html" caption="Fig 2.3 — Cowrie: The First Network Currency" height="520"]
<h2>2.4 The Debasement Cycle</h2>
<p>The Kingdom of Lydia (modern Turkey) minted the first standardised coins around 650 BC. But coins introduced a new problem: <strong>debasement</strong>. The Roman denarius began as nearly pure silver under Augustus. By the reign of Gallienus (260–268 AD), it contained less than 5% silver.</p>
[graphic file="10_debasement_cycle.html" caption="Fig 2.4 — The Debasement Cycle" height="520"]
<h2>2.5 Electronics: The Final Medium?</h2>
<p>Today roughly 90% of the money in advanced economies exists only as entries in bank databases. Electronic money scores at or near the optimum on every currency dimension. The question that remains is not about the medium. It is about the protocol. Specifically: <strong>at what rate should the protocol depreciate?</strong></p>
[graphic file="11_electronic_optimum.html" caption="Fig 2.5 — Electronic Money: Near-Perfect Scores" height="520"]""",

    3: """<h2>3.1 The Central Insight</h2>
<p>Every economic good exists in one of three states at any given moment. The state is not determined by what the object <em>is</em>. It is determined by what its holder <em>expects it to become</em>.</p>
<p><strong>State 1: Asset.</strong> The holder expects the good to increase in value. Rational behaviour is to hold. Flow declines.</p>
<p><strong>State 2: Currency.</strong> The holder expects stable or mildly declining value. Hold briefly, spend when needed. Flow is maximised.</p>
<p><strong>State 3: Wasting Consumable.</strong> The holder expects rapid value loss. Spend immediately — hot potato. Acceptance collapses.</p>
[graphic file="12_three_states.html" caption="Fig 3.1 — Three States Phase Diagram" height="520"]
<h2>3.2 The Gold Standard Problem</h2>
<p>For most of human history, gold-backed currencies experienced periodic deflation as economic output grew faster than the gold supply. The classical gold standard era (1870–1914) produced an average deflation rate of roughly 1.5% per year in the United States.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://files.stlouisfed.org/files/htdocs/publications/review/81/05/Classical_May1981.pdf" target="_blank" rel="noopener">Michael D. Bordo, "The Classical Gold Standard," Federal Reserve Bank of St. Louis Review, 1981</a></p>
[graphic file="13_gold_standard_deflation.html" caption="Fig 3.2 — The Gold Standard Deflation Problem" height="520"]
<h2>3.3 Japan's Lost Decades</h2>
<p>Japan provides the modern case study. After the asset bubble collapse of 1989–91, Japan entered chronic deflation. The BoJ's adoption of a 2% target in 2013 was an explicit attempt to push the yen back into the currency state.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.boj.or.jp/en/mopo/outline/qqe.htm" target="_blank" rel="noopener">Bank of Japan, "Price Stability Target of 2 Percent," 2013</a></p>
[graphic file="14_japan_lost_decades.html" caption="Fig 3.3 — Japan's Lost Decades" height="520"]
<h2>3.4 Bitcoin: Permanent Asset State</h2>
<p>Bitcoin's protocol caps supply at 21 million tokens, ensuring permanent deflation in a growing economy. Bitcoin is, by protocol design, an asset. It is not and cannot be a currency.</p>
[graphic file="15_bitcoin_asset_state.html" caption="Fig 3.4 — Bitcoin: Permanent Asset State" height="520"]
<h2>3.5 The State Transition Map</h2>
<p>The state a token occupies is determined by one variable: the <strong>real holding cost</strong>, defined as π − g. When π &lt; g, tokens drift to asset state. When π ≈ g, tokens remain currency. When π ≫ g, tokens enter wasting state.</p>
[graphic file="16_state_transition_map.html" caption="Fig 3.5 — The State Transition Map" height="520"]""",

    4: """<h2>4.1 The Separation Principle</h2>
<p>Every currency has exactly two separable components. The <strong>protocol</strong> is the informational layer: unit of account, denomination rules, issuer identity. The <strong>medium</strong> is the physical or electronic substrate: paper, metal, ledger entries, blockchain.</p>
[graphic file="17_protocol_vs_medium.html" caption="Fig 4.1 — Protocol ≠ Medium" height="520"]
<p><strong>These are separable.</strong> The USD protocol is expressed through paper notes, coins, bank entries, Fed balances, and USDC on blockchain simultaneously.</p>
[graphic file="18_same_medium_diff_protocols.html" caption="Fig 4.2 — Same Medium, Different Protocols" height="520"]
<h2>4.2 Why This Matters</h2>
<p><strong>Inflation is a protocol-level phenomenon, not a medium-level one.</strong> Bitcoin's failure as currency is not its blockchain medium — which is excellent — but its protocol: fixed supply producing permanent deflation.</p>
[graphic file="19_british_pound_timeline.html" caption="Fig 4.3 — The British Pound: 1,000 Years of Media" height="520"]
<h2>4.3 Media Evolution Scorecard</h2>
<p>Each era's currency medium has a binding constraint — the single weakest dimension that limits adoption. Progress comes from solving that constraint, which then reveals the next one.</p>
[graphic file="20_media_scorecard.html" caption="Fig 4.4 — Media Evolution Scorecard" height="600"]
[graphic file="21_constraint_chain.html" caption="Fig 4.5 — Each Era's Binding Constraint" height="520"]""",

    5: """<h2>5.1 The Framework</h2>
<p>Each currency medium can be evaluated along ten dimensions that determine its fitness for enabling network flow: <strong>divisibility, uniformity, durability, portability, verifiability, stability, provenance, fidelity, network size,</strong> and <strong>intrinsic value</strong>.</p>
[graphic file="22_ten_dimensions.html" caption="Fig 5.1 — The Ten Dimensions of Currency" height="520"]
<h2>5.2 Scoring Historical Media</h2>
<p>Rating six major currency media across all ten dimensions reveals a clear evolutionary trajectory. Each transition pushed aggregate dimensional fitness higher.</p>
[graphic file="23_full_heatmap.html" caption="Fig 5.2 — Scoring Historical Media" height="650"]
[graphic file="24_fitness_over_time.html" caption="Fig 5.3 — Dimensional Fitness Over Time" height="520"]
<h2>5.3 The Electronic Optimum</h2>
<p>Electronic money scores near-perfectly on the first nine dimensions. The only dimension where it scores low is intrinsic value — and as the next chapter argues, that is actually optimal.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3281845" target="_blank" rel="noopener">Network Capital framework, SSRN 3281845</a></p>
[graphic file="25_electronic_optimum_radar.html" caption="Fig 5.4 — The Electronic Optimum" height="520"]""",

    6: """<h2>6.1 The Inverse Law</h2>
<p><strong>The optimal currency medium has zero intrinsic value.</strong> This sounds counterintuitive. The answer is no — intrinsic value creates a gravitational pull toward the asset state.</p>
[graphic file="26_inverse_law.html" caption="Fig 6.1 — The Inverse Law of Currency" height="520"]
<h2>6.2 Gresham's Law in Action</h2>
<p>When the US Mint reduced silver content in dimes and quarters in 1965, pre-1965 coins vanished from circulation almost overnight. The "good" money (silver) was driven out by the "bad" money (base metal).</p>
[graphic file="27_greshams_law.html" caption="Fig 6.2 — Gresham's Law in Action" height="520"]
<h2>6.3 The Dollar's Paradox</h2>
<p>The dollar's purchasing power has declined 98% since 1913. But the US economy grew over 2,000%. The dollar succeeded <em>not despite</em> its depreciation but <em>partly because of it</em>.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.bls.gov/data/inflation_calculator.htm" target="_blank" rel="noopener">Bureau of Labor Statistics CPI data; Bureau of Economic Analysis GDP data</a></p>
[graphic file="28_dollar_paradox.html" caption="Fig 6.3 — The Dollar's Paradox" height="520"]""",

    7: """<h2>7.1 Winner-Take-Most Dynamics</h2>
<p>Currency networks exhibit powerful winner-take-most dynamics following Metcalfe's law. Fewer than 10 currency protocols account for 95% of global trade. The US dollar alone is involved in 88% of foreign exchange transactions.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.bis.org/statistics/rpfx22.htm" target="_blank" rel="noopener">BIS Triennial Central Bank Survey 2022</a></p>
[graphic file="29_winner_take_most.html" caption="Fig 7.1 — Winner-Take-Most" height="520"]
<h2>7.2 The Network Dividend</h2>
<p>Analysis of 95 currency protocols reveals that currency value per node converges when normalised by GDP per capita. Larger networks generate more value per node — the relationship is super-linear.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3281845" target="_blank" rel="noopener">Network Capital analysis of 95 currencies, SSRN 3281845</a></p>
[graphic file="30_value_per_node.html" caption="Fig 7.2 — Currency Value Per Node" height="520"]
<h2>7.3 The Flywheel</h2>
<p>Network effects create a self-reinforcing flywheel: more adoption → more utility → more acceptance → more adoption. Once a currency protocol achieves critical mass, it becomes extremely difficult to displace.</p>
[graphic file="31_network_flywheel.html" caption="Fig 7.3 — The Network Effects Flywheel" height="520"]""",

    8: """<h2>8.1 The Universal Pattern</h2>
<p>Every hyperinflation follows the same five-step pattern: <strong>productive capacity drops → government revenue falls → money printing fills the gap → inflation expectations unanchor → death spiral</strong>.</p>
[graphic file="32_five_step_pattern.html" caption="Fig 8.1 — The Universal Five-Step Pattern" height="520"]
<h2>8.2 Weimar Germany (1921–1923)</h2>
<p>After World War I, the Treaty of Versailles imposed crippling reparations. By November 1923, prices doubled every 3.7 days. A loaf of bread cost 200 billion marks.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.cato.org/working-paper/world-hyperinflations" target="_blank" rel="noopener">Steve H. Hanke and Nicholas Krus, "World Hyperinflations," Cato Working Paper, 2012</a></p>
[graphic file="33_weimar.html" caption="Fig 8.2 — Weimar: The Mark Dies" height="520"]
<h2>8.3 Zimbabwe (2007–2009)</h2>
<p>Zimbabwe's hyperinflation began with the destruction of productive capacity through forced land redistribution. By November 2008, monthly inflation reached 79.6 billion percent.</p>
[graphic file="34_zimbabwe.html" caption="Fig 8.3 — Zimbabwe: 100 Trillion Dollar Note" height="520"]
<h2>8.4 Venezuela (2013–present)</h2>
<p>Venezuela's crisis combined oil price collapse, price controls that destroyed domestic production, and massive money printing. By 2018, annual inflation exceeded 1,000,000%.</p>
[graphic file="35_venezuela.html" caption="Fig 8.4 — Venezuela: Oil Curse" height="520"]
<h2>8.5 Hungary (1945–1946)</h2>
<p>The most extreme hyperinflation in recorded history. Hungary's monthly inflation peaked at 41.9 quadrillion percent. Prices doubled every 15.3 hours.</p>
[graphic file="36_hungary.html" caption="Fig 8.5 — Hungary: Prices Double Every 15 Hours" height="520"]
<h2>8.6 Comparative Analysis</h2>
[graphic file="37_five_cases_table.html" caption="Fig 8.6 — Five Cases Side-by-Side" height="480"]""",

    9: """<h2>9.1 The Mortality Data</h2>
<p>Analysis of 95 currency protocols reveals a median lifespan of approximately 27 years. The distribution is heavily right-skewed — a handful of currencies survive for centuries while the majority die young.</p>
[graphic file="38_lifespan_histogram.html" caption="Fig 9.1 — Currency Lifespan Distribution" height="520"]
<h2>9.2 Causes of Death</h2>
<p>Hyperinflation is the leading cause of currency protocol death. Political dissolution, conquest, and voluntary adoption of a foreign protocol account for most of the remainder.</p>
[graphic file="39_how_protocols_die.html" caption="Fig 9.2 — How Protocols Die" height="520"]
<h2>9.3 The Survival Curve</h2>
<p>A Kaplan-Meier survival curve reveals a steep initial decline — roughly half of all currencies fail within their first 30 years — followed by a flattening tail. Longevity breeds longevity.</p>
[graphic file="40_survival_curve.html" caption="Fig 9.3 — The Survival Curve" height="520"]
<h2>9.4 What Survivors Share</h2>
<p>Long-lived currencies share common traits: institutional credibility, inflation near 2%, large network size, and willingness to adapt their medium while preserving protocol continuity.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3281845" target="_blank" rel="noopener">Network Capital dataset of 95 currencies, SSRN 3281845</a></p>
[graphic file="41_survivors.html" caption="Fig 9.4 — Survivors and Their Crises" height="520"]""",

    10: """<h2>10.1 Three Paths When Currency Dies</h2>
<p>When a currency protocol fails, three paths emerge: <strong>dollarisation</strong> (adopt a foreign protocol), <strong>barter</strong> (direct exchange without any protocol), or <strong>parallel currencies</strong> (use multiple protocols simultaneously).</p>
[graphic file="42_three_paths.html" caption="Fig 10.1 — When Your Currency Dies: Three Paths" height="520"]
<h2>10.2 The Dollarised World</h2>
<p>Dozens of countries and territories use the US dollar or euro as their primary currency. Ecuador, El Salvador, Panama, Zimbabwe, and Kosovo are among the most prominent cases.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.imf.org/en/Publications/Annual-Report-on-Exchange-Arrangements-and-Exchange-Restrictions" target="_blank" rel="noopener">IMF Annual Report on Exchange Arrangements and Exchange Restrictions</a></p>
[graphic file="43_dollarised_world.html" caption="Fig 10.2 — The Dollarised World" height="600"]
<h2>10.3 The Dollarisation Paradox</h2>
<p>Dollarisation creates a paradox: the country gains protocol stability but permanently surrenders the ability to set monetary policy appropriate to its own economic conditions.</p>
[graphic file="44_dollarisation_paradox.html" caption="Fig 10.3 — The Dollarisation Paradox" height="520"]""",

    11: """<h2>11.1 The Origin Story</h2>
<p>In 1988, New Zealand's Finance Minister Roger Douglas mentioned "around 0 to 1 percent" inflation on live television. Reserve Bank Governor Don Brash nudged it to 0–2%. The number was essentially improvised.</p>
<blockquote>"The figure was plucked out of the air to influence the public's expectations."<cite>— Don Brash, Reserve Bank of New Zealand Governor, 1988</cite></blockquote>
<p>Within a decade, Canada (1991), the UK (1992), Sweden (1993), and Australia (1993) adopted similar targets. By 2025, over 60 central banks target approximately 2%.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.rbnz.govt.nz/monetary-policy" target="_blank" rel="noopener">Reserve Bank of New Zealand, "A History of Inflation Targeting," 2018</a></p>
[graphic file="45_how_2pct_global.html" caption="Fig 11.1 — How 2% Went Global" height="520"]
[graphic file="46_global_targets.html" caption="Fig 11.2 — 60+ Central Banks Target ~2%" height="600"]
<h2>11.2 Three Arguments for Low Inflation</h2>
<p>Orthodox economics offers three justifications: the <strong>zero lower bound</strong>, <strong>measurement bias</strong>, and <strong>downward wage rigidity</strong>. These arguments are correct but incomplete. They explain why the target should be positive. They do not explain why it should be approximately 2%.</p>
[graphic file="47_three_arguments.html" caption="Fig 11.3 — Three Arguments for Low Inflation" height="520"]
<h2>11.3 The Network Equation</h2>
<p>This book offers a deeper explanation. The optimal inflation rate emerges from network dynamics:</p>
<div class="equation">π* ≈ g + ε<div class="equation__label">where g = real productivity growth (~2%) and ε = buffer for measurement error (~0.5%)</div></div>
<p>For developed economies where g ≈ 2%, this yields π* ≈ 2–2.5%. The 2% target was an accident that landed on the equilibrium.</p>
[graphic file="48_network_equation.html" caption="Fig 11.4 — The Network Equation" height="550"]""",

    12: """<h2>12.1 The Flow Curve</h2>
<p>Network flow as a function of inflation follows an inverted U-curve. At the left extreme (deep deflation), flow approaches zero as all tokens are hoarded. At the right extreme (hyperinflation), flow also approaches zero as acceptance collapses. The peak occurs where inflation approximately equals real productivity growth.</p>
[graphic file="49_flow_curve.html" caption="Fig 12.1 — The Flow Curve (Inverted U)" height="520"]
<h2>12.2 Agent-Based Simulation</h2>
<p>An agent-based model with 1,000 rational agents confirms the theory. At π = 2% ≈ g + ε, agents transact at maximum rate. At −2% deflation, steady-state flow settles at only 43% of maximum. At 2%, flow reaches 100%. At 15%, flow collapses to 18%.</p>
[graphic file="50_agent_simulation.html" caption="Fig 12.2 — Agent Simulation Results" height="520"]
<h2>12.3 The Critical Asymmetry</h2>
<p>Equal deviations from the optimum cause <strong>unequal damage</strong>. A 2 percentage point overshoot reduces flow modestly. A 2 percentage point undershoot reduces flow substantially more. Deflation is worse than equivalent inflation.</p>
<p>This asymmetry explains why ε > 0 — it is <strong>safer to lean slightly inflationary than slightly deflationary</strong>.</p>
[graphic file="51_asymmetry.html" caption="Fig 12.3 — Deflation vs. Inflation" height="520"]
[graphic file="52_deflationary_spiral.html" caption="Fig 12.4 — The Deflationary Spiral" height="520"]""",

    13: """<h2>13.1 Cross-Country Evidence</h2>
<p>Countries with inflation in the 1–4% band consistently achieve higher real GDP growth than those with inflation below 1% or above 5%. The relationship follows the inverted-U shape predicted by the flow curve.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.imf.org/en/Publications/WEO" target="_blank" rel="noopener">IMF World Economic Outlook historical data</a></p>
[graphic file="53_regimes_vs_growth.html" caption="Fig 13.1 — Inflation Regimes vs. Growth" height="520"]
<h2>13.2 The Holding Cost</h2>
<p>At 0% inflation with 2% growth, cash appreciates — agents hoard. At 2% inflation with 2% growth, the holding cost is 0% — cash is neutral. At 4%, the holding cost is +2% — a modest nudge to invest or spend. The 2% target produces a holding cost close to zero.</p>
[graphic file="54_holding_cost.html" caption="Fig 13.2 — Real Holding Cost Comparison" height="520"]
<h2>13.3 The Goldilocks Zone</h2>
<p>The optimal inflation rate sits in a narrow band — and the tails are asymmetric. The left tail (deflation toward asset state) is a gentle slope. The right tail (inflation toward wasting state) is a steep cliff. Therefore ε > 0: it is <em>safer to lean slightly right</em>.</p>
<div class="equation">π* ≈ g + ε<div class="equation__label">For advanced economies: ~2% growth + ~0.5% buffer ≈ 2–2.5% optimal inflation</div></div>
[graphic file="55_goldilocks_zone.html" caption="Fig 13.3 — The Goldilocks Zone" height="520"]""",

    14: """<h2>14.1 2,000 Years of Experiments</h2>
<p>Humanity has been running monetary experiments for millennia. Fixed supply fails — chronic deflation starves the network. Unconstrained supply fails — hyperinflation destroys the protocol. The survivor: <strong>adaptive supply targeting low, stable inflation near the growth rate</strong>.</p>
[graphic file="56_grand_timeline.html" caption="Fig 14.1 — 2,000 Years of Monetary Evolution" height="520"]
<h2>14.2 Fixed vs. Adaptive: The Thermostat</h2>
<p>Bitcoin is the digital gold standard: excellent medium, wrong protocol. Stablecoins grew from $0 to over $200 billion because they combine the electronic medium with an adaptive protocol.</p>
<p>The analogy: Bitcoin is a house with no thermostat. A well-managed fiat currency is a house with a thermostat set to 2%. Both have the same walls — but only one is liveable year-round.</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.coingecko.com/en/categories/stablecoins" target="_blank" rel="noopener">CoinGecko stablecoin market cap data</a></p>
[graphic file="57_fixed_vs_adaptive.html" caption="Fig 14.2 — Fixed vs. Adaptive: The Thermostat" height="520"]
[graphic file="58_stablecoin_growth.html" caption="Fig 14.3 — Stablecoin Growth" height="520"]""",

    15: """<h2>15.1 Three Scenarios for Growth</h2>
<p>π* ≈ g + ε means the optimal target is not fixed — it moves with g.</p>
<p><strong>Scenario 1: AI acceleration.</strong> If AI drives g to 4–5%, the optimal inflation target rises with it.</p>
<p><strong>Scenario 2: Demographic decline.</strong> Ageing populations may push g below 1%. The Goldilocks zone narrows.</p>
<p><strong>Scenario 3: Climate disruption.</strong> Supply shocks create noise that the target must filter. The ε buffer may need to widen.</p>
[graphic file="59_three_scenarios.html" caption="Fig 15.1 — Three Scenarios for g" height="520"]
<h2>15.2 CBDCs: The Next Medium</h2>
<p>Over 100 countries are developing Central Bank Digital Currencies. CBDCs represent the logical endpoint of the medium evolution. The medium is changing. The protocol question remains the same: at what rate should it depreciate?</p>
<p class="source-citation"><span class="source-label">Source:</span> <a href="https://www.atlanticcouncil.org/cbdctracker/" target="_blank" rel="noopener">Atlantic Council CBDC Tracker, 2025</a></p>
[graphic file="60_cbdc_status.html" caption="Fig 15.2 — CBDC Global Status" height="600"]
<h2>15.3 Conclusion</h2>
<p>The 2% target was an accident. A finance minister said a number on television. A central bank governor rounded it up. Other central bankers copied each other.</p>
<p>But the number works. It works because currency is a network protocol. Networks need flow to survive. Flow is maximised when inflation equals real growth plus a small positive buffer. <strong>It is the rate at which money is neither an asset (too valuable to spend) nor a wasting resource (too costly to hold). It is just right.</strong></p>""",
}


# ─── STEP 5: Create WXR Export ─────────────────────────────

def create_wxr_export():
    """Create a WordPress eXtended RSS (WXR) XML file for import."""
    print("\n═══ Creating WXR Export File ═══")

    from xml.sax.saxutils import escape
    import html

    now = time.strftime("%Y-%m-%d %H:%M:%S")

    items = []
    post_id = 100

    # Homepage
    items.append(f"""
    <item>
      <title>The Goldilocks Rate</title>
      <link>https://thegoldilocksrate.wordpress.com/</link>
      <wp:post_id>{post_id}</wp:post_id>
      <wp:post_date>{now}</wp:post_date>
      <wp:post_type>page</wp:post_type>
      <wp:status>publish</wp:status>
      <wp:post_name>home</wp:post_name>
      <content:encoded><![CDATA[{create_homepage_content()}]]></content:encoded>
    </item>""")
    post_id += 1

    # Chapters as posts
    for num in range(1, 16):
        title_text = CHAPTER_TITLES[num]
        full_title = f"Chapter {num}: {title_text}"
        slug = f"chapter-{num}-{title_text.lower().replace(' ', '-').replace('—', '').replace(',', '').replace('?', '')}"
        slug = re.sub(r'-+', '-', slug).strip('-')[:60]

        content = CHAPTERS_CONTENT.get(num, "")
        content = f'<p class="chapter-number">Chapter {num}</p>\n{content}'

        part_slug = CHAPTER_PARTS.get(num, "part-i")
        part_name = next((p["name"] for p in PARTS if p["slug"] == part_slug), "")

        items.append(f"""
    <item>
      <title>{escape(full_title)}</title>
      <link>https://thegoldilocksrate.wordpress.com/{slug}/</link>
      <wp:post_id>{post_id}</wp:post_id>
      <wp:post_date>{now}</wp:post_date>
      <wp:post_type>post</wp:post_type>
      <wp:status>publish</wp:status>
      <wp:post_name>{slug}</wp:post_name>
      <category domain="category" nicename="{part_slug}"><![CDATA[{part_name}]]></category>
      <category domain="post_tag" nicename="goldilocks-rate"><![CDATA[goldilocks-rate]]></category>
      <content:encoded><![CDATA[{content}]]></content:encoded>
    </item>""")
        post_id += 1

    wxr = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
  xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"
  xmlns:content="http://purl.org/rss/1.0/modules/content/"
  xmlns:wfw="http://wellformedweb.org/CommentAPI/"
  xmlns:dc="http://purl.org/dc/elements/1.1/"
  xmlns:wp="http://wordpress.org/export/1.2/"
>
<channel>
  <title>The Goldilocks Rate</title>
  <link>https://thegoldilocksrate.wordpress.com</link>
  <description>Why Currency Networks Converge on 2% Inflation</description>
  <wp:wxr_version>1.2</wp:wxr_version>
  <wp:base_site_url>https://thegoldilocksrate.wordpress.com</wp:base_site_url>
  <wp:base_blog_url>https://thegoldilocksrate.wordpress.com</wp:base_blog_url>

  {chr(10).join(items)}

</channel>
</rss>"""

    wxr_path = Path("/sessions/inspiring-quirky-dirac/mnt/Network economics goldilocks/goldilocks-rate-export.xml")
    wxr_path.write_text(wxr, encoding="utf-8")
    print(f"  ✓ WXR export saved to: {wxr_path}")
    return wxr_path


def create_homepage_content():
    return """<div style="text-align:center; padding:2em 0;">
<p style="color:#888; font-size:0.9em; letter-spacing:0.1em; text-transform:uppercase;">Working Paper — Expanded Edition</p>
<h1 style="font-size:2.4em; color:#1a1a2e; margin:0.3em 0;">The Goldilocks Rate</h1>
<p style="font-size:1.3em; color:#555;">Why Currency Networks Converge on 2% Inflation</p>
<p style="color:#888; font-size:0.9em;">Protocol States, Medium Dimensions, and Agent-Based Flow Optimisation · February 2026</p>
<p style="font-size:1.5em; color:#E3120B; font-family:serif;">π* ≈ g + ε</p>
</div>
<hr />
<h2>Abstract</h2>
<p><strong>Bottom line:</strong> The 2% inflation target was plucked from thin air by a New Zealand finance minister in 1988. Yet 60+ countries now use it. We explain why it works using network theory. Currency exists in one of three states—asset, currency, or wasting consumable—determined by the inflation rate relative to real growth. Every currency has two separable traits: protocol (the informational unit) and medium (its physical expression). An agent-based simulation shows the flow-maximising inflation rate equals real productivity growth plus a small buffer: <em>π* ≈ g + ε</em>. For developed economies at <em>g ≈ 2%</em>, this yields <em>π* ≈ 2–2.5%</em>.</p>
<p style="color:#888; font-size:0.9em;">JEL: E31, E52, D85, G12 · 15 Chapters · 60 Interactive Graphics</p>"""


# ─── MAIN ──────────────────────────────────────────────────

def main():
    print("╔══════════════════════════════════════════╗")
    print("║  The Goldilocks Rate → WordPress.com     ║")
    print("╚══════════════════════════════════════════╝")
    print(f"\nTarget: {SITE}")

    # Always create WXR export (no auth needed)
    wxr_path = create_wxr_export()

    if not TOKEN:
        print("\n" + "="*50)
        print("NO API TOKEN FOUND")
        print("="*50)
        print("""
To deploy via API, set your WordPress.com OAuth token:

  export WPCOM_TOKEN="your_token_here"

To get a token:
  1. Go to https://developer.wordpress.com/apps/
  2. Create an app → get client_id and client_secret
  3. Authorize at:
     https://public-api.wordpress.com/oauth2/authorize?client_id=YOUR_ID&redirect_uri=https://example.com&response_type=token
  4. Copy the access_token from the redirect URL

  OR use the simpler method:
  1. Go to https://wordpress.com/me/security/two-step
  2. Create an Application Password
  3. Use that as your token

Meanwhile, you can import the WXR file manually:
  1. Go to https://wordpress.com/import/thegoldilocksrate.wordpress.com
  2. Choose "WordPress"
  3. Upload: {wxr_path}
  4. Map authors and import

Graphics can be uploaded via Media → Add New
""")
        return

    # Verify auth
    print("\nVerifying authentication...")
    try:
        site_info = api_get("")
        print(f"  ✓ Connected to: {site_info.get('name', SITE)}")
        print(f"  Plan: {site_info.get('plan', {}).get('product_name_short', 'Unknown')}")
    except Exception as e:
        print(f"  ✗ Auth failed: {e}")
        print("  Check your WPCOM_TOKEN and try again.")
        return

    # Deploy
    cat_ids = create_categories()
    cover_result = upload_cover()

    # Upload graphics (optional, takes a while)
    print("\nSkipping bulk graphic upload (can be done separately).")
    print("Graphics can be uploaded via Media → Add New at WordPress.com dashboard.")
    media_map = {}

    create_posts(cat_ids, media_map)
    create_homepage(cover_result)

    print("\n" + "="*50)
    print("DEPLOYMENT COMPLETE")
    print("="*50)
    print(f"\nSite: https://{SITE}")
    print("""
Next steps:
  1. Visit https://wordpress.com/settings/general/thegoldilocksrate.wordpress.com
     - Set "Your homepage displays" → "A static page" → "The Goldilocks Rate"
  2. Choose a theme at https://wordpress.com/themes/thegoldilocksrate.wordpress.com
     - Recommended: Flavor, Flavor Developer, or Flavor Publisher (clean, editorial)
  3. Upload graphics via Media → Add New
  4. Update posts to embed graphics as needed
""")


if __name__ == "__main__":
    main()
