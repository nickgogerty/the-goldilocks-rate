# THE GOLDILOCKS RATE — Economic Argument Audit

**Prepared by: Prof. Marcus Webb, Economics Editor**
**Date: 21 February 2026**

---

## 1. ARGUMENT AUDIT: Major Claims Tested

### 1.1 "Currency Is Information"

**Claim**: Currency value is entirely informational — 100% of purchasing power derives from network expectations about future acceptance, not from physical backing or intrinsic commodity value.

**Assessment: STRONG**

This claim is well-supported and aligns with established monetary theory, though the manuscript does not adequately cite the lineage. The proposition echoes:

- Kiyotaki & Wright (1989, 1993) on money as a self-fulfilling equilibrium in search models
- Searle's (1995) concept of institutional facts and collective intentionality
- Tobin's (1963) critique of commodity-backed money
- The post-1971 empirical record: fiat currencies function despite zero commodity backing

**Strengths**: The $100 bill example (costs $0.12 to produce, carries $100 of purchasing power) is vivid and correct. The protocol/medium separation is a genuine analytical contribution that clarifies persistent confusions in crypto discourse.

**Weaknesses**: The claim overstates novelty. The idea that money is a social convention with informational properties is standard in New Keynesian and search-theoretic monetary economics (Lagos & Wright 2005, Williamson & Wright 2010). The manuscript should acknowledge this lineage more explicitly while showing what the network framing adds beyond existing models.

**Rating: Strong** — Defensible claim, but needs better citation of intellectual antecedents.

---

### 1.2 "Three States: Asset, Currency, Wasting"

**Claim**: Every currency exists in one of three states — asset (deflationary, hoarded), currency (mild inflation, flowing), or wasting (hyperinflationary, rejected) — determined by the real holding cost (pi - g).

**Assessment: STRONG**

This is the manuscript's best contribution. The three-state framework is:

- **Intuitive**: Maps cleanly onto observed behavior (Bitcoin hoarding, USD circulation, Zimbabwe rejection)
- **Analytically useful**: Collapses a complex behavioral continuum into actionable categories
- **Empirically grounded**: Every historical example cited (gold standard deflation, Japan's lost decades, Weimar, Zimbabwe, Venezuela) fits the framework

**Precedents**: The framework has partial antecedents in:
- Mundell's (1963) analysis of inflation and optimal currency areas
- Friedman's (1969) "Optimum Quantity of Money" which argued for the Friedman Rule (deflation equal to the real interest rate)
- Bailey's (1956) welfare cost of inflation analysis

**What's genuinely new**: The insight that the state is determined by a *single variable* (pi - g) is a simplification that works remarkably well. The "asset state" framing of Bitcoin is novel and powerful — it reframes Bitcoin's appreciation not as success but as protocol dysfunction. The asymmetry observation (wasting-state transitions are sudden and self-reinforcing; asset-state transitions are gradual and partially self-correcting) is important and under-theorized in existing literature.

**Weaknesses**:
1. The boundaries between states are not formally defined. At what threshold does "currency" become "wasting"? The text says the band is "2-3 percentage points wide in either direction" — this needs more precision and ideally empirical calibration.
2. The framework treats all agents as homogeneous in their state-transition thresholds. In reality, different agents (pension funds, day laborers, multinational corporations) have very different tolerances for real holding costs.
3. There is no formal model of the transition dynamics. The claim that wasting-state transitions are sudden deserves a formal treatment (perhaps drawing on phase-transition models from statistical mechanics or threshold models from epidemiology).

**Rating: Strong** — The manuscript's most original and defensible contribution.

---

### 1.3 "pi* approximately equals g + epsilon"

**Claim**: The flow-maximizing inflation rate equals real productivity growth plus a small buffer. For developed economies with g approximately 2%, this yields pi* approximately 2-2.5%.

**Assessment: ADEQUATE — bordering on Strong, but needs more formal rigor**

**Mathematical soundness**: The logic is clean:
- Real holding cost = pi - g
- Flow is maximized when real holding cost = 0
- Therefore pi* = g
- Plus epsilon for the deflation asymmetry

This is internally consistent and the intuition is correct. The equation is essentially a restatement of the Friedman Rule's logic but with the opposite sign (Friedman argued for pi = -r, i.e., deflation; Gogerty argues for pi = g, i.e., mild inflation). The disagreement with Friedman is substantive and the manuscript's position is arguably better supported by empirical evidence.

**Empirical validation**: This is the weak point. The claim rests on:
1. An agent-based simulation (1,000 agents, sweep from -2% to +15%) — described but not published or peer-reviewed
2. A qualitative comparison table of inflation regimes and outcomes
3. The observation that 60+ central banks converge on approximately 2%

What's missing:
- **Formal econometric evidence.** There is no regression of GDP growth or flow measures on inflation rates across countries and time periods. This would be the standard evidentiary bar for an empirical claim of this magnitude.
- **The agent-based simulation is a black box.** The text describes results but provides no model specification, no parameter sensitivity analysis, no comparison with alternative agent decision rules. An appendix with the model equations, calibration, and robustness checks is essential.
- **The epsilon term is hand-waved.** "Roughly 0-0.5%" is not a derivation; it is a guess. The deflation asymmetry argument is correct in direction but the magnitude of epsilon should be derived from the model or estimated empirically.
- **Growth rates vary.** If pi* = g + epsilon, then China (g approximately 5-6%) should target 5-6% inflation, India (g approximately 6-7%) should target 6-7%, and Japan (g approximately 0.5-1%) should target 0.5-1%. The manuscript acknowledges this in Chapter 15 but does not confront its implications head-on: most developing-country central banks *do not* target their growth rate. India targets 4%, China targets approximately 3%, Brazil targets 3-3.25%. Are these suboptimal? The manuscript should address this directly.

**Rating: Adequate** — Correct in direction, persuasive in logic, but under-evidenced by the standards of a serious economic argument.

---

### 1.4 "27-Year Average Lifespan"

**Claim**: The average currency protocol survives only 27 years, drawn from the Network Capital dataset of 95 currencies serving 6 billion people.

**Assessment: ADEQUATE — but methodologically vulnerable**

**Concerns**:

1. **Sample definition.** What counts as a "currency protocol"? The text notes that even the US dollar has been "substantially reformed multiple times" and the pound has been "fundamentally redesigned." If the post-1971 fiat dollar is a different protocol from the pre-1971 Bretton Woods dollar, then the dollar's lifespan is approximately 55 years (1971-2026), not 234 years (1792-2026). Conversely, if we count continuity of name and issuer, then many "dead" currencies are simply renamed or redenominated versions of living ones. The definitional choice drives the statistic.

2. **Survivor bias / selection bias.** The sample of 95 "active" protocols is a snapshot of survivors. To calculate average lifespan, you also need the birth and death dates of all *extinct* protocols. If the 95 active currencies are the survivors, and they are still living, then 27 years is likely an underestimate of the true mean lifespan (because the survivors haven't died yet — right-censoring). If the 27-year figure includes both living and dead currencies, how was the death date defined for living currencies?

3. **Sample size.** 95 currencies is a reasonable but not large sample. Given the heterogeneity of political, geographic, and economic conditions across these 95 cases, the confidence interval around "27 years" could be enormous. Is the median reported? The distribution shape matters: if the distribution is bimodal (many die young, survivors live long), the mean is misleading.

4. **Attribution.** The claim is attributed to "Network Capital Working Paper (SSRN 3281845)" — but this is the author's own paper. Self-citation as the sole source for a central empirical claim is a vulnerability. Independent validation from IMF, BIS, or academic sources would substantially strengthen this.

**Rating: Adequate** — Arresting statistic, probably directionally correct, but methodologically exposed. Needs a detailed methodological appendix.

---

### 1.5 "Zero Intrinsic Value Is Optimal"

**Claim**: The best money has zero intrinsic value, because non-zero intrinsic value creates gravitational pull toward the asset state (Gresham's Law mechanism).

**Assessment: STRONG**

This is one of the manuscript's strongest arguments. The logic is airtight:
- If medium has intrinsic value > face value, tokens exit circulation (asset state)
- Historical evidence: silver coins post-1965, gold hoarding, cattle consumption
- The progression from high-intrinsic (cattle) to zero-intrinsic (electronic fiat) is empirically observable

**Counter-examples that should be addressed**:
1. **Gold's persistent role.** Central banks still hold approximately $2 trillion in gold reserves. If zero intrinsic value is optimal, why do sophisticated actors hoard an intrinsic-value commodity as a reserve asset? The manuscript should distinguish between the *circulating medium* (where zero intrinsic value is optimal) and the *reserve asset* (where intrinsic value may serve as a credibility anchor for the protocol).
2. **Commodity-backed stablecoins.** Tether Gold (XAUT) and Paxos Gold (PAXG) are gold-backed tokens that circulate as currency. They combine intrinsic value with medium-of-exchange function. Are they counter-examples or exceptions that prove the rule?
3. **The "nothing backing it" vulnerability.** The manuscript correctly notes that fiat's zero intrinsic value is a strength, but it should also acknowledge that this makes fiat currencies entirely dependent on institutional credibility. When institutions fail (as in hyperinflationary cases), the zero-intrinsic-value currency goes to zero. Gold doesn't go to zero. This is the legitimate kernel of truth in the gold bug's argument, and the manuscript should engage with it rather than dismissing it.

**Rating: Strong** — Analytically sound, historically supported. Needs engagement with counter-examples.

---

### 1.6 "Currency as Search Function Optimizer"

**Claim (from new Chapter 2)**: Currency is best understood not as a "medium of exchange" but as a search function optimizer that collapses the search space from N-squared to N.

**Assessment: STRONG — the manuscript's second-best contribution**

This reframing is genuinely illuminating. It connects monetary economics to search theory (Diamond 1982, Mortensen & Pissarides 1994) and network theory in a way that is accessible and analytically powerful.

**Strengths**:
- The N-squared to N compression is mathematically correct and vivid
- The "triple coincidence" framing (counterparty, time, value) is a genuine improvement over the textbook "double coincidence of wants"
- The positive externality argument is well-constructed: currency is indeed one of the rare goods where each additional user benefits all existing users
- The "inflation as operating cost of the search function" metaphor is novel and persuasive

**Weaknesses**:
1. **The N-squared claim is an upper bound, not a realistic estimate.** In practice, barter economies develop local networks, repeated trading relationships, and commodity intermediaries (proto-currencies). The actual search cost is much less than N-squared. The manuscript should acknowledge this and note that N-squared is the theoretical worst case.
2. **The star topology metaphor oversimplifies.** Currency does not literally reduce the network to a star topology — agents still must find specific counterparties for specific goods. Currency reduces the *monetary* matching problem but not the *product* matching problem. You still need to find someone selling bread; you just don't need them to also want apples.
3. **The connection to Kiyotaki-Wright search models is not cited.** This is a significant omission. The search-theoretic approach to money is a well-established field, and the manuscript's contribution should be positioned within it.

**Rating: Strong** — Genuinely useful reframing, but needs to cite the existing search-theoretic literature.

---

## 2. EVIDENCE GAPS

| # | Gap | Severity | Recommendation |
|---|-----|----------|----------------|
| E1 | Agent-based simulation not published or specified | **Critical** | Publish model code, equations, parameter sensitivity. Without this, the pi* = g + epsilon claim lacks its primary supporting evidence. |
| E2 | No econometric cross-country panel regression | **Critical** | Run panel regression of flow/growth on inflation rate for 50+ countries over 30+ years. This is the standard evidence bar for the central claim. |
| E3 | Network Capital paper (SSRN 3281845) is self-cited as sole source for the 27-year statistic | **Major** | Cross-validate with IMF IFS database, BIS currency histories, or Reinhart & Rogoff's dataset. |
| E4 | Epsilon term (0-0.5%) is asserted, not derived | **Major** | Derive from model or estimate from data. Connect to the existing literature on the welfare cost of inflation (Bailey 1956, Lucas 2000). |
| E5 | No formal model of state transitions or their dynamics | **Major** | Provide a threshold model showing when/how transitions occur. This would elevate the three-state framework from metaphor to testable theory. |
| E6 | Velocity data cited imprecisely | **Minor** | Specify M1 vs M2 velocity, source (FRED), time period. The claim "1.1 to 2.2" for M2 velocity is approximately correct but should be sourced. |
| E7 | Claim that "fewer than 2% of Bitcoin transactions are for goods and services" | **Minor** | Source needed. Chainalysis reports or similar. The number is probably directionally correct but varies by methodology. |
| E8 | "95% of international trade is denominated in fewer than ten currencies" | **Minor** | Source needed. BIS Triennial Survey is the likely basis — cite it. |
| E9 | Historical growth rates for US, eurozone, Japan cited without sources | **Minor** | Use FRED, OECD, or World Bank data with specific date ranges. |
| E10 | Corruption statistics ($2.6T, $1T in bribes) cited to WEF and World Bank but dates are vague | **Minor** | Provide specific publication dates and URLs. These figures are widely cited but their methodology is contested. |
| E11 | No engagement with the "optimal inflation" empirical literature | **Major** | Khan & Senhadji (2001), Barro (1996), and Bruno & Easterly (1998) all estimated threshold effects of inflation on growth. The manuscript's claims are consistent with their findings but should cite them. |
| E12 | Credit multiplier and money creation claims need sourcing | **Minor** | McLeay, Radia & Thomas (2014, Bank of England Quarterly Bulletin) is the canonical modern source for endogenous money creation. |

---

## 3. COUNTER-ARGUMENT ANALYSIS

### 3.1 What Would Monetarists Say? (Friedman Tradition)

**Likely objections**:
1. **The Friedman Rule contradiction.** Friedman (1969) argued the optimal inflation rate is *negative* — specifically, pi = -r (where r is the real interest rate), so that the nominal interest rate is zero and the opportunity cost of holding money is eliminated. The manuscript argues the opposite: pi = g > 0. This is a direct contradiction of one of the most influential results in monetary economics. The manuscript needs to engage with this explicitly and explain why Friedman was wrong.

2. **Money supply causality.** Monetarists emphasize that inflation is "always and everywhere a monetary phenomenon" (Friedman 1963). The manuscript's framework de-emphasizes money supply and emphasizes network dynamics, expectations, and institutional credibility. Monetarists would argue this puts the cart before the horse.

3. **Velocity as endogenous.** The manuscript treats velocity as a dependent variable (it responds to inflation). Monetarists would note that in the Quantity Theory (MV = PY), velocity is assumed stable, and it is the money supply that drives prices.

**Preempted in text?** Partially. The hyperinflation chapter implicitly addresses the monetarist position (money printing causes inflation), but the Friedman Rule is never mentioned. This is a significant gap.

### 3.2 What Would Austrians Say? (Mises/Hayek)

**Likely objections**:
1. **Inflation is theft.** Austrians view any inflation as a redistribution from savers to borrowers and the government. The manuscript's claim that 2% inflation is the "maintenance cost" of the system would be rejected as apologetics for state expropriation.

2. **Malinvestment.** Hayek (1931) argued that artificially low interest rates (enabled by inflation) cause malinvestment — capital is directed to projects that would not be viable at natural interest rates. The boom-bust cycle is the result. The manuscript does not address the business cycle implications of its framework.

3. **The gold standard worked.** The manuscript claims the gold standard caused deflationary problems. Austrians would counter that the 1870-1914 classical gold standard era produced remarkable growth, stability, and international trade expansion. Deflation was mild and did not prevent prosperity.

4. **Cantillon effects.** New money does not enter the economy uniformly. It enters through specific channels (bank lending, government spending) and benefits early recipients at the expense of later ones. The manuscript's aggregate flow framework ignores these distributional effects entirely.

**Preempted in text?** Insufficiently. The gold standard is discussed but the Austrian counternarrative (that it worked well) is not engaged. Cantillon effects are completely absent.

### 3.3 What Would MMT Proponents Say?

**Likely objections**:
1. **The constraint is real resources, not inflation.** MMT (Kelton 2020, Wray 2015) argues that a sovereign currency issuer is never financially constrained — it can always create more currency. The only real constraint is inflation, which signals that real productive capacity has been exceeded. MMT proponents would broadly agree with the three-state framework but argue that the manuscript is too conservative about the government's ability to manage the system.

2. **Taxes drive currency acceptance.** MMT emphasizes that currency value derives from the state's power to impose tax obligations denominated in that currency (chartalism). The manuscript's "network expectations" story is compatible but under-emphasizes the role of state power. The search function chapter in particular treats currency emergence as spontaneous, when in fact many currencies were imposed by sovereign decree.

3. **The 2% target is arbitrary and may be too low.** Some MMT-adjacent economists argue for higher targets (3-4%) to maintain fiscal space. The manuscript's framework would respond that this pushes toward the wasting state, but the rebuttal would need to explain why developing countries can sustain higher inflation without protocol collapse.

**Preempted in text?** Partially. The taxation chapter (1.5.1) acknowledges the state's role in currency acceptance. But the chartalist argument is not directly engaged.

### 3.4 What Would Crypto Advocates Say?

**Likely objections**:
1. **Bitcoin is not trying to be a currency.** Many Bitcoin advocates have repositioned BTC as "digital gold" — a store of value, not a medium of exchange. The manuscript's critique (that Bitcoin's deflation makes it a poor currency) would be met with "that's not the point."

2. **Stablecoins prove crypto works.** The manuscript acknowledges this, and crypto advocates would seize on it: stablecoins show that the blockchain medium is excellent; the only question is protocol design. This actually supports the manuscript's thesis.

3. **Central bank credibility is fragile.** Crypto advocates argue that trusting central banks is itself a risk — the 2008 crisis, the 2020 money-printing surge, and periodic inflationary episodes show that institutional management is unreliable. A rules-based algorithmic protocol (even a deflationary one) is preferable to discretionary human management.

4. **DeFi as search function improvement.** Decentralized finance protocols (AMMs, DEXs) improve the search function through algorithmic market-making, potentially better than traditional financial intermediaries. The manuscript should address this.

**Preempted in text?** Yes, largely. Chapter 14 addresses Bitcoin's diagnosis vs. prescription, and the stablecoin section is fair-minded. The "digital gold" repositioning could be noted more explicitly.

---

## 4. CREDIT/SEARCH FUNCTION INTEGRATION ASSESSMENT

### 4.1 Does the Credit Material Strengthen or Dilute the Core Thesis?

**Verdict: Strengthens significantly, but risks scope creep.**

The credit chapters (A.0-A.6, B.1-B.5) make two genuinely important contributions:

1. **Credit as emergent property of stable currency networks.** This is a powerful extension of the core framework. If currency resolves the search function spatially (finding counterparties now), credit resolves it temporally (matching present resources with future needs). The "future network flow brought forward to the present" formulation is excellent.

2. **The tripartite power structure (Bankers / Politicians / Populace).** This adds political economy to what is otherwise a purely technical argument. The Calomiris & Haber "Fragile by Design" integration is apt and well-executed.

**Risks**:
- The credit material is approximately 10,000 words — adding roughly 40% to the manuscript length. This is a lot of new material for a book that already covers extensive ground.
- The credit chapter introduces concepts (credit multiplier, the credit ladder, Minsky dynamics, four resolution paths) that each deserve their own careful treatment. At the current level of depth, they risk feeling like a survey rather than a sustained argument.
- The tripartite power structure section ventures into political economy territory that may alienate readers who found the original manuscript's technocratic tone appealing.

**Recommendation**: Include credit as a full chapter but limit it to the core argument (credit as emergent property + the factory example + the credit-inflation nexus). Move the political economy material (tripartite structure, four resolutions) to a later chapter or appendix. The main argument should remain tightly focused: currency resolves search spatially; credit extends the resolution temporally; both are optimized at pi = g.

### 4.2 Does the Search Function Chapter Change the Argument Chain?

**Yes, and for the better.** The search function chapter transforms the argument from:

*Old chain*: Currency exists in three states -> pi = g maximizes flow -> 2% matches g for developed economies

*New chain*: Trade requires search -> Currency resolves search (N-squared to N) -> Currency is pure information -> Information generates positive externalities -> Inflation is the operating cost of the search function -> Three states describe search function health -> pi = g optimizes the search function -> 2% matches g

The new chain is longer but much more robust. It grounds the three-state framework in a deeper "why" — the search function — and makes the entire argument derivable from first principles. The seven-proposition structure (laid out in section 2.8 of the search function chapter) is clean, logical, and builds a strong Minto pyramid.

### 4.3 What's Genuinely New vs. Restating Existing Monetary Theory?

| Element | Novelty Assessment |
|---------|-------------------|
| Currency as search function optimizer | **Partially new.** Kiyotaki-Wright search models exist but the N-squared framing and integration with network theory is original. |
| Three states (asset/currency/wasting) | **Mostly new.** Partial antecedents in Mundell and Friedman but the tripartite framework with pi-g as the state variable is original. |
| Protocol/medium separation | **New framing of existing idea.** Economists distinguish between unit of account and medium of exchange, but the "protocol" language and the explicit separation argument applied to crypto are fresh. |
| pi* = g + epsilon | **New derivation of a known result.** The idea that optimal inflation is close to growth is not new (it's implicit in many models), but the specific network-flow derivation is original. |
| Currency as positive externality | **Known but underappreciated.** Network effects in money are well-established (Dowd & Greenaway 1993) but rarely stated this crisply. |
| 27-year lifespan statistic | **New empirical claim** from the author's Network Capital work. |
| Credit as emergent property of stable currency | **Partially new.** Post-Keynesian endogenous money theory covers similar ground, but the framing through the network/search lens is fresh. |
| Tripartite power structure | **Not new.** Calomiris & Haber (2014) is the acknowledged source. The integration is well done but the ideas are borrowed. |

---

## 5. MISSING TOPICS

An economics reviewer would expect engagement with the following topics, which are currently absent or under-developed:

### 5.1 Critical Omissions

| # | Missing Topic | Why It Matters |
|---|---------------|----------------|
| M1 | **The Friedman Rule** | The most influential optimality result in monetary economics directly contradicts the manuscript's central claim. Not mentioning it is a reviewable oversight. |
| M2 | **Cantillon effects and distributional consequences of inflation** | 2% inflation is not neutral — it redistributes from creditors to debtors, from wage-earners to asset-owners. The manuscript treats inflation as a benign "maintenance cost" without addressing who bears the cost. |
| M3 | **Interest rate policy and the Taylor Rule** | The manuscript discusses inflation targeting but never discusses how central banks actually *implement* it. Interest rate policy is the transmission mechanism. Its absence makes the framework feel disconnected from monetary practice. |
| M4 | **The Lucas Critique** | The claim that pi = g maximizes flow relies on stable behavioral parameters. Lucas (1976) showed that these parameters change when policy changes. If agents know the central bank targets pi = g, does their behavior change in ways that invalidate the model? |
| M5 | **Financial stability and macro-prudential policy** | The 2008 crisis was not caused by the wrong inflation target — it was caused by financial instability at 2% inflation. The manuscript should address whether the 2% target is sufficient for financial stability or whether additional tools are needed. |
| M6 | **Inequality** | Inflation affects different income groups differently. The manuscript's aggregate-flow framework ignores distribution entirely. A reviewer would flag this. |
| M7 | **Open economy considerations** | Exchange rates, capital flows, and the "impossible trinity" are barely mentioned. For small open economies, the inflation target interacts with exchange rate policy in ways the manuscript does not address. |

### 5.2 Minor Gaps

| # | Missing Topic | Comment |
|---|---------------|---------|
| M8 | Seigniorage revenue | Briefly mentioned in the credit chapters but not connected to the main argument. The government earns revenue from money creation — this is relevant to the "inflation as cost" framing. |
| M9 | Central bank independence | Mentioned in passing but not analyzed. Independence is arguably the institutional prerequisite for maintaining the Goldilocks Rate. |
| M10 | Emerging market inflation targeting | The manuscript focuses on developed economies. Emerging markets with higher growth and higher volatility present a more complex case. |
| M11 | Expectations anchoring | How do central banks actually anchor expectations at 2%? Forward guidance, credibility, track record — these mechanisms deserve discussion. |
| M12 | The "new normal" of low interest rates | Post-2008 secular stagnation, r-star declining — these affect whether 2% remains optimal. |

---

## 6. TECHNICAL CORRECTIONS

### 6.1 Mathematical Issues

1. **Real Holding Cost = pi - g**: This is presented as the central equation, but it is actually the *real depreciation rate* of currency. The *holding cost* in the economic sense also includes the opportunity cost of not investing in real assets (i.e., the real interest rate). The full holding cost of money is pi + r - g, where r is the real return on alternative assets. At the Goldilocks Rate, if pi = g, the holding cost is r, not zero. This is a meaningful distinction because it means money always has a positive opportunity cost relative to real investment — which is exactly what keeps agents investing rather than hoarding. The text should clarify this.

2. **The flow function F(pi) is described as "inverted-U shaped" but never formally specified.** What functional form? Is it quadratic? Is there a closed-form optimum? The simulation results are described but the underlying utility/decision function of agents is not specified.

3. **The claim that flow at pi = 0% is "roughly 85% of maximum"** comes from the agent-based simulation. Without the model specification, this precise number cannot be evaluated.

4. **Metcalfe's Law is cited as "value scales with N-squared" but then weakened to "logarithm of network size."** These are contradictory. Metcalfe's Law says V proportional to N-squared. Log scaling says V proportional to log(N). The manuscript uses both without resolving the contradiction. The empirical evidence (Zhang et al. 2015) suggests sub-quadratic scaling (perhaps N * log(N)). The manuscript should pick one and defend it.

### 6.2 Factual Issues

1. **"Don Brash... during a television interview"**: The 2% origin story is slightly garbled. Brash became Governor in 1988 and has told the story differently in different speeches. In some tellings, it was Finance Minister Roger Douglas in a TV interview; in others, it was Brash himself. The manuscript attributes the TV moment to Brash but then credits Douglas with the legislative choice. This should be clarified with a specific citation to Brash's 2002 AEA address.

2. **"More than 60 central banks worldwide target approximately 2% inflation"**: As of 2025, approximately 45 central banks have explicit inflation targets, and of these, roughly 30 target 2%. Others target 3% (Brazil, South Korea target ranges centered above 2%), 4% (India), or 5%+ (various developing economies). The "60" figure may include countries with implicit targets, but this should be specified.

3. **"The average deflation rate of roughly 1.5% per year" under the classical gold standard**: This is approximately correct for the US (Friedman & Schwartz 1963 show about -1.2% CPI change 1870-1896) but the gold standard era also included periods of inflation. The average for the full 1870-1914 period is closer to 0% for the US and slightly negative for the UK. Citation needed.

4. **"Roughly 90% of the money in advanced economies exists only as entries in bank databases"**: This is approximately correct (M1 minus physical currency, as a fraction of M2 or M3), but the exact percentage varies by country and by which monetary aggregate is used as the denominator. Should be specified more precisely.

5. **Chapter numbering inconsistency in the original manuscript**: Section headers have mismatched numbers (e.g., "Chapter 2" is titled but then starts with section "3.1"; "Chapter 3" starts with "7.1"; "Chapter 5" starts with "7.1" again). This appears to be a manuscript-formatting artifact but creates confusion.

### 6.3 Characterization Issues

1. **Japan's "lost decades" are oversimplified.** The manuscript implies that deflation caused Japan's stagnation, but the causal direction is debated. Many economists argue that structural factors (aging population, zombie banks, rigid labor markets) caused stagnation, and deflation was a symptom. The BoJ's 2013 adoption of 2% has produced some inflation but has not clearly resolved Japan's structural issues. The manuscript should acknowledge this complexity rather than presenting Japan as a simple "asset state" case.

2. **"No stable, well-governed democracy with functioning tax collection has ever experienced hyperinflation."** This is broadly true but the phrase "stable, well-governed democracy" is doing a lot of work. Weimar Germany was a democracy with functioning tax collection — it was the reparations burden and the Ruhr occupation that caused the crisis. The claim is essentially tautological: define "well-governed" as "not experiencing hyperinflation" and the statement is vacuously true.

3. **The Bitcoin critique is correct but may alienate readers.** Bitcoin holders are a substantial potential readership for a book about monetary theory. The critique should acknowledge Bitcoin's genuine innovations (censorship resistance, borderless transfer, programmatic monetary policy) while maintaining the analytical point that its deflationary protocol prevents currency-state operation.

---

## 7. SUMMARY ASSESSMENT

### Overall Verdict: A strong and original framework with critical evidence gaps.

**What works**:
- The three-state framework is the manuscript's killer contribution — intuitive, analytically useful, and novel enough to advance the field
- The search function chapter is an excellent addition that grounds the entire argument
- The protocol/medium separation is a genuine analytical tool
- The historical sweep (from cattle to crypto) is well-told and supports the argument effectively
- The writing is clear, engaging, and accessible without being simplistic

**What needs work**:
- The empirical evidence base is the primary vulnerability. The agent-based simulation must be published and specified. Cross-country econometric evidence is needed.
- Engagement with the existing monetary economics literature (Friedman Rule, Kiyotaki-Wright, Bailey welfare cost, Lucas Critique) is insufficient for a work making claims of this magnitude
- Distributional effects of inflation are completely absent
- The 27-year lifespan claim needs methodological transparency
- The credit material adds value but risks diluting the core argument if not carefully scoped

**If this manuscript were submitted to a top economics journal** (AER, QJE, JPE), the referee reports would focus on: (1) the simulation needs full specification, (2) econometric evidence is needed, (3) engage with the Friedman Rule, and (4) address the Lucas Critique. These are addressable issues, and the underlying framework is strong enough to survive peer review if the evidence gaps are filled.

**If this is intended as a trade book** (which the tone suggests), the evidentiary bar is lower, but the author should still bolster the empirical claims and engage with the most obvious counter-arguments (Friedman Rule, Cantillon effects, Austrian critique of inflation as theft) to pre-empt reviewers and sophisticated readers.

---

*End of Economic Argument Audit*
*Prof. Marcus Webb, February 2026*
