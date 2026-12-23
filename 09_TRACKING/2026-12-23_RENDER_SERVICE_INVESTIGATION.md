# Render Core service — source-level investigation and shutdown gate

**Date:** 23 December 2026  
**Owner question:** Cristian asks whether the Render Core instance is running, what data it holds, who pays for it and whether it can be shut down if unused.  
**Status:** Source-level review completed; live Render inspection blocked pending workspace access. No service was stopped or deleted.

## 1. Hostname discrepancy

Cristian referred to:

`https://veridical-mindcore.onrender.com`

The Somos Felices website deployment workflow currently builds with:

`VITE_API_BASE_URL=https://veridical-mind-core.onrender.com`

These are different hostnames: Cristian's version omits the hyphen between `mind` and `core`; the GitHub workflow version includes it. Verify both hostnames and the actual Render service custom/default domain in the Render dashboard. Do not assume they are aliases.

## 2. What current GitHub source shows

Repository inspected: `Somos-Felices/somos-felices-site`, branch `main`, commit `915d72307105d3495c3e8fa1299efbe77c74925e`.

- `src/App.tsx` is a static React marketing page describing the association, initiatives and contact routes. It contains no Core API request.
- `src/main.tsx` only mounts the React application.
- `vite.config.ts` contains a local development `/api` proxy to `http://127.0.0.1:8000`; this is not a production Render dependency.
- `.github/workflows/deploy.yml` builds the static site and uploads `dist/` to Namecheap over FTPS. It sets `VITE_API_BASE_URL` to the hyphenated Render hostname, but the inspected runtime source does not consume that variable.
- Thus, **the currently inspected public website source does not appear to call either Render URL**. The workflow's unused build variable is stale configuration; it is not proof that the Render service is unused by all consumers.

Investor Demos is a separate application and has a server-side `CORE_API_URL` setting (example default `http://localhost:8000`). Its deployed runtime configuration was not inspected. Core reads its Qdrant endpoint through server-side `QDRANT_URL`. Those separate services must be checked before any shutdown.

## 3. What is not known from GitHub

GitHub cannot establish:
- Whether either Render hostname currently resolves or the service is running.
- Which Render workspace/team owns the service and who pays its invoice.
- Runtime health, last deployment, current traffic or other inbound consumers.
- Service type, region, instance size, plan, environment-variable names/values, secret references, disk mounts or filesystem contents.
- Persistent disk attachments, managed Postgres/Key Value services, external Qdrant endpoint, snapshots/backups, logs or any data retained outside ephemeral local files.
- Whether another API client, investor demo, job, webhook or operator depends on the service.

Render documents that web-service filesystems are ephemeral by default, but paid services may have persistent disks attached; managed Postgres and Key Value are separate data services. Therefore the absence of a visible data file in GitHub does not prove that the Render project stores no data.

## 4. Required Render inspection

Request read-only Render workspace access for `yxshas565@gmail.com`. Inspect without exposing secret values:
1. Exact service name, ID, workspace/owner, region, service type, plan and domains.
2. Deploy history, current health, logs, incoming traffic/metrics and configured repository/ref.
3. Environment-variable **names and references only**, not secret values. Identify `QDRANT_URL`, `DATABASE_URL`, storage, API keys and consumer URLs without copying their values to Git or this Hub.
4. Persistent disks, mount paths, managed databases, key-value instances, Docker volumes, snapshots/backups and external data services.
5. All known callers/consumers and whether the public site, Investor app or any scheduled job invokes it.
6. Billing page/account invoice owner and monthly service/data charges.
7. Data backup, recovery and rollback path, then owner confirmation before the stop action if any dependency remains ambiguous.

## 5. Stop decision

Do **not** stop or delete the Render service based only on the static-site code review. The public website does not appear to use it, but the service's current health, data, other consumers and payer have not been verified. Once read-only inspection proves it is unused and any data is backed up or explicitly disposable, prefer a reversible service suspend/stop first. Destructive service/database/disk deletion is a separate action and requires explicit owner confirmation after the inventory is reviewed.

## Evidence boundary

No Render account was accessed, no secrets were read, no runtime data was inspected, no service was stopped/deleted, and no deployment or billing change was made. This is a source-level dependency audit only.

## Official infrastructure note

Render states that services have ephemeral filesystems by default, while persistent disks can preserve filesystem changes across deploys/restarts on eligible paid services: https://render.com/docs/disks
