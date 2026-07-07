# ASO Research — State of App Store Optimization, mid-2026

**Researched:** 2026-07-07 (live WebSearch/WebFetch, prioritizing last 12 months)
**Scope:** Apple App Store + Google Play, for authoring `AGENT_ASO.md`
**Evidence classes:** `[OFFICIAL]` = Apple/Google docs or newsroom; `[STUDY]` = measured data study; `[INDUSTRY]` = ASO-vendor/practitioner consensus (directional, not primary); `[SPECULATION]` = plausible but unconfirmed.
**Currency note:** Store surfaces changed materially in 2025-2026 (Play AI revamp Sept 2025 + I/O 2026; Apple WWDC 2026). Feature names and limits below are current as of the dates stamped on each claim. Anything version- or limit-specific must be re-verified at authoring time — this domain moves quarterly.

---

## App Store (Apple)

### Ranking / search signals (current best evidence)
- Apple has **never published its ranking algorithm**. The durable, consensus model is two signal families `[INDUSTRY, 2026]`:
  - **Textual relevance** — how well Title, Subtitle, and the 100-char Keyword field match the query. Title carries the highest single weight; Subtitle second; Keyword field third.
  - **Behavioral relevance** — tap-through rate, download velocity (downloads relative to recent baseline), and **post-install retention/engagement**.
- **The 2024→2026 rebalance is the headline trend:** both stores shifted weight *away from pre-install signals (keywords, raw installs)* and *toward post-install signals (retention, conversion, engagement)*. "Installs alone no longer win rankings; what users do after download matters more." `[INDUSTRY, 2026]` Treat retention and in-app conversion as first-class ASO levers, not just product concerns.
- Ratings volume + average and review quality feed ranking and conversion. `[INDUSTRY, 2026]`

### Custom Product Pages (CPP)
- CPPs = alternate product pages (own screenshots, preview videos, promo text), each with a **unique URL**, historically used as paid/social ad landing pages. `[OFFICIAL]`
- **Limit doubled to 70 CPPs per app (from 35), reported Oct 2025.** `[INDUSTRY, 2025]` (verify exact current cap in App Store Connect).
- **Contested claim — VERIFY BEFORE PRESCRIBING:** multiple 2025-2026 vendor posts state you can now *assign keywords to a CPP* so it surfaces in **organic** search instead of the default page. This contradicts the long-standing model where CPPs are reachable only by direct URL. Apple's own WWDC 2026 material talks about **Creative Assets in search results** and PPO, not CPP-organic-ranking. Class this `[INDUSTRY/SPECULATION, 2025-2026]` and have the agent confirm against App Store Connect docs before recommending a "CPP-for-organic" tactic.

### Product Page Optimization (PPO) — Apple's native A/B test `[OFFICIAL]`
- Tests **up to 3 treatments** against the original default page.
- Testable elements: **app icon, screenshots, app preview videos** (not text metadata; not the icon on iOS <15 for treatments).
- **Duration up to 90 days** (or manual stop). App must be **"Ready for Distribution"**; treatments require **iOS/iPadOS 15+** to be shown.
- Winner chosen by **estimated conversion-rate lift + confidence algorithms** (Bayesian-style), surfaced in App Store Connect Analytics. `[OFFICIAL]`
- **Not available** for CPPs, Apple Watch pages, or iMessage pages. Localize treatments per supported language. `[OFFICIAL]`
- **Practical limit:** icon changes in a PPO treatment ship the new icon to test users' home screens — factor that into icon tests.

### In-App Events
- Event cards (name ≤30 chars, short description ≤50 chars) appear on the product page, in search, editorial, and the Today/Games/Apps tabs; **event metadata is indexed** and considered for query relevance. `[OFFICIAL surface]` `[INDUSTRY: indexing/relevance, 2026]`
- Practitioner signal: apps publishing **~2-4 events/month** earn meaningfully more organic impressions than apps that never use the surface. `[INDUSTRY, 2026]` Concrete/descriptive event names outperform marketing-copy names (latter get rejected or shown less).

### 2025-2026 changes to know
- **AI-generated review summaries (iOS 18.4, March/April 2025)** `[OFFICIAL]`: a multi-step LLM condenses review themes into a paragraph above the reviews. English-only, US, limited apps at launch, expanding through the year; refreshed **≥weekly**; needs a sufficient review count. Developers can report bad summaries in App Store Connect; users long-press to flag. **Implication:** summaries surface *themes* — recurring complaints now shape the first impression, so review *content* (not just star average) is an ASO asset.
- **WWDC 2026 App Store expansion (June 2026)** `[OFFICIAL — Apple Newsroom]`:
  - **Personalized Collections** — recommendations based on a user's downloads/activity, across Apps, Games, and Search tabs (on-device intelligence).
  - **App Notes** — short text explaining *why* an app was recommended.
  - **Creative Assets** — rich media for the **product-page header and search results**; managed in a new centralized **Asset Library** (reusable across campaigns). The old "Feature Banner" was renamed **"Header"** and opened to all developers for editing/upload.
  - **Featuring Nominations** — developers can propose offers/limited-time discounts to the editorial team.
  - **Cross-developer App Store Bundles + Suites** and **cancellation/retention messaging** — commerce, not discovery, but relevant to LTV framing.

---

## Google Play

### Ranking signals (current best evidence)
- Consensus factor set `[INDUSTRY, 2026]`: **Title → Short Description → Long Description** keyword relevance; **install velocity & conversion**; **ratings/reviews**; **engagement/retention**; and **technical quality (Android vitals)**. Play indexes the **entire 4,000-char long description** (unlike Apple).
- Same 2024→2026 post-install rebalance as Apple: retention and conversion are now heavily weighted; metadata alone loses to real user behavior. `[INDUSTRY, 2026]`

### Android vitals as a ranking/visibility factor `[OFFICIAL]`
- Google states: if an app exceeds a **bad-behavior threshold**, "Play may reduce the visibility of your title" and may show a **warning on the store listing.** This is the one *officially confirmed* technical-quality→visibility link.
- **Current thresholds (user-perceived, 28-day window):**
  - **Crash rate:** 1.09% overall / 8% per-phone-model.
  - **ANR rate:** 0.47% overall / 8% per-phone-model.
- **Excessive partial wake locks (5% threshold): store-visibility impact begins March 1, 2026.** `[OFFICIAL]`
- Emerging-issue alerts fire after ~7 days of impact, giving ~21 days to fix before listing warnings. `[OFFICIAL]`
- Good vitals *boosting* rank (beyond avoiding suppression) is an **industry inference**, not officially stated. `[INDUSTRY, 2026]`

### Custom Store Listings (CSL) + Store Listing Experiments `[OFFICIAL feature]`
- **CSL count raised to 50 (from 5), up to 100 for Play partners** `[INDUSTRY, 2025]`; each CSL supports its own creatives, deep links, analytics, and **audience targeting** — including a 2025 addition to target **inactive/churned users** (defined as installed >28 days ago and not opened in last 28 days, or uninstalled). `[INDUSTRY, 2025]`
- **Store Listing Experiments** = Play's native A/B test: **up to 3 variants** per experiment against current listing; you can run experiments on the default listing and on CSLs. 2025 upgrade: **finer controls (configurable confidence level, minimum detectable effect, time-to-completion); default confidence raised to 95%** (was capped at 90%). `[INDUSTRY, 2025]`
- **2025 Gemini in Play Console:** experimental AI text generation for CSL copy. `[INDUSTRY, 2025]`

### Ratings & review mechanics `[INDUSTRY, 2026 unless noted]`
- **Public rating = time-weighted average (recent ratings weighted more)** and is **device- and region-segmented** — a user sees the rating for their device type, filterable by country. Poor performance on a region's popular devices drags that region's visible rating. `[OFFICIAL: device/region segmentation]`
- Google **does not disclose the weighting formula**; private Play Console data exposes lifetime average + breakdowns by version/device/country/distribution.
- No public "reset," but the **latest-version + recency weighting behaves like a rolling reset** — a bad release can move the visible score quickly; a good one recovers it faster than a lifetime average would.

### Policy changes 2025-2026 `[OFFICIAL]`
- **Developer identity verification tightened (2025):** new personal accounts require government ID before publishing; org accounts need D-U-N-S / business registration; existing accounts subject to re-verification.
- **Target API level 35 (Android 15)** required for new apps and updates from **Aug 31, 2025**.
- **April 2026 policy set:** geofencing removed as an approved foreground-service use (use the Geofence API); new Contacts-permissions policy (use the Contact Picker unless broad access is justified); mandatory "Transfer ownership" workflow for account transfers.
- **News & Magazines apps** must complete a Play Console self-declaration by **May 27, 2026** or be removed.

### The AI store redesign (biggest Play shift) `[OFFICIAL/INDUSTRY]`
- **Play Store AI revamp announced Sept 2025**; expanded at **Google I/O 2026**: **Ask Play** (conversational search overlay — natural-language app queries), **Guided Search** (type a goal, AI organizes options), **Play Shorts** (short-form video feed), **curated spaces** (seasonal/interest content pulling across apps), a **"You" tab**, and **"Gemini Discovery"** intent-based matching. `[INDUSTRY, 2025-2026 reporting on Google announcements]`
- **ASO implication:** discovery is moving from keyword pattern-matching toward **intent understanding** — the description must *genuinely answer a user goal*, not just contain the keyword. Short-form video and event/promotional content become discovery surfaces.

---

## Keywords & Metadata

### Field inventory and what's indexed
| Store | Field | Limit | Indexed? | Notes |
|---|---|---|---|---|
| Apple | Title | 30 chars | Yes (highest weight) | Brand + top keyword |
| Apple | Subtitle | 30 chars | Yes (2nd) | Benefit + secondary keywords |
| Apple | Keyword field | 100 chars | Yes (3rd) | Comma-separated, **no spaces**, no repeats of Title/Subtitle words, singular/plural handled by Apple |
| Apple | Description / Promo text | 4000 / 170 | **Not indexed** | Conversion copy only |
| Apple | In-App Event name/desc | 30 / 50 | Yes | Extra indexed surface |
| Play | Title | 30 chars | Yes (highest weight) | |
| Play | Short description | 80 chars | Yes (high visibility) | |
| Play | Long description | 4000 chars | **Yes, fully indexed** | ~1 exact match / 250 chars; semantic matching applies — coverage/context beats repetition |

### Keyword research methodology (2026)
1. **Seed from intent, not just volume.** Play's Gemini Discovery and Apple's better intent handling reward apps that answer a goal. `[INDUSTRY, 2026]`
2. **Long-tail is rising** (mid-2026 trend): specific multi-word phrases convert better and face less competition as AI search parses intent. `[INDUSTRY, 2026]`
3. **Volume-data caveat — important:** the **Apple Search Ads "popularity" score is now unreliable as an organic-volume proxy.** Starting **Sept 29, 2025**, US keywords with popularity >5 dropped **~77%** in four days; Apple introduced a **Monthly Search Term Rank Report** that **excludes terms with popularity <35**, signaling a move to monthly aggregated ranks. `[INDUSTRY, 2025]` Do not build an organic strategy on raw ASA popularity; corroborate with tool models (see Measurement).
4. **Apple keyword-field hygiene:** no spaces after commas (wastes chars), no duplicate words across Title/Subtitle/Keyword (Apple de-dupes and combines them), no category names Apple already indexes, no competitor brand names (rejection risk).

### Localization leverage (high-ROI, including non-English markets)
- **Each Apple locale adds its own indexable Title/Subtitle/Keyword set = +160 indexable chars per locale.** `[INDUSTRY, 2026]`
- **Cross-localization trick (Apple):** Apple **merges Title+Subtitle+Keyword words within a locale** to form rankable combinations, and some storefronts read **multiple locales** (e.g., US English storefront also indexes the "English (UK)" and often "Spanish (Mexico)" localizations). You can fill a secondary locale you *aren't* targeting demographically with **additional English keywords** to roughly double keyword real estate — but words only combine **within the same locale**, so keep each locale semantically self-contained. `[INDUSTRY, 2026]`
- **Turkish / non-English markets:** localize fully into the local language (Türkçe) rather than shipping English — the local language is where those users search, and it's a largely uncontested keyword space vs. English. Apply the same cross-localization idea using the storefront's secondary locales. Also localize **screenshots and their caption text** (the caption text is a conversion and — on Play — an indexing asset). Do not rely on machine translation alone for keyword fields; native phrasing and search habits differ. `[INDUSTRY, 2026]`
- **Play equivalent:** ship a full localized listing per target language; there's no separate keyword field, so translated Title + Short + Long description carry the keywords.

---

## Creative Optimization

### Measured impact (use as defaults, cite as ranges)
- **Screenshots are the single highest-leverage conversion asset** — one analysis across >1B impressions found screenshot changes drive larger conversion swings than icon + title + description **combined**. `[STUDY/INDUSTRY, 2026]`
- **First screenshot change: ~15-30% conversion movement** in controlled tests; **~24.3% average uplift** cited for optimized Google Play screenshots. `[STUDY/INDUSTRY, 2026]`
- **First 1-3 screenshots do most of the work:** ~90% of users don't scroll past the third; the first 1-3 appear inline in search *before* a tap; ~60% of the install decision is made on that first frame. Treat frame 1 as an **ad creative**, not a UI screenshot. `[INDUSTRY, 2026]`
- **Icon** is the first-seen element in search/lists and a high-value test, but typically a smaller mover than the first screenshot. `[INDUSTRY, 2026]`

### Methodology per store
- **One variable per test.** Change frame-1 headline *or* framed-vs-unframed *or* benefit-vs-feature caption — never several at once, or attribution is lost. `[INDUSTRY, 2026]`
- **Apple:** use **PPO** (3 treatments, ≤90 days, icon/screenshots/video, conversion-lift + confidence). Localize treatments. Remember icon treatments push to test users' home screens. `[OFFICIAL]`
- **Play:** use **Store Listing Experiments** (3 variants; configurable confidence — default to **95%**, set a minimum detectable effect, let Play compute required duration). Can test on default listing and per-CSL. `[OFFICIAL/INDUSTRY]`
- **Statistical discipline:** don't stop a test early on a favorable peak; respect the tool's confidence/decision output. Seasonality and a concurrent app-version release both contaminate results — Apple explicitly warns a new version during a test can invalidate it.
- **Third-party pre-testing** (SplitMetrics, StoreMaven-style) tests creatives on paid traffic *before* committing store-side; useful when native-test traffic is too low for significance, but it's simulated demand, not real store search intent. `[INDUSTRY, 2026]`

---

## Ratings & Reviews

### Prompting rules (policy-compliant — these are hard constraints)
- **Apple — use `SKStoreReviewController` / `requestReview`.** Hard cap: **max 3 prompts per user per 365 days**, and **Apple decides whether to show it at all** (you request; the system may suppress). Never gate it behind a custom "Do you like the app?" pre-question and never use a custom UI mimicking the native prompt. In TestFlight the prompt never shows; in dev it always shows. `[OFFICIAL]`
- **Play — use the In-App Review API (`launchReviewFlow`).** Google enforces an **undocumented quota**, so the dialog may not appear. **Prohibited:** any call-to-action button that triggers it (broken UX when quota is hit — redirect to the Play listing instead), and **any question before/while showing it** ("Do you like the app?", "Would you rate 5 stars?"). Build your own timing logic; let the API decide. `[OFFICIAL]`
- **Both stores: review gating (filtering happy users to the store, unhappy users to private feedback) violates policy.** `[OFFICIAL/INDUSTRY]`

### Operations & impact
- **Velocity + recency matter more than lifetime volume** because both stores weight recent ratings. A steady inflow beats a big one-time push. `[INDUSTRY, 2026]`
- **Prompt at a "success moment"** (task completed, level cleared, value delivered) — highest conversion and highest star average. `[INDUSTRY, 2026]`
- **Respond to reviews.** Apple and Play both support developer responses; responding (and the user updating their star) measurably lifts averages and is read as an engagement/quality signal. `[INDUSTRY, 2026]`
- **Apple AI review summaries make review *themes* front-of-listing** — a cluster of "crashes on X" complaints now shapes the summary a shopper reads first. Fixing and soliciting fresh reviews can shift the summary within a week (refresh ≥weekly). `[OFFICIAL feature + INDUSTRY implication]`

---

## Measurement & Attribution

### First-party store analytics
- **App Store Connect Analytics (revamped 2025-2026):** combine multiple filters at once (country + device + source type); new monetization cohorts (download-to-paid conversion, accumulated proceeds); category **Benchmarks** compare you against the real distribution of apps in your exact category. `[INDUSTRY, 2026 reporting]`
- **Google Play Console:** major analytics overhaul in progress — new **impressions/reach** metrics, ROI measurement, **multi-touchpoint pre-install attribution**, plus a new **reporting API + MCP connector**; **"Compare to peers"** tab for normalized benchmarks. `[INDUSTRY, 2026 reporting]`
- **Benchmark defaults (cross-check only — each store defines "conversion" differently, do not compare across stores):** tap-through-to-install ≈ **33.4% iOS / 27.7% Play**; **search drives ≈65% of iOS / 58% of Play discovery** (keyword discoverability is the highest-leverage lever). `[STUDY/INDUSTRY, 2026]`

### Paid attribution & privacy state (2026)
- **iOS:** **SKAdNetwork (SKAN 4) is still the operational standard**, **no Apple deprecation date announced.** `[OFFICIAL/INDUSTRY]` **AdAttributionKit (AAK)** — introduced 2024, **major updates at WWDC 2025** (overlapping re-engagement windows, configurable attribution windows/cooldowns) — is the positioned successor and now interoperates with SKAN. **Recommended posture: dual-integrate (run SKAN + AAK).** `[OFFICIAL: interoperability]` `[INDUSTRY: dual-integration]`
- **Android:** **Privacy Sandbox on Android was deprecated Oct 17, 2025** — Google retired a large set of the APIs (including the Attribution Reporting API path) citing low uptake and regulatory pressure. **GAID deprecation is a phased 2025-2026 rollout** (GAID returning null for a growing share of Android 13+ devices), not a hard cutover. The **Install Referrer API remains** and is now the key durable attribution primitive on Play. `[OFFICIAL: Sandbox deprecation]` `[INDUSTRY: GAID timeline]`
- **Net:** the feared "Android ATT-style collapse" did **not** happen on Google's original terms — Sandbox rollback means GAID + Install Referrer remain usable longer than expected, but plan for GAID erosion.

### Third-party ASO tools — reliability
- **Keyword-volume estimates are all *models*, not ground truth**, and diverged further after the Sept 2025 ASA popularity change. **AppTweak** is regarded as the most refined keyword-volume model (proprietary + ASA integration); **Sonar** and cheaper tools lean on ASA popularity + autocomplete (solid, less refined). `[INDUSTRY, 2026]`
- **Market-intelligence tier:** **Sensor Tower (merged with data.ai)** is the main source for download/revenue estimates + ad intelligence; **Apptopia** similar. Enterprise pricing $300-$5,000+/mo; mid-tier (AppTweak, Asolytics, AppFollow, MobileAction) far cheaper. `[INDUSTRY, 2026]`
- **Rule for the agent:** treat any single tool's volume/download number as an estimate; corroborate across ≥2 sources and against first-party Console/Connect data before acting.

---

## Dead Tactics

Prescribe *against* these explicitly `[INDUSTRY, 2026]`:
- **Keyword stuffing** — Play's NLP flags ~5% density; Apple de-dupes and ignores repetition. Repeating keywords in the Apple keyword field or cramming the Play long description no longer helps and can hurt.
- **Repeating Title words in the Apple Keyword field** — wasted characters; Apple already combines them.
- **Putting spaces after commas in the Apple keyword field** — wastes the 100-char budget.
- **Incentivized / bot installs and fake reviews** — both stores run anomaly detection on install/rating/behavior patterns; risk is suspension. Short, generic, detail-free reviews are trivially detected.
- **Review gating / "rate us 5 stars?" pre-prompts** — explicit policy violation on both stores (see Ratings & Reviews).
- **Treating ASA "popularity" as organic search volume** — broken since Sept 2025.
- **Category/competitor-brand keywords in metadata** — rejection risk, no benefit.
- **CSS-hidden / metadata-injected keyword tricks ported from web SEO** — irrelevant to app stores (no such surface) and flagged where attempted.
- **"Set-and-forget" metadata** — with retention/engagement now dominant and AI-driven discovery live, static listings decay; iterate creatives, events, and copy continuously.
- **Optimizing acquisition in isolation from retention** — the algorithms now couple them; fast churn suppresses ranking regardless of metadata quality.

---

## Implications for the Agent Prompt

Concrete, DECISION-TREE-ready guidance for the `AGENT_ASO.md` writer:

**Framing / north star.** ASO in 2026 is *conversion + retention optimization with keyword hygiene*, not keyword gaming. Encode the 2024→2026 post-install rebalance as the agent's core mental model: metadata gets you matched; behavior gets you ranked.

**Decision-tree branches to encode:**
- *Store?* Apple → Title/Subtitle/**Keyword field**; PPO for creatives; CPPs for paid landing pages. Play → Title/Short/**Long description (fully indexed)**; Store Listing Experiments; CSLs (up to 50/100) with audience + churned-user targeting.
- *Goal = visibility?* → keyword relevance + velocity + **fix vitals first on Play** (crash <1.09%, ANR <0.47%, or Play suppresses you) + in-app events/promotional content.
- *Goal = conversion?* → test **first screenshot** first (biggest mover, 15-30%), then icon, then subtitle/short-description; one variable per test; respect confidence (Play default 95%, Apple lift+confidence).
- *Volume data question?* → do **not** trust ASA popularity post-Sept-2025; corroborate ≥2 tool models + first-party data.
- *New/low-traffic app?* → native store tests may lack significance; consider paid pre-testing, but weight real store data higher.
- *International?* → full localization per market (name the cross-localization +160-chars-per-locale trick; call out non-English markets like Turkish as low-competition keyword space); localize screenshots + captions.
- *Version-/limit-specific fact?* (CPP cap, CSL cap, vitals thresholds, "CPP organic ranking") → **state the principle, then instruct verify-against-current-docs** — these changed within the last 12 months and the CPP-organic claim is unconfirmed.

**Quality-gate items the agent should self-check before delivering advice:**
1. Did I separate *ranking* levers from *conversion* levers? (Different fixes.)
2. Did I check Play vitals thresholds before blaming metadata for a Play visibility drop?
3. Is every prompting recommendation policy-compliant (no gating, no CTA button on Play, ≤3/365 on Apple, no pre-questions)?
4. Did I flag any version/limit-specific number as "verify current"?
5. Did I avoid every Dead Tactic?
6. Did I attach an evidence class to non-obvious claims and avoid presenting `[INDUSTRY]` as `[OFFICIAL]`?
7. For a test recommendation: one variable, adequate power/confidence, no concurrent version release, seasonality considered?

**Defaults the agent can state as starting points (label as defaults, not laws):** first-screenshot test before anything else; 2-4 in-app events/month on Apple; prompt for reviews at a success moment; 95% confidence on Play experiments; dual-integrate SKAN+AAK on iOS; Install Referrer as the durable Play attribution primitive.

---

## Sources (with dates and evidence class)

**Apple — official**
- Apple Developer — Product Page Optimization overview (App Store Connect Help) — 3 treatments, 90 days, iOS 15+, Ready-for-Distribution, conversion-lift methodology. Fetched 2026-07-07. `[OFFICIAL]`
- Apple Developer — Product Page Optimization landing + In-App Events pages. Fetched 2026-07-07. `[OFFICIAL]`
- Apple Newsroom — "Apple expands App Store capabilities…" (WWDC 2026, June 2026) — Personalized Collections, App Notes, Creative Assets/Header, Asset Library, Featuring Nominations, Bundles/Suites, retention messaging. Fetched 2026-07-07. `[OFFICIAL]`
- Apple Developer — SKAdNetwork, SKAN 4 release notes, AdAttributionKit↔SKAN interoperability. Via search 2026-07-07. `[OFFICIAL]`
- Apple Developer — SKStoreReviewController (3/365 cap, system-decides). Via search 2026-07-07. `[OFFICIAL]`

**Apple — reporting on Apple**
- MacRumors / TechCrunch / AppleInsider — iOS 18.4 AI review summaries (March-April 2025): multi-step LLM, English/US limited launch, ≥weekly refresh, reporting flow. `[OFFICIAL-sourced reporting]`
- Phiture / Appbot / PricePush — WWDC 2026 recaps corroborating newsroom. 2026. `[INDUSTRY]`

**Apple — industry**
- Appbot, MobileAction, Adapty, AppRadar — PPO/CPP guides (CPP cap 70 as of Oct 2025; keyword-assignment-to-CPP claim). 2026. `[INDUSTRY]` (CPP-organic claim = `[SPECULATION]`, unverified vs Apple docs)
- RespectASO, aso.dev, Applyzer — ASA popularity drop (−77%, Sept 29 2025) + Monthly Search Term Rank Report (excludes <35). 2025-2026. `[INDUSTRY]`

**Google — official**
- Android Developers — Android vitals (crash 1.09%/8%, ANR 0.47%/8%, 28-day window, partial-wake-lock 5% from March 1 2026, visibility reduction + listing warning). Fetched 2026-07-07. `[OFFICIAL]`
- Google Play Console — Custom Store Listings, Store Listing Experiments, Statistics/Vitals about-pages. Via search 2026-07-07. `[OFFICIAL feature]`
- Android Developers — Play In-App Review API (quota, no-CTA, no pre-question policy). Via search 2026-07-07. `[OFFICIAL]`
- Play Console Help — policy announcements (developer verification 2025; API 35 from Aug 31 2025; April 2026 geofencing/contacts/transfer; News & Magazines self-declaration by May 27 2026). Via search 2026-07-07. `[OFFICIAL]`
- privacysandbox.google.com / developers.google.com — Privacy Sandbox on Android deprecated Oct 17 2025. Via search 2026-07-07. `[OFFICIAL]`

**Google — reporting/industry**
- TechCrunch (Sept 23 2025) — Play Store AI revamp. `[OFFICIAL-sourced reporting]`
- AndroidHeadlines / Tom's Guide / RevenueCat / ASO World — Google I/O 2026: Ask Play, Guided Search, Play Shorts, curated spaces, You tab, Gemini Discovery. 2026. `[INDUSTRY]`
- MobileAction, Phiture, ASOMobile, AppTweak, AppFollow — Play ranking factors, CSL/experiment limits & 95% confidence, ratings device/region weighting, long-description indexing. 2026. `[INDUSTRY]`
- AppsFlyer / Adjust / Trackier / Segwise / RocketShipHQ — GAID phased deprecation, Install Referrer persistence, AAK-vs-SKAN posture. 2025-2026. `[INDUSTRY]`

**Cross-cutting**
- SplitMetrics, Apptweak, SEMNexus, ScreenFast, Kirro — screenshot A/B uplift (15-30% first screenshot; 24.3% Play; first-3-screenshots weight), TTR benchmarks (33.4% iOS / 27.7% Play), search share (65%/58%). 2026. `[STUDY/INDUSTRY]`
- AppDrift, Sonar, FoxData, RespectASO — ASO tool reliability; Sensor Tower + data.ai merger; AppTweak keyword-model standing. 2026. `[INDUSTRY]`
- MobileAction, better-i18n, Outrank, ASOMobile, AppShots — Apple metadata limits (30/30/100), Play limits (30/80/4000), cross-localization +160-chars-per-locale trick, keyword-field hygiene. 2026. `[INDUSTRY]`
- MobileAction, AppRadar, ASO Professional — dead tactics / black-hat detection. 2026. `[INDUSTRY]`
