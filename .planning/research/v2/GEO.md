# GEO Research — Generative Engine Optimization, State of Mid-2026

**Researched:** 2026-07-07
**Purpose:** Evidence base for authoring `AGENT_GEO.md` (standalone GEO specialist system prompt with DECISION TREE and QUALITY GATE).
**Overall confidence:** MEDIUM. The *direction* of nearly every finding is well-corroborated; *exact magnitudes* vary 2–3x across sources and drift monthly. Every load-bearing number below is date-stamped and evidence-classed. Treat single-vendor percentages as directional, not literal.

**Evidence classes:** `[OFFICIAL]` platform documentation/statements · `[STUDY]` measured research with stated methodology · `[INDUSTRY]` vendor/agency analysis (often self-interested, sampling opaque) · `[SPECULATION]` forecast/folklore (de-weighted).

**Measured-vs-folklore rule for the downstream writer:** Only the Princeton GEO paper, Pew, Ahrefs SERP studies, and the large-N citation-corpus analyses (Semrush/Profound-class, 100M+ citations) rise to `[STUDY]`. Almost everything phrased as "X% boost from tactic Y" on a vendor blog is `[INDUSTRY]` and should be presented as a hypothesis, not a law.

---

## Surfaces & Current Behavior (dated)

The 2026 answer-engine landscape is **five surfaces with barely-overlapping source-selection logic**. A single citation-corpus analysis of ~680M citations found **only 11% of domains are cited by both ChatGPT and Perplexity** `[INDUSTRY, 2026]`, and **88% of Bing Copilot citations are unique to Copilot** `[INDUSTRY, 2026]`. The load-bearing implication: *there is no single "AI ranking." Optimize per-surface or accept partial coverage.* (Confidence: HIGH on divergence; MEDIUM on the exact percentages.)

### Google AI Overviews + AI Mode
- **Reach:** AI Overviews appear on ~42% of queries `[STUDY, Jan–Feb 2026 field experiment]`. AI Mode reached **~100M MAU (US + India) by Q1 2026**, 4x its Dec 2025 figure `[INDUSTRY, 2026]`.
- **Mechanism — query fan-out:** AI Mode decomposes one query into **8–12 parallel sub-queries** (Gemini 2.5), retrieves **passages, not just pages**, then synthesizes. Sub-queries are hidden from the user and target different facets of intent `[INDUSTRY, 2026, multiple corroborating sources]`. This is the single most important mechanical fact for Google GEO: you are competing to be the best passage for *sub-questions the user never typed*, not for the head query. (Confidence: HIGH — consistently described across independent SEO analysts.)
- **Passage length:** one analysis put the optimal extraction window at **~134–167 words** `[INDUSTRY, Wellows, Dec 2025]` (LOW–MEDIUM confidence; single source, plausible, do not treat as a hard rule).
- **Source age skew:** AI Overviews cite **older domains heavily — ~49% of citations from domains 15+ years old** `[INDUSTRY, 2026]`.
- **Official stance on optimization:** Google states you do **not** need `llms.txt`, special machine-readable files, Markdown, or any special schema.org type to appear in AI features `[OFFICIAL, Google AI-features docs, reaffirmed 2026-06-15]`.

### Traffic impact (the "click collapse")
This is the business case for GEO, and the numbers **genuinely conflict by methodology** — flag this to the writer rather than picking one:
- **Randomized field experiment (Jan–Feb 2026):** AI Overviews reduced outbound organic clicks **38%** on triggered queries; zero-click rose 54%→72%; removing AIO raised clicks from 0.38→0.61 per search `[STUDY]`. This is the strongest causal evidence (randomized, within-subject).
- **Ahrefs SERP-CTR model (Dec 2025 data):** presence of an AIO cut top-result CTR **~58%** `[STUDY/INDUSTRY]`.
- **Pew Research (Mar 2025, 900 users / 68,879 searches):** organic click rate 15%→8% when an AI summary is present `[STUDY]`.
- **AI Mode specifically:** ~**93% of AI Mode queries produce zero outbound clicks** `[INDUSTRY, 2026]`; general Google zero-click ~68% early 2026 `[STUDY, 2026]`.
- **Writer guidance:** cite the **38% randomized figure** as the defensible causal number and the 58% as the upper-bound correlational estimate. Do not average them; state the range and the methodology difference.

### ChatGPT Search
- **Hybrid retrieval:** for ~**65.5% of queries ChatGPT does not trigger web search** and answers from training data alone `[INDUSTRY, 2026]` — so for those, visibility depends on being in the *training corpus*, which you influence only over long horizons. When it does search, it uses a Bing-derived real-time index.
- **Source skew:** heavily favors **Wikipedia (~48% of cited sources)** and older/authoritative domains (~46% of citations from 15+ year domains) `[INDUSTRY, 2026]`.
- **Access gate:** `OAI-SearchBot` builds the search index; blocking it removes you from ChatGPT search answers `[OFFICIAL, OpenAI bot docs]`.

### Perplexity
- **Retrieves on every query** (no training-only path), pulling from multiple search APIs (Google + Bing) `[INDUSTRY, 2026]`.
- **Recency-biased:** cited **content <30 days old at ~82%** in one 2026 analysis `[INDUSTRY]`; visible year signals ("2026" in title/H1) reportedly lift Perplexity citation ~30% `[INDUSTRY]` (MEDIUM; recency bias is real and cross-corroborated, the exact 30% is single-source).
- **Community-source skew:** favors **Reddit (~47% of cited sources)** `[INDUSTRY, 2026]`.

### Microsoft Copilot
- **Two hard gates:** (1) indexed and ranking in **Bing**, then (2) content structured cleanly enough to extract a clean answer `[INDUSTRY, 2026]`. GPT-backed, Bing-index-fed.
- **Most distinct surface:** ~88% of its citations are unique to Copilot. Winning Copilot ≈ winning Bing SEO first.

### Cross-surface source-type pattern (the durable takeaway)
Wikipedia, Reddit, YouTube, and other **UGC/authority hubs are disproportionately cited across all engines** `[INDUSTRY, multiple, 2026]`. Being *present and well-described on third-party high-authority surfaces* is a bigger lever than any on-page tweak. (Confidence: HIGH on the pattern.)

---

## Citation Evidence — what measurably increases citation

### The anchor study (the one real experiment)
**Princeton "GEO: Generative Engine Optimization"** (Aggarwal, Murahari, Rajpurohit, Kalyan, Narasimhan, Deshpande; arXiv 2311.09735; **KDD 2024**) `[STUDY]`. Method: 9 tactics tested across **GEO-bench = 10,000 queries × 8 domains**, on a Bing-Chat-mimic engine, validated on Perplexity. Metric: **position-adjusted word count** ("impression score"), plus citation recall/precision. Headline: GEO tactics lift visibility **up to ~40%**.

Per-tactic results (magnitudes are from the paper as reported by secondary sources; treat exact figures as approximate — the paper's own headline is "up to 40%"):

| Tactic | Effect | Notes / domain skew | Confidence |
|--------|--------|---------------------|-----------|
| **Cite Sources** | +30–40% (up to **+115%** for lower-ranked/5th-position content) | Biggest equalizer for non-top-ranked pages | HIGH direction, MEDIUM magnitude |
| **Quotation Addition** | +30–40% | Strongest in People/Society, Explanation, History | HIGH / MEDIUM |
| **Statistics Addition** | +30–40% | Strongest in Law/Government, Opinion; compounds with Cite Sources | HIGH / MEDIUM |
| **Fluency Optimization** | +15–30% | Best paired with Statistics | MEDIUM |
| **Authoritative Voice** | +10–20% | Strongest in History, Explanation | MEDIUM |
| **Keyword Stuffing** | ~0 / negative | Classic SEO tactic that actively fails in GEO | HIGH |
| **Easy-to-Understand simplification** | small / negative | Over-simplifying removes citable specifics | MEDIUM |
| **Content Padding** | ~0 | Length-for-length's-sake does nothing | MEDIUM |
| **Pure Persuasive Language** | small / negative | Marketing tone repels extraction | MEDIUM |

**Critical caveats the writer must carry forward:**
1. **The paper is ~2 years old (Nov 2023 / KDD 2024)** and tested on 2023-era Bing Chat + Perplexity. The *ranking of tactics* (cite sources / quotes / stats win; stuffing / padding / persuasion lose) is the durable, transferable finding. The *exact percentages* should NOT be quoted as current-engine truth. Confidence on 2026 magnitudes: LOW–MEDIUM.
2. Effects are **domain-dependent** — no universal multiplier.
3. The metric is *impression within a response*, not necessarily click or conversion.

### Corroborating / extending signals (2025–2026)
- **Distribution beats on-page:** publishing across many third-party publications reportedly increases AI citations **up to 325%** vs. own-site-only `[INDUSTRY, 2026]` (LOW–MEDIUM; direction matches the cross-surface source-skew data and is the most-repeated claim in the space).
- **Community presence:** domains with heavy Reddit/Quora brand mentions have **~4x higher citation odds** `[INDUSTRY, SE Ranking, 2026]` (MEDIUM). Social's share of AI citations climbed past **9% by Jan 2026, Reddit-dominated** `[INDUSTRY, Tinuiti Q1 2026]`.
- **Quantified target from practitioners:** ~**2+ attributed expert quotes per 1,000 words**, plus verifiable statistics `[INDUSTRY]` — a reasonable operational default that *aligns with* the Princeton quote/stat findings (MEDIUM).
- **The convergent, high-confidence recipe:** structural clarity (answer-first, extractable passages), factual specificity (stats + named sources), entity clarity (unambiguous who/what you are), and third-party validation. Every independent source lands here. **This is the safest prescriptive core.** (Confidence: HIGH on the recipe; MEDIUM on any single number.)

### Schema / structured data (contested — flag explicitly)
- **Official:** Google says there is **no special schema you need** for AI features `[OFFICIAL, 2026]`; at I/O 2026 framed schema as **"correlation, not causation"** — it signals trust/structure to Gemini as to Googlebot.
- **Industry claims:** "2.5x higher citation with schema," "+40% AIO appearances with full schema," "73% improvement in AIO selection" `[INDUSTRY, 2026]` — all vendor-sourced, self-interested, methodology opaque (LOW–MEDIUM).
- **Resolution for the prompt:** treat schema (Article, Organization, FAQ where still supported, Product) as **cheap, low-risk hygiene that plausibly helps and does not hurt** — NOT as a guaranteed lever. Do not promise a citation lift from schema.

---

## llms.txt & AI Crawlers

### llms.txt — 2026 reality check (do not oversell)
- **No major AI platform honors it for search visibility.** As of Q1 2026, **OpenAI, Google, Anthropic, Meta, Mistral have not committed to reading/acting on `llms.txt` in production search** `[INDUSTRY/OFFICIAL synthesis, 2026]`.
- **Google, explicitly:** `llms.txt` is **not required** for Google Search; note added to its AI-optimization guide **2026-06-15** `[OFFICIAL]`.
- **Adoption vs. use gap:** adoption rose ~8.8x YoY, but **~97% of valid `llms.txt` files received zero AI requests in May 2026** `[STUDY, ~38,000-domain crawl]`. It is largely *written but not read*.
- **Where it genuinely matters:** **developer/agent tooling** — Cursor, GitHub Copilot, RAG frameworks, Anthropic's Claude products, and Perplexity **do** consume it when present `[INDUSTRY/OFFICIAL, 2026]`. Worthwhile for sites with **substantial docs/APIs/structured product info** an agent must navigate.
- **Prescription:** For a *marketing/content* site chasing AI-search citations → `llms.txt` is **optional, low priority, do not expect visibility gains**. For a *docs/API/product* site → implement it as a clean site map for agents. Confidence: HIGH.

### AI crawler landscape — the "block training / allow search" consensus
The 2026 operator consensus: **allow retrieval/search bots, disallow training bots.** Vendors deliberately split fleets so this is possible `[OFFICIAL bot docs + INDUSTRY consensus, 2026]`.

| Vendor | ALLOW (search/retrieval → drives citations) | Consider blocking (training) | User-triggered fetch |
|--------|---------------------------------------------|------------------------------|----------------------|
| OpenAI | `OAI-SearchBot` | `GPTBot` | `ChatGPT-User` (post-click) |
| Anthropic | `Claude-SearchBot` | `ClaudeBot` | `Claude-User` |
| Perplexity | `PerplexityBot` | — | `Perplexity-User` |
| Google | (Googlebot powers AIO/AI Mode — do not block) | `Google-Extended` (opts out of Gemini training only, not AIO) | — |
| Apple | — | `Applebot-Extended` (training opt-out) | `Applebot` (Search/Siri) |
| Common Crawl | — | `CCBot` (feeds many trainers) | — |

**Load-bearing facts:**
- **Blocking `OAI-SearchBot` removes you from ChatGPT search answers** `[OFFICIAL]`. Blocking a *search* bot is a direct visibility cost; blocking a *training* bot is not.
- **`Google-Extended` opts out of Gemini model training only — it does NOT remove you from AI Overviews/AI Mode**, which are served via Googlebot. A common, costly misconception. `[OFFICIAL]`
- **Compliance is not universal:** `Bytespider` (and at times Perplexity's stealth fetchers) have been documented **ignoring robots.txt**; robots.txt is advisory. Enforce non-compliant bots at **WAF/CDN** level, not robots.txt. Bytespider is the single highest-volume offender in several datasets (~90% of AI-crawler traffic on some sites). `[INDUSTRY, 2026]`
- **CDN interaction:** Cloudflare/Fastly bot-management can block AI bots by category (incl. "AI training") independent of robots.txt — verify your CDN isn't silently blocking the *search* bots you want to allow. `[INDUSTRY, 2026]`

**Prescription:** Default posture = **allow all search/retrieval + user bots, allow Googlebot, optionally block training bots** (`GPTBot`, `ClaudeBot`, `CCBot`, `Google-Extended`, `Applebot-Extended`) if the client wants to opt out of training. Enforce known bad actors (`Bytespider`) at the edge. Confidence: HIGH.

---

## GEO × SEO Relationship

**The decoupling is the headline finding of 2026.** Overlap between top-Google-ranking pages and AI-cited sources has **collapsed from ~70% to under 20%** `[STUDY/INDUSTRY, 5W Research + BrightEdge, 2026]`.

Supporting data (note the spread — report as a range):
- Ahrefs (Feb 2026, 863K keyword SERPs): **only ~38% of AIO-cited pages rank in the top 10** — down from **~76% in mid-2025** `[STUDY]`. This ~76%→38% drop in ~12 months is the cleanest single time-series.
- **~80% of LLM citations don't rank in Google's top 100** for the original query `[INDUSTRY, 2026]`.
- BrightEdge: **+400% citations from positions 21–30**; a claimed **89% of AI citations from beyond the top 100** `[INDUSTRY, 2026]` (the 89% is aggressive/single-source — LOW–MEDIUM).
- **Exception — YMYL:** healthcare, insurance, finance retain **~68–75% citation-to-top-10 overlap**, because trust signals drive both ranking and citation `[INDUSTRY, 2026]`.

**Where GEO and SEO conflict, and the resolution:**
- **Keyword density / stuffing:** helps neither now; actively fails in GEO (Princeton). → Write for entities and answers, not keyword frequency.
- **Backlink volume:** classic SEO lever; GEO rewards **brand mentions and third-party context even without links** ("LLMs cite brands from unlinked mentions") `[INDUSTRY, 2026]`. → Shift PR goal from "get the link" to "get accurately described in a credible source."
- **Persuasive/marketing tone:** can aid conversion pages but *repels* extraction (Princeton). → Separate answer-optimized informational content from persuasion-optimized conversion content.
- **What still overlaps:** technical crawlability, page structure, E-E-A-T/trust, and being indexed (Bing for Copilot/ChatGPT, Google for AIO). **SEO remains the prerequisite substrate; GEO is the layer on top.**

**The honest framing for the prompt (avoid hype):** SEO is **not dead and still sends more total traffic than all AI surfaces combined** `[INDUSTRY consensus, 2026]`. GEO is **additive**, not a replacement. But the *marginal* opportunity and the *divergence* are now large enough that a top-10 Google ranking no longer guarantees AI visibility — they must be optimized as related-but-distinct targets. Confidence: HIGH.

---

## Measurement

**How AI visibility is tracked in 2026 (four methods, decreasing reliability):**
1. **Prompt-sampling / share-of-voice platforms** — run a fixed prompt set repeatedly across engines, score brand mention/citation frequency and sentiment. **Standard operating model: Define → Sample → Score → Alert.** The category leader **Profound** ($1B valuation, ~$155M raised, 700+ enterprise incl. ~10% of Fortune 500, up to 10 models) `[INDUSTRY, Feb 2026]`; accessible tier **Otterly** ($29–989/mo); others: Peec, Superlines, Visiblie, LLM Pulse. Vendor-reported "accuracy vs. manual API": Visiblie 97.3%, Profound 96.1%, Otterly 94.7% `[INDUSTRY]` (self-reported — LOW confidence, not independently audited).
2. **UI-scraping tools** (Peec, Superlines) — simulate real user sessions rather than hitting APIs; closer to *what users actually see* than API-based tools.
3. **Referral analytics** — measure real sessions from `chat.openai.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com` in GA4/server logs. Ground truth for *traffic*, but **undercounts influence**: most AI value is zero-click brand exposure that never refers.
4. **Brand-mention / citation-share tracking** — which of your earned placements LLMs actually cite; share of voice vs. named competitors; accuracy + sentiment of how the AI describes you.

**Reliability — the core caveat the prompt must encode:**
- **LLMs are non-deterministic.** Same prompt, same engine, same moment → different answers. A single check is noise.
- **Mitigation = multi-sampling at scale.** Run each prompt many times; aggregate like a poll. Practitioners cite needing **thousands of prompts, run from the UI (not just APIs)** for a statistically stable read.
- **Honest characterization from the field: "more art than science… expect fluctuation."** `[INDUSTRY, 2026]`
- **Silent drift:** model updates change citation behavior overnight; visibility can move with no content change. Re-baseline on known model releases.

**Prescription:** Never report a single-run result. Default to a **defined prompt panel (≥ dozens of prompts per topic), ≥ multiple samples each, tracked over time as a trend, cross-checked against referral logs.** Report **share-of-voice trend + sentiment/accuracy**, not a point estimate. Confidence: HIGH on the method; the tools' own accuracy claims are LOW confidence.

---

## Dead / Overhyped Tactics

| Tactic | Verdict | Evidence |
|--------|---------|----------|
| **Keyword stuffing / keyword-density targeting** | **Dead.** Fails in GEO and harms SEO. | Princeton `[STUDY]`; NLP-era Google `[OFFICIAL/INDUSTRY]` |
| **`llms.txt` as a citation "hack"** | **Overhyped for search visibility.** Not honored by major search engines; ~97% never fetched. Keep for docs/agent use only. | `[OFFICIAL Google 2026-06-15]`, `[STUDY 38K-domain crawl]` |
| **Schema as a guaranteed citation lever** | **Overhyped.** "Correlation, not causation" per Google I/O 2026. Do as hygiene, don't promise gains. | `[OFFICIAL, 2026]` |
| **Content padding / length-for-length's-sake** | **Dead.** No effect on citation. | Princeton `[STUDY]` |
| **Pure persuasive / marketing tone on informational pages** | **Counterproductive** for extraction. | Princeton `[STUDY]` |
| **Over-simplification ("explain like I'm 5" everywhere)** | **Neutral-to-negative** — strips citable specifics. | Princeton `[STUDY]` |
| **Blocking training bots to "protect" content while expecting citations** | **Self-defeating if you block the *search* bot.** Block `GPTBot`; do NOT block `OAI-SearchBot`. | `[OFFICIAL]` |
| **Assuming `Google-Extended` removes you from AI Overviews** | **False.** It's training-opt-out only; AIO served by Googlebot. | `[OFFICIAL]` |
| **Backlink-volume chasing as the AI lever** | **Overhyped for GEO** — unlinked brand mentions + accurate third-party description matter more. | `[INDUSTRY, 2026]` |
| **Single-run AI-visibility "checks" / screenshots as proof** | **Unreliable** — non-determinism makes them noise. | `[INDUSTRY, 2026]` |
| **"AI-optimized" content spun by AI at scale, thin** | **Overhyped/risky** — repels extraction, no factual specificity, and risks quality-signal penalties. | Convergent `[INDUSTRY]` |

---

## Implications for the Agent Prompt

**Prescriptive defaults the DECISION TREE and QUALITY GATE should encode:**

1. **Audit before prescribe (hard gate).** Before recommending anything, establish per-surface baseline: which engines cite the client today (multi-sample prompt panel), current Bing + Google indexation, current crawler access (robots.txt + CDN). Never prescribe blind.
2. **Surface-specific routing, not one "AI ranking."** Branch: Google AIO/AI Mode (win passages for fan-out sub-queries; Googlebot access) · ChatGPT (Bing index + training-corpus presence; `OAI-SearchBot` allowed) · Perplexity (recency + Reddit + `PerplexityBot`) · Copilot (Bing SEO first). Because 11% cross-surface overlap → coverage requires per-surface work.
3. **The durable content recipe (state as the safe core, HIGH confidence):** answer-first extractable passages (~40–160 words), verifiable **statistics**, **attributed quotes** (~2+/1,000 words), **cited sources**, unambiguous **entity/brand clarity**. This is the Princeton-anchored, cross-corroborated intersection. Present *magnitudes* as directional, not guaranteed.
4. **Off-site > on-site for the marginal win.** Prioritize accurate third-party presence (Reddit/Quora/YouTube/credible publications, Wikipedia where legitimate). Reframe PR from "get link" to "get accurately described." Cross-surface source-skew data supports this over any on-page tweak.
5. **Crawler stance = allow search/user bots, allow Googlebot; block training bots only on explicit client opt-out; enforce bad actors (`Bytespider`) at the edge.** Correct the two common misconceptions (`OAI-SearchBot`, `Google-Extended`) proactively.
6. **`llms.txt`: optional. Recommend only for docs/API/product/agent-facing sites; explicitly say it will not move search-citation visibility.**
7. **SEO is the substrate, GEO the layer.** Never frame GEO as SEO-replacement. Keep informational (extraction-optimized) and conversion (persuasion-optimized) content separate.
8. **Measurement = trend, not snapshot.** Mandate multi-sample prompt panels + referral cross-check; forbid single-run claims; re-baseline on model releases. State that tool accuracy claims are self-reported and unaudited.
9. **Evidence discipline in the prompt's own voice.** Instruct the agent to label recommendations by evidence class and confidence, quote the 38% (causal) / 58% (correlational) click figures with their methodology, and treat any "+X% from tactic Y" vendor stat as a hypothesis to test on the client's own prompt panel — not a promised outcome.
10. **Currency self-defense.** This field moves monthly; the prompt should instruct the agent to **verify crawler tokens, engine behavior, and platform llms.txt/schema stances against current official docs before relying on them**, and to distinguish measured findings from folklore in its recommendations.

**Confidence summary for the writer:**

| Area | Confidence | Why |
|------|-----------|-----|
| Surface divergence (per-engine source skew) | HIGH | Cross-corroborated large-N + consistent analyst reporting |
| Click-collapse direction | HIGH | Randomized study + Pew + Ahrefs agree on direction |
| Click-collapse magnitude | MEDIUM | 38–58% spread by methodology |
| Content recipe (stats/quotes/cite/structure/entity) | HIGH | Princeton `[STUDY]` + convergent industry |
| Content recipe exact effect sizes for 2026 engines | LOW–MEDIUM | Princeton is 2023-era; magnitudes drift |
| llms.txt reality | HIGH | Official Google statement + 38K-domain crawl |
| Crawler block/allow mechanics | HIGH | Official vendor bot docs |
| SEO↔GEO overlap collapse | HIGH direction / MEDIUM magnitude | Multiple studies, wide spread (17–38%) |
| Measurement method | HIGH | Convergent operating model |
| Tool accuracy numbers | LOW | Self-reported, unaudited |

---

## Sources (with dates)

**[STUDY] — measured research**
- Princeton — *GEO: Generative Engine Optimization* (Aggarwal et al.), arXiv 2311.09735, **KDD 2024**. GEO-bench 10K queries × 8 domains; up-to-40% visibility; per-tactic effects. https://arxiv.org/abs/2311.09735
- Randomized field experiment on AI Overviews, **Jan–Feb 2026** — 38% outbound-click reduction; zero-click 54%→72% (reported via Search Engine Journal). https://www.searchenginejournal.com/ai-overviews-cut-organic-clicks-38-field-study-finds/573145/
- Ahrefs — AIO CTR study (Dec 2025 data): ~58% top-result CTR reduction. https://ppc.land/googles-ai-summaries-now-swallow-58-of-clicks-that-once-went-to-websites/
- Ahrefs — Feb 2026, 863K SERPs: only ~38% of AIO citations from top 10 (down from ~76% mid-2025). https://almcorp.com/blog/google-ai-overview-citations-drop-top-ranking-pages-2026/ · https://news.designrush.com/ai-overview-citations-drop-ahrefs
- Pew Research — **Mar 2025**, 900 users / 68,879 searches: organic click 15%→8% with AI summary present (via Search Engine Land). https://searchengineland.com/google-zero-click-searches-2026-study-479717
- `llms.txt` adoption crawl — ~38K domains, May 2026: 97% zero AI requests. https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/
- 5W Research (2026) — top-ranking↔AI-cited overlap 70%→<20%. https://www.prnewswire.com/news-releases/new-5w-research-overlap-between-top-google-rankings-and-ai-cited-sources-has-collapsed-from-70-to-under-20-302760132.html

**[OFFICIAL] — platform documentation/statements**
- Google — AI-features / AI-optimization guidance: no llms.txt, no special schema required; llms.txt note added 2026-06-15; I/O 2026 "schema = correlation not causation." (Referenced across sources below; verify at Google Search Central current docs.) https://medium.com/@jsanthoshwriter/google-says-you-dont-need-llms-txt-so-why-is-everyone-talking-about-it-1756d5c98ffd
- OpenAI — Overview of OpenAI Crawlers (`GPTBot`, `OAI-SearchBot`, `ChatGPT-User`; blocking OAI-SearchBot removes ChatGPT-search visibility). https://developers.openai.com/api/docs/bots
- Anthropic/Perplexity crawler tokens (`ClaudeBot`/`Claude-SearchBot`/`Claude-User`; `PerplexityBot`/`Perplexity-User`) — via user-agent references. https://nohacks.co/blog/ai-user-agents-landscape-2026

**[INDUSTRY] — vendor/agency analysis (directional; self-interest noted)**
- Cross-surface citation overlap (~680M citations; 11% ChatGPT∩Perplexity; 88% Copilot-unique). https://www.tryprofound.com/blog/ai-platform-citation-patterns · https://discoveredlabs.com/blog/ai-citation-patterns-how-chatgpt-claude-and-perplexity-choose-sources
- Source skew / freshness (Wikipedia ~48%, Reddit ~47%, domain-age, Perplexity <30-day 82%). https://www.leapd.ai/blog/ai-visibility/how-chatgpt-google-ai-overviews-and-perplexity-source-information-in-2026 · https://www.pravinkumar.co/blog/perplexity-chatgpt-google-ai-mode-citation-differences-2026
- Query fan-out (8–12 sub-queries, Gemini 2.5, passage retrieval; ~134–167w). https://searchengineland.com/guide/query-fan-out · https://ipullrank.com/expanding-queries-with-fanout
- AI Mode adoption / zero-click 93%. https://nobori.ai/blog/google-ai-mode-zero-click-rate-100m-users-2026
- Crawler block/allow strategy + Bytespider non-compliance + CDN. https://www.anagram.ai/blog/ai-crawlers-explained-gptbot-claudebot-perplexitybot-and-how-to-let-them-in-2026 · https://www.digitalapplied.com/blog/ai-crawler-access-control-2026-robots-llms-txt-decision-matrix · https://cubitrek.com/blog/robots-txt-2026-managing-ai-crawler-budgets
- Off-site/PR/brand-mention lever (Reddit/Quora 4x; social >9% Jan 2026; unlinked mentions; +325% distribution). https://www.cmswire.com/digital-marketing/reddits-rise-in-ai-citations-what-marketers-must-know-about-aeo-strategy/ · https://www.meltwater.com/en/blog/digital-pr-ai-visibility · https://www.digitalapplied.com/blog/ai-share-of-voice-tracking-brand-citations-framework-2026
- Schema-for-AI claims (2.5x, +40%, 73% — self-interested). https://globerunner.com/structured-data-schema-markup-ai-2026/ · https://www.stackmatix.com/blog/structured-data-ai-search
- Measurement tools + non-determinism/multi-sampling. https://www.surmado.com/blog/best-ai-visibility-tools-2026 · https://searchengineland.com/llm-optimization-tracking-visibility-ai-discovery-463860 · https://nicklafferty.com/blog/llm-tracking-tools/
- GEO myths / dead tactics. https://www.arfadia.com/blog/geo-myths-debunked/ · https://ahrefs.com/blog/what-is-llms-txt/
- Princeton paper per-tactic breakdown (secondary). https://derivatex.agency/blog/princeton-geo-paper-plain-english/

**Currency note:** All URLs fetched/searched 2026-07-07. GEO behavior changes monthly; re-verify crawler tokens, engine mechanics, and Google's llms.txt/schema stance against current official docs before relying on any specific figure.
