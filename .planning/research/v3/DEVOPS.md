# DEVOPS — Live Research Notes (v3)

Researched 2026-07-07 via live web search. Evidence classes: [OFFICIAL] = vendor/project docs or announcements; [STUDY] = measured/benchmark publication; [INDUSTRY] = practitioner or secondary source.

## Verified Facts

### CI/CD — GitHub Actions
- 2026-07-07 [OFFICIAL] Actions ships changelog batches roughly monthly through 2026. Notable current capabilities: runner scale set client in public preview (standalone Go module — custom runner autoscaling without Kubernetes), Actions Runner Controller 0.14.0 (multilabel runner scale sets, resource customization), entrypoint/command overrides for service containers. Source: github.blog/changelog (Feb–Jun 2026 entries).
- 2026-07-07 [OFFICIAL] OIDC tokens now include repository custom properties as claims — enables finer-grained keyless-deploy trust policies toward cloud providers. Source: github.blog/changelog 2026.
- 2026-07-07 [OFFICIAL] GitHub is resuming minimum-version enforcement for self-hosted runners (announced 2026-06-12) as part of a core Actions rebuild; runner images are migrating (Windows/VS2026 preview, macOS 26). Self-hosted fleets must track runner versions actively or jobs will stop being assigned. Source: github.blog/changelog.

### Orchestration — Kubernetes and GitOps
- 2026-07-07 [OFFICIAL] Kubernetes current stable line is v1.35.x ("Timbernetes", released 2025-12-17); cadence is 3 minor releases/year (~every 4 months); only the 3 most recent minors are supported (1.35/1.34/1.33 as of now); v1.34 EOL 2026-10-27; v1.37 targeted 2026-08-26. Practical consequence: a cluster must absorb a minor upgrade roughly every 8 months to stay in support. Sources: kubernetes.io/releases, endoflife.date/kubernetes.
- 2026-07-07 [OFFICIAL/INDUSTRY] Argo CD is on the 3.x line (v3.4.3, 2026-05-28; 3.3 focused on deletion safety, auth UX, repo performance — InfoQ 2026-02). Flux is actively maintained on v2.8.x (v2.8.8, 2026-05-20). Both are CNCF-graduated, Apache-2.0, pull-based reconciliation per the OpenGitOps model. Selection axis in current practice: Argo when application teams need the UI/product surface; Flux as a lean platform/edge engine.

### Observability — OpenTelemetry
- 2026-07-07 [OFFICIAL] OpenTelemetry graduated from CNCF incubation on 2026-05-21 (CNCF announcement) — de-facto vendor-neutral telemetry standard.
- 2026-07-07 [OFFICIAL/INDUSTRY] Traces, metrics, and logs are stable signals in the specification; log SDK maturity still varies by language. The fourth signal (continuous profiling, eBPF-based) entered public alpha/release-candidate stage in H1 2026 with GA targeted ~Q3 2026 — not yet production-contract material. Sources: opentelemetry.io blog (profiles alpha), CNCF announcement.

### Secrets management
- 2026-07-07 [OFFICIAL/INDUSTRY] HashiCorp Vault remains under BSL 1.1 (not OSI open source). OpenBao — the Linux Foundation fork of Vault 1.14 under MPL 2.0 — is API-compatible and ships namespaces (Vault Enterprise feature) for free; no automated Vault→OpenBao migration tool exists as of early 2026. External Secrets Operator syncs both into Kubernetes (OpenBao supported via the Vault provider; integration tested ESO v0.16.1 + OpenBao v2.2.0). Sources: external-secrets.io provider docs, GitGuardian/Infisical 2026 tool surveys.

### GPU host stack — NVIDIA compatibility discipline
- 2026-07-07 [OFFICIAL] CUDA Toolkit is at 13.3 Update 1; the CUDA Compatibility document is on the r595 driver line (updated 2026-03-31). The durable rules: host installs the driver only (no host CUDA toolkit needed for containers); the driver is backward-compatible with older CUDA-built applications; each CUDA line has a minimum driver; official CUDA base images + NVIDIA Container Toolkit provide minor-version and forward-compat library handling. Sources: docs.nvidia.com/deploy/cuda-compatibility, docs.nvidia.com/datacenter/tesla/drivers.
- 2026-07-07 [OFFICIAL] TensorRT publishes a filterable support matrix covering 10.0.0 through the 11.x line; a single TensorRT build compiled against one CUDA 12.x toolkit supports all CUDA 12.x versions; hardware floor SM 7.5. The matrix changes per release — it must be re-checked at time of use. Source: docs.nvidia.com/deeplearning/tensorrt/latest/getting-started/support-matrix.
- 2026-07-07 [OFFICIAL] DCGM + dcgm-exporter (Prometheus /metrics endpoint) is the standard datacenter GPU telemetry path — health, utilization, memory, ECC/XID. Sources: docs.nvidia.com/datacenter/dcgm, github.com/NVIDIA/DCGM.

### Supply-chain scanning
- 2026-07-07 [INDUSTRY/OFFICIAL] Current standard stack: Trivy as the all-in-one scanner (images, filesystems, IaC, secrets, licenses, SBOM generation; v0.68+ adds read-only DB mode for concurrent scans) vs Grype+Syft as the SBOM-first pair. SBOM formats: CycloneDX (OWASP, VEX integration) and SPDX (ISO/IEC 5962). Integrity chain: cosign/Sigstore signing, in-toto attestations, Rekor transparency log, SLSA provenance levels; cluster admission via Kyverno/OPA Gatekeeper rejecting unsigned images. Sources: trivy.dev docs, practitioner guides 2026.

## Corrections vs Common Belief
- "Flux is dead after the Weaveworks shutdown" — false as of 2026-07: flux2 v2.8.8 released 2026-05-20, CNCF-graduated, dominant in low-footprint/edge deployments. [OFFICIAL/INDUSTRY]
- "Kubernetes releases quarterly" — cadence has been 3/year since 2021; support window is 3 minors, so upgrade debt accrues faster than teams assume. [OFFICIAL]
- "OpenTelemetry is traces-only / logs aren't ready" — logs are spec-stable; the actually-immature signal is profiles (pre-GA). [OFFICIAL]
- "Vault is open source" — BSL 1.1 since 2023; the OSI-licensed continuation is OpenBao. Licensing is a load-bearing selection fact. [OFFICIAL]
- "GitOps requires Kubernetes-scale infra" — the reconciliation pattern does; but the underlying principle (declared state in git, converge, drift-detect) applies at compose scale too. Tools, however, are k8s-native. [INDUSTRY]

## Implications for the Prompt
1. Version facts (K8s 1.35, Argo 3.4, CUDA 13.3, Trivy 0.68…) must be stated "as of 2026-07" and each paired with a named re-verification source (kubernetes.io/releases, endoflife.date, project release pages, docs.nvidia.com support matrices, opentelemetry.io) — the durable content is the ladders and conditions.
2. The orchestration ladder can honestly state Kubernetes as the single mainstream multi-node verdict and GitOps (Argo/Flux, both graduated) as mandatory-when-k8s; selection axis is team surface, not fashion.
3. GPU provisioning section must encode the matrix discipline (host pins driver; containers carry CUDA/TensorRT; verify against NVIDIA support matrices at time of use) rather than any version table — NVIDIA updates quarterly.
4. Observability contract standardizes on OTel signals traces/metrics/logs; profiles explicitly excluded from the mandatory contract until GA.
5. Secrets ladder must carry the licensing caveat (Vault BSL vs OpenBao MPL) and ESO as the k8s sync layer; encrypted-in-repo remains the honest small-team rung.
6. Scan-gate stage in the pipeline ladder can name Trivy/Grype+Syft/cosign as current defaults while the gate thresholds themselves come from SECURITY's policy (I-39).

## Sources
- kubernetes.io/releases + endoflife.date/kubernetes (release cadence, support window) — fetched 2026-07-07
- github.blog/changelog Feb–Jun 2026 (Actions runner/OIDC/ARC updates) — fetched 2026-07-07
- infoq.com 2026-02 (Argo CD 3.3), project release data Argo v3.4.3 / Flux v2.8.8 — fetched 2026-07-07
- cncf.io announcement 2026-05-21 (OpenTelemetry graduation); opentelemetry.io blog (profiles alpha) — fetched 2026-07-07
- external-secrets.io (Vault/OpenBao providers); GitGuardian/Infisical 2026 surveys — fetched 2026-07-07
- docs.nvidia.com: CUDA compatibility r595, TensorRT support matrix, DCGM docs; github.com/NVIDIA/nvidia-container-toolkit — fetched 2026-07-07
- trivy.dev docs + 2026 practitioner supply-chain guides (Trivy/Grype/Syft/cosign/SLSA state) — fetched 2026-07-07
