# Hosting options research — 20 December 2026

**Owner constraint:** Continue hosting locally. Research only; do not create accounts, buy infrastructure, deploy, move data or change hosting.

## Current disposition

The current Investor Demos application is a single-process, in-memory internal demo. Core/Qdrant and private corpus evidence are intended to remain local while approved FMT source and runtime evidence are incomplete. Do not expose this environment to the public internet.

## Option A — AWS Lightsail virtual server

**Shape to price later:** Linux bundle with 8 GB RAM, 2 vCPU, 160 GB SSD and 5 TB transfer, listed at USD $44/month. A smaller 4 GB/80 GB bundle is listed at USD $24/month. Prices are published bundle list prices; tax, snapshots, additional storage, data transfer beyond allowance and any adjacent services may add cost.

**Fit:** A predictable single VM could host the current containerized API and a self-managed Qdrant instance on durable block storage. Lightsail lists Mumbai and São Paulo among its supported Regions, allowing an owner-approved region choice nearer the approved data subjects/company operations.

**Trade-offs:** This preserves a simple single-node topology but not high availability. The team would own OS patching, ingress/TLS, secret storage, firewall, backup/restore, monitoring, incident response and capacity management. 4 GB is likely too constrained to assume adequate for Core, Qdrant and model/inference workloads; even the 8 GB bundle requires a real load test. It does not solve multi-instance session/media consistency.

## Option B — Google Cloud Run

**Shape:** Containerized stateless API/service, request- or instance-based billing, scale-to-zero and autoscaling; the pricing page lists regional pricing, a free tier and both Mumbai (`asia-south1`) and Santiago (`southamerica-west1`) regions. Exact cost depends on region, CPU/RAM allocation, concurrency, min instances, request duration, networking/egress and connected products; use the official calculator after traffic and region are approved.

**Fit:** Potentially useful for a stateless API tier after the application is redesigned to externalize state. It offers less VM administration and lets the owner choose an available region after data-residency and processor review.

**Trade-offs:** Cloud Run's writable container filesystem is disposable and does not persist across instance shutdown. Qdrant, sessions, rate limiting, media-job state, protected media and audit data cannot remain process-local if requests can be routed to different instances or instances are scaled down. Durable external databases/object storage/queue, cross-instance revocation and deletion semantics, observability and backups would need design and validation first. This is not a drop-in hosting migration for the current runtime.

## Comparison and recommendation

| Criterion | AWS Lightsail | Google Cloud Run |
|---|---|---|
| Cost model | Fixed monthly VM bundle; predictable baseline | Usage-based; free tier; region and runtime dependent |
| Runtime shape | Persistent single VM | Stateless autoscaling container service |
| Qdrant fit | Self-managed on the VM, subject to disk/RAM/backup validation | Qdrant must be external or use a separately designed persistent network service |
| Current in-memory Investor state | Still single-node only; keep one instance | Not safe as-is under autoscaling/scale-to-zero |
| Ops responsibility | Higher: VM, OS, firewall, backups, patching | Lower service ops, but more architecture/integration work |
| Candidate regions | Includes Mumbai and São Paulo | Includes Mumbai and Santiago |
| Status | Research only | Research only |

**Recommendation:** keep the current local single-instance deployment. For a later controlled pilot, evaluate Lightsail first only if the owner chooses a single-node self-managed topology and a region consistent with legal/data requirements. Evaluate Cloud Run only after durable shared state, storage and revocation semantics are implemented. This is a technical shortlist, not a purchase recommendation or owner selection.

## Mandatory decisions before external hosting

1. Cristian/company confirms the legal data location, processor/subprocessor conditions, audience, owner of the cloud account and region.
2. Written request records the exact provider, plan, monthly and variable costs, storage/egress, retention/deletion terms, backups, security responsibilities, auto-renew/reload defaults and spending cap.
3. Company-owned account for Veridical Mind SpA; least-privilege access, MFA, billing alerts and hard monthly cap.
4. Approved architecture separates dev/test/private FMT source collections and eliminates process-local state before >1 replica.
5. Security review, TLS, ingress restrictions, secrets, backup/restore rehearsal, deletion/revocation tests, incident shutdown and owner acceptance.
6. No purchase until a separate written approval exists. No cost ceiling has yet been set.

## Official references

- AWS Lightsail pricing: https://aws.amazon.com/lightsail/pricing/
- AWS Lightsail region list: https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-regions-and-availability-zones-in-amazon-lightsail.html
- Google Cloud Run pricing: https://cloud.google.com/run/pricing
- Cloud Run regional availability: https://cloud.google.com/run/docs/locations
- Cloud Run disposable filesystem / persistence guidance: https://cloud.google.com/run/docs/overview/what-is-cloud-run

Pricing and region availability reviewed 20 December 2026; confirm exact region SKUs, tax, currency and terms before any future request.

## Owner-scope shortlist correction — DigitalOcean BLR1 and AWS Lightsail Mumbai

Cristian's 19 December decision record identifies DigitalOcean Bangalore (BLR1) and AWS Lightsail Mumbai (ap-south-1) as the two requested hosting research options. The Cloud Run comparison above was preliminary additional exploration and is not one of the two owner-nominated shortlist entries. See [the owner-scope shortlist](HOSTING_OPTIONS_OWNER_SCOPE_2026-12-20.md) for the corrected two-option comparison using official pricing and regional availability checked on 20 December 2026. Neither is selected; remain local.
