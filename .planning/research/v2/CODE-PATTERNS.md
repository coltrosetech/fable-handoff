# CODE-PATTERNS.md — How Search Visibility Is Implemented in Code (Mid-2026)

**Scope:** Code-level SEO/GEO implementation patterns for Next.js-class stacks, with deltas for plain React SPAs and non-Next SSR. Feeds the code-facing specifications inside `AGENT_SEO.md` / `AGENT_GEO.md` that hand implementable work to FRONTEND and BACKEND agents.

**Researched:** 2026-07-07. **Anchor framework version at time of research:** Next.js **16.2.10** (official docs `lastUpdated` 2026-03-02/03/05-13). Everything version-numbered below is a *snapshot* — the agent prompts must say **"verify the current API against official docs"** for any signature, because the consumer model may have a different cutoff.

**Evidence classes used throughout:**
- `[OFFICIAL]` — vendor documentation (Next.js docs, React docs, Google Search Central).
- `[STUDY]` — cited empirical research (e.g. Princeton/Georgia Tech GEO study).
- `[INDUSTRY]` — practitioner reporting / measurement studies from 2026 (blogs, crawler-log analyses). Treat as directional.
- `[SPECULATION]` — reasoned inference, not directly sourced.

**Confidence key:** HIGH = official docs or corroborated. MEDIUM = single credible source or industry consensus. LOW = single blog / unverified.

---

## Metadata & Structured Data (Next.js)

All of this section is `[OFFICIAL]`, verified against Next.js docs v16.2.10 on 2026-07-07. **HIGH confidence** for API names; mark version-sensitive in prompts.

### The two entry points: `metadata` object vs `generateMetadata`

Export **one or the other** from a `layout.js`/`page.js` (Server Components only — exporting either from a Client Component is unsupported, and you cannot export both from the same segment).

```tsx
// Static — use when metadata does not depend on request data
import type { Metadata } from 'next'
export const metadata: Metadata = {
  title: '...',
  description: '...',
}

// Dynamic — use when metadata depends on params / fetched data
export async function generateMetadata(
  { params, searchParams }: PageProps<'/products/[id]'>,
  parent: ResolvingMetadata,
): Promise<Metadata> {
  const { id } = await params            // params & searchParams are Promises (App Router)
  const product = await fetch(`.../${id}`).then(r => r.json())
  const previousImages = (await parent).openGraph?.images || []
  return {
    title: product.title,
    openGraph: { images: ['/og.jpg', ...previousImages] },
  }
}
```

Load-bearing facts for the prompts:
- `params` and `searchParams` are **Promises** and must be `await`ed. `searchParams` is only available in `page.js`, not `layout.js`.
- `fetch` inside `generateMetadata` is **automatically memoized** and deduped against the page's own fetches — no double-fetch cost. Use React `cache()` if not using `fetch`.
- Metadata merges **shallowly** root→leaf; nested objects like `openGraph` are **replaced wholesale**, not deep-merged, by the last segment that defines them. Share partial OG data by importing a common object and spreading it.
- Use the `title.template` / `title.default` / `title.absolute` pattern in the root layout to get `%s | Brand` titles without repeating the suffix per page.
- `metadataBase: new URL('https://example.com')` in the root layout lets every child use **relative** URLs for canonical/OG/hreflang. Without it, relative URL-based fields throw a build error.

### Canonical, hreflang, robots directives via the object

```tsx
export const metadata: Metadata = {
  metadataBase: new URL('https://example.com'),
  alternates: {
    canonical: '/products/42',                  // -> <link rel="canonical">
    languages: {                                // -> <link rel="alternate" hreflang=...>
      'en-US': '/en-US/products/42',
      'de-DE': '/de-DE/products/42',
    },
  },
  robots: {                                     // per-page robots meta
    index: true, follow: true,
    googleBot: { 'max-image-preview': 'large', 'max-snippet': -1, 'max-video-preview': -1 },
  },
}
```

- `alternates.canonical` is the code-level canonicalization primitive per page (see URL & Server Discipline for the server-side complement).
- `alternates.languages` is the **preferred hreflang mechanism** in App Router (the `<head>` variant). The sitemap route offers the alternative XML-sitemap hreflang mechanism (below) — pick one and be consistent; do not emit conflicting sets.
- Page-level `robots` overrides site-level `robots.txt` for *indexing directives* (they answer different questions: `robots.txt` gates crawling, the meta/header gates indexing).

### Metadata routes (file conventions)

These are special files in `app/`. All `[OFFICIAL]`.

**`app/sitemap.ts`** returns `MetadataRoute.Sitemap` (an array):

```tsx
import type { MetadataRoute } from 'next'
export default function sitemap(): MetadataRoute.Sitemap {
  return [{
    url: 'https://example.com/blog',
    lastModified: new Date(),
    changeFrequency: 'weekly',                 // 'always'|'hourly'|'daily'|'weekly'|'monthly'|'yearly'|'never'
    priority: 0.5,
    alternates: { languages: { es: 'https://example.com/es/blog' } }, // hreflang in sitemap
    images: ['https://example.com/cover.jpg'],
    videos: [{ title, thumbnail_loc, description }],
  }]
}
```
  - **50,000 URLs per sitemap** is Google's hard limit. Split with `generateSitemaps()` (returns `[{ id: 0 }, ...]`; the `sitemap(props)` fn receives **`props.id` as a Promise<string>` as of v16.0.0** — was a plain value before, a breaking change worth a "verify current docs" flag). Nested `app/products/sitemap.ts` also works.
  - It is a cached Route Handler by default; using request-time APIs or dynamic config makes it dynamic.

**`app/robots.ts`** returns `MetadataRoute.Robots`:

```tsx
import type { MetadataRoute } from 'next'
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [                                    // array = per-user-agent rules
      { userAgent: 'Googlebot', allow: '/', disallow: '/private/' },
      { userAgent: ['Applebot', 'Bingbot'], disallow: '/' },
    ],
    sitemap: 'https://example.com/sitemap.xml',
    host: 'https://example.com',
  }
}
```
  - `rules` may be a single object or an array; each rule supports `userAgent` (string | string[]), `allow`, `disallow`, `crawlDelay`. This is where AI-crawler policy is expressed (see AI-Crawler Serving).
  - A static `app/robots.txt` is also valid if no dynamic logic is needed.

**`app/opengraph-image.tsx`** (and `twitter-image.tsx`): file-based OG images. Next.js recommends the file convention over hand-syncing `openGraph.images` because it auto-generates the correct tags. Dynamic OG images are generated with the `ImageResponse` API (`next/og`) — a JSX-to-PNG renderer; keep it edge/runtime-appropriate and cache it, as it is CPU-heavy. *(Verify `ImageResponse` import path against current docs.)*

### JSON-LD structured data — the current recommendation

`[OFFICIAL]`, Next.js JSON-LD guide v16.2.10 (lastUpdated 2026-03-02). **HIGH.** This is the single most load-bearing GEO/rich-result primitive.

```tsx
export default async function Page({ params }) {
  const product = await getProduct((await params).id)
  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    name: product.name,
    image: product.image,
    description: product.description,
  }
  return (
    <section>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c'),  // XSS scrub: escape '<'
        }}
      />
      {/* page content */}
    </section>
  )
}
```

Rules the prompts must carry:
- Render a **native `<script type="application/ld+json">`**, NOT `next/script`. Next.js explicitly states `next/script` is for executable JS; JSON-LD is data, so a plain tag is correct. Getting this wrong is a common error.
- **Sanitize**: `JSON.stringify` does not escape XSS payloads; escape `<` → `<` (shown) or use `serialize-javascript`. Any user-derived field in the payload is an injection vector.
- Place it in the **server-rendered page/layout body** so it lands in the initial HTML — critical because AI crawlers do not execute JS (see Rendering & Indexability).
- Type payloads with **`schema-dts`** (`WithContext<Product>`) for compile-time schema safety.
- Validate with Google **Rich Results Test** (`search.google.com/test/rich-results`) and **Schema Markup Validator** (`validator.schema.org`).

---

## Rendering & Indexability

### The core 2026 split: Google renders JS, AI crawlers do not

- Google indexes via a **headless-Chromium Web Rendering Service** — it *can* render modern client-side JS, but rendering is a **deferred, resource-metered second pass**, so CSR content can be indexed days-to-weeks late and imperfectly. `[OFFICIAL]` Google Search Central + `[INDUSTRY]` Vercel/rendering studies 2026. **HIGH.**
- **No major AI crawler renders JavaScript as of mid-2026** (GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot, etc. fetch raw HTML only). `[INDUSTRY]`, corroborated across multiple 2026 crawler-log analyses. **MEDIUM–HIGH** (consistent across sources, no vendor contradiction). Direct consequence: **anything that matters for SEO/GEO — main content, `<title>`/meta, JSON-LD, canonical, hreflang — must be in the server-rendered initial HTML**, not injected client-side.

### Rendering-mode implications for crawlers (Next.js App Router)

| Mode | How to get it | Crawler/SEO implication |
|------|---------------|--------------------------|
| **SSG / static** | Default for static routes; `generateStaticParams` for dynamic segments | Best case: full HTML at request time, instantly indexable. Preferred for content pages. |
| **ISR / revalidate** | `export const revalidate = N` or `use cache` + `cacheLife` | Static freshness without rebuilds; indexable HTML. Good default for catalog/blog. |
| **SSR / dynamic** | Request-time APIs (`cookies()`, `headers()`, `searchParams`) or `dynamic = 'force-dynamic'` | Full HTML per request; indexable but higher TTFB — watch LCP. |
| **PPR (Partial Prerendering)** | Now delivered via **`cacheComponents: true`** (Next.js 16 unified `ppr`+`useCache`+`dynamicIO`; the old `experimental.ppr` flag and `experimental_ppr` segment config were **removed**) | Static shell (incl. metadata & above-the-fold content) is prerendered and served immediately; dynamic holes stream in via Suspense. Put SEO-critical content in the **static shell**, not the streamed hole. `[OFFICIAL]` cacheComponents docs v16.2.10. **HIGH.** |
| **Streaming metadata** | Default since v15.2.0 | `generateMetadata` can resolve *after* initial UI; tags are appended to `<body>` then. Next.js states JS-executing bots (Googlebot) read them fine, but **HTML-limited bots** (e.g. `facebookexternalhit`) get metadata blocked into `<head>`. The `htmlLimitedBots` config controls the UA list; set it to `/.*/ ` to fully disable streaming metadata if a critical HTML-only consumer needs `<head>` tags. `[OFFICIAL]`. |

**Client-only content risk (the recurring failure):** content behind `'use client'` + `useEffect`/data-fetch-on-mount, tab panels, infinite scroll, and modal-loaded content is invisible to non-rendering AI bots and delayed for Google. Fix: render it server-side (RSC), or SSR it, so it is in the HTML source. The prompt rule: **if a bot that never runs JS must see it, it must be in the initial HTML.**

**Cache Components + metadata interaction** `[OFFICIAL]`: when `cacheComponents` is on and `generateMetadata` reads runtime data while the rest of the page is prerenderable, Next.js *raises an error* forcing an explicit choice — wrap the metadata fetch in `'use cache'` (if it depends on external but not request data), or add a dynamic-marker component (`await connection()` inside a Suspense-wrapped child) to signal intentional deferral. Prompts should mention this as a known 16.x gotcha.

---

## URL & Server Discipline

### Canonicalization — two complementary layers
1. **Per-page canonical tag** via `alternates.canonical` (Metadata section above). This is the declarative signal.
2. **Server-side URL hygiene** so duplicate URLs don't exist in the first place: enforce one host (www vs apex), one scheme (https), consistent trailing-slash policy (`trailingSlash` in `next.config`), and lowercase paths. Strip or canonicalize tracking query params. These are done in `proxy.ts` (below) or `next.config` `redirects`.

### Redirects — where and with what status
`[OFFICIAL]` proxy docs v16.2.10. **Middleware was renamed to `proxy` in Next.js 16.0.0** and **now defaults to the Node.js runtime** (edge was the old default) — a significant change; flag "verify current docs / file name." A codemod exists: `npx @next/codemod@canary middleware-to-proxy .`

Redirect decision order (fastest/most-durable first):
1. **Static, known redirects → `next.config` `redirects()`** — evaluated before proxy, cacheable at the CDN, cleanest. Use `permanent: true` for **301**, `false` for **307/308** temporaries.
2. **Dynamic/conditional redirects → `proxy.ts`** with `NextResponse.redirect(new URL('/dest', request.url))`. Runs before render; can be CDN-deployed for fast redirect/rewrite handling. Use a `matcher` to scope it and **exclude static assets** (`_next/static`, `_next/image`, `favicon.ico`, `sitemap.xml`, `robots.txt`) — an over-broad matcher silently blocks CSS/JS/images.
3. **In-render redirects → `redirect()` / `permanentRedirect()` from `next/navigation`** inside a Server Component or `generateMetadata` when the decision needs page data.

Status-code discipline the prompts must enforce:
- **301/308** for permanent moves (consolidates ranking signals); **302/307** only for genuine temporary moves.
- **404** for gone-and-not-coming-back, **410** to accelerate de-indexing; never soft-404 (200 status on an empty/"not found" page).
- Real HTTP status codes, not JS-router redirects, for anything a crawler must respect.
- Avoid redirect chains/loops — each hop dilutes signals and wastes crawl budget.

### Rewrites vs redirects
`NextResponse.rewrite()` changes what is served **without changing the URL** (no crawler-visible redirect). Use for A/B internal routing, locale internals, proxying — but rewriting to *materially different content per user-agent* crosses into cloaking (see AI-Crawler Serving).

### Response headers that matter for SEO
- **`X-Robots-Tag`** — the header-level equivalent of the robots meta; the only way to set indexing directives on **non-HTML resources** (PDFs, images, JSON). Set via `next.config` `headers()` or `proxy.ts` (`response.headers.set('X-Robots-Tag', 'noindex')`). *(Next.js docs list `X-Robots-Tag` under "use HTTP headers" for `http-equiv`-style needs.)*
- **`Link: rel="canonical"`** header — canonical for non-HTML resources.
- **`Content-Type`**, correct **`Cache-Control`** (so ISR/CDN caching doesn't serve stale or block re-crawl), and **`Vary`** discipline (avoid `Vary: User-Agent` unless you truly serve different content, since it interacts with caching and cloaking suspicion).

### Pagination
The old `rel="next"/rel="prev"` link relations are no longer used by Google for indexing. Current pattern: give each page a **self-referential canonical**, ensure paginated URLs are crawlable (real `<a href>` links, not JS-only "load more"), and expose deep items via the **sitemap** rather than relying on crawlers walking pagination. `[INDUSTRY]` 2026 JS-SEO guides. **MEDIUM.** For infinite scroll, back it with real paginated URLs (history API) so content has crawlable addresses.

### hreflang
Two valid mechanisms — **pick one**: (a) `alternates.languages` in metadata (emits `<link rel="alternate" hreflang>` in `<head>`), or (b) `alternates.languages` in `sitemap.ts` (emits `xhtml:link` in the XML sitemap). Requirements: bidirectional/reciprocal (each locale references the others **and itself**), use ISO language[-region] codes, and include an `x-default`. Mismatched or non-reciprocal sets are ignored by Google.

---

## Performance Implementation

Core Web Vitals in 2026 are **LCP, CLS, and INP** (INP replaced FID in 2024). `[INDUSTRY]` 2026 CWV guides report **~43% of sites still fail the 200 ms INP threshold**, making INP the most-failed metric. **MEDIUM.** CWV is a real but modest Google ranking input; the stronger reason to fix it is conversion + crawl efficiency.

### Images (LCP + CLS)
- Use **`next/image`** (`import Image from 'next/image'`): automatic responsive `srcset`, modern formats (AVIF/WebP), and lazy-loading by default.
- **`priority`** on the LCP image (hero) to preload it — never lazy-load the LCP element; lazy-loading it is a top LCP-regression cause. `[INDUSTRY]` HIGH consensus.
- Always provide **`width`/`height`** (or `fill` + sized container) to reserve space → prevents CLS.
- Provide `sizes` for responsive images so the browser fetches the right resolution. *(Verify `next/image` prop names against current docs.)*

### Fonts (LCP + CLS)
- Use **`next/font`** (`next/font/google` or `next/font/local`): self-hosts fonts at build, removes render-blocking external requests, and auto-computes fallback metrics for **zero layout shift**. Prefer `font-display: swap`. This is the single cleanest font-CLS fix in Next.

### Third-party scripts + INP
- Load third-party JS with **`next/script`** and the right `strategy`: `afterInteractive` (default), `lazyOnload` for non-critical (chat widgets, analytics), and `worker` (Partytown-style off-main-thread, experimental — verify status).
- For common vendors use **`@next/third-parties`** (`GoogleTagManager`, `GoogleAnalytics`, `YouTubeEmbed`, `GoogleMapsEmbed`) which wrap best-practice loading. *(Verify package/exports against current docs.)*
- **INP is dominated by main-thread work in event handlers.** `[INDUSTRY]` MEDIUM. Code patterns to specify to FRONTEND:
  - Keep click/input handlers doing almost nothing synchronously; defer expensive filtering/sorting/logging/analytics off the interaction path.
  - **Yield to the main thread** during long tasks (`await scheduler.yield()` where available, or `setTimeout`/`postTask` chunking) so the browser can paint.
  - Break long tasks (>50 ms); minimize hydration cost by keeping Client Components small and leaf-level (RSC-first).
  - Analytics on every click running synchronously is a classic INP killer — batch/defer it.
- Inline critical CSS / preload it; `preconnect`/`dns-prefetch` to required origins via React DOM resource-hint methods (`ReactDOM.preconnect`, `ReactDOM.preload`) — Next's `next/font`/`next/image`/`next/script` already emit relevant hints. `[OFFICIAL]`.

### CLS beyond images/fonts
Reserve space for every async-inserted element (ads, embeds, cookie banners); avoid inserting content above existing content after load.

---

## AI-Crawler Serving

### robots.txt for AI bots — the retrieval-vs-training split
`[INDUSTRY]` 2026, corroborated across multiple sources + `ai.robots.txt` GitHub list. **MEDIUM** (UA names change; verify against the live list before shipping any blocklist). The 2026 practitioner consensus distinguishes:

- **Training crawlers** (feed model training): `GPTBot` (OpenAI), `Google-Extended` (Gemini training; note: **a robots.txt token, not a crawler that fetches** — it only gates training use, does not affect Google Search indexing), `anthropic-ai`/`ClaudeBot` (Anthropic training), `CCBot` (Common Crawl), `Bytespider`, `Applebot-Extended`, `FacebookBot`, `Diffbot`, `Omgili`.
- **Retrieval/live crawlers** (power AI answers + can send citation/referral traffic): `ChatGPT-User` and `OAI-SearchBot` (OpenAI), `Claude-Web` (Anthropic live retrieval), `PerplexityBot`, `Amazonbot`, `Cohere-ai`.

A widely-used policy: **block training crawlers, allow retrieval crawlers** so content still surfaces in AI answers without entering training sets. Expressed via `robots.ts` `rules` array. Caveat the prompts must state: robots.txt is **advisory** — well-behaved bots honor it, but UA strings are trivially spoofed; enforce hard blocks (paywalls, auth, WAF/edge rules) at the server, not in robots.txt.

Example (illustrative — **verify UA tokens against the current `ai.robots.txt` list**):
```tsx
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      { userAgent: ['GPTBot', 'Google-Extended', 'CCBot', 'anthropic-ai', 'Bytespider'], disallow: '/' },
      { userAgent: ['ChatGPT-User', 'OAI-SearchBot', 'PerplexityBot', 'Claude-Web'], allow: '/' },
      { userAgent: '*', allow: '/', disallow: '/private/' },
    ],
    sitemap: 'https://example.com/sitemap.xml',
  }
}
```

### llms.txt — implement optionally, don't oversell it
`[INDUSTRY]`/`[OFFICIAL]` (Google confirmation). **HIGH** on the "not adopted by production search" claim:
- **No major AI company reads `llms.txt` in production search** as of mid-2026. Google (John Mueller, then a **June 15 2026** note in its AI-optimization guide) states `llms.txt` is **not required for Google Search**; OpenAI/Anthropic point site owners to `robots.txt` for crawler management and only reference `llms.txt` in *developer* docs.
- Measured usage is negligible (one study: 408 direct fetches out of 500M+ AI-bot visits over 90 days); adoption ~10% of sites.
- **Real, proven use:** developer tooling — AI coding assistants (Cursor, Copilot) read it to pull clean docs. So: worth serving for a docs/dev-tool site; low-value effort for a general marketing site. Serve it as a static `public/llms.txt` (a curated Markdown index of key pages) or a route handler. Frame it in the agent prompts as **"cheap optional hedge, not a ranking lever."**

### Bot-aware rendering and the cloaking boundary
`[OFFICIAL]` Google Search Central + Search Engine Land 2026. **HIGH.**
- **Google removed dynamic rendering from its recommended solutions** (deprecated as a long-term strategy ~2022, reaffirmed since); it is a **migration workaround, not a new-build strategy**. New builds should use SSR/SSG so all agents get the same HTML.
- Serving prerendered HTML to bots is **not cloaking *iff* the bot version is materially equivalent** to what users get. It **becomes cloaking** when variants diverge in content/intent — the operative test: *would a user landing from a SERP click accomplish the same goal on the bot variant?* If yes, fine; if the variant pivots to different content/commercial action, it's cloaking and a penalty risk.
- Practical risk even when well-intentioned: **implementation drift** — the prerendered path silently diverges from the live app over time. Prefer one rendering path (SSR/SSG) for everyone; if UA-detection serving is unavoidable, treat parity as a tested invariant (snapshot the bot HTML vs user HTML).
- **GEO content pattern** (from `[STUDY]` Princeton/Georgia Tech/IIT-Delhi GEO study + `[INDUSTRY]`): front-load the answer — the **first ~200 words should directly answer the primary query**; add **statistics, cited sources, and quotations** (the study's highest-lift tactics, up to ~+40% visibility in AI answers); keep content **fresh** (a reported ~50% of AI-cited sources are <13 weeks old; Perplexity penalizes staleness hardest). Entity clarity + JSON-LD + author/expertise signals help selection. Note the decoupling: <10% of AI-cited sources rank in Google's organic top-10 for the same query — GEO and SEO overlap but are **not** the same objective. **MEDIUM.**

---

## Other Stacks

### Plain React SPA (Vite/CRA-style, no SSR)
- **React 19 native Document Metadata** `[OFFICIAL]` React docs: rendering `<title>`, `<meta>`, `<link>` anywhere in the tree now **auto-hoists them into `<head>`**. This replaces `react-helmet`/`react-helmet-async` for simple per-view metadata and removes a dependency. **HIGH.** But **hoisting happens client-side** — a pure SPA still ships an empty-ish initial HTML, so **non-JS AI crawlers see nothing and Google indexes late.** The metadata feature does *not* solve the CSR indexability problem.
- Verdict for the prompts: a **CSR-only SPA is not viable for SEO/GEO-relevant content in 2026.** If content must rank/be-cited, add SSR/SSG (move to a framework) or pre-render. If SEO is genuinely irrelevant (internal dashboards, authed apps), CSR is fine and React 19 metadata is sufficient for share previews on JS-executing consumers.

### Server-rendered non-Next stacks
Same first principles, different APIs — always emit SEO-critical content + metadata + JSON-LD in server HTML:
- **Astro** — content-first, ships zero JS by default (islands architecture); excellent for SEO/GEO. Metadata via components in `<head>`; `@astrojs/sitemap` integration for sitemaps. Strong default for content sites. `[INDUSTRY]` MEDIUM.
- **Remix / React Router 7 (framework mode)** — SSR by default; `meta` and `links` route export functions; `headers` export for `Cache-Control`/`X-Robots-Tag`; sitemap/robots via resource routes. `[INDUSTRY]` MEDIUM. *(Verify current export names.)*
- **SvelteKit / Nuxt / plain Express+template** — same checklist: SSR the content, set `<link rel="canonical">`, emit robots/sitemap, put JSON-LD in server HTML, set status codes and `X-Robots-Tag` at the server.

The durable cross-stack rule for the agent prompts: **the framework is an implementation detail; the invariant is "SEO/GEO-critical bytes appear in the server response, with correct status codes and headers."**

---

## CI & Regression Testing

How teams catch SEO regressions before deploy `[OFFICIAL]`/`[INDUSTRY]`. **MEDIUM–HIGH.**

- **Lighthouse CI (`@lhci/cli`)** — Google's tool for CI. `lhci collect` runs Lighthouse (3+ runs for stable numbers) against a staging URL; `lhci assert` fails the build on threshold breaches; integrate via the `lighthouse-ci-action` GitHub Action with performance budgets and status checks. Audits Performance/SEO/Accessibility/Best-Practices. **Caveat:** Lighthouse's **"Structured data is valid" audit is manual and does not affect the score** — it does not actually validate your schema, so do not rely on it for JSON-LD correctness.
- **Structured-data validation in CI** — do it explicitly: run the JSON-LD payload through **schema validation** (Schema.org validator / Google Rich Results Test; some teams script the Rich Results API or use `structured-data-testing-tool`-class libraries), plus **`schema-dts` compile-time typing** to catch shape errors at build. **MEDIUM.**
- **Meta/sitemap/robots snapshot tests** — render routes (Playwright/Puppeteer or the framework's test renderer) and **assert on the produced HTML**: `<title>`, `canonical`, `og:*`, `hreflang` set (reciprocity), `robots` directives, and that JSON-LD parses and has required fields. Snapshot `sitemap.xml`/`robots.txt` output and diff on PRs so an accidental `noindex` or a dropped URL fails CI. Assert **HTTP status codes** for known redirects (301 vs 302) and 404/410 pages.
- **Rendered-HTML assertions for the AI-crawler invariant** — fetch pages with JS disabled (or curl the raw HTML) in CI and assert that main content + JSON-LD + metadata are present in the **initial HTML**, catching accidental client-only regressions. `[SPECULATION]`/`[INDUSTRY]` — this is the concrete test that enforces the "AI bots don't render JS" rule. **MEDIUM.**
- **The `noindex` guard** — a dedicated CI check that production build output contains no unintended `noindex`/`X-Robots-Tag: noindex`/`Disallow: /` (a staging directive leaking to prod is the classic catastrophic SEO regression). **HIGH-value, low-cost.**

---

## Implications for the Agent Prompts

For `AGENT_SEO.md` / `AGENT_GEO.md` handing specs to FRONTEND / BACKEND:

1. **Make "server-rendered initial HTML" a hard invariant, framework-agnostic.** The single durable rule behind almost every finding: SEO/GEO-critical bytes (content, title/meta, canonical, hreflang, JSON-LD) must be in the server response because AI crawlers don't run JS and Google renders JS late. FRONTEND owns emitting it server-side; BACKEND owns status codes + headers.
2. **Split responsibilities cleanly at the interface:** FRONTEND → metadata objects/`generateMetadata`, JSON-LD tags, `next/image`/`next/font`, INP-safe handlers, sitemap/robots route files. BACKEND/infra → `proxy.ts`/`next.config` redirects with correct status codes, `X-Robots-Tag`, `Cache-Control`/`Vary`, canonical host/scheme enforcement, CDN behavior. Give each a delivery-receipt for the canonical/hreflang/robots policy so they don't emit conflicting signals.
3. **Version-proof every framework fact.** Next.js moved fast into 16.x: `middleware`→`proxy` (Node runtime default), `experimental.ppr`/`dynamicIO`/`useCache`→unified `cacheComponents`, sitemap `id` now a Promise, streaming metadata + `htmlLimitedBots`. State the *principle*, show the API as an illustrative snapshot, and attach **"verify the current API against official docs."**
4. **Encode the cloaking boundary as a bright line, not a technique.** Recommend one rendering path for all agents; if UA-serving is unavoidable, require content parity as a tested invariant. Never prescribe serving different *content* to bots.
5. **Calibrate GEO claims to evidence.** Front-load answers, add statistics/citations/quotes, keep fresh, emit JSON-LD + entity signals — but state that GEO citation and SEO ranking are measurably decoupled, and that `llms.txt` is an optional hedge, not a ranking lever.
6. **Bake SEO regression tests into the QUALITY GATE:** noindex-leak guard, meta/canonical/hreflang snapshot, sitemap/robots diff, redirect status-code assertions, structured-data validation, Lighthouse-CI budgets, and a raw-HTML (JS-off) content-presence check.

---

## Sources (with dates)

**Official — Next.js docs, all v16.2.10, fetched 2026-07-07 (HIGH):**
- generateMetadata / Metadata object (lastUpdated 2026-03-03) — https://nextjs.org/docs/app/api-reference/functions/generate-metadata
- sitemap.xml file convention (v16.0.0 `id` Promise change) — https://nextjs.org/docs/app/api-reference/file-conventions/metadata/sitemap
- robots.txt file convention — https://nextjs.org/docs/app/api-reference/file-conventions/metadata/robots
- proxy.js (renamed from middleware v16.0.0, Node runtime default; lastUpdated 2026-05-13) — https://nextjs.org/docs/app/api-reference/file-conventions/proxy
- JSON-LD guide (lastUpdated 2026-03-02) — https://nextjs.org/docs/app/guides/json-ld
- cacheComponents / PPR unification (v16.0.0; lastUpdated 2026-05-13) — https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheComponents

**Official — other vendors:**
- React `<meta>` / Document Metadata (React 19 hoisting) — https://react.dev/reference/react-dom/components/meta (via 2026 guides)
- Google Search Central — JavaScript SEO basics; Dynamic Rendering (deprecated as recommendation) — https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics ; https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering
- Chrome for Developers — Lighthouse "Structured data is valid" (manual audit) — https://developer.chrome.com/docs/lighthouse/seo/structured-data
- Unlighthouse — Lighthouse CI (`@lhci/cli`) 2026 guide — https://unlighthouse.dev/learn-lighthouse/lighthouse-ci

**Industry / measurement (2026, MEDIUM unless noted):**
- Google JS rendering + AI bots don't render JS — https://www.seo-kreativ.de/en/blog/javascript-seo-rendering/ ; https://www.rankarise.com/blog/javascript-seo-in-2026-what-google-really-renders/ ; https://vercel.com/blog/how-google-handles-javascript-throughout-the-indexing-process
- AI crawler user-agent landscape + block/allow strategy — https://github.com/ai-robots-txt/ai.robots.txt ; https://nohacks.co/blog/ai-user-agents-landscape-2026 ; https://cubitrek.com/blog/robots-txt-2026-managing-ai-crawler-budgets ; https://robotstxt.com/ai
- llms.txt adoption / non-adoption by production search (Google note 2026-06-15) — https://presenc.ai/research/state-of-llms-txt-2026 ; https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/ ; https://codersera.com/blog/llms-txt-complete-guide-2026/
- Core Web Vitals / INP 2026 patterns — https://www.digitalapplied.com/blog/core-web-vitals-2026-inp-lcp-cls-optimization-guide ; https://dev.to/benriemer/core-web-vitals-in-2026-the-practical-fixes-for-inp-lcp-and-cls-that-actually-work-4ef0 ; https://www.patterns.dev/react/nextjs-vitals/
- Dynamic rendering deprecation / cloaking boundary — https://searchengineland.com/google-no-longer-recommends-using-dynamic-rendering-for-google-search-387054 ; https://www.searchenginejournal.com/google-dynamic-rendering-is-not-cloaking/322579/
- React 19 metadata vs react-helmet — https://blog.logrocket.com/guide-react-19-new-document-metadata-feature/ ; https://robslog.com/en/managing-metadata-in-react-19-no-more-react-helmet/

**Study (cited via industry summaries; verify primary before quoting figures):**
- GEO methods study (Princeton / Georgia Tech / IIT-Delhi) — statistics/citations/quotations up to ~+40% AI visibility — https://llmrefs.com/generative-engine-optimization ; https://aithinkerlab.com/generative-engine-optimization-2026/ ; https://www.enrichlabs.ai/blog/generative-engine-optimization-geo-complete-guide-2026

**Note on tooling:** Context7 MCP was specified in the mandate but was **not available in this execution environment**; framework APIs were therefore verified directly against official Next.js/React/Google documentation via authenticated fetch of the live docs pages (versions and `lastUpdated` dates captured inline above). This is an equivalent-or-higher authority source than Context7 for these APIs.
