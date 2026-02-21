<?php
/**
 * Content Import Script for The Goldilocks Rate
 *
 * USAGE: Place this file in your theme's inc/ directory.
 * Navigate to: WordPress Admin → Appearance → Import Book Content
 * Click the "Import" button to populate chapters, parts, and graphics.
 *
 * This script creates:
 * - 5 Book Parts (taxonomy terms)
 * - 16 Chapters (custom post type)
 * - Graphics metadata linked to each chapter
 */

// Add admin page for import
function goldilocks_import_admin_page() {
    add_theme_page(
        'Import Book Content',
        'Import Book Content',
        'manage_options',
        'goldilocks-import',
        'goldilocks_import_page'
    );
}
add_action('admin_menu', 'goldilocks_import_admin_page');

function goldilocks_import_page() {
    if (isset($_POST['goldilocks_do_import']) && check_admin_referer('goldilocks_import')) {
        goldilocks_run_import();
        echo '<div class="updated"><p>Book content imported successfully.</p></div>';
    }
    ?>
    <div class="wrap">
        <h1>Import Book Content</h1>
        <p>This will create all 5 parts, 16 chapters, and link the 60 interactive graphics.</p>
        <p><strong>Note:</strong> Ensure the graphics HTML files are in <code>wp-content/themes/goldilocks-rate/assets/graphics/</code> before importing.</p>
        <form method="post">
            <?php wp_nonce_field('goldilocks_import'); ?>
            <input type="hidden" name="goldilocks_do_import" value="1">
            <?php submit_button('Import Book Content'); ?>
        </form>
    </div>
    <?php
}

function goldilocks_run_import() {
    // ========================================
    // PARTS
    // ========================================
    $parts = [
        'part-i' => [
            'name' => 'Part I',
            'description' => 'The Nature of Money',
        ],
        'part-ii' => [
            'name' => 'Part II',
            'description' => 'The Dimensions of Currency',
        ],
        'part-iii' => [
            'name' => 'Part III',
            'description' => 'When Protocols Die',
        ],
        'part-iv' => [
            'name' => 'Part IV',
            'description' => 'The Goldilocks Rate',
        ],
        'part-v' => [
            'name' => 'Part V',
            'description' => 'Implications and Futures',
        ],
    ];

    foreach ($parts as $slug => $data) {
        if (!term_exists($slug, 'book_part')) {
            wp_insert_term($data['name'], 'book_part', [
                'slug'        => $slug,
                'description' => $data['description'],
            ]);
        }
    }

    // ========================================
    // CHAPTERS
    // ========================================
    $chapters = [
        // PART I: The Nature of Money
        [
            'title'    => 'What Is an Economy?',
            'number'   => '1',
            'order'    => 1,
            'part'     => 'part-i',
            'subtitle' => 'Economies are transaction networks. Every exchange creates a connection. Currency is the protocol that enables flow.',
            'graphics' => "01_atomic_transaction.html\n02_transaction_to_flow.html\n03_gdp_understates_flow.html\n04_velocity_of_money.html\n05_four_conditions.html\n06_coerced_flow_spectrum.html",
            'content'  => '<p>An economy is a network of transactions. Every time Alice pays Bob for a good or service, a connection forms between two nodes. The sum of all such connections — billions per day — constitutes the economic network.</p>

<p>The density of this network determines prosperity. Dense networks create more opportunities for specialisation, exchange, and innovation. Sparse networks trap participants in subsistence.</p>

<p>Currency is the protocol that enables these connections. Without a shared medium of exchange, each transaction requires a double coincidence of wants — Alice must have what Bob wants, and vice versa, at the same time. Currency eliminates this constraint, increasing potential connections by orders of magnitude.</p>

<h2>The Four Conditions for Flow</h2>

<p>For transactions to occur, four conditions must be met simultaneously: willingness (both parties want to trade), information (both know what they\'re getting), cost (the transaction cost is low enough to justify it), and medium (a shared protocol exists to denominate and settle).</p>

<p>When any condition fails, flow stops. Coercion can force flow (taxation, corruption), but willing flow — voluntary exchange between parties who both benefit — is the foundation of sustainable economic growth.</p>',
        ],
        [
            'title'    => 'Everything Is a Potential Currency',
            'number'   => '2',
            'order'    => 2,
            'part'     => 'part-i',
            'subtitle' => 'From cattle to blockchain. Any good with economic utility can serve as money — what matters is the protocol it embodies.',
            'graphics' => "07_debt_not_barter.html\n08_currency_timeline.html\n09_cowrie_network.html\n10_debasement_cycle.html\n11_electronic_optimum.html",
            'content'  => '<p>Any good with economic utility can serve as a medium of exchange. Salt sustained Roman commerce — the word "salary" derives from <em>salarium</em>. Beaver pelts denominated the Hudson\'s Bay Company\'s trade network for two centuries. Cowrie shells circulated across Africa and Asia. Cigarettes became currency in World War II prisoner-of-war camps.</p>

<p>What determines whether a good functions as currency is not its intrinsic properties but its expected behaviour in the hands of its holder.</p>

<h2>Before Money: Debt, Not Barter</h2>

<p>The standard economics textbook tells a story: first there was barter, then money emerged to solve the double coincidence problem. David Graeber\'s research suggests the opposite. Before formal currency, communities ran on informal debt — social credit networks where obligations were tracked by memory and reputation. Currency formalised these debts into transferable tokens.</p>

<h2>10,000 Years of Media</h2>

<p>The physical expression of currency has evolved through distinct eras: cattle and grain in prehistory, metal coins in antiquity, paper notes in the medieval period, and electronic ledger entries today. Each transition improved on the dimensions that matter: divisibility, portability, verifiability, and durability.</p>',
        ],
        [
            'title'    => 'The Three States of Currency Protocol',
            'number'   => '3',
            'order'    => 3,
            'part'     => 'part-i',
            'subtitle' => 'Every token exists as asset, currency, or wasting consumable. Inflation determines which state.',
            'graphics' => "12_three_states.html\n13_gold_standard_deflation.html\n14_japan_lost_decades.html\n15_bitcoin_asset_state.html\n16_state_transition_map.html",
            'content'  => '<p>Every economic good used as a medium of exchange exists, at every moment, in one of three states.</p>

<p><strong>Asset state:</strong> The holder expects the good to increase in value over time. Rational behaviour is to hold. Tokens are removed from circulation. Network flow declines. Gold bars, Bitcoin, and silver coins after their melt value exceeded face value are examples.</p>

<p><strong>Currency state:</strong> The holder expects the good to retain roughly stable value, or to decline mildly. The holding cost is low enough to accept but high enough to discourage hoarding. Tokens circulate. Flow is maximised. This is the Goldilocks state.</p>

<p><strong>Wasting state:</strong> The holder expects the good to lose value rapidly. Velocity spikes but acceptance collapses. The network enters a death spiral. Zimbabwe dollars in 2008 and the Venezuelan bolívar are examples.</p>

<h2>Inflation Determines the Transition</h2>

<p>The state a token occupies is determined by one variable: the real holding cost, which is the nominal inflation rate minus the real productivity growth rate (π − g). When π < g, tokens drift into asset state. When π ≈ g, they remain as currency. When π ≫ g, they enter the wasting state.</p>',
        ],
        [
            'title'    => 'Two Traits — Protocol and Medium',
            'number'   => '4',
            'order'    => 4,
            'part'     => 'part-i',
            'subtitle' => 'Every currency has exactly two separable components: the informational protocol and the physical medium.',
            'graphics' => "17_protocol_vs_medium.html\n18_same_medium_diff_protocols.html\n19_british_pound_timeline.html\n20_media_scorecard.html\n21_constraint_chain.html",
            'content'  => '<p>Every currency has exactly two components. The <strong>protocol</strong> is the informational layer: the unit of account, the denomination rules, the issuer identity, the legal tender status. "Dollar," "pound," "bitcoin" are protocols. They exist in the intersubjective — in the shared belief system of the network\'s participants.</p>

<p>The <strong>medium</strong> is the physical or electronic substrate: paper, metal, electronic ledger entries, blockchain records, shells, stones. The medium is the carrier. The protocol is the signal.</p>

<p>These are separable. The USD protocol is simultaneously expressed through paper notes, metal coins, bank ledger entries, Federal Reserve digital balances, and USDC stablecoins on blockchain. Each medium has different properties, but they all express the same protocol.</p>

<h2>Why This Matters</h2>

<p>Inflation is a protocol-level phenomenon, not a medium-level one. This distinction clarifies Bitcoin\'s failure as a currency. The problem is not its blockchain medium — which is excellent. The problem is its protocol: a fixed supply of 21 million tokens that produces permanent deflation in a growing economy.</p>',
        ],

        // PART II: The Dimensions of Currency
        [
            'title'    => 'The Ten Dimensions',
            'number'   => '5',
            'order'    => 5,
            'part'     => 'part-ii',
            'subtitle' => 'Divisibility, uniformity, durability, portability, verifiability, stability, provenance, fidelity, network size, and intrinsic value.',
            'graphics' => "22_ten_dimensions.html\n23_full_heatmap.html\n24_fitness_over_time.html\n25_electronic_optimum_radar.html",
            'content'  => '<p>Every currency medium can be evaluated along ten dimensions. These determine its fitness — how well it serves the functions of money.</p>

<p><strong>Divisibility:</strong> Can it be broken into small units? <strong>Uniformity:</strong> Is every unit identical? <strong>Durability:</strong> Does it survive handling? <strong>Portability:</strong> Can it move cheaply? <strong>Verifiability:</strong> Can you confirm it\'s real? <strong>Stability:</strong> Is its value predictable? <strong>Provenance:</strong> Can you trace its history? <strong>Fidelity:</strong> Is counterfeiting hard? <strong>Network size:</strong> How many people accept it? <strong>Intrinsic value:</strong> Does it have value beyond its monetary function?</p>

<p>Electronic money scores near-perfectly on the first nine dimensions. Infinite divisibility, perfect uniformity, zero degradation, instant portability, cryptographic verification. The only dimension where it scores low is intrinsic value — and as we\'ll see, that\'s actually optimal.</p>',
        ],
        [
            'title'    => 'The Paradox of Zero Intrinsic Value',
            'number'   => '6',
            'order'    => 6,
            'part'     => 'part-ii',
            'subtitle' => 'Zero intrinsic value is a feature, not a flaw. It maximises the network signal by eliminating the commodity noise.',
            'graphics' => "26_inverse_law.html\n27_greshams_law.html\n28_dollar_paradox.html",
            'content'  => '<p>The most counterintuitive finding: the optimal intrinsic value for a currency medium is zero. Currency with intrinsic value creates a permanent tension between its commodity use and its monetary use. When the commodity value rises above face value, Gresham\'s Law kicks in — good money is hoarded, bad money circulates.</p>

<p>This is exactly what happened with US silver coins after 1965. When silver\'s commodity price exceeded the coins\' face value, they disappeared from circulation. The "bad" copper-clad coins drove out the "good" silver ones.</p>

<p>The dollar\'s purchasing power has declined by 98% since 1913. By commodity standards, this is catastrophic failure. But the US economy has grown by over 2,000% in the same period. The dollar succeeded not despite its depreciation but partly because of it — the steady decline kept tokens in the currency state, maximising flow.</p>',
        ],

        // PART III: When Protocols Die
        [
            'title'    => 'The Convergence Principle',
            'number'   => '7',
            'order'    => 7,
            'part'     => 'part-iii',
            'subtitle' => 'Winner-take-most dynamics. Network effects drive currency markets toward monopoly.',
            'graphics' => "29_winner_take_most.html\n30_value_per_node.html\n31_network_flywheel.html",
            'content'  => '<p>Currency networks exhibit powerful winner-take-most dynamics. The value of a currency to each user grows with the number of other users — classic network effects following Metcalfe\'s law. This creates a flywheel: more adoption increases utility, which increases acceptance, which drives more adoption.</p>

<p>The result is extreme concentration. Fewer than 10 currency protocols account for 95% of global trade. The USD alone denominates over 70% of bilateral international trade. This isn\'t imperial imposition — it\'s network economics. The most connected protocol wins.</p>

<p>The average currency protocol survives only 27 years. Most die not from external conquest but from internal protocol failure — typically hyperinflation that pushes tokens into the wasting state.</p>',
        ],
        [
            'title'    => 'Hyperinflation — Five Cases',
            'number'   => '8',
            'order'    => 8,
            'part'     => 'part-iii',
            'subtitle' => 'Weimar, Zimbabwe, Venezuela, Hungary, and the universal five-step pattern of currency collapse.',
            'graphics' => "32_five_step_pattern.html\n33_weimar.html\n34_zimbabwe.html\n35_venezuela.html\n36_hungary.html\n37_five_cases_table.html",
            'content'  => '<p>Every hyperinflation follows the same five-step pattern: productive capacity drops, government revenue falls, money printing fills the gap, inflation expectations become unanchored, and the currency enters a self-reinforcing death spiral.</p>

<p>Weimar Germany (1921–1923): The mark lost all value in 26 months. At peak, prices doubled every 3.7 days. Zimbabwe (2007–2009): Culminated in the 100 trillion dollar note. Venezuela (2016–present): Oil price collapse triggered fiscal crisis. Hungary (1945–1946): The all-time record — prices doubled every 15 hours.</p>

<p>The cause is always the same: the protocol\'s inflation rate exceeds the threshold where holders flee to alternatives. The mechanism is network abandonment — participants switch to a competing protocol (usually the dollar), and the original network collapses.</p>',
        ],
        [
            'title'    => 'The 27-Year Lifespan',
            'number'   => '9',
            'order'    => 9,
            'part'     => 'part-iii',
            'subtitle' => 'Most currency protocols die young. The survival curve reveals which traits predict longevity.',
            'graphics' => "38_lifespan_histogram.html\n39_how_protocols_die.html\n40_survival_curve.html\n41_survivors.html",
            'content'  => '<p>Analysis of 95 currency protocols reveals a median lifespan of approximately 27 years. The distribution is heavily right-skewed — a few survivors (the pound, the dollar, the yen) persist for centuries, while most protocols die within decades.</p>

<p>The causes of death cluster into categories: hyperinflation and fiscal collapse, political dissolution (the Soviet ruble, the Yugoslav dinar), conquest and occupation, and voluntary surrender to a stronger protocol (dollarisation).</p>

<p>The survivors share common traits: institutional credibility, inflation management near the 2% target, large network size creating self-reinforcing stability, and adaptation — willingness to evolve the protocol without breaking the network.</p>',
        ],
        [
            'title'    => 'Crisis Protocols and Dollarisation',
            'number'   => '10',
            'order'    => 10,
            'part'     => 'part-iii',
            'subtitle' => 'When your currency dies, three paths emerge: dollarisation, barter, or parallel currencies.',
            'graphics' => "42_three_paths.html\n43_dollarised_world.html\n44_dollarisation_paradox.html",
            'content'  => '<p>When a currency protocol fails, populations face three options. <strong>Dollarisation:</strong> adopt a foreign protocol wholesale. Ecuador, El Salvador, Zimbabwe all replaced their currencies with the USD. <strong>Barter:</strong> revert to direct exchange, accepting massive efficiency loss. <strong>Parallel currencies:</strong> maintain the dying protocol for small transactions while using a foreign protocol for savings and large purchases.</p>

<p>The dollarisation paradox: adopting the dollar provides immediate stability but permanently surrenders monetary sovereignty. The adopting country cannot set interest rates, cannot act as lender of last resort, and cannot use monetary policy to respond to local economic shocks. It\'s trading protocol control for network access.</p>',
        ],

        // PART IV: The Goldilocks Rate
        [
            'title'    => 'The Accidental Target',
            'number'   => '11',
            'order'    => 11,
            'part'     => 'part-iv',
            'subtitle' => 'How a TV interview in New Zealand in 1988 became the global standard for monetary policy.',
            'graphics' => "45_how_2pct_global.html\n46_global_targets.html\n47_three_arguments.html\n48_network_equation.html",
            'content'  => '<p>In 1988, New Zealand\'s Finance Minister Roger Douglas mentioned "around 0 to 1 percent" inflation as a goal during a television interview. Reserve Bank Governor Don Brash, tasked with implementing this, negotiated the target up to 0–2%. The midpoint — effectively 1% — was later relaxed to a 1–3% band, centering on 2%.</p>

<p>Within a decade, Canada, the UK, Sweden, and Australia adopted similar targets. By 2025, over 60 central banks target approximately 2%. The convergence was not coordinated — it was emergent. Each central bank independently arrived at the same number.</p>

<h2>The Network Equation</h2>

<p>We propose this convergence is not accidental. The flow-maximising inflation rate for a currency network is: π* ≈ g + ε, where g is real productivity growth and ε is a small buffer for measurement error and wage rigidity. For developed economies with g ≈ 2%, this yields π* ≈ 2–2.5%.</p>',
        ],
        [
            'title'    => 'The Mathematics of Stability',
            'number'   => '12',
            'order'    => 12,
            'part'     => 'part-iv',
            'subtitle' => 'The flow curve, agent-based simulation, and the asymmetry between deflation and inflation.',
            'graphics' => "49_flow_curve.html\n50_agent_simulation.html\n51_asymmetry.html\n52_deflationary_spiral.html",
            'content'  => '<p>Network flow as a function of inflation follows an inverted U-curve. Flow rises as inflation increases from deep deflation (tokens trapped in asset state), peaks in the Goldilocks zone near π = g, then declines as inflation rises further (tokens flee to the wasting state).</p>

<p>An agent-based simulation confirms this shape. Heterogeneous agents with different time preferences, risk tolerances, and switching costs participate in a currency network. The simulation sweeps inflation from −2% to +15% and measures total flow at each level. Maximum flow consistently occurs near π = g + ε.</p>

<h2>The Critical Asymmetry</h2>

<p>The curve is not symmetric. Equal deviations from the optimum cause unequal damage. A 2% undershoot (deflation) reduces flow more than a 2% overshoot (moderate inflation). Deflation creates a self-reinforcing spiral: falling prices reward holding, reduced spending lowers prices further, repeat. Inflation must exceed a higher threshold before the same feedback loop kicks in.</p>',
        ],
        [
            'title'    => 'Why 2% Wins',
            'number'   => '13',
            'order'    => 13,
            'part'     => 'part-iv',
            'subtitle' => 'Cross-country evidence, holding cost analysis, and the Goldilocks zone defined.',
            'graphics' => "53_regimes_vs_growth.html\n54_holding_cost.html\n55_goldilocks_zone.html",
            'content'  => '<p>Cross-country data confirms the theoretical prediction. Countries with inflation in the 1–4% band consistently achieve higher real growth than those with deflation or high inflation. The relationship is not linear — it\'s a plateau with steep drop-offs on either side.</p>

<p>The real holding cost at different targets tells the story. At 0% inflation with 2% growth, holders gain 2% annually — tokens drift to asset state. At 2% inflation with 2% growth, the real holding cost is zero — the Goldilocks zone. At 4% inflation, the 2% real cost is noticeable but tolerable.</p>

<p>The Goldilocks zone is not a point but a band: approximately 1.5% to 3.5% for developed economies, shifting upward for higher-growth economies. The zone is defined by the asymmetric tolerance: the upper bound is where acceptance begins to erode; the lower bound is where hoarding incentives become material.</p>',
        ],

        // PART V: Implications and Futures
        [
            'title'    => 'The End of Monetary Experimentation',
            'number'   => '14',
            'order'    => 14,
            'part'     => 'part-v',
            'subtitle' => '2,000 years of experiments, the thermostat analogy, and why stablecoins validate the theory.',
            'graphics' => "56_grand_timeline.html\n57_fixed_vs_adaptive.html\n58_stablecoin_growth.html",
            'content'  => '<p>Two thousand years of monetary history can be read as a series of experiments converging on the same answer. Fixed supply (gold standard) fails because it produces deflation in a growing economy. Unconstrained supply (fiat without discipline) fails because it produces hyperinflation. The surviving protocol design is adaptive supply targeting low, stable inflation — the thermostat model.</p>

<p>Bitcoin represents a return to the fixed-supply experiment. Its protocol is the digital equivalent of the gold standard: excellent medium, wrong protocol. The market has already rendered its verdict — stablecoins (USDC, USDT) have grown from zero to over $200 billion precisely because they combine the electronic medium with an adaptive protocol pegged to established currencies.</p>

<p>This is the theory in action: the market converges on the protocol that maximises flow, expressed through the medium that maximises dimensional fitness.</p>',
        ],
        [
            'title'    => 'What Comes After',
            'number'   => '15',
            'order'    => 15,
            'part'     => 'part-v',
            'subtitle' => 'Three scenarios for growth, CBDC status worldwide, and the future of the Goldilocks rate.',
            'graphics' => "59_three_scenarios.html\n60_cbdc_status.html",
            'content'  => '<p>The Goldilocks rate is not fixed at 2% — it\'s fixed at π* ≈ g + ε. If g changes, the optimal target changes with it. Three scenarios illustrate the range.</p>

<p><strong>AI acceleration:</strong> If artificial intelligence drives productivity growth to 4–5%, the optimal inflation target rises correspondingly. Central banks would need to accept higher inflation as a feature of faster growth, not a failure of policy.</p>

<p><strong>Demographic decline:</strong> Ageing populations in Europe, Japan, and China may push g below 1%. The optimal target falls, and the zero lower bound becomes a binding constraint — the Goldilocks zone shrinks.</p>

<p><strong>Climate disruption:</strong> Supply shocks from extreme weather create inflationary pressure unrelated to monetary policy. The challenge is distinguishing supply-driven inflation (which the target should accommodate) from demand-driven inflation (which it should offset).</p>

<h2>CBDCs: The Next Medium</h2>

<p>Over 100 countries are developing Central Bank Digital Currencies. CBDCs represent the next medium evolution — maintaining existing protocols while upgrading the substrate to fully electronic. The protocol stays the same. Only the medium changes.</p>',
        ],
    ];

    // ========================================
    // CREATE CHAPTERS
    // ========================================
    foreach ($chapters as $ch) {
        // Check if chapter already exists
        $existing = get_page_by_title($ch['title'], OBJECT, 'chapter');
        if ($existing) continue;

        $post_id = wp_insert_post([
            'post_type'    => 'chapter',
            'post_title'   => $ch['title'],
            'post_content' => $ch['content'],
            'post_excerpt' => $ch['subtitle'],
            'post_status'  => 'publish',
        ]);

        if (!is_wp_error($post_id)) {
            update_post_meta($post_id, '_chapter_number', $ch['number']);
            update_post_meta($post_id, '_chapter_subtitle', $ch['subtitle']);
            update_post_meta($post_id, '_chapter_order', $ch['order']);
            update_post_meta($post_id, '_chapter_graphics', $ch['graphics']);

            // Assign part taxonomy
            $term = get_term_by('slug', $ch['part'], 'book_part');
            if ($term) {
                wp_set_post_terms($post_id, [$term->term_id], 'book_part');
            }
        }
    }

    // Flush rewrite rules
    flush_rewrite_rules();
}
