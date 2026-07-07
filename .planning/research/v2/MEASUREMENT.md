# Measurement & Tooling for Search Visibility (SEO / GEO / ASO)

**Research window:** July 2026 (mid-2026). Prioritizes sources from the last 12 months.
**Purpose:** Define what evidence is *actually collectible* in 2026 and how, so AGENT_SEO / AGENT_GEO / AGENT_ASO can enforce "audit before prescribe" and "every recommendation carries evidence."
**Overall confidence:** HIGH for tool/API capabilities and limits (vendor docs); MEDIUM for the AI-visibility and rank-tracking landscape (fast-moving, vendor-blog-heavy).

**Evidence classes used throughout:**
- `[OFFICIAL]` — vendor/platform documentation or first-party announcement (Google Search Central, Chrome for Developers, Apple/Google Play developer docs).
- `[STUDY]` — academic or large-N empirical analysis.
- `[INDUSTRY]` — practitioner blogs, tool vendors, community consensus. Directional, not authoritative.
- `[SPECULATION]` — forward-looking or unverified; flagged as such.

A recommendation's strength is capped by the weakest evidence class in its chain. Date every perishable fact.

---

## Search Console

Google Search Console (GSC) is the only **first-party, ground-truth** record of how a site performed *in Google's own results*. It is authoritative for your own impressions, clicks, average position, and CTR — and for nothing else.

### Access surfaces and their hard limits

| Surface | Row / data limit | Freshness | Retention | Evidence |
|---|---|---|---|---|
| **UI Performance report** | 1,000 rows per report/table | ~2–3 day lag | 16 months | `[OFFICIAL]` |
| **Search Analytics API** (`searchanalytics.query`) | `rowLimit` **1–25,000 per request** (default 1,000); paginate with `startRow` offset to exceed | ~2–3 day lag; `dataState=all` (fresh, mutable) vs `final` | 16 months | `[OFFICIAL]`, verified 2026-07-07 against developers.google.com/webmaster-tools/v1/searchanalytics/query |
| **Bulk data export → BigQuery** | **No row limit**; daily complete dump | 2–3 day delay to land in BQ | Unlimited (you own the table) | `[OFFICIAL]` |

> Correction to a common myth: the API caps at **25,000 rows per request**, not 50,000. Several secondary guides state 50,000 — the official reference says 25,000 max, default 1,000. `[OFFICIAL]`

### Sampling and anonymization (the "missing data" problem)

- GSC stores **top rows sorted by clicks descending**, so **long-tail / low-volume queries are dropped first** under the UI and API row ceilings. This is *truncation*, not statistical sampling. `[INDUSTRY]`
- **Query anonymization:** queries issued by too few users are omitted for privacy (returned as anonymized / `NULL` query). This affects every surface. `[OFFICIAL]` (privacy filtering) / `[INDUSTRY]` (magnitude).
- **BigQuery bulk export escapes the row ceiling** and shows a *lower* anonymization rate than the API (it captures borderline-volume queries the API drops) — but anonymized queries still appear as `NULL`. Tables: `searchdata_site_impression` (property-aggregated), `searchdata_url_impression` (URL-aggregated), `ExportLog`. `[OFFICIAL]`
- Practical rule: if a team needs complete, un-truncated query/URL data, **BigQuery bulk export is the only path** `[OFFICIAL]`. Export is free; you pay BigQuery storage/query.

### AI-search reporting (new, June 2026)

- **2026-06-03:** Google launched **Search Generative AI performance reports** in GSC — dedicated views of **impressions inside AI Overviews, AI Mode, and generative features in Discover**. `[OFFICIAL]`
- **Critical limitation:** these reports are **impressions-only**. No clicks, no CTR, no query data yet. Impressions break down by page, country, device, date. `[OFFICIAL]`
- AI-feature appearances are **also folded into overall "Web" search-type totals** in the main Performance report — so you cannot fully isolate classic-organic from AI-surfaced impressions in the aggregate. `[OFFICIAL]`

### What GSC can and cannot prove

**Can prove:** your own impressions, clicks, CTR, average position for queries where you appeared; page/query/country/device breakdowns; indexing status (Index Coverage, URL Inspection — including **rendered HTML / screenshot of what Google actually rendered**); 16 months of first-party history. `[OFFICIAL]`

**Cannot prove:** competitor performance; the traffic *value* of AI features (impressions only, no clicks); the complete long tail (truncation + anonymization); *why* a ranking or traffic level changed (correlation only); anything outside Google (Bing, in-app, AI engines).

---

## Field Performance

Distinguish **field data** (Real User Monitoring — what real users experienced) from **lab data** (synthetic, controlled). Recommendations about live user experience must rest on field data; lab data is for reproduction and diagnosis only.

### CrUX (Chrome UX Report) — the field baseline

- **What it is:** aggregated RUM from opt-in Chrome users, reported at **p75** (75% of experiences at or below the value). **Chrome-only** — no Safari, Firefox, in-app webviews. `[OFFICIAL]`
- **Metrics:** LCP, **INP** (replaced FID as a Core Web Vital in March 2024), CLS; plus TTFB/FCP as diagnostics. `[OFFICIAL]`
- **Window:** every value is a **28-day rolling aggregate**. `[OFFICIAL]`
  - **Daily CrUX API:** updates daily; each value = trailing 28 days.
  - **CrUX History API:** updates **weekly (Mondays)**, returns up to ~40 weekly collection periods (each a 28-day window; ~6–10 months of history depending on request). Collection periods overlap (moving average). `[OFFICIAL]`
  - The so-called "28-day delay" is a rolling-window effect, not a hard latency: a fix ships in gradually and is **fully reflected after ~28 days**. `[INDUSTRY]`
- **Coverage floor:** CrUX only publishes when there is **sufficient traffic**. Small sites get **origin-level only**; low-traffic URLs return empty (`loadingExperience` empty). `[OFFICIAL]`
- **Tooling churn (2026):** Google is removing CrUX Vis's experimental status and has signaled it will **deprecate and eventually remove the legacy CrUX Dashboard** (Looker Studio). Prefer the API / CrUX Vis. `[OFFICIAL]`

### Lab vs field gap (why Lighthouse ≠ CrUX)

Lighthouse uses **simulated throttling**: it loads on a fast connection, then *models* how the page would load on a slow connection, and throttles CPU ~4×. Divergence from field is expected because:
- **Caching:** field includes repeat visits with warm cache; lab is always cold. `[INDUSTRY]`
- **Simulation error:** simulated throttling can *underestimate* load time when a render-blocking request shares an origin with fast responses, and mismodels preload. `[INDUSTRY]`
- **Real network/device spread:** real users on genuinely slow mobile networks aren't captured by a single simulated profile. `[INDUSTRY]`
- **INP is not measurable in the lab at all** — it requires real user interactions. Lab can only estimate Total Blocking Time as a proxy. `[OFFICIAL]/[INDUSTRY]`

**Rule for the agents:** never present a Lighthouse/PSI lab score as evidence of what users experience. Use CrUX/RUM for the claim; use lab only to reproduce and fix.

### INP debugging workflow (field → cause)

CrUX tells you *whether* INP is a problem; it never tells you *why*. To get to cause:
1. **`web-vitals.js` attribution build** (`web-vitals/attribution`) → the specific **element and event handler** behind the INP interaction. `[OFFICIAL]`
2. **Long Animation Frames API (LoAF)** (Chrome 123+) → **script-level attribution**: which scripts ran during the long frame, how long each took, style/layout durations. Supersedes the Long Tasks API for INP diagnosis. `[OFFICIAL]`
3. **Self-hosted RUM** (feeding web-vitals attribution + LoAF) closes the loop and covers the browsers CrUX omits. `[INDUSTRY]`

---

## Crawl & Log Evidence

### Crawler tooling landscape (2026)

| Tool | Deployment | JS rendering | Best for | Evidence |
|---|---|---|---|---|
| **Screaming Frog SEO Spider** | Desktop only | Headless Chromium | Configurable "power tool"; technical SEOs who know what they're looking for; RAM-bound (~hundreds of thousands of URLs) | `[INDUSTRY]` |
| **Sitebulb** | Desktop **and** cloud | Headless Chromium | Guided audits, prioritized hints, WCAG/accessibility checks Screaming Frog doesn't surface | `[INDUSTRY]` |
| **JetOctopus, Lumar (ex-Deepcrawl), Botify, Oncrawl** | Cloud-native | Yes | Enterprise scale (millions of URLs), segmentation, **log + crawl stitched together** | `[INDUSTRY]` |

### JavaScript rendering audit method

- Crawl **twice** — rendering on vs off — and diff the rendered DOM against raw HTML to see what content/links exist only after JS executes. `[INDUSTRY]`
- The **authoritative check** is GSC **URL Inspection → Live Test**: it returns the **rendered HTML and a screenshot of what Google actually rendered**. Third-party renderers approximate; GSC is ground truth for Google specifically. `[OFFICIAL]`

### Log-file analysis (crawl-budget evidence)

Raw server logs are **first-party ground truth of what bots actually fetched** — the only direct evidence of crawl behavior. Tools: Screaming Frog Log File Analyzer, JetOctopus (logs stitched to crawl data), Botify, Oncrawl. `[INDUSTRY]`

- **Crawl budget** (Google's definition) = **crawl-capacity limit** (how much Google can fetch without overloading the server) + **crawl demand** (popularity, staleness, perceived inventory quality). `[OFFICIAL]`
- **2026 nuance:** the access log is now **fractured across many bots** — Googlebot, Bingbot, plus AI crawlers (GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot, Google-Extended). You must **segment by verified bot** (reverse-DNS / published IP ranges) because user-agent strings are spoofable. `[INDUSTRY]`

**Logs can prove:** actual crawl frequency per URL/section, what's crawled vs ignored, orphan pages (crawled-not-in-crawl or in-crawl-not-crawled), status codes bots hit, crawl waste on parameters/redirects.
**Logs cannot prove:** rankings, rendering outcome, or *why* a URL isn't crawled (only that it isn't).

---

## Rank Tracking in the AI Era

### "Rank" is now three different things

A single number no longer describes visibility. As of 2026, "ranking well" decomposes into: `[INDUSTRY]`
1. **Classic organic position** — the ordinal blue-link rank.
2. **Pixel / share-of-visibility position** — how far down the page the result actually appears, after ads, AI Overview, local pack, and featured snippets push it down. A "#1" can be the 4th–5th thing a user sees, or below the fold.
3. **Presence/citation inside AI surfaces** — whether you appear in the AI Overview / AI Mode answer and whether you're cited.

Tracking any one alone leaves you blind to the others.

### Reliability of SERP tracking

- **Average Position** (from rank trackers *or* GSC) is a **dangerous metric in isolation** in 2026 — it ignores SERP-feature context and blends devices/geos/intents. `[INDUSTRY]`
- Scraped SERPs are **personalized, localized, and volatile**; a scraped rank ≠ what any specific user sees. `[INDUSTRY]`
- **Tools disagree on AI Overview detection** — some only flag *presence* of an overview, others attempt to capture the *cited sources*. Detection accuracy varies by vendor; treat cross-tool numbers as non-comparable. `[INDUSTRY]`

### Measurement pitfalls (for the agents to forbid)

- Reporting bare "average position" as success.
- Not segmenting by device / geography / query intent.
- Ignoring SERP-feature context (an AI Overview above you suppresses clicks even at position #1 — zero-click).
- Treating one tool's AI-Overview presence flag as equivalent to another's.

---

## AI-Visibility Tracking

### The tool landscape

Tools that track brand **mentions** and **citations** across ChatGPT, Perplexity, Gemini, Google AI Overviews/AI Mode, and Claude: **Profound, Peec AI, Otterly.ai, Scrunch, Semrush (AI toolkit), BrandMentions, Frase**, and many newer entrants. `[INDUSTRY]`

**Mention vs citation (must be distinguished):** a *mention* names your brand/product/domain in the answer text; a *citation* is a linked source/source-panel entry pointing to your URL. They are different metrics. Perplexity averages ~21.9 citations/response vs ChatGPT ~10.4. `[INDUSTRY]`

**How they work:** run a fixed prompt set repeatedly across engines, parse each answer for brand mention / cited URL, compute a share-of-voice.

### Methodological weaknesses (the core of the GEO evidence problem)

- **Non-determinism:** the same prompt yields different answers across runs, even at settings that should be deterministic. "Mentioned today, not tomorrow" is often **noise, not signal**. `[STUDY]` (arXiv 2603.08924) / `[INDUSTRY]`
- **Snapshot bias:** tools relying on **single-run point estimates treat variance as signal**. Citation visibility should be treated as a **sample estimator of an underlying response distribution**, not a fixed value. `[STUDY]`
- **Prompt sensitivity:** tiny prompt perturbations can flip which brand "wins," with reported differences **up to ~78%**. Prompt *selection* is itself an unvalidated design choice (no ground-truth prompt universe). `[STUDY]`
- **Disjoint engines:** across ~680M AI citations analyzed in early 2026, only **~11% of domains were cited by both ChatGPT and Perplexity** — the two engines' "brand graphs" are almost completely disjoint. A single-engine metric doesn't generalize. `[INDUSTRY]` (Averi analysis)
- **Personalization/geo/account state** further fragment results.

**Rigorous method (what the GEO agent should require):** measure **mention probability across multiple runs and prompt variants**, report **confidence bands**, and separate **mention** from **citation**. Never report a single-run number as ground truth. `[STUDY]/[INDUSTRY]`

### The traffic-attribution gap (why AI visibility rarely proves ROI)

- AI platforms **strip the referrer** (embedded browsers, apps, link handling), so **35–70% of AI-referred sessions land in GA4 as "direct."** `[INDUSTRY]`
- **Zero-click is the majority:** when an AI answer mentions you and the user never clicks, **no analytics tool registers anything.** `[INDUSTRY]`
- **GA4 added a native "AI Assistant" channel on 2026-05-13** (auto-recognizes ChatGPT, Gemini, Claude). But **Perplexity still lands in Referral**, **AI Overviews count as Organic Search**, and most AI traffic carries no referrer at all. `[INDUSTRY]`
- Net: you **cannot cleanly attribute AI visibility → traffic → conversion**. Any ROI claim must carry this caveat.

---

## ASO Measurement

### Store-console analytics (first-party, authoritative)

- **Apple App Store Connect Analytics** — largest overhaul since launch landed **2026-03-25**: **100+ new metrics**, cohort analysis, two new peer benchmarks (download-to-paid conversion, proceeds per download), and an **Analytics Reports API**. `[INDUSTRY]` (corroborated by Apple developer channels)
- **Google Play Console** — 2026 analytics overhaul: new **reach/impressions metrics**, new ROI/attribution capturing multi-touch pre-install journeys, and a **new reporting API + MCP connector** for pulling Play data into external stacks. `[INDUSTRY]`

### Store-native experiments (true RCTs — strongest causal evidence in the stack)

Because the store randomizes real users, store A/B tests are genuine randomized controlled experiments — the strongest causal evidence available anywhere in SEO/GEO/ASO.

- **Apple Product Page Optimization (PPO):** native A/B test of icon, screenshots, preview video, promo text; up to **3 treatments vs the default**; **90-day maximum** run; configurable traffic share; store reports confidence. **Custom Product Pages (CPP)** doubled to **70 active pages**, with per-CPP keyword assignment. `[OFFICIAL]/[INDUSTRY]`
- **Google Play Store Listing Experiments:** native test of icon/screenshots/description/etc. on primary or **custom (localized) listings**; **run ≥7 days** to absorb daily/weekend seasonality; end on statistical significance rather than fixed time. `[OFFICIAL]/[INDUSTRY]`

### Experiment statistics and pitfalls (agents must enforce)

- **Duration alone is insufficient** — the criterion is **statistical significance + adequate sample size**. High-traffic apps reach significance in days; low-traffic apps may never reach it in two weeks. Use **power calculators / MDE**, not a calendar. `[INDUSTRY]`
- **False positives:** at 90% confidence, **~1 in 10 experiments reports a false positive.** `[INDUSTRY]`
- **Premature stopping (peeking)** is the most common error — inflates false positives.
- **A/B/B design** (one control + two identical-intent variants) helps detect false positives/negatives.
- **3+ graphic variants** dilute traffic per arm, run much longer, and are often unreliable/invalid. `[INDUSTRY]`
- Apple and Google **report differently** (Apple: conversion improvement with confidence; Google: scaled installs with confidence interval) — don't compare across stores naively.

### Third-party ASO tool reliability

Third-party suites (AppTweak, Sensor Tower, MobileAction, Appfigures, AppFollow, and data.ai's successors) provide keyword rank / **search volume / difficulty as *modeled estimates*, not store truth.** Search-volume indices are proprietary and vendor-specific. **Calibrate against console data**; treat cross-tool volume numbers as non-comparable. `[INDUSTRY]`

---

## Experiment Design & Attribution

The whole point of "audit before prescribe" is that a recommendation must be tied to **evidence that a change *causes* an outcome**, not that it *correlates* with one.

### The causal-strength ladder (best → weakest)

1. **Store A/B test (PPO / Play Experiments)** — true RCT, store-randomized users. Strongest. `[OFFICIAL]`
2. **SEO split testing** (e.g., SearchPilot) — randomize **pages** (not users) into control/variant, apply the change to the variant, model **expected-vs-actual** with a Bayesian structural time-series / CausalImpact-style counterfactual. Typically **2–4 weeks to significance** (a trend can appear inside a week); requires **many similar pages** and enough traffic. Supports **full-funnel** measurement (impressions → clicks → sessions → conversions/revenue). `[INDUSTRY]` (SearchPilot) + `[STUDY]` (Google CausalImpact BSTS)
3. **Difference-in-differences / synthetic control** — compare the changed segment against an unaffected control segment or competitor over the same period; removes shared time-based confounds.
4. **CausalImpact / Bayesian structural time series** — builds a counterfactual from a control time series; needs a good control. `[STUDY]`
5. **Interrupted time series / naive before-after** — **weakest for site-wide changes**, because algorithm updates confound it.

### The algorithm-update confound (why before/after is dangerous in 2026)

- 2026 was exceptionally volatile: **three separate algorithm updates within six weeks** (a Discover update in February, then a spam update and a broad core update in late March), plus a **core update on 2026-05-21 that landed two days after the Google I/O Search announcement** — making surface-change vs algorithm-change effects **impossible to separate** in a naive before/after. `[INDUSTRY]`
- Other confounders to name explicitly: **seasonality, tracking/measurement changes, demand shifts, indexing lag, sampling/anonymization.** `[INDUSTRY]`
- **Mitigations:** use a **holdout/control** (split test or DiD), wait until an update **"settles"** before reading results (not the first few days), **annotate known update dates**, and prefer counterfactual methods (CausalImpact) over raw deltas. `[INDUSTRY]/[STUDY]`

---

## Implications for the Agent Prompts

Concrete items for the **Currency Protocol**, **evidence-class definitions**, and **QUALITY GATE** of AGENT_SEO / AGENT_GEO / AGENT_ASO.

### Shared Currency Protocol (all three agents)

- **Date-stamp every perishable claim** and **re-verify version-sensitive facts against official docs before relying on them.** Fast-moving items to always re-check: GSC API row limits and the AI performance reports (launched 2026-06-03, impressions-only), CrUX windows and dashboard deprecation, GA4 AI-Assistant channel (2026-05-13), Apple/Google experiment limits, Apple Analytics overhaul (2026-03-25).
- **Evidence-class every recommendation** using `[OFFICIAL] / [STUDY] / [INDUSTRY] / [SPECULATION]`. A recommendation inherits the **weakest** class in its evidence chain. Bare assertions with no class fail the gate.

### AGENT_SEO — QUALITY GATE items

- **Audit before prescribe:** a recommendation must draw on **first-party evidence** — GSC (Performance + URL Inspection), CrUX/RUM, server logs, and a crawl — not a third-party rank tracker alone.
- **Core Web Vitals claims must cite field data** (CrUX or RUM), never a Lighthouse lab score alone. **INP claims require attribution-build or LoAF evidence** of the causing script/element.
- **Rank claims must state which "rank"** (organic position / pixel visibility / AI citation) **and the source.** Bare "average position" as a success metric fails the gate.
- **Completeness:** if the task needs full long-tail query/URL data, prescribe **BigQuery bulk export** (only un-truncated source), not the UI/API.
- **Attribution:** any before/after claim within the blast radius of a known algorithm update must be **flagged as confounded**; prefer split-test / holdout / DiD.

### AGENT_GEO — QUALITY GATE items

- **AI-visibility metrics must be reported as distributions** (multiple runs × prompt variants, with confidence bands), never single-run point estimates.
- **Separate "mention" from "citation"** explicitly; don't conflate them.
- **Per-engine, not blended:** because ChatGPT and Perplexity graphs are ~89% disjoint, report per engine.
- **Acknowledge the referral-attribution gap:** never claim AI visibility drove traffic/revenue without stating that 35–70% of AI sessions are unattributable and zero-click is invisible.
- **Flag third-party AI-visibility tool numbers** as vendor-methodology-dependent (detection accuracy varies).

### AGENT_ASO — QUALITY GATE items

- **Prefer store-native experiments (RCTs)** over correlational keyword/ranking inference for any causal claim.
- **Enforce experiment hygiene:** adequate sample size / MDE (not calendar duration alone), significance before conclusion, no peeking, A/B/B where feasible, ≤2 variants for reliable graphic tests, ≥7-day Play runs, ≤90-day Apple runs.
- **Flag third-party keyword volume/difficulty as modeled estimates**, calibrated against console data — never as store truth.
- **Don't compare Apple vs Google experiment outputs naively** (different reporting models).

### Cross-cutting "cannot prove" ledger (bake into all three)

Each agent should refuse to overclaim on: competitor internals (GSC/console are first-party only), AI-feature *traffic value* (GSC AI reports are impressions-only), AI visibility → conversion (attribution gap), and causation from any naive before/after near an algorithm update.

---

## Sources (with dates)

**Official — Google / Chrome**
- Google Search Central — *Bulk data export to BigQuery* (support.google.com/webmasters/answer/12918484) and *Bulk data export* blog (developers.google.com/search/blog/2023/02/bulk-data-export) — no row limit, table schema, anonymization. `[OFFICIAL]`, accessed 2026-07-07.
- Google — *Search Analytics API query reference* (developers.google.com/webmaster-tools/v1/searchanalytics/query) — rowLimit 1–25,000 (default 1,000), startRow, dataState. `[OFFICIAL]`, verified 2026-07-07.
- Google Search Central — *Introducing Search Generative AI performance reports in Search Console* (developers.google.com/search/blog/2026/06/gen-ai-performance-reports) — impressions-only AI Overviews/AI Mode/Discover reports. `[OFFICIAL]`, dated 2026-06-03.
- Chrome for Developers — *CrUX API*, *CrUX History API*, *CrUX methodology*, *Release notes* (developer.chrome.com/docs/crux/…) — p75, 28-day window, weekly History API, dashboard deprecation. `[OFFICIAL]`, accessed 2026-07-07.
- web.dev — *Interaction to Next Paint (INP)* and Chrome Long Animation Frames API docs — attribution build, LoAF (Chrome 123+). `[OFFICIAL]`, accessed 2026-07-07.

**Official — Apple / Google Play**
- Apple Developer — *Product Page Optimization* overview (developer.apple.com/help/app-store-connect/…) — up to 3 treatments, 90-day limit, custom product pages. `[OFFICIAL]`, accessed 2026-07-07.
- Google Play — Store Listing Experiments guidance (via Phiture/MobileAction deep-dives citing Play docs). `[OFFICIAL]`/`[INDUSTRY]`, 2026.

**Study — empirical / academic**
- *Quantifying Uncertainty in AI Visibility: A Statistical Framework for Generative Search Measurement* (arXiv 2603.08924) — non-determinism, snapshot bias, sample-estimator framing, confidence bands. `[STUDY]`, 2026.
- *A Practical Guide for Evaluating LLMs and LLM-Reliant Systems* (arXiv 2506.13023) — prompt-perturbation sensitivity. `[STUDY]`, 2025.
- Google Research — *Inferring causal impact using Bayesian structural time-series models* (CausalImpact) — counterfactual attribution method underpinning SEO split testing. `[STUDY]`.
- Averi — analysis of ~680M AI citations (early 2026): ~11% ChatGPT/Perplexity domain overlap. `[INDUSTRY]` (large-N vendor study), 2026.

**Industry — practitioner / vendor**
- DebugBear — *Why Lighthouse lab data doesn't match field data*, *Simulated throttling*, *web-vitals.js* — lab/field gap, INP attribution. `[INDUSTRY]`, accessed 2026-07-07.
- Piped Out / Advanced Web Ranking / SEO-Stack — GSC sampling, anonymization, BigQuery-vs-API completeness. `[INDUSTRY]`, 2026.
- SearchPilot — *What is SEO split testing*, *test results algorithm*, *doubling sensitivity*, *Split Optimizer* — page-split RCTs, 2–4 week significance, Bayesian priors, full-funnel. `[INDUSTRY]`, updated 2026.
- JetOctopus / Screaming Frog / Sitebulb / Lumar docs and comparisons; digitalapplied.com *Log File Analysis 2026 crawl-budget guide*; Medium (P. Grishechkin, Mar 2026) — crawler landscape, log analysis, bot fragmentation. `[INDUSTRY]`, 2026.
- SERPapi blog *Rank tracking in the age of AI Overviews*; Yotpo *Rank Tracking 2026*; SE Ranking AI Overviews Tracker — pixel position, three-part "rank," detection variance. `[INDUSTRY]`, 2026.
- SeekLab / QuickSEO / Frase / GeoZ-AI (Medium) / Dageno — AI-visibility tool comparisons and methodology critiques (Profound, Peec, Otterly). `[INDUSTRY]`, 2026.
- AuthorityTech / OrganikPI / DigitalApplied — GA4 AI-referral attribution, AI Assistant channel (2026-05-13), 35–70% referrer loss. `[INDUSTRY]`, 2026.
- Adjust / MobileAction / Apptweak / JenLi / Phiture / Appfollow — App Store & Play A/B testing statistics, false-positive rates, Apple 2026-03-25 analytics overhaul, Google 2026 analytics overhaul. `[INDUSTRY]`, 2026.

*Note: `[INDUSTRY]` sources are directional and vendor-influenced; every load-bearing limit above is anchored to an `[OFFICIAL]` or `[STUDY]` source where one exists. Version-sensitive facts should be re-verified against official docs before use.*
