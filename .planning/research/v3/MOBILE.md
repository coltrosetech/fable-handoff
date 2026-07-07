# Mobile Research — React Native/Expo, Offline, Push, Release Engineering, mid-2026

**Researched:** 2026-07-07 (live WebSearch; Context7 not used — official docs reached directly via search)
**Scope:** Authoring `AGENT_MOBILE.md`. Cross-checked against `.planning/research/v2/ASO.md` (vitals gates, review mechanics, Play policy deadlines) — no contradictions introduced.

## Verified Facts

- **Expo SDK 55 (Feb 2026, React Native 0.83) removed the Legacy Architecture entirely.** `newArchEnabled` is gone from app config; the New Architecture is always on and cannot be disabled. SDK 54 (RN 0.81) is the last release supporting legacy, and receives no further updates. ~83% of SDK 54 EAS-built projects were already on New Architecture by 2026-01. [OFFICIAL — Expo changelog SDK 54/55, docs.expo.dev/guides/new-architecture, 2026-07-07]
- **"Managed vs bare" has been superseded by CNG (Continuous Native Generation):** native `android/`/`ios/` directories are generated on demand by prebuild from app config; native customization goes through config plugins before ever checking in native dirs. Development builds (expo-dev-client) are the recommended dev vehicle; Expo Go is explicitly not for production, and updates with a `runtimeVersion` cannot load in Expo Go. [OFFICIAL — docs.expo.dev CNG + development-builds pages, 2026-07-07]
- **OTA policy state (as of Q2 2026):** Apple App Review Guideline 2.5.2 + DPLA 3.3 permit interpreted-code (JS) updates that do not "introduce or change features or functionality"; enforcement applies a functional test (did the app's purpose/behavior materially change), not a "was code pushed" test. Google Play prohibits self-update and downloading executable code (dex/JAR/.so) outside Play, but the restriction "does not apply to code that runs in a virtual machine or an interpreter" with only indirect Android API access — JS bundles qualify. [OFFICIAL policy text + INDUSTRY enforcement reading — Bitrise policy explainer, Expo EAS Update docs, 2026-07-07]
- **EAS Update binds updates to `runtimeVersion`:** any native change (new native lib, app-config change under CNG) requires a store build and a runtime-version bump; OTA reaches only matching runtimes. [OFFICIAL — docs.expo.dev/eas-update/runtime-versions, 2026-07-07]
- **Push:** Android 13+ requires the `POST_NOTIFICATIONS` runtime permission before showing notifications. FCM is HTTP v1 only (legacy FCM APIs retired 2024). APNs uses token-based (p8/JWT) server auth. Expo apps can use the Expo push service as a relay (Expo push token) or go direct to FCM/APNs via `getDevicePushTokenAsync`. [OFFICIAL — Expo push docs + Android/Firebase docs, 2026-07-07]
- **Deep links:** iOS Universal Links verify against `apple-app-site-association` (Apple CDN-cached; served as JSON, exact path); Android App Links verify against `/.well-known/assetlinks.json` with the app's SHA-256 signing fingerprint. Most common production failure: fingerprint mismatch under Play App Signing (Play Console cert ≠ local keystore) and CDN redirects/auth middleware/content-type breaking verification. [OFFICIAL requirements + INDUSTRY failure data — Apple/Android docs, validator vendors, 2026-07-07]
- **Staged rollout mechanics (as of 2026-07):** Google Play — developer-chosen percentage, adjustable any time, can **halt** (no new users receive it), and a fully-rolled-out release can now also be halted (Play Console Help 16285429). Apple — **phased release** is a fixed 7-day curve (1/2/5/10/20/50/100%), applies **only to automatic updates** (manual App Store downloads always get the new version), can be **paused up to 30 days** but never halted/pulled; the only recovery is shipping a new build. [OFFICIAL — Play Console Help, App Store Connect Help, 2026-07-07]
- **Play quality gates (from ASO.md, re-confirmed):** user-perceived crash rate 1.09% overall / 8% per device model; ANR 0.47% / 8%; 28-day window; visibility reduction + listing warning are official consequences; excessive partial wake locks (5%) affect visibility from 2026-03-01. Target API 35 required since 2025-08-31 (annual ratchet). [OFFICIAL — Android vitals docs, 2026-07-07]
- **Crash/vitals tooling state:** Sentry has first-class RN support (JS source maps, Hermes profiling, native NDK crashes); Crashlytics lacks RN source-map support (native-first tool); MetricKit (iOS 14+) delivers on-device crash/perf diagnostics including users who opt out of third-party SDKs. Store-side ground truth: Play Console Android vitals and Xcode Organizer/App Store Connect metrics. [OFFICIAL + INDUSTRY — Sentry docs, tooling comparisons, 2026-07-07]
- **Offline-first stack consensus (2026):** ladder = read-through cache → queued mutations → local database → sync engine. TanStack Query dominant for server state; TanStack DB 0.6 (2026) added SQLite-backed persistence/offline incl. React Native/Expo; WatermelonDB (SQLite, reactive, sync protocol) for large local datasets; PowerSync/ElectricSQL as Postgres-to-client sync engines; expo-sqlite as baseline. [INDUSTRY + vendor-OFFICIAL — TanStack blog, PowerSync/Supabase writeups, 2026-07-07]

## Corrections vs Common Belief

- **"Expo is the limited option; serious apps eject."** Obsolete. CNG + config plugins + dev builds cover custom native code without leaving Expo tooling; "eject" no longer exists as a concept. Fully-native is justified by platform-API depth or performance ceilings, not by "seriousness."
- **"OTA updates violate Apple rules."** False — interpreted-code exception; the boundary is functional change, not code delivery. But it is policy-sensitive and enforcement-defined: prompts must carry a verify directive, never a blanket "OTA is fine."
- **"New Architecture is a flag you can defer."** False since SDK 55/RN 0.83 — there is no flag. Libraries incompatible with New Architecture are now blockers, not warnings.
- **"Apple phased release throttles everyone like Play staging."** False — it only meters automatic updates, cannot be halted (pause ≤30 days), and manual downloads bypass it. Halt-capable rollout plans must treat the two stores asymmetrically.
- **"assetlinks.json uses your keystore fingerprint."** Frequently wrong under Play App Signing — use the Play Console signing cert. Top real-world App Links failure.
- **"Crashlytics is the default for RN crash reporting."** Weak choice — no RN source-map symbolication; JS crashes arrive unreadable.

## Implications for the Prompt

- Framework tree: RN+Expo default → CNG until a native need forces prebuild (still Expo) → fully native only for named conditions. Encode "New Architecture compatibility is a dependency-selection gate" as durable procedure.
- OTA sits inside release engineering with a hard policy boundary: JS-only, same runtimeVersion, no functional-purpose change; verify Guideline 2.5.2 + Play Device & Network Abuse policy at time of use.
- Rollout tree must be store-asymmetric (Play halt vs Apple pause-only) and tie halt thresholds to the official Play vitals gates (stay well below 1.09%/0.47%).
- Deep-link procedure: inventory + cold-start testing + fingerprint/CDN verification steps are durable; keep file names (AASA/assetlinks) as stable facts with verify directives.
- Push: token lifecycle (register/rotate/revoke) is durable; FCM v1/APNs p8/POST_NOTIFICATIONS are dated facts with named sources.
- Offline ladder maps cleanly to data criticality; per-screen offline behavior table is the enforcement instrument for the "no undefined offline state" hard refusal.
- Perishable named tools (EAS, TanStack Query, WatermelonDB, PowerSync, Sentry, FlashList) → present as "-class" categories with one named example, dated, plus re-verification source.

## Sources

- Expo changelog — SDK 54 (expo.dev/changelog/sdk-54), SDK 55 (expo.dev/changelog/sdk-55); docs.expo.dev: new-architecture guide, CNG, development builds, EAS Update + runtime versions, push notification setup/sending. Fetched 2026-07-07. [OFFICIAL]
- Bitrise — "What App Stores allow with OTA updates" (policy texts + enforcement history, Q2 2026); Expo EAS Update docs. 2026-07-07. [OFFICIAL policy quotes / INDUSTRY reading]
- Play Console Help — staged roll-outs (answer 6346149), halting a fully rolled-out release (answer 16285429); App Store Connect/phased-release guides (Departures, Montemagno). 2026-07-07. [OFFICIAL]
- Android Developers — Android vitals thresholds; App Links/assetlinks; POST_NOTIFICATIONS. Apple Developer — Universal Links/AASA, APNs token auth. Via search 2026-07-07. [OFFICIAL]
- Sentry RN docs + iOS crash-tooling comparisons (drizz.dev 2026); MetricKit docs. 2026-07-07. [OFFICIAL/INDUSTRY]
- TanStack blog — TanStack DB 0.6 persistence/offline (2026); PowerSync local-database options survey; Supabase WatermelonDB guide; oneuptime offline-architecture (2026-01). [INDUSTRY]
- `.planning/research/v2/ASO.md` (2026-07-07) — vitals gates, review-prompt policy, Play policy deadlines (API 35, contacts policy 2026-04). [internal, OFFICIAL-sourced]
