# Owner-scope hosting shortlist — 20 December 2026

**Owner direction:** remain local. This document records two research options, not a provider selection or purchase request. No accounts, resources or deployments were created.

Cristian's 19 December decision record names DigitalOcean Bangalore (BLR1) and AWS Lightsail Mumbai (ap-south-1). Official pricing and regional availability were checked on 20 December 2026.

## DigitalOcean Basic Droplet — Bangalore BLR1

- Example Basic plan: 8 GiB RAM, 4 vCPUs, 160 GiB SSD, 5,000 GiB transfer.
- Current list price: USD $48/month.
- DigitalOcean's regional-availability page lists BLR1 (Bangalore) and its Droplet availability page lists Basic plans there as available.
- Unmanaged VM. Operations owns OS/container patching, ingress/egress controls, TLS, secrets, monitoring, backups, restore and incident response.
- Backups are additional: official pricing lists percentage-based backup plans (weekly 20%, daily 30% of Droplet cost); snapshots are USD $0.06/GB-month. Confirm exact backup product and terms before purchase.

## AWS Lightsail Linux/Unix — Mumbai ap-south-1

- Example bundle: 8 GiB RAM, 2 vCPUs, 160 GiB SSD, standard 5 TB transfer.
- Current list price: USD $44/month.
- Mumbai has half the standard bundle transfer allowance, so the 8 GB bundle includes 2.5 TB in Mumbai. Transfer in and out both count toward the allowance; excess outbound to the internet is billable. Current AWS Mumbai overage is USD $0.13/GB.
- Unmanaged VM. Lightsail firewall controls inbound; enforce outbound egress at host/network level.
- Snapshots/storage/taxes/other services are additional and must appear in any final quote.

## Comparison

| Attribute | DigitalOcean BLR1 | AWS Lightsail Mumbai |
|---|---:|---:|
| Base price | USD $48/month | USD $44/month |
| RAM | 8 GiB | 8 GiB |
| vCPU | 4 | 2 |
| SSD | 160 GiB | 160 GiB |
| Transfer | 5,000 GiB | 2.5 TB in Mumbai |
| Operating model | Unmanaged VM | Unmanaged VM |

No capacity test has been performed. These are candidate single-node hosts, not a multi-replica design. The Investor demo still stores sessions, rate limits, media jobs and protected media in process memory. Keep one replica unless shared state, revocation and deletion semantics are redesigned and tested.

## Prerequisites before any purchase

1. Cristian/company selects the provider/region and counsel reviews data residency, processor/subprocessor, retention, deletion and cross-border terms.
2. Company-owned account for Veridical Mind SpA, MFA, least-privilege operators and protected billing access.
3. A hard monthly spending ceiling (not yet supplied), usage limits and billing alerts.
4. Written purchase request with exact plan, tax, backup, storage, transfer/overage costs, data terms, auto-renew/reload off, cancellation and rollback.
5. Private ingress, TLS, egress controls, secret management, encrypted backups, restore/deletion/revocation rehearsals and emergency shutdown.
6. Cristian's written purchase approval before account/resource provisioning.

**Decision:** no option selected; remain local.

## Official references

- DigitalOcean Droplet pricing: https://www.digitalocean.com/pricing/droplets
- DigitalOcean regional availability: https://docs.digitalocean.com/platform/regional-availability/
- DigitalOcean Droplet availability: https://docs.digitalocean.com/products/droplets/details/availability/
- AWS Lightsail pricing: https://aws.amazon.com/lightsail/pricing/
- AWS Lightsail Mumbai transfer allowance and overage: https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-faq-data-transfer-allowance.html
- AWS Lightsail regional availability: https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-regions-and-availability-zones-in-amazon-lightsail.html

Prices and availability checked 20 December 2026; confirm against a company account quote before any later request.
