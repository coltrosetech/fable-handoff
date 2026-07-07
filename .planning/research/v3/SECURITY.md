# Research Notes — SECURITY agent prompt (v3)

Researched live via WebSearch, 2026-07-07. Evidence classes: [OFFICIAL] = standards body / vendor of record; [STUDY] = measured research; [INDUSTRY] = practitioner consensus / security-vendor reporting.

## Verified Facts

- **OWASP Top 10:2025 (web) is released and current.** Announced Nov 2025 at Global AppSec DC; final version Jan 2026. Built on ~175,000 CVE records + practitioner surveys; categories map to 248 CWEs. (2026-07-07, [OFFICIAL], owasp.org/Top10/2025/)
- **A01:2025 Broken Access Control stays #1; SSRF is folded into it** (no longer a standalone web category). (2026-07-07, [OFFICIAL], owasp.org/Top10/2025/)
- **Two new 2025 categories:** A03 Software Supply Chain Failures (supersedes/expands "Vulnerable and Outdated Components" — covers dependencies, build systems, registries, distribution) and A10 Mishandling of Exceptional Conditions (24 CWEs: improper error handling, failing open). Security Misconfiguration rose to #2; Injection fell to #5. (2026-07-07, [OFFICIAL], owasp.org/Top10/2025/ + gitlab.com/orca.security summaries)
- **OWASP API Security Top 10: the 2023 edition is still the current standard as of mid-2026.** BOLA (API1) remains #1; three of the top five are authorization classes; SSRF keeps its own slot (API7:2023). (2026-07-07, [OFFICIAL], owasp.org/API-Security/editions/2023/)
- **OWASP GenAI/LLM Top 10: 2025 edition current; LLM01 Prompt Injection is #1 for the second consecutive edition.** Direct + indirect (content-borne) vectors; recommended mitigations: least-privilege tooling, input/output filtering, human approval for high-risk actions, treat model output as untrusted, adversarial testing. (2026-07-07, [OFFICIAL], genai.owasp.org via aembit/lasso/mend summaries)
- **npm/PyPI supply chain: self-propagating worm era is real.** Shai-Hulud (Sept 2025, 500+ npm packages, first self-propagating npm worm: install-time execution on dev/CI machines → steals npm+GitHub tokens → backdoors victim's own packages → exfiltrates CI secrets publicly); Shai-Hulud 2.0 (Nov 2025); "Mini Shai-Hulud" resurgence May 2026 (170+ npm + 2 PyPI packages, 404 malicious versions, AntV/TanStack ecosystems hit). (2026-07-07, [INDUSTRY], unit42.paloaltonetworks.com, microsoft.com/security/blog, stepsecurity.io, snyk.io)
- **PyPI 2026 incidents:** LiteLLM compromised Mar 2026 via a poisoned Trivy GitHub Action in its own CI (TeamPCP campaign — env vars/SSH keys/cloud creds exfiltrated); Microsoft's durabletask SDK compromised May 2026; "Hades" campaign abuses Python interpreter-startup hooks (.pth) across 26 packages. H1-2026 alone: 37 campaigns / 497 malicious packages ≈ 2.6× the campaign count of the entire preceding year. (2026-07-07, [INDUSTRY], securitylabs.datadoghq.com, truesec.com, orca.security, phoenix.security)
- **Secrets scanning consensus (2026): four gates.** Pre-commit blocking + CI diff scanning (rule-first scanner — Gitleaks, sub-second on diffs) + scheduled full-history scans with live credential verification (TruffleHog, 700+ verifier detectors) + platform monitoring. Found secret ⇒ rotate, not merely delete. (2026-07-07, [INDUSTRY], jit.io, rafter.so, appsecsanta.com comparisons)
- **SAST/DAST tooling state:** Semgrep CE and CodeQL (GitHub code scanning) are the open-source SAST defaults; Bandit/gosec for language-specific; **ZAP is now "ZAP by Checkmarx" — no longer an OWASP project**; common free stack: Semgrep CE + Trivy/Grype + Checkov + Gitleaks + ZAP. (2026-07-07, [INDUSTRY], owasp.org free-tools page, orca.security, appsecsanta.com)
- **Transport baseline 2026:** TLS 1.3 default, TLS 1.2 only as legacy fallback, AEAD suites only (AES-GCM / ChaCha20-Poly1305); 1.0/1.1 disabled. HSTS long max-age with preload as explicit opt-in after subdomain audit. CSP report-only → enforced progression is the standard rollout. **Max certificate validity dropped to 200 days on 2026-03-15 (CA/Browser Forum schedule, continuing downward) — ACME automation is effectively mandatory.** (2026-07-07, [OFFICIAL] for CA/B + OWASP TLS cheat sheet; [INDUSTRY] for header baselines)
- **CVE-class patterns, Node/Python stacks:** Next.js CVE-2025-29927 (CVSS 9.1) — a single `x-middleware-subrequest` header skipped all middleware auth across v11.1.4–15.2.2; further 2026 waves hit React Server Components (RCE via RSC protocol, CVE-2025-55182) and WebSocket-upgrade SSRF (CVE-2026-44578). Python: pickle deserialization RCE keeps recurring (DiskCache CVE-2025-69872, PyFory CVE-2025-61622, Picklescan bypass CVE-2025-1716). JS prototype pollution remains a live gadget class (322 CVEs 2018-2022; new protobuf-schema variant CVE-2026-5758). (2026-07-07, [INDUSTRY]/[OFFICIAL-advisory], projectdiscovery.io, securitylabs.datadoghq.com, GitHub advisories)

## Corrections vs Common Belief

- "SSRF is OWASP Top 10 #10" — outdated: folded into A01 in the 2025 web list, but still standalone in the API list (API7:2023). The two lists diverge; cite the right one.
- "Vulnerable and Outdated Components" no longer exists as a category — superseded by the broader Software Supply Chain Failures (A03:2025), which covers build systems and registries, not just old libraries.
- "ZAP is the OWASP DAST tool" — ZAP left the OWASP umbrella; it is maintained by Checkmarx. Still free; the name "OWASP ZAP" is stale.
- "Framework middleware/gateway auth is defense-in-depth" — CVE-2025-29927 showed middleware-only authorization is a single point of failure; enforcement must live at the handler/service layer.
- "Supply-chain risk = old dependencies with CVEs" — the 2025-26 pattern is *fresh, actively-malicious* versions executing at install time on CI runners and self-propagating via stolen publish tokens. Scanning deployed artifacts misses it; install-time controls (ignore-scripts, lockfile pinning, scoped short-lived tokens, egress control on CI) are the counter.
- "Error handling is a code-quality concern, not security" — A10:2025 elevates fail-open/exception mishandling to a Top-10 category; fail-closed checks belong in the threat model.

## Implications for the Prompt

- Threat-model tree ranks access control first (OWASP #1 two cycles running); authorization test matrix (object-level BOLA + function-level) is the highest-value verification artifact.
- Supply chain gets a full decision-tree class at parity with app-layer risks, including CI-runner install-time execution and publish-token hygiene; directive to check *current* advisories at time of use (worm campaigns move faster than any prompt).
- AuthZ requirements must mandate handler/service-layer enforcement with middleware as secondary only — cite the CVE class as rationale, durable lesson stated version-agnostically.
- AI-feature branch anchors on OWASP GenAI LLM Top 10 with genai.owasp.org as the named re-verification source; model output treated as untrusted input is the durable core.
- All tool names (Gitleaks, TruffleHog, Semgrep, CodeQL, Trivy, Grype, ZAP), list editions, cert-lifetime figures, and thresholds must be marked "as of 2026-07" with a named re-check source (owasp.org, genai.owasp.org, CA/B Forum, CISA KEV, registry advisory DBs, Mozilla TLS guidelines).
- Fail-open behavior at enforcement points added to the threat-model checklist (A10:2025); forensic-logging sufficiency doubles as the A09 answer.

## Sources

- https://owasp.org/Top10/2025/ ; https://owasp.org/Top10/2025/0x00_2025-Introduction/
- https://owasp.org/API-Security/editions/2023/en/0x11-t10/
- OWASP GenAI LLM Top 10 2025 via https://aembit.io/blog/owasp-top-10-llm-risks-explained/ , https://www.lasso.security/blog/owasp-top-10-for-llm-applications-generative-ai-key-updates-for-2025 , https://www.mend.io/blog/2025-owasp-top-10-for-llm-applications-a-quick-guide/
- https://unit42.paloaltonetworks.com/npm-supply-chain-attack/ ; https://www.microsoft.com/en-us/security/blog/2025/12/09/shai-hulud-2-0-guidance-for-detecting-investigating-and-defending-against-the-supply-chain-attack/ ; https://www.stepsecurity.io/blog/shai-hulud-here-we-go-again-mass-npm-supply-chain-attack-hits-the-antv-ecosystem ; https://snyk.io/blog/tanstack-npm-packages-compromised/
- https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/ ; https://www.stepsecurity.io/blog/microsofts-durabletask-pypi-package-compromised-in-supply-chain-attack ; https://orca.security/resources/blog/hades-pypi-supply-chain-attack/ ; https://phoenix.security/accelerating-supply-chain-attacks-npm-pypi-vsx-ai-enabled-2026/
- https://www.jit.io/resources/appsec-tools/trufflehog-vs-gitleaks-a-detailed-comparison-of-secret-scanning-tools ; https://appsecsanta.com/secret-scanning-tools/gitleaks-vs-trufflehog
- https://owasp.org/www-community/Free_for_Open_Source_Application_Security_Tools ; https://orca.security/resources/blog/open-source-application-security-tools/
- https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html ; https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security ; https://www.openempower.com/blog/ssl-tls-best-practices-2026
- https://projectdiscovery.io/blog/nextjs-middleware-authorization-bypass ; https://securitylabs.datadoghq.com/articles/nextjs-middleware-auth-bypass/ ; https://byteiota.com/next-js-security-meltdown-13-cves-middleware-bypass-ssrf/
