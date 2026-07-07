# SEO Research — State of the Practice, Mid-2026

**Researched:** 2026-07-07
**For:** Author of `AGENT_SEO.md` (a standalone SEO specialist system prompt with a DECISION TREE and QUALITY GATE)
**Overall confidence:** MEDIUM-HIGH. Core mechanics (thresholds, policy structure, IndexNow stance, schema deprecations) are verified against official Google documentation. Quantitative impact figures (CTR deltas, rewrite rates, AI Overview prevalence) come from third-party studies that disagree on magnitude and are labeled accordingly.

**Evidence classes used below:** `[OFFICIAL]` = Google/Bing docs or official blog; `[STUDY]` = measured research with stated methodology; `[INDUSTRY]` = reputable practitioner consensus, multiple corroborating sources; `[SPECULATION]` = single-source, unverified, or contradicted — de-weighted and flagged.

**A discipline note for the prompt author, load-bearing:** SEO blog content in 2026 is heavily AI-generated and routinely invents precise-sounding dates and thresholds ("LCP tightened to 2.0s on March 2026"). Several such claims surfaced in this research and were **contradicted by Google's own current documentation**. The agent prompt must instruct: *treat any threshold, date, or "Google now does X" claim as a hypothesis until confirmed against `developers.google.com/search` or an official Google blog post.* This is the single most important behavioral rule for an SEO agent operating on a stale knowledge base.

---

## Current State (dated)

### The defining shift: search is now three surfaces, not one

As of mid-2026 a single query can be answered by three distinct Google surfaces, each ranking and citing differently: **classic organic Search**, **AI Overviews** (the summary block above results), and **AI Mode / Gemini** (a conversational answer surface). `[INDUSTRY]` The practical consequence: "ranking #1" no longer guarantees the click, because the answer may be synthesized above the blue links.

- AI Overviews appeared on roughly **48% of queries as of March 2026**, up from ~34% in December 2025 (Ahrefs). `[STUDY]` Skewed heavily toward informational queries (~39%) and away from transactional/e-commerce (~4%). `[STUDY]`
- **Zero-click searches ≈ 58.5% of US Google searches** (SparkToro/Datos). `[STUDY]` More than half of sessions end with no outbound click.
- CTR impact studies **disagree on magnitude** but agree on direction: reported organic CTR declines of **15%–46%** on AIO queries. `[STUDY]` One nuance worth carrying: brands *cited inside* an AI Overview reportedly see materially more clicks than uncited brands on the same SERP `[STUDY]` — i.e., the game shifts from "rank" to "rank **and** be cited."

**Implication for the agent:** SEO in 2026 is inseparable from being a citable source for generative surfaces. The SEO agent should hand off generative-answer optimization to the GEO agent rather than treating "organic rank" as the sole KPI. Traditional technical/content SEO remains the *foundation* both surfaces draw from — it is necessary but no longer sufficient.

### Ranking systems and updates

- **Helpful Content System is not a standalone system anymore.** Google folded it into the core ranking system in the **March 2024 core update**; there is no separate "HCU" classifier to recover from — recovery now happens through core updates. `[OFFICIAL]` Do not advise clients to "wait for the next HCU."
- **Core updates in 2026:** practitioner sources report a March 2026 core update (following a March 2026 spam update) and a May 2026 core update. `[INDUSTRY]` Specific rollout dates circulating in blogs are `[SPECULATION]` — verify against Google's Search Status Dashboard before citing a date.
- **Spam policies from the March 2024 update remain active and are the enforcement backbone:** scaled content abuse, expired-domain abuse, and site-reputation abuse. `[OFFICIAL]`

### AI-generated content: Google's actual position

Google does **not** penalize content for being AI-written. `[OFFICIAL]` The policy is **method-agnostic**: it targets *scaled content abuse* — mass-producing pages primarily to manipulate rankings with little user value — regardless of whether a human, a model, or a scraper produced them. `[OFFICIAL]` (Google, *Using gen-AI content* guidance.)

- What gets sites hit is **intent + outcome** (pages made for search engines, low added value), not authorship. The March 2026 spam/core updates explicitly named scaled content abuse and manipulative link schemes as targets. `[INDUSTRY]`
- Practitioner reports of 50–80% traffic drops on unedited mass-AI sites are `[INDUSTRY]`/`[STUDY]` and directionally consistent, but exact figures vary by source.

**Decision rule for the prompt:** *If content is AI-assisted → require human editorial review, first-hand experience signals, and demonstrable added value before publishing. If content is AI-generated at scale with no editorial layer → flag as a spam-policy risk (scaled content abuse), because Google's enforcement targets scaled low-value output, not the tool.* `[OFFICIAL]`

### Site reputation abuse ("parasite SEO")

The policy has hardened from manual-only to algorithmic. `[OFFICIAL]` policy exists (Google blog: *Defending Search users from Parasite SEO spam*); timeline is `[INDUSTRY]`: manual actions from ~March 2024, algorithmic enforcement reported from ~August 2025, reinforced by 2026 spam updates. Google can now treat a topically-divergent third-party subsection of an authoritative host as an independent entity and withhold the host's authority from it. `[INDUSTRY]`

- Regulatory wrinkle relevant to EU/international clients: the **European Commission opened a DMA investigation (12 Nov 2025)** into how this policy is applied to publishers; Google's May 2026 remedy offer was deemed insufficient. `[INDUSTRY]` The agent should note that enforcement specifics may differ under EU regulatory pressure.

**Decision rule:** *If a growth tactic relies on renting/embedding content under a stronger domain's authority (coupons, "best-of" review sections on news sites, third-party subfolders) → treat as high-risk and recommend against; lifespan of such pages has collapsed and detection is now algorithmic.* `[INDUSTRY]`

---

## Technical SEO Priorities

Priority order for a 2026 technical audit, highest-leverage first: **(1) crawlability of critical content in raw HTML, (2) indexation hygiene, (3) Core Web Vitals, (4) structured data, (5) internationalization correctness.**

### JavaScript rendering — the crawl/render pipeline

- Google processes **raw HTML first**, then **queues the page for rendering** via the Web Rendering Service (WRS), a headless **evergreen Chromium** (kept current, supports modern ES6+, async/await, Fetch). `[OFFICIAL]`/`[INDUSTRY]`
- **Correcting a common overstatement:** blogs describe a "two-wave" model with render delays of "hours to weeks." The *median* render delay is now short (minutes for most sites); Google walked back the rigid "two waves of indexing" framing years ago. `[OFFICIAL]` **However**, rendering is deferred and not guaranteed to be fast or complete for large or low-priority sites, and Google has signaled it will be **more selective about which pages it spends rendering budget on** in 2026. `[INDUSTRY]`
- Practical resource limits still bite: Googlebot won't fetch unbounded bytes per page, and JS/CSS/XHR needed for content must be crawlable (not blocked in robots.txt). `[INDUSTRY]`

**Decision rule:** *If a page's primary content or internal links exist only after client-side JS execution → require SSR, SSG, or prerendering so critical content and links are in the initial HTML response, because deferred rendering is a latency and completeness risk, not a guarantee.* `[OFFICIAL]`-grounded. *If the site is small and server-rendered → JS rendering is a non-issue; do not over-engineer.*

### Core Web Vitals — verified thresholds and honest ranking weight

**Verified against Google's official Core Web Vitals documentation, last updated 2025-12-10** `[OFFICIAL]`:

| Metric | "Good" threshold | Measures | Assessed at |
|--------|------------------|----------|-------------|
| **LCP** (Largest Contentful Paint) | **< 2.5 s** | Loading | 75th percentile, real-user field data |
| **INP** (Interaction to Next Paint) | **< 200 ms** | Responsiveness | 75th percentile, field data |
| **CLS** (Cumulative Layout Shift) | **< 0.1** | Visual stability | 75th percentile, field data |

- INP replaced FID as a Core Web Vital in March 2024 and is the **most-failed metric** (~43% of sites fail 200 ms per practitioner data). `[INDUSTRY]`
- Assessment uses the **75th percentile of a 28-day rolling window** of Chrome UX Report (CrUX) field data. `[OFFICIAL]`/`[INDUSTRY]`

**Two widely-circulated 2026 claims that are FOLKLORE — flag explicitly:**
1. *"Google tightened LCP to 2.0s in the March 2026 core update."* **Contradicted by official docs**, which still state 2.5s as of the 2025-12-10 revision. `[OFFICIAL]` vs `[SPECULATION]`. Do not repeat.
2. *"INP was promoted to an equal ranking signal on March 18, 2026."* No official confirmation; not in the Core Web Vitals doc. `[SPECULATION]`.

**Honest ranking weight:** CWV is a **real but weak, tie-breaker-grade signal**. Google's consistent position: page experience is one of many signals; strong content on a slow page still outranks thin content on a fast page. `[OFFICIAL]` The defensible practitioner framing: *CWV rarely wins you rankings but a failing INP/LCP can cap otherwise-good content in competitive SERPs, and it affects real conversion/bounce regardless of ranking.* `[INDUSTRY]`

**Decision rule:** *If CWV is failing AND content/authority are competitive with rivals → fix CWV, because it becomes the tie-breaker. If CWV is failing but content is the weak point → fix content first; CWV optimization won't rescue thin pages.* Prioritize **INP** (hardest to pass, driven by JS main-thread work), then LCP, then CLS.

### Indexing APIs, sitemaps, robots

- **Google does not support IndexNow (as of 2026)** and has no announced plan to. `[OFFICIAL]`-adjacent/`[INDUSTRY]` (Google's public position + its pull-based Caffeine architecture). Bing, Yandex, Naver, Seznam, Yep do support it. Google's own **Indexing API is scoped to `JobPosting` and `BroadcastEvent` (livestream) content only** — not general-purpose. `[OFFICIAL]`
- **XML sitemaps + Search Console remain the discovery mechanism for Google.** `[OFFICIAL]` Sitemap hygiene: include only indexable, canonical, 200-status URLs; **set `lastmod` only on real content changes** — Google learns to distrust and ignore a site's `lastmod` if it's falsified. `[OFFICIAL]`/`[INDUSTRY]`
- **robots.txt controls crawling, not indexing.** A URL blocked in robots.txt can still be indexed (URL-only) if linked externally. To *prevent indexing*, allow the crawl and use `noindex` (meta or header). `[OFFICIAL]` This distinction is a frequent audit failure.

**Decision rule:** *If the client also targets Bing/Yandex or needs fast non-Google indexing → implement IndexNow (low cost, real benefit there). For Google → rely on sitemaps, internal linking, and Search Console URL Inspection; do not promise IndexNow helps Google, because it does not.* `[INDUSTRY]` *If a page must be kept out of the index → use `noindex` and keep it crawlable; never rely on robots.txt disallow for de-indexing.* `[OFFICIAL]`

---

## Structured Data

### What still produces rich results (2026)

Verified as still-supported rich-result types: **Product, Review/AggregateRating, Article, Recipe, Video, Organization, LocalBusiness, BreadcrumbList, Event, FAQ (markup valid but SERP feature removed — see below), JobPosting, Q&A (limited).** `[INDUSTRY]`/`[OFFICIAL]`

### Deprecations 2024–2026 (the agent must not recommend dead types for rich results)

- **June 2025 — seven types retired as rich results:** Book Actions, Course Info, Claim Review, Estimated Salary, Learning Video, Special Announcement, Vehicle Listing. `[INDUSTRY]` (widely corroborated; verify each against the Rich Results docs before advising).
- **January 2026 — Practice Problem** removed from Rich Results Test, Search Console reporting, and appearance filters. `[INDUSTRY]`
- **May 7, 2026 — FAQ rich results stopped displaying in Search.** Critical nuance: **`FAQPage` schema is still valid Schema.org vocabulary, will not error, and is not "deprecated"** — only the *SERP visual feature* ended. `[INDUSTRY]` Google states rankings are unaffected; this is a search-appearance change, not an algorithmic one. `[OFFICIAL]`-stated/`[INDUSTRY]`

### The role beyond rich results — increasingly the main point

Structured data's value in 2026 is shifting from "pretty SERP feature" to **machine-readable entity grounding for Google's Knowledge Graph and AI surfaces.** `[INDUSTRY]`

- `Organization` + `sameAs` + `knowsAbout` help Google resolve your content to a **known entity**, feeding the Knowledge Graph that underpins AI Overviews / AI Mode answer assembly. `[INDUSTRY]`
- Practitioner/third-party research suggests marked-up pages are **cited more often** by AI answer surfaces (one source cites a large "selection boost"; treat magnitude as `[STUDY]`/`[SPECULATION]`, direction as `[INDUSTRY]`).
- Google's own line is that it is **not diminishing structured data's role**, even as it prunes rich-result *features*. `[OFFICIAL]`-stated/`[INDUSTRY]`

**Decision rule:** *Recommend structured data for two distinct reasons and be explicit which applies: (a) to win a still-supported rich result → use the type only if it's on the current supported list; (b) to establish entity identity for Knowledge Graph / AI citation → prioritize Organization, Article with author, Product, and `sameAs`/`knowsAbout` linkage even when no rich result renders.* *Never add FAQ/HowTo/deprecated markup expecting a SERP feature; add valid schema only where it aids machine understanding.*

---

## Content & E-E-A-T

### Operationalizing E-E-A-T (making the intangible measurable)

E-E-A-T is **not a direct ranking score**; it is a framework Google's *systems approximate through observable proxy signals* and its *human quality raters* evaluate to calibrate those systems. `[OFFICIAL]` The agent's job is to make the proxies present and verifiable:

| Pillar | Measurable proxy signals the agent can audit/require |
|--------|------------------------------------------------------|
| **Experience** | First-hand evidence in content: original photos, test data, "we used this for N months," specifics only a practitioner would know. The 2026 emphasis is on *demonstrated* experience. `[INDUSTRY]` |
| **Expertise** | Named authors with bios and verifiable credentials; author entity linked via `sameAs` to authoritative profiles; topical depth/coverage. `[INDUSTRY]` |
| **Authoritativeness** | Editorial backlinks and citations from recognized sources; brand mentions; entity presence in Knowledge Graph. `[INDUSTRY]` |
| **Trust** (the load-bearing pillar) | Accurate, current information; clear sourcing; contact/about/policy transparency; HTTPS; for YMYL, credential and fact-check rigor. `[OFFICIAL]` (raters weight Trust highest). |

- **Author-level signals rose sharply in 2026.** Google added an **Authors section to Search Central docs (Feb 2026)** and ran a **Discover-only core update rewarding named authors with verifiable credentials**, with anonymous content losing Discover ground. `[INDUSTRY]` E-E-A-T assessment is increasingly happening **per-author, not just per-page**. `[INDUSTRY]`

**Decision rule:** *If content is YMYL (health, finance, legal, safety) → require named credentialed authorship, citations, and factual review; Trust and Expertise gate everything here. If content is experiential (reviews, how-to, travel) → require first-hand Experience signals; a generic aggregated summary will underperform demonstrably-used content.* `[OFFICIAL]`/`[INDUSTRY]`

### Title tags and meta descriptions — Google rewrites aggressively

- Google **rewrites title links very often**: ~**76% in Q1 2025** per McAlpin's study (up from ~61% in 2023, Zyppy's earlier study). `[STUDY]` When it rewrites, it strips an average of ~2.7 words and keeps ~35% of the original. `[STUDY]`
- Google rewrites **meta descriptions ~60–70%** of the time, often to match the specific query. `[STUDY]`/`[INDUSTRY]`
- Rewrites are driven by **query-match and clarity**, not keyword stuffing. Titles that are concise (~**51–60 characters** had the lowest rewrite rates), clear, and intent-matched survive most often. `[STUDY]`

**Decision rule:** *Write titles for a single clear intent at ~50–60 chars to minimize rewrites; treat meta descriptions as CTR influence, not a ranking factor, and expect Google to override them for ~2/3 of queries. Do not obsess over meta-description keyword inclusion — it is not a ranking input and is usually replaced.* `[STUDY]`/`[OFFICIAL]`

### Internal linking — real, measurable, under-exploited

- Internal links distribute PageRank and are one of the strongest topical signals via **descriptive anchor text**. `[INDUSTRY]` A 2026 study of ~23M internal links reported pages with ≥1 exact-match internal anchor had ~5× the traffic of those without `[STUDY]` (correlational — treat as directional, not causal).
- Structural rules with consensus support: keep key pages **within ~3 clicks of the homepage**; use a pyramid (pillar → cluster) architecture; audit **orphan pages** (a large share of pages get zero internal links and struggle to be discovered). `[INDUSTRY]`
- Anchor guidance shifted: **descriptive/varied** anchors, not rigid exact-match. Blog-quoted precise ratios (e.g., "15–25% exact match") are `[SPECULATION]` — use as heuristics, not rules.

**Decision rule:** *If pages are orphaned or buried >3 clicks deep → fix internal links first; it's the cheapest ranking and crawl-efficiency lever available. Use descriptive anchors that reflect the destination topic; avoid identical exact-match anchors sitewide, which now reads as manipulation.* `[INDUSTRY]`

---

## International

- **hreflang remains the mechanism** for language/region targeting and is implementable three ways: `<head>` link tags, HTTP headers (for non-HTML like PDFs), or **XML sitemap** (best for large sites — avoids bloating every page's head). `[OFFICIAL]`/`[INDUSTRY]`
- **Non-negotiable correctness rules** (each is a common, cluster-breaking failure `[INDUSTRY]`):
  - **Bidirectional/reciprocal** annotations: if A points to B, B must point back to A, or Google ignores the pair.
  - **Self-referencing** hreflang on every page.
  - **Correct ISO codes:** language lowercase, region uppercase, hyphen. Classic errors: `en-uk` (invalid — Britain is `en-gb`), and `uk` means **Ukraine**, not the United Kingdom.
  - **Canonical must self-reference within each language** — never canonicalize the Spanish page to the English one; that contradicts hreflang and collapses the cluster.
  - All hreflang targets must be **200 OK, indexable** URLs.
  - **`x-default`** once, for the language/region selector or default fallback page.
- Reported reality: a large majority of international sites carry hreflang errors `[INDUSTRY]` — so on any multi-region site, **audit hreflang before anything else**.

### Turkish-market / non-English nuances

- Turkish is a **single dominant language–region** (`tr` / `tr-tr`), so hreflang complexity is low **unless** the site also serves German-Turkish diaspora or English variants — then the cluster and `x-default` rules above apply. `[INDUSTRY]`
- **Turkish dotted/dotless İ/ı casing** is a genuine technical trap: keep URLs lowercase-ASCII where possible, and ensure title/heading casing logic is locale-aware so `İstanbul`/`istanbul` don't fragment matching. `[INDUSTRY]`/`[SPECULATION]` on SEO impact — verify per-project.
- Yandex retains meaningful share in some Turkic/CIS-adjacent contexts and **does support IndexNow**, so for those audiences IndexNow has real value even though Google ignores it. `[INDUSTRY]`

**Decision rule:** *If the site is single-language single-region → skip hreflang entirely; adding it wrong is worse than omitting it. If multi-region → audit reciprocity, self-reference, ISO codes, and per-language canonicals before optimizing anything else, because a broken hreflang cluster mis-serves the wrong-country page and silently caps international performance.*

---

## Measurement & Evidence

What a 2026 practitioner actually trusts, and the limits the agent must state honestly:

| Source | Use it for | Known limits (state these) |
|--------|-----------|----------------------------|
| **Google Search Console** | Ground truth for *Google* impressions, clicks, position, indexation status, CWV field data, manual actions. **24-hour view** (launched Dec 2024) for near-real-time post-publish signal; **weekly/monthly aggregation** (Dec 2025). `[INDUSTRY]` | Sampled/aggregated; ~1,000-row UI cap (use the API/bulk export for more); position is averaged; **does not** show AI Overview/AI Mode impressions cleanly; 16-month history. `[INDUSTRY]` |
| **CrUX (Chrome UX Report)** | Real-user CWV field data — the *same data Google ranks on*. Available in GSC's CWV report, PageSpeed Insights, and the CrUX API/BigQuery. `[OFFICIAL]` | Only origins/pages with enough Chrome traffic get field data; 28-day rolling, 75th percentile — slow to reflect fixes. `[OFFICIAL]` |
| **Server log files** | The only source of **actual Googlebot behavior**: what's crawled, how often, crawl budget waste, render-vs-raw fetch patterns, status codes at scale. `[INDUSTRY]` | Requires log access + tooling; high-effort; essential mainly for large sites. `[INDUSTRY]` |
| **Lab tools** (Lighthouse, WebPageTest) | Diagnosing *why* CWV fails (lab, reproducible). | Lab ≠ field; **rankings use field/CrUX, not Lighthouse scores** — never report a Lighthouse score as "your ranking CWV." `[OFFICIAL]` |
| **Third-party rank/visibility tools** (Ahrefs, Semrush, etc.) | Competitive view, keyword/backlink discovery, SERP-feature and AIO-presence tracking. | Modeled estimates, not Google truth; increasingly report AIO/citation presence as a new KPI. `[INDUSTRY]` |

**The measurement loop the agent should run:** hypothesis → change → measure in the *field* source that matches the claim (GSC for clicks/impressions/index, CrUX for CWV, logs for crawl) → wait for the relevant lag (28 days for CWV, days–weeks for ranking/index) → confirm before claiming causation.

**Decision rule:** *Match the evidence source to the claim. Never validate a CWV fix with Lighthouse (lab) — wait for CrUX (field). Never validate an indexation fix with a rank tracker — check GSC URL Inspection / Page Indexing. Never assert a ranking change is causal from a single week of data given core-update volatility.* `[OFFICIAL]`/`[INDUSTRY]`

---

## Dead Tactics

Standard advice from ~2020–2023 that is now useless or actively harmful. The agent should recognize and stop these on sight.

| Dead / harmful tactic | Status 2026 | Why | Evidence |
|-----------------------|-------------|-----|----------|
| **Keyword density targets / stuffing** | Harmful | NLP (BERT/MUM-era) understands synonyms, entities, intent; density reads as spam. | `[INDUSTRY]` |
| **Exact-match anchor text everywhere** (internal or external) | Harmful | Triggers link-spam signals; use descriptive/varied anchors. | `[INDUSTRY]` |
| **Scaled/mass AI content with no editorial layer** | Harmful | Directly matches "scaled content abuse" spam policy; 2026 updates target it. | `[OFFICIAL]` |
| **Parasite SEO / renting authoritative subfolders** | Harmful | Algorithmic site-reputation-abuse enforcement since ~2025; page lifespans collapsed. | `[OFFICIAL]`/`[INDUSTRY]` |
| **"Recover from HCU" as a distinct workstream** | Obsolete | Helpful-content is inside core ranking since Mar 2024; no separate classifier. | `[OFFICIAL]` |
| **Waiting for FID / optimizing FID** | Obsolete | FID retired; **INP** is the responsiveness metric since Mar 2024. | `[OFFICIAL]` |
| **FAQ/HowTo schema for SERP real estate** | Obsolete | HowTo rich results gone earlier; FAQ rich results ended May 7 2026 (markup still valid, no feature). | `[INDUSTRY]` |
| **Guest-post link farms / bulk link buying** | Harmful | Link-spam systems + March 2026 spam update target manipulative link schemes. | `[INDUSTRY]` |
| **Meta-keywords tag; obsessing over meta-description keywords** | Useless | Meta keywords ignored for years; meta descriptions rewritten ~2/3 of the time and not a ranking factor. | `[OFFICIAL]`/`[STUDY]` |
| **Chasing a "100" Lighthouse score for rankings** | Misguided | Rankings use CrUX field data at p75, not lab Lighthouse. | `[OFFICIAL]` |
| **Submitting to Google via IndexNow** | Useless (for Google) | Google does not support IndexNow. | `[OFFICIAL]`/`[INDUSTRY]` |
| **`llms.txt` for Google/AI ranking** | Useless (2026) | Google confirmed it doesn't use it; ~97% of files got zero requests (study). Only useful for dev-doc/IDE agents. | `[OFFICIAL]`/`[STUDY]` |
| **Falsifying sitemap `lastmod` to force recrawl** | Harmful | Google learns to distrust and then ignores your `lastmod`. | `[OFFICIAL]` |
| **robots.txt `Disallow` to de-index a page** | Broken | Disallow blocks crawl, not indexing; use `noindex` and keep it crawlable. | `[OFFICIAL]` |
| **Thin doorway/location pages at scale** | Harmful | Scaled content / doorway policies. | `[OFFICIAL]` |

---

## Implications for the Agent Prompt

Concrete, prescriptive guidance for whoever writes `AGENT_SEO.md` (ROLE / METHODOLOGY / DECISION TREE / OUTPUT FORMAT / INTERFACES / QUALITY GATE):

**1. Encode "verify before asserting" as the top behavioral rule.** SEO advice decays fast and 2026 blog content invents thresholds. The prompt must direct the agent to confirm any threshold/date/policy claim against `developers.google.com/search`, Google Search Central blog, or the Search Status Dashboard before stating it — and to label its own confidence. This mirrors the LCP-2.5s-vs-folklore-2.0s catch in this research.

**2. DECISION TREE seeds (each phrased "if X → Y because [evidence]"):**
- Critical content behind client-side JS → require SSR/SSG/prerender (deferred render is a risk, not a guarantee). `[OFFICIAL]`
- CWV failing → fix only if content/authority are already competitive (tie-breaker signal); else fix content first. `[OFFICIAL]`
- Keep a page out of the index → `noindex` + crawlable, never robots.txt disallow. `[OFFICIAL]`
- Need fast indexing on Bing/Yandex → IndexNow; on Google → sitemaps + internal links (Google ignores IndexNow). `[OFFICIAL]`
- AI-assisted content → require editorial review + first-hand signals; scaled unedited AI → flag as spam-policy risk. `[OFFICIAL]`
- Multi-region → audit hreflang reciprocity/self-ref/ISO/per-language canonical before other work; single-region → skip hreflang. `[OFFICIAL]`
- Schema request → distinguish "for rich result" (only current supported types) vs "for entity/AI grounding" (Organization/author/`sameAs`). `[INDUSTRY]`
- Validate a CWV fix → CrUX field data after ≥28 days, never Lighthouse. `[OFFICIAL]`

**3. QUALITY GATE seeds (audit-before-prescribe, per the user's no-superficial constraint):**
- No recommendation ships without naming the evidence source and its recency; distinguish `[OFFICIAL]` from `[INDUSTRY]`/`[SPECULATION]`.
- No dead tactic from the table above is ever recommended.
- Every threshold cited carries its verification date (e.g., "LCP < 2.5s, per Google docs 2025-12-10").
- Any causal ranking claim requires field evidence + adequate lag + acknowledgment of concurrent core-update volatility.
- International recommendations only after an hreflang correctness audit.

**4. INTERFACES.** SEO owns crawl/index/render, technical health, on-page/content structure, CWV, structured data, internationalization, and the classic-Search measurement loop. It should **hand off to the GEO agent** for AI Overview/AI Mode citation optimization and answer-engine visibility (overlapping foundation: entity schema, E-E-A-T, citable content). It should **hand off to the ASO agent** for app-store surfaces. Flag where a deliverable it consumes (e.g., a rendering decision from a Frontend agent) is missing rather than assuming SSR exists.

**5. Frame the mission correctly for 2026:** the goal is no longer "rank #1" but "be the source Google's systems trust and cite" across three surfaces. Traditional technical + content + E-E-A-T work is the shared foundation; the agent should present it as necessary-but-not-sufficient and route generative-surface specifics onward.

---

## Sources (with dates)

**Official Google (highest authority):**
- Google Search Central — *Understanding Core Web Vitals and Google Search* (doc last updated **2025-12-10**; verified LCP < 2.5s, INP < 200ms, CLS < 0.1, p75 field data). `[OFFICIAL]` — https://developers.google.com/search/docs/appearance/core-web-vitals
- Google Search Central — *Google Search's Guidance on Generative AI Content* (method-agnostic, targets scaled abuse not authorship). `[OFFICIAL]` — https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Google Search Central Blog — *Inside Googlebot: demystifying crawling, fetching, and the bytes we process* (**March 2026**; crawl/render pipeline, WRS). `[OFFICIAL]` — https://developers.google.com/search/blog/2026/03/crawler-blog-post *(fetch returned nav only; verify body directly)*
- Google Search Central — *Build and Submit a Sitemap* (sitemap/`lastmod`/canonical hygiene). `[OFFICIAL]` — https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- The Keyword / Google blog — *Defending Search users from "Parasite SEO" spam* (site reputation abuse policy). `[OFFICIAL]` — https://blog.google/company-news/inside-google/company-announcements/defending-search-users-from-parasite-seo-spam/
- Google Search Central — *Latest Search Documentation Updates* (change log, incl. Authors section Feb 2026). `[OFFICIAL]` — https://developers.google.com/search/updates

**Studies (methodology stated; magnitudes vary — treat as directional):**
- Zyppy / John McAlpin — title-rewrite studies (~61% 2023 → ~76% Q1 2025). `[STUDY]` — https://zyppy.com/seo/google-title-rewrite-study/
- seoClarity — AI Overviews impact study. `[STUDY]` — https://www.seoclarity.net/research/ai-overviews-impact
- Ahrefs — AI Overview prevalence (~48% of queries, Mar 2026). `[STUDY]` — referenced across sources; verify at ahrefs.com
- SparkToro / Datos — zero-click ≈ 58.5% US searches. `[STUDY]`
- Search Engine Journal — *Google Says llms.txt Is Purely Speculative* (Illyes/Mueller; ~97% zero-request study). `[OFFICIAL]`-quote/`[STUDY]` — https://www.searchenginejournal.com/google-says-llms-txt-is-purely-speculative-for-now/577576/
- Search Engine Journal — *Google Is Not Diminishing the Use of Structured Data in 2026*. `[OFFICIAL]`-quote/`[INDUSTRY]` — https://www.searchenginejournal.com/google-is-not-diminishing-the-use-of-structured-data-in-2026/560516/

**Industry consensus (multiple corroborating practitioner sources, 2025-07 → 2026-07):**
- Structured data deprecations 2024–2026 & FAQ removal 2026-05-07 — getpassionfruit, thehoth, engagecoders, digitalapplied (retrieved 2026-07-07). `[INDUSTRY]`
- IndexNow vs Google — pressonify, crawlwp, seodisias (Google unsupported, 2026). `[INDUSTRY]`
- hreflang best practice & mistakes — linkgraph, clickrank, brightedge, scalarly (2026). `[INDUSTRY]`
- Site reputation abuse timeline & EU DMA probe — khalidseo, searchengineland (EU probe 2025-11-12). `[INDUSTRY]`
- Core Web Vitals 2026 field practice — digitalapplied, corewebvitals.io, ideafueled (used only for practitioner context; thresholds taken from official doc, **not** these blogs). `[INDUSTRY]`
- Internal linking evidence — 23M-link study via digitalapplied/rankability (correlational). `[STUDY]`/`[INDUSTRY]`
- E-E-A-T author-level shift & Feb 2026 Discover update — seo-kreativ, digitalapplied, theguidex. `[INDUSTRY]`
- GSC 2026 features (24h view Dec 2024, weekly/monthly Dec 2025) — marketing.inc, incremys, valuehits. `[INDUSTRY]`

**Flagged as SPECULATION / contradicted — do not propagate:**
- "LCP tightened to 2.0s in March 2026" — **contradicted by official docs (still 2.5s, 2025-12-10)**. `[SPECULATION]`
- "INP became an equal ranking signal on March 18 2026" — no official confirmation. `[SPECULATION]`
- Precise internal-anchor ratios ("15–25% exact match") — single-source heuristics. `[SPECULATION]`
- Specific 2026 core-update rollout dates from blogs — verify on Search Status Dashboard. `[SPECULATION]`
