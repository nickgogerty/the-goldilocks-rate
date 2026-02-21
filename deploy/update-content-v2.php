<?php
/**
 * Content Enrichment + Link Fix Script — The Goldilocks Rate v2
 *
 * Adds rich narrative from the book, proper source citations,
 * and fixes permalink/rewrite rules.
 *
 * Run in Local's Site Shell:
 *   wp eval-file ~/Desktop/Network\ economics\ goldilocks/update-content-v2.php
 */

if (!defined('ABSPATH')) {
    echo "Run via WP-CLI: wp eval-file update-content-v2.php\n";
    exit;
}

echo "=== Content Enrichment v2 ===\n\n";

// ============================================
// STEP 0: Ensure CPT and taxonomy are registered
// ============================================
if (!post_type_exists('chapter')) {
    register_post_type('chapter', [
        'public'       => true,
        'has_archive'  => true,
        'rewrite'      => ['slug' => 'chapter', 'with_front' => false],
        'supports'     => ['title', 'editor', 'excerpt', 'custom-fields'],
        'show_in_rest' => true,
    ]);
    echo "Registered 'chapter' post type\n";
}
if (!taxonomy_exists('book_part')) {
    register_taxonomy('book_part', 'chapter', [
        'hierarchical' => true,
        'public'       => true,
        'rewrite'      => ['slug' => 'part', 'with_front' => false],
        'show_in_rest' => true,
    ]);
    echo "Registered 'book_part' taxonomy\n";
}

// ============================================
// Graphic shortcode helper
// ============================================
function g($file, $caption = '', $height = 520) {
    return "\n\n" . '[graphic file="' . $file . '" caption="' . $caption . '" height="' . $height . '"]' . "\n\n";
}

// ============================================
// Source citation helper
// ============================================
function cite($text, $url = '') {
    if ($url) {
        return '<p class="source-citation"><span class="source-label">Source:</span> <a href="' . $url . '" target="_blank" rel="noopener">' . $text . '</a></p>';
    }
    return '<p class="source-citation"><span class="source-label">Source:</span> ' . $text . '</p>';
}

function ref($text) {
    return '<p class="source-citation"><span class="source-label">Reference:</span> ' . $text . '</p>';
}

// ============================================
// STEP 1: Update all chapter content
// ============================================
echo "Updating chapter content with enriched narrative...\n\n";

$chapters = [
    // ─── CHAPTER 1 ─────────────────────────────────
    [
        'title' => 'What Is an Economy?',
        'num' => 1,
        'content' =>
'<h2>1.1 The Simplest Possible Economy</h2>

<p>Before we can understand money, we need to understand what money is for. Money exists to serve an economy. An economy, at its core, is nothing more than a series of transactions between willing parties who each perceive themselves as better off after the exchange.</p>

<p>Consider the simplest possible economy: two people. Alice has apples. Bob has bread. Alice values bread more than she values her marginal apple. Bob values an apple more than he values his marginal loaf. They trade. Both walk away believing they are richer than before. No money is needed. No government is involved. No contract is signed.</p>

<p>This is the atomic unit of economic activity: a voluntary exchange where both sides have different <strong>utility functions</strong> for the goods in question. The trade happens precisely because they disagree about relative value. If they agreed, there would be nothing to trade.</p>

<p><strong>Trade does not require agreement on value. It requires disagreement.</strong> Every successful transaction is proof that two people valued the same objects differently.</p>'
. g('01_atomic_transaction.html', 'Fig 1.1 — The Atomic Transaction')
. '<h2>1.2 From Transactions to Flow</h2>

<p>One transaction is an event. Many transactions create a <strong>flow</strong>. Flow is the aggregate movement of goods, services, and tokens of exchange through a network of participants over time. It is the difference between a single heartbeat and a circulatory system.</p>'
. g('02_transaction_to_flow.html', 'Fig 1.2 — From Transaction to Flow')
. '<p>The global economy in 2024 produced approximately $111 trillion in goods and services, as measured by GDP. But GDP dramatically understates total transactional flow. The global payments industry processed 3.4 trillion individual transactions in 2023, worth an estimated $1.8 quadrillion in gross value — roughly 16 times GDP. Most of this volume represents intermediate transactions: payments between businesses, financial transfers, and the long chains of exchange that connect raw materials to finished products.</p>'
. cite('McKinsey Global Payments Report 2024; World Bank GDP data', 'https://www.mckinsey.com/industries/financial-services/our-insights/global-payments-report')
. g('03_gdp_understates_flow.html', 'Fig 1.3 — GDP Understates Flow', 480)
. '<p>Economists measure this movement with a concept called <strong>velocity</strong> — how many times a unit of currency changes hands in a given period. The velocity of the US dollar (M2) has fluctuated between roughly 1.1 and 2.2 over the past fifty years. When velocity is high, each dollar is facilitating more transactions per year. When velocity collapses — as it did after 2008 and again during COVID — the economy is telling us that people are holding tokens rather than exchanging them.</p>'
. cite('Federal Reserve Economic Data (FRED), M2 Velocity series', 'https://fred.stlouisfed.org/series/M2V')
. g('04_velocity_of_money.html', 'Fig 1.4 — Velocity of Money (M2) 1960–2024')
. '<h2>1.3 The Four Conditions for Flow</h2>

<p>For transactions to occur, four conditions must be met simultaneously:</p>

<p><strong>Condition 1: Willing participants.</strong> Both parties must enter the transaction voluntarily, with the ability to walk away. When this holds, every transaction is proof of value creation.</p>

<p><strong>Condition 2: Adequate information.</strong> Both parties must have sufficient knowledge of what they are exchanging. A trade based on fraud generates flow in the accounting sense but destroys trust and therefore future flow.</p>

<p><strong>Condition 3: Low transaction costs.</strong> If it costs more to execute the trade than the surplus it generates, the trade will not happen. Throughout history, the dominant innovations in economic infrastructure — from roads to banks to the internet — have been innovations that reduced transaction costs.</p>

<p><strong>Condition 4: A stable medium of exchange.</strong> As networks scale beyond bilateral barter, participants need a shared token. If the token is unreliable — too volatile, too scarce, or too easily counterfeited — flow slows or stops. This is where money enters the story.</p>'
. g('05_four_conditions.html', 'Fig 1.5 — The Four Conditions for Flow', 480)
. '<h2>1.4 Induced and Coerced Flow</h2>

<p>Not all economic flow is voluntary. Power — political, military, or criminal — can compel transactions. Taxation is the most widespread form of coerced flow, averaging roughly 34% of GDP across OECD countries. Why do functioning societies tolerate it? Because taxation purchases <strong>superordinate goods</strong> — goods that benefit everyone but that the private sector cannot provide efficiently: basic research, national defence, courts, public health, and the currency system itself.</p>

<p>At the destructive end lies corruption. The World Economic Forum estimates corruption costs approximately $2.6 trillion annually, about 5% of global GDP. Corruption is flow-destructive because it increases transaction costs, erodes institutional trust, and distorts capital allocation away from productive activity.</p>'
. cite('OECD Revenue Statistics 2024; World Economic Forum corruption estimates', 'https://www.oecd.org/tax/tax-policy/revenue-statistics-highlights-brochure.htm')
. g('06_coerced_flow_spectrum.html', 'Fig 1.6 — The Coerced Flow Spectrum')
. '<h2>1.5 The Flow Imperative</h2>

<p>The global economy is, at its most fundamental level, a network of 8 billion nodes connected by trillions of daily transactions. Each transaction is a small act of perceived mutual benefit. The aggregate — flow — is what we call economic activity. GDP is its shadow on the wall.</p>

<p>Everything that follows in this book — the history of money, the three states of currency, the ten dimensions of media, hyperinflation, and ultimately the Goldilocks Rate itself — is a story about what makes flow possible, what makes it stop, and what rate of token depreciation keeps it flowing at maximum velocity.</p>

<p><strong>The currency is the circulatory system of the economy. Inflation is its blood pressure. Too low, and the system stagnates. Too high, and the vessels burst.</strong></p>',
    ],

    // ─── CHAPTER 2 ─────────────────────────────────
    [
        'title' => 'Everything Is a Potential Currency',
        'num' => 2,
        'content' =>
'<h2>2.1 Before Money: The Barter Myth</h2>

<p>The standard economics textbook begins the story of money with barter. Two farmers meet. One has wheat; the other has fish. They trade. The story is clean, intuitive, and almost certainly wrong.</p>

<p>David Graeber, drawing on decades of ethnographic fieldwork, argued that no society has ever operated primarily through barter. Instead, the earliest economies ran on gift exchange and debt — on obligations, not simultaneous swaps. A hunter shared meat with the village not because someone handed him berries in return, but because the act created a social debt. The obligation was tracked in memory, not in a ledger.</p>

<p>This matters because it reframes what money actually is. Money did not emerge to solve a logistics problem. It emerged to solve an <strong>information problem</strong>: how to track obligations across time, space, and expanding networks of strangers who have no social bond to enforce repayment.</p>'
. ref('David Graeber, <em>Debt: The First 5,000 Years</em> (Melville House, 2011)')
. g('07_debt_not_barter.html', 'Fig 2.1 — Before Money: Debt, Not Barter')

. '<h2>2.2 10,000 Years of Currency Media</h2>

<p>The physical expression of currency has evolved through distinct eras. Cattle are the oldest form of standardised exchange, dating to at least 9000 BC. The etymological fingerprints remain: <em>pecunia</em> (money) derives from <em>pecus</em> (cattle). "Capital" traces to <em>caput</em> (head of cattle). "Fee" comes from Old English <em>feoh</em>, meaning both cattle and money.</p>

<p>Each transition — cattle to grain, grain to shells, shells to metal, metal to paper, paper to electronic — solved one set of dimensional failures while introducing new vulnerabilities.</p>'
. g('08_currency_timeline.html', 'Fig 2.2 — 10,000 Years of Currency Media')

. '<h2>2.3 Cowrie: The First Network Currency</h2>

<p>Cowrie shells represented a genuine leap in currency technology. First used in China around 1200 BC, cowries eventually circulated from the Maldive Islands through India, China, Southeast Asia, across the Indian Ocean to East Africa. Some scholars estimate that cowrie shells served as currency for more of human history than any other medium.</p>

<p>Cowries scored well on dimensions that cattle and grain did not: durable (lasting centuries), portable, relatively uniform, and difficult to counterfeit. Critically, they had <strong>near-zero intrinsic value</strong> — their value was entirely derived from the network of people who agreed to accept them. This is the same structure that sustains the US dollar today.</p>'
. cite('Jan Hogendorn and Marion Johnson, <em>The Shell Money of the Slave Trade</em> (Cambridge, 1986)')
. g('09_cowrie_network.html', 'Fig 2.3 — Cowrie: The First Network Currency')

. '<h2>2.4 The Debasement Cycle</h2>

<p>The Kingdom of Lydia (modern Turkey) minted the first standardised coins around 650 BC — a piece of metal with a stamped guarantee of weight and purity from a sovereign authority. The stamp converted raw metal into a protocol.</p>

<p>But coins introduced a new problem: <strong>debasement</strong>. If the king\'s stamp guaranteed value, what stopped the king from reducing the metal content while maintaining the face value? Nothing. The Roman denarius began as nearly pure silver under Augustus. By the reign of Gallienus (260–268 AD), it contained less than 5% silver. Each act of debasement pushed the currency incrementally from the currency state toward the wasting state.</p>'
. cite('Data reconstructed from numismatic analysis of surviving denarii. See Kevin Butcher and Matthew Ponting, <em>The Metallurgy of Roman Silver Coinage</em> (Cambridge, 2014)')
. g('10_debasement_cycle.html', 'Fig 2.4 — The Debasement Cycle')

. '<h2>2.5 Electronics: The Final Medium?</h2>

<p>Today roughly 90% of the money in advanced economies exists only as entries in bank databases. Electronic money scores at or near the optimum on every currency dimension: infinitely divisible, perfectly uniform, indefinitely durable, instantly portable, and cryptographically verifiable. The only dimension where electronic money faces a tradeoff is provenance — but this is now tuneable through privacy-preserving digital currencies.</p>

<p>Electronic money is the best medium humanity has ever produced. The question that remains is not about the medium. It is about the protocol. Specifically: <strong>at what rate should the protocol depreciate?</strong></p>'
. g('11_electronic_optimum.html', 'Fig 2.5 — Electronic Money: Near-Perfect Scores'),
    ],

    // ─── CHAPTER 3 ─────────────────────────────────
    [
        'title' => 'The Three States of Currency Protocol',
        'num' => 3,
        'content' =>
'<h2>3.1 The Central Insight</h2>

<p>Every economic good — every token, every asset, every object with exchange value — exists in one of three states at any given moment. The state is not determined by what the object <em>is</em>. It is determined by what its holder <em>expects it to become</em>.</p>

<p>A gold bar in a vault is an asset. A gold coin in a Roman merchant\'s purse is currency. A gold tooth filling is a consumable. Same element. Different state.</p>

<p><strong>State 1: Asset.</strong> The holder expects the good to increase in value. Rational behaviour is to hold. Tokens are removed from circulation. Network flow declines. Examples: gold bars, Bitcoin, silver coins post-1965.</p>

<p><strong>State 2: Currency.</strong> The holder expects stable or mildly declining value. Hold briefly, spend when needed. Flow is maximised. This is the Goldilocks state.</p>

<p><strong>State 3: Wasting Consumable.</strong> The holder expects rapid value loss. Spend immediately — hot potato. Acceptance collapses. Death spiral.</p>'
. g('12_three_states.html', 'Fig 3.1 — Three States Phase Diagram')

. '<h2>3.2 The Gold Standard Problem</h2>

<p>For most of human history, gold-backed currencies experienced periodic deflation as economic output grew faster than the gold supply. The classical gold standard era (1870–1914) produced an average deflation rate of roughly 1.5% per year in the United States. This sounds mild, but it created chronic problems: farmers couldn\'t repay debts denominated in appreciating dollars, business investment faced higher real hurdle rates, and downturns were amplified because deflation increased real debt burdens.</p>'
. cite('Michael D. Bordo, "The Classical Gold Standard: Some Lessons for Today," <em>Federal Reserve Bank of St. Louis Review</em>, May 1981', 'https://files.stlouisfed.org/files/htdocs/publications/review/81/05/Classical_May1981.pdf')
. g('13_gold_standard_deflation.html', 'Fig 3.2 — The Gold Standard Deflation Problem')

. '<h2>3.3 Japan\'s Lost Decades</h2>

<p>Japan provides the modern case study. After the asset bubble collapse of 1989–91, Japan entered chronic deflation and near-zero growth. The Bank of Japan\'s inflation target (effectively 0–1% for most of the 1990s and 2000s) was too low relative to growth, pushing the yen into the asset state. Japanese households responded rationally: they saved. Cash earned real returns simply by sitting in a drawer. Velocity collapsed. The BoJ\'s adoption of a 2% target in 2013 was an explicit attempt to push the yen back into the currency state.</p>'
. cite('Bank of Japan, "Price Stability Target of 2 Percent," January 2013', 'https://www.boj.or.jp/en/mopo/outline/qqe.htm')
. g('14_japan_lost_decades.html', 'Fig 3.3 — Japan\'s Lost Decades')

. '<h2>3.4 Bitcoin: Permanent Asset State</h2>

<p>Bitcoin\'s protocol caps supply at 21 million tokens, ensuring permanent deflation in a growing economy. Bitcoin holders are rewarded for holding — the price has appreciated roughly 100x over the past decade — which means they are punished for spending. Laszlo Hanyecz\'s two pizzas, purchased for 10,000 BTC in May 2010, are the canonical illustration: those tokens would be worth hundreds of millions today. No rational actor spends a token that appreciates this fast. Bitcoin is, by protocol design, an asset. It is not and cannot be a currency.</p>'
. g('15_bitcoin_asset_state.html', 'Fig 3.4 — Bitcoin: Permanent Asset State')

. '<h2>3.5 The State Transition Map</h2>

<p>The state a token occupies is determined by one variable: the <strong>real holding cost</strong>, defined as π − g (nominal inflation rate minus real productivity growth rate). When π &lt; g, tokens drift to asset state. When π ≈ g, tokens remain currency. When π ≫ g, tokens enter wasting state.</p>'
. g('16_state_transition_map.html', 'Fig 3.5 — The State Transition Map'),
    ],

    // ─── CHAPTER 4 ─────────────────────────────────
    [
        'title' => 'Two Traits — Protocol and Medium',
        'num' => 4,
        'content' =>
'<h2>4.1 The Separation Principle</h2>

<p>Every currency has exactly two separable components. The <strong>protocol</strong> is the informational layer: unit of account, denomination rules, issuer identity. "Dollar," "pound," "bitcoin" are protocols existing in the shared belief system of network participants. The <strong>medium</strong> is the physical or electronic substrate: paper, metal, ledger entries, blockchain. The medium is the carrier. The protocol is the signal.</p>'
. g('17_protocol_vs_medium.html', 'Fig 4.1 — Protocol ≠ Medium')

. '<p><strong>These are separable.</strong> The USD protocol is expressed through paper notes, coins, bank entries, Fed balances, and USDC on blockchain simultaneously. Bitcoin, Ethereum, USDC, and USDT all use the same blockchain medium but run different protocols. Same carrier, different signals.</p>'
. g('18_same_medium_diff_protocols.html', 'Fig 4.2 — Same Medium, Different Protocols')

. '<h2>4.2 Why This Matters</h2>

<p><strong>Inflation is a protocol-level phenomenon, not a medium-level one.</strong> Bitcoin\'s failure as currency is not its blockchain medium — which is excellent — but its protocol: fixed supply producing permanent deflation. The British pound has survived for over 1,000 years by changing its medium repeatedly (metal → paper → electronic) while maintaining protocol continuity.</p>'
. g('19_british_pound_timeline.html', 'Fig 4.3 — The British Pound: 1,000 Years of Media')

. '<h2>4.3 Media Evolution Scorecard</h2>

<p>Each era\'s currency medium has a binding constraint — the single weakest dimension that limits adoption. Progress comes from solving that constraint, which then reveals the next one. Cattle\'s binding constraint was divisibility. Coins\' was verifiability. Paper\'s was counterfeiting. Electronic money\'s remaining constraint is political: who controls the protocol?</p>'
. g('20_media_scorecard.html', 'Fig 4.4 — Media Evolution Scorecard', 600)
. g('21_constraint_chain.html', 'Fig 4.5 — Each Era\'s Binding Constraint'),
    ],

    // ─── CHAPTER 5 ─────────────────────────────────
    [
        'title' => 'The Ten Dimensions',
        'num' => 5,
        'content' =>
'<h2>5.1 The Framework</h2>

<p>Each currency medium can be evaluated along ten dimensions that determine its fitness for enabling network flow: <strong>divisibility, uniformity, durability, portability, verifiability, stability, provenance, fidelity, network size,</strong> and <strong>intrinsic value</strong>. Each dimension has an optimal state, and no historical medium has scored perfectly on all ten until electronics.</p>'
. g('22_ten_dimensions.html', 'Fig 5.1 — The Ten Dimensions of Currency')

. '<h2>5.2 Scoring Historical Media</h2>

<p>Rating six major currency media — cattle, grain, shells, metal coins, paper notes, and electronic ledger entries — across all ten dimensions on a 5-point scale reveals a clear evolutionary trajectory. Each transition pushed aggregate dimensional fitness higher. Electronic money reaches near-perfection on the first nine dimensions.</p>'
. g('23_full_heatmap.html', 'Fig 5.2 — Scoring Historical Media', 650)
. g('24_fitness_over_time.html', 'Fig 5.3 — Dimensional Fitness Over Time')

. '<h2>5.3 The Electronic Optimum</h2>

<p>Electronic money scores near-perfectly on the first nine dimensions. The only dimension where it scores low is intrinsic value — and as the next chapter argues, that is actually optimal. Zero intrinsic value is a feature, not a flaw.</p>'
. cite('Network Capital framework, SSRN 3281845', 'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3281845')
. g('25_electronic_optimum_radar.html', 'Fig 5.4 — The Electronic Optimum'),
    ],

    // ─── CHAPTER 6 ─────────────────────────────────
    [
        'title' => 'The Paradox of Zero Intrinsic Value',
        'num' => 6,
        'content' =>
'<h2>6.1 The Inverse Law</h2>

<p><strong>The optimal currency medium has zero intrinsic value.</strong> This sounds counterintuitive. Shouldn\'t money be "backed" by something? The answer is no — and the reason is that intrinsic value creates a gravitational pull toward the asset state. When a currency\'s commodity value exceeds its face value, Gresham\'s Law kicks in: bad money drives out good. People hoard the valuable coins and spend the debased ones.</p>'
. g('26_inverse_law.html', 'Fig 6.1 — The Inverse Law of Currency')

. '<h2>6.2 Gresham\'s Law in Action</h2>

<p>When the US Mint reduced silver content in dimes and quarters in 1965, pre-1965 coins vanished from circulation almost overnight. Citizens melted or hoarded the silver coins and spent the new copper-nickel versions. The "good" money (silver) was driven out by the "bad" money (base metal) — exactly as Sir Thomas Gresham predicted in 1558.</p>'
. ref('Robert Mundell, "Uses and Abuses of Gresham\'s Law in the History of Money," <em>Columbia University</em>, 1998')
. g('27_greshams_law.html', 'Fig 6.2 — Gresham\'s Law in Action')

. '<h2>6.3 The Dollar\'s Paradox</h2>

<p>The dollar\'s purchasing power has declined 98% since 1913. But the US economy grew over 2,000%. The dollar succeeded <em>not despite</em> its depreciation but <em>partly because of it</em>. Gentle depreciation kept the dollar in the currency state — circulating, facilitating transactions, generating flow — rather than being hoarded as an asset.</p>'
. cite('Bureau of Labor Statistics CPI data; Bureau of Economic Analysis GDP data', 'https://www.bls.gov/data/inflation_calculator.htm')
. g('28_dollar_paradox.html', 'Fig 6.3 — The Dollar\'s Paradox'),
    ],

    // ─── CHAPTER 7 ─────────────────────────────────
    [
        'title' => 'The Convergence Principle',
        'num' => 7,
        'content' =>
'<h2>7.1 Winner-Take-Most Dynamics</h2>

<p>Currency networks exhibit powerful winner-take-most dynamics following Metcalfe\'s law: the value of a network is proportional to the square of its users. Fewer than 10 currency protocols account for 95% of global trade. The US dollar alone is involved in 88% of foreign exchange transactions.</p>'
. cite('BIS Triennial Central Bank Survey 2022', 'https://www.bis.org/statistics/rpfx22.htm')
. g('29_winner_take_most.html', 'Fig 7.1 — Winner-Take-Most')

. '<h2>7.2 The Network Dividend</h2>

<p>Analysis of 95 currency protocols serving 6 billion people reveals that currency value per node converges when normalised by GDP per capita. Larger networks generate more value per node. This is non-linear — the relationship is super-linear, meaning each additional user makes every existing user wealthier. This is the network dividend.</p>'
. cite('Network Capital analysis of 95 currencies, SSRN 3281845', 'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3281845')
. g('30_value_per_node.html', 'Fig 7.2 — Currency Value Per Node (95 Currencies)')

. '<h2>7.3 The Flywheel</h2>

<p>Network effects create a self-reinforcing flywheel: more adoption → more utility → more acceptance → more adoption. Once a currency protocol achieves critical mass, it becomes extremely difficult to displace. The dollar has maintained dominance for 80 years not because it is perfect, but because switching costs are enormous when the entire network has coordinated on a single protocol.</p>'
. g('31_network_flywheel.html', 'Fig 7.3 — The Network Effects Flywheel'),
    ],

    // ─── CHAPTER 8 ─────────────────────────────────
    [
        'title' => 'Hyperinflation — Five Cases',
        'num' => 8,
        'content' =>
'<h2>8.1 The Universal Pattern</h2>

<p>Every hyperinflation follows the same five-step pattern: <strong>productive capacity drops → government revenue falls → money printing fills the gap → inflation expectations unanchor → death spiral</strong>. The trigger varies — war, commodity collapse, political upheaval — but the mechanism is universal.</p>'
. g('32_five_step_pattern.html', 'Fig 8.1 — The Universal Five-Step Pattern')

. '<h2>8.2 Weimar Germany (1921–1923)</h2>

<p>After World War I, the Treaty of Versailles imposed crippling reparations payable in gold or foreign currency. The Weimar government printed marks to buy foreign currency for reparations. When France occupied the Ruhr Valley in 1923, the government ordered workers to strike and printed money to pay them. By November 1923, prices doubled every 3.7 days. A loaf of bread cost 200 billion marks. Workers were paid twice daily and ran to spend wages before prices rose again.</p>'
. cite('Steve H. Hanke and Nicholas Krus, "World Hyperinflations," <em>Cato Working Paper</em>, August 2012', 'https://www.cato.org/working-paper/world-hyperinflations')
. g('33_weimar.html', 'Fig 8.2 — Weimar: The Mark Dies')

. '<h2>8.3 Zimbabwe (2007–2009)</h2>

<p>Zimbabwe\'s hyperinflation began with the destruction of productive capacity through forced land redistribution in the early 2000s. Agricultural output collapsed. The government printed money to cover its budget. By November 2008, monthly inflation reached 79.6 billion percent. The Reserve Bank issued a 100-trillion-dollar note. The Zimbabwe dollar was abandoned; the government adopted a multi-currency system anchored by the US dollar.</p>'
. g('34_zimbabwe.html', 'Fig 8.3 — Zimbabwe: 100 Trillion Dollar Note')

. '<h2>8.4 Venezuela (2013–present)</h2>

<p>Venezuela\'s crisis combined oil price collapse, price controls that destroyed domestic production, and massive money printing. By 2018, annual inflation exceeded 1,000,000%. A 2.4kg chicken cost 14.6 million bolívars. The government attempted to launch a cryptocurrency (the Petro) backed by oil reserves, but a government-backed digital token cannot solve a trust crisis caused by the government.</p>'
. cite('IMF World Economic Outlook data; Banco Central de Venezuela')
. g('35_venezuela.html', 'Fig 8.4 — Venezuela: Oil Curse')

. '<h2>8.5 Hungary (1945–1946)</h2>

<p>The most extreme hyperinflation in recorded history. After World War II, with 40% of capital stock destroyed and Soviet reparation demands consuming half the budget, Hungary\'s monthly inflation peaked at 41.9 quadrillion percent. Prices doubled every 15.3 hours. The government issued a 100-quintillion pengő note — a number so large the note spelled it out in words rather than digits.</p>'
. g('36_hungary.html', 'Fig 8.5 — Hungary: Prices Double Every 15 Hours')

. '<h2>8.6 Comparative Analysis</h2>'
. g('37_five_cases_table.html', 'Fig 8.6 — Five Cases Side-by-Side', 480),
    ],

    // ─── CHAPTER 9 ─────────────────────────────────
    [
        'title' => 'The 27-Year Lifespan',
        'num' => 9,
        'content' =>
'<h2>9.1 The Mortality Data</h2>

<p>Analysis of 95 currency protocols reveals a median lifespan of approximately 27 years. The distribution is heavily right-skewed — a handful of currencies survive for centuries while the majority die young. This is a survival distribution, not a normal one.</p>'
. g('38_lifespan_histogram.html', 'Fig 9.1 — Currency Lifespan Distribution')

. '<h2>9.2 Causes of Death</h2>

<p>Currency protocols die for identifiable reasons. Hyperinflation is the leading cause — the wasting state — accounting for a large share of protocol deaths. Political dissolution (the issuing state ceases to exist), conquest, and voluntary adoption of a foreign protocol account for most of the remainder.</p>'
. g('39_how_protocols_die.html', 'Fig 9.2 — How Protocols Die')

. '<h2>9.3 The Survival Curve</h2>

<p>A Kaplan-Meier survival curve for currency protocols reveals a steep initial decline — roughly half of all currencies fail within their first 30 years — followed by a flattening tail. Currencies that survive past 50 years have substantially higher odds of reaching 100. Longevity breeds longevity, because network effects compound over time.</p>'
. g('40_survival_curve.html', 'Fig 9.3 — The Survival Curve')

. '<h2>9.4 What Survivors Share</h2>

<p>Long-lived currencies share common traits: institutional credibility, inflation near 2%, large network size, and willingness to adapt their medium while preserving protocol continuity. The British pound, the US dollar, and the Swiss franc have all survived major crises by adapting — changing their medium, adjusting their target, but maintaining the protocol\'s identity.</p>'
. cite('Analysis based on Network Capital dataset of 95 currencies, SSRN 3281845', 'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3281845')
. g('41_survivors.html', 'Fig 9.4 — Survivors and Their Crises'),
    ],

    // ─── CHAPTER 10 ────────────────────────────────
    [
        'title' => 'Crisis Protocols and Dollarisation',
        'num' => 10,
        'content' =>
'<h2>10.1 Three Paths When Currency Dies</h2>

<p>When a currency protocol fails, three paths emerge: <strong>dollarisation</strong> (adopt a foreign protocol), <strong>barter</strong> (direct exchange without any protocol), or <strong>parallel currencies</strong> (use multiple protocols simultaneously, letting users choose).</p>'
. g('42_three_paths.html', 'Fig 10.1 — When Your Currency Dies: Three Paths')

. '<h2>10.2 The Dollarised World</h2>

<p>Dozens of countries and territories use the US dollar or euro as their primary currency — either officially or de facto. Ecuador, El Salvador, Panama, Zimbabwe, and Kosovo are among the most prominent cases. Each chose to surrender monetary sovereignty in exchange for immediate protocol stability.</p>'
. cite('IMF Annual Report on Exchange Arrangements and Exchange Restrictions (AREAER)', 'https://www.imf.org/en/Publications/Annual-Report-on-Exchange-Arrangements-and-Exchange-Restrictions')
. g('43_dollarised_world.html', 'Fig 10.2 — The Dollarised World', 600)

. '<h2>10.3 The Dollarisation Paradox</h2>

<p>Dollarisation creates an immediate paradox: the country gains protocol stability but permanently surrenders the ability to set monetary policy appropriate to its own economic conditions. It imports the Federal Reserve\'s interest rate decisions, optimised for the American economy, not its own. The cure for a failed protocol is to adopt someone else\'s — but someone else\'s protocol is never a perfect fit.</p>'
. g('44_dollarisation_paradox.html', 'Fig 10.3 — The Dollarisation Paradox'),
    ],

    // ─── CHAPTER 11 ────────────────────────────────
    [
        'title' => 'The Accidental Target',
        'num' => 11,
        'content' =>
'<h2>11.1 The Origin Story</h2>

<p>In 1988, New Zealand\'s Finance Minister Roger Douglas mentioned "around 0 to 1 percent" inflation on live television. Reserve Bank Governor Don Brash nudged it to 0–2%. The number was, by Brash\'s own admission, essentially improvised.</p>

<blockquote>"The figure was plucked out of the air to influence the public\'s expectations."<cite>— Don Brash, Reserve Bank of New Zealand Governor, 1988</cite></blockquote>

<p>Within a decade, Canada (1991), the UK (1992), Sweden (1993), and Australia (1993) adopted similar targets. By 2025, over 60 central banks target approximately 2%. The accidental number became the global standard — not because of rigorous derivation, but because it <em>worked</em>.</p>'
. cite('Reserve Bank of New Zealand, "A History of Inflation Targeting," 2018', 'https://www.rbnz.govt.nz/monetary-policy')
. g('45_how_2pct_global.html', 'Fig 11.1 — How 2% Went Global')
. g('46_global_targets.html', 'Fig 11.2 — 60+ Central Banks Target ~2%', 600)

. '<h2>11.2 Three Arguments for Low Inflation</h2>

<p>Orthodox economics offers three justifications for a positive (rather than zero) inflation target: the <strong>zero lower bound</strong> (central banks need room to cut real rates below zero), <strong>measurement bias</strong> (CPI overstates true inflation by roughly 0.5–1%), and <strong>downward wage rigidity</strong> (workers resist nominal pay cuts, so mild inflation provides a lubricant for real wage adjustment).</p>

<p>These arguments are correct but incomplete. They explain why the target should be positive. They do not explain why it should be approximately 2%.</p>'
. g('47_three_arguments.html', 'Fig 11.3 — Three Arguments for Low Inflation')

. '<h2>11.3 The Network Equation</h2>

<p>This book offers a deeper explanation. The optimal inflation rate is not arbitrary — it emerges from network dynamics. Real growth is inherently deflationary: more goods chase the same tokens. The optimal inflation rate offsets this deflation to keep tokens in the currency state:</p>

<div class="equation">π* ≈ g + ε<div class="equation__label">where g = real productivity growth (~2% for advanced economies) and ε = buffer for measurement error (~0.5%)</div></div>

<p>For developed economies where g ≈ 2%, this yields π* ≈ 2–2.5%. The 2% target was an accident that landed on the equilibrium.</p>'
. g('48_network_equation.html', 'Fig 11.4 — The Network Equation', 550),
    ],

    // ─── CHAPTER 12 ────────────────────────────────
    [
        'title' => 'The Mathematics of Stability',
        'num' => 12,
        'content' =>
'<h2>12.1 The Flow Curve</h2>

<p>Network flow as a function of inflation follows an inverted U-curve. At the left extreme (deep deflation), flow approaches zero as all tokens are hoarded. At the right extreme (hyperinflation), flow also approaches zero as acceptance collapses. The peak — maximum flow — occurs where inflation approximately equals real productivity growth.</p>'
. g('49_flow_curve.html', 'Fig 12.1 — The Flow Curve (Inverted U)')

. '<h2>12.2 Agent-Based Simulation</h2>

<p>An agent-based model with rational agents choosing between holding cash and transacting under different inflation regimes confirms the theory. Agents update expectations adaptively. At π = 2% ≈ g + ε, agents transact at maximum rate because the holding cost is just slightly positive — enough to discourage hoarding but not enough to trigger flight.</p>

<p>At −2% deflation, steady-state flow settles at only 43% of maximum. At 0%, flow reaches 85%. At 2%, flow reaches 100%. At 5%, flow drops to 78%. At 15%, flow collapses to 18%.</p>'
. g('50_agent_simulation.html', 'Fig 12.2 — Agent Simulation Results')

. '<h2>12.3 The Critical Asymmetry</h2>

<p>Equal deviations from the optimum cause <strong>unequal damage</strong>. A 2 percentage point overshoot (4% inflation with 2% growth) reduces flow modestly. A 2 percentage point undershoot (0% inflation with 2% growth) reduces flow substantially more. Deflation is worse than equivalent inflation because it creates a self-reinforcing spiral: falling prices → deferred spending → lower demand → falling prices.</p>

<p>This asymmetry explains why ε > 0 — why the optimal target includes a small positive buffer. It is <strong>safer to lean slightly inflationary than slightly deflationary</strong>.</p>'
. g('51_asymmetry.html', 'Fig 12.3 — Deflation vs. Inflation')
. g('52_deflationary_spiral.html', 'Fig 12.4 — The Deflationary Spiral'),
    ],

    // ─── CHAPTER 13 ────────────────────────────────
    [
        'title' => 'Why 2% Wins',
        'num' => 13,
        'content' =>
'<h2>13.1 Cross-Country Evidence</h2>

<p>Countries with inflation in the 1–4% band consistently achieve higher real GDP growth than those with inflation below 1% or above 5%. The relationship is not linear — it follows the inverted-U shape predicted by the flow curve. The empirical Goldilocks zone for developed economies sits between approximately 1.5% and 3.5%.</p>'
. cite('IMF World Economic Outlook historical data; cross-country regression analysis', 'https://www.imf.org/en/Publications/WEO')
. g('53_regimes_vs_growth.html', 'Fig 13.1 — Inflation Regimes vs. Growth')

. '<h2>13.2 The Holding Cost</h2>

<p>At 0% inflation with 2% growth, the real holding cost of cash is −2% — cash appreciates. Rational agents hoard. At 2% inflation with 2% growth, the real holding cost is 0% — cash is neutral. At 4% inflation with 2% growth, the real holding cost is +2% — a modest nudge to invest or spend. The 2% target produces a holding cost close to zero: money is neither an investment nor a hot potato.</p>'
. g('54_holding_cost.html', 'Fig 13.2 — Real Holding Cost Comparison')

. '<h2>13.3 The Goldilocks Zone</h2>

<p>This is the full argument of the book, compressed into a single diagram. The optimal inflation rate sits in a narrow band — and the tails are asymmetric. The left tail (deflation toward asset state) is a gentle slope taking years to decades. The right tail (inflation toward wasting state) is a steep cliff taking months to protocol death.</p>

<p>Therefore ε > 0: it is <em>safer to lean slightly right</em>.</p>

<div class="equation">π* ≈ g + ε<div class="equation__label">For advanced economies: ~2% growth + ~0.5% buffer ≈ 2–2.5% optimal inflation</div></div>'
. g('55_goldilocks_zone.html', 'Fig 13.3 — The Goldilocks Zone'),
    ],

    // ─── CHAPTER 14 ────────────────────────────────
    [
        'title' => 'The End of Monetary Experimentation',
        'num' => 14,
        'content' =>
'<h2>14.1 2,000 Years of Experiments</h2>

<p>Humanity has been running monetary experiments for millennia. Fixed supply (gold standard) fails — chronic deflation starves the network of flow. Unconstrained supply (fiat without discipline) fails — hyperinflation destroys the protocol. The survivor: <strong>adaptive supply targeting low, stable inflation near the growth rate</strong>.</p>

<p>This is not a coincidence. It is convergent evolution. Different civilisations, different centuries, different technologies — all converging on the same narrow parameter space.</p>'
. g('56_grand_timeline.html', 'Fig 14.1 — 2,000 Years of Monetary Evolution')

. '<h2>14.2 Fixed vs. Adaptive: The Thermostat</h2>

<p>Bitcoin is the digital gold standard: excellent medium, wrong protocol. Its fixed supply ensures permanent deflation in a growing economy, locking it permanently in the asset state. Stablecoins grew from $0 to over $200 billion because they combine the electronic medium (blockchain) with an adaptive protocol (pegged to fiat currencies that target ~2%).</p>

<p>The analogy: Bitcoin is a house with no thermostat. The temperature is whatever the weather delivers. A well-managed fiat currency is a house with a thermostat set to a comfortable 2%. Both have the same walls and windows — but only one is liveable year-round.</p>'
. cite('CoinGecko stablecoin market cap data; Bitcoin whitepaper (Nakamoto, 2008)', 'https://www.coingecko.com/en/categories/stablecoins')
. g('57_fixed_vs_adaptive.html', 'Fig 14.2 — Fixed vs. Adaptive: The Thermostat')
. g('58_stablecoin_growth.html', 'Fig 14.3 — Stablecoin Growth'),
    ],

    // ─── CHAPTER 15 ────────────────────────────────
    [
        'title' => 'What Comes After',
        'num' => 15,
        'content' =>
'<h2>15.1 Three Scenarios for Growth</h2>

<p>π* ≈ g + ε means the optimal target is not fixed — it moves with g. If real productivity growth changes, the Goldilocks zone shifts.</p>

<p><strong>Scenario 1: AI acceleration.</strong> If artificial intelligence drives g to 4–5%, the optimal inflation target rises with it. Central banks would need to raise targets — a politically difficult but economically necessary adjustment.</p>

<p><strong>Scenario 2: Demographic decline.</strong> Ageing populations in Japan, Europe, and China may push g below 1%. The Goldilocks zone narrows and shifts left, making monetary policy harder to calibrate.</p>

<p><strong>Scenario 3: Climate disruption.</strong> Supply shocks from extreme weather create noise that the inflation target must filter. The ε buffer may need to widen to accommodate greater volatility in underlying growth rates.</p>'
. g('59_three_scenarios.html', 'Fig 15.1 — Three Scenarios for g')

. '<h2>15.2 CBDCs: The Next Medium</h2>

<p>Over 100 countries are developing Central Bank Digital Currencies — the same protocol, expressed through an upgraded medium. CBDCs represent the logical endpoint of the medium evolution: a government-issued token that is natively digital, programmable, and potentially privacy-preserving.</p>

<p>The medium is changing. The protocol question remains the same: at what rate should it depreciate? The answer this book provides — π* ≈ g + ε — does not depend on the medium. It holds for paper, electronic ledgers, and CBDCs alike.</p>'
. cite('Atlantic Council CBDC Tracker, updated 2025', 'https://www.atlanticcouncil.org/cbdctracker/')
. g('60_cbdc_status.html', 'Fig 15.2 — CBDC Global Status', 600)

. '<h2>15.3 Conclusion</h2>

<p>The 2% target was an accident. A finance minister said a number on television. A central bank governor rounded it up. Other central bankers copied each other. Economists rationalised afterward.</p>

<p>But the number works. It works because currency is a network protocol. Networks need flow to survive. Flow is maximised when inflation equals real growth plus a small positive buffer. Central banks found this rate by trial and error over 35 years. This book explains why: <strong>it is the rate at which money is neither an asset (too valuable to spend) nor a wasting resource (too costly to hold). It is just right.</strong></p>',
    ],
];


// ============================================
// Apply updates
// ============================================
$updated = 0;

foreach ($chapters as $ch) {
    $existing = get_page_by_title($ch['title'], OBJECT, 'chapter');

    if (!$existing) {
        // Try by chapter number
        $q = new WP_Query([
            'post_type'  => 'chapter',
            'meta_key'   => '_chapter_number',
            'meta_value' => $ch['num'],
            'posts_per_page' => 1,
        ]);
        if ($q->have_posts()) {
            $existing = $q->posts[0];
        }
    }

    if ($existing) {
        wp_update_post([
            'ID'           => $existing->ID,
            'post_content' => $ch['content'],
        ]);
        echo "   Updated Ch {$ch['num']}: {$ch['title']}\n";
        $updated++;
    } else {
        echo "   NOT FOUND Ch {$ch['num']}: {$ch['title']}\n";
    }
}

echo "\n$updated chapters updated with enriched content.\n";

// ============================================
// STEP 2: Flush rewrite rules (fixes broken links)
// ============================================
echo "\nFlushing rewrite rules...\n";
flush_rewrite_rules(true);
echo "Rewrite rules flushed.\n";

// ============================================
// STEP 3: Verify permalink structure
// ============================================
$structure = get_option('permalink_structure');
if ($structure !== '/%postname%/') {
    update_option('permalink_structure', '/%postname%/');
    flush_rewrite_rules(true);
    echo "Permalink structure fixed to /%postname%/\n";
} else {
    echo "Permalink structure OK: $structure\n";
}

// ============================================
// STEP 4: Verify all part terms exist and have correct slugs
// ============================================
echo "\nVerifying part terms...\n";
$expected_parts = [
    'part-i'   => ['Part I', 'The Nature of Money'],
    'part-ii'  => ['Part II', 'The Dimensions of Currency'],
    'part-iii' => ['Part III', 'When Protocols Die'],
    'part-iv'  => ['Part IV', 'The Goldilocks Rate'],
    'part-v'   => ['Part V', 'Implications and Futures'],
];

foreach ($expected_parts as $slug => $d) {
    $term = get_term_by('slug', $slug, 'book_part');
    if ($term) {
        echo "   ✓ $slug → {$term->name} ({$term->description})\n";
        $link = get_term_link($term);
        echo "     URL: $link\n";
    } else {
        echo "   ✗ $slug MISSING — creating...\n";
        wp_insert_term($d[0], 'book_part', ['slug' => $slug, 'description' => $d[1]]);
    }
}

// ============================================
// STEP 5: Verify all chapters are assigned to parts
// ============================================
echo "\nVerifying chapter → part assignments...\n";
$all_chapters = get_posts([
    'post_type'      => 'chapter',
    'posts_per_page' => -1,
    'orderby'        => 'meta_value_num',
    'meta_key'       => '_chapter_order',
    'order'          => 'ASC',
]);

foreach ($all_chapters as $chapter) {
    $num = get_post_meta($chapter->ID, '_chapter_number', true);
    $terms = wp_get_post_terms($chapter->ID, 'book_part');
    $part = !empty($terms) ? $terms[0]->slug : 'NONE';
    $url = get_permalink($chapter->ID);
    echo "   Ch $num: {$chapter->post_title} → $part → $url\n";
}

echo "\n=== Content enrichment complete ===\n";
echo "Flush your browser cache and visit the site.\n";
