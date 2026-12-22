# Independent recovery tooling and TTS asset-license addendum — 22 December 2026

## Executive result

The existing independent Core/Investor repository closeout remains green: 8/8 local closeout checks passed on the operator workstation, with Core 638 tests, Investor 72 tests and synthetic OpenAI E2E passing. The additional work below extends tooling and closes a documentation gap; it does not imply private-data recovery, production backup compliance, human voice acceptance or P0 approval.

## 1. Qdrant synthetic restore rehearsal — merged

Core PR #85: https://github.com/Somos-Felices/veridical-mind-core/pull/85  
Merge commit: `b77f1cad61d87feab826ae4c7532b2f9c4e7e3c4`

Core CI:
- PR-head run #327 — passed.
- Post-merge main run #328 — passed; full suite reported 650 passed.
- Secret Scan #355 (PR head) and #356 (main) — passed.

Added:
- `scripts/rehearse_synthetic_qdrant_restore.py`
- `tests/test_synthetic_qdrant_restore_rehearsal.py`
- `docs/SYNTHETIC_QDRANT_RESTORE_REHEARSAL.md`

The runner accepts only a loopback Qdrant source, creates a uniquely named collection with three synthetic points, snapshots and downloads only that owned collection, computes SHA-256, starts a fresh disposable Qdrant container using the same exact version on an internal Docker network, restores to a fresh target collection with snapshot priority, and verifies green status, exact point count, vector dimension and distance. It then removes only the container/network/collection/snapshot created by that run. It neither enumerates nor accesses pre-existing collection content and makes no provider calls. The default is dry-run; `--execute` is required.

**Local command** (PowerShell, from Core repository):
```powershell
python scripts/rehearse_synthetic_qdrant_restore.py --execute
```
This must be executed on the operator's Windows workstation with Docker Desktop/Engine and the local Qdrant service running. GitHub CI validates the code but does not execute against the operator's localhost.

A passing result establishes only synthetic snapshot/restore mechanics for the local Qdrant version. It does not establish that the historical 1 December snapshot is recoverable, nor that private backup encryption, ACL, schedule, retention, RPO or RTO is compliant.

## 2. Private backup operations — still host-dependent

The owner-directed policy remains local encrypted backups, access limited to Cristian and Yashas, daily snapshots, 30-day retention, target RPO 24 hours and target RTO 48 hours. Before creating or using a backup, the host must verify encryption at rest and ACLs. A restore involving private data requires Cristian's written approval; deletion/revocation state must be replayed before service resumes.

No local backup volume, ACL, scheduled task, existing snapshot or private collection was changed or inspected by the GitHub automation. These checks cannot be truthfully marked complete until the host-specific checks and scheduled snapshot operation have been run and evidenced.

## 3. MeloTTS public asset-license research

Core PR #86 documents a preliminary engineering research note in `evals/voice_tts/README.md`.

Public references:
- MeloTTS upstream library README: https://github.com/myshell-ai/MeloTTS — states the library code is MIT-licensed and supports English and Spanish.
- English BERT model card: https://huggingface.co/google-bert/bert-base-uncased — identifies Apache-2.0.
- Spanish BETO model card: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased — says CC BY 4.0 best describes the authors' intent, but authors are unsure whether all original training datasets have compatible licenses, especially for commercial use.

The MeloTTS library license does not clear separate model checkpoints, BERT weights, speaker assets, datasets or bundled dependencies. In particular, commercial-use clearance for the Spanish BETO asset is unresolved. Do not mark the Spanish BERT license/terms flags true or substitute another encoder as a workaround. The offline-only runner remains fail-closed on a human-reviewed asset manifest. No weights were downloaded and no local inference/listening evaluation was run.

## 4. Remaining work and boundaries

| Work item | Current state |
|---|---|
| Core and Investor automated engineering closeout | Complete on 22 Dec local run |
| Core synthetic Qdrant restore harness | Merged and CI-green; local execution requested |
| Historical private Qdrant snapshot recovery | Not proven; separate owner-approved recovery incident |
| Backup volume encryption / ACL | Needs Windows host evidence |
| Daily backup schedule / 30-day retention | Not configured or verified |
| Measured RPO/RTO | Not demonstrated |
| MeloTTS actual local inference | Requires reviewed assets and BERT cache |
| MeloTTS commercial use of Spanish BETO | Unresolved, owner/legal review required |
| Human listening evaluation | Not performed |
| Physical iPhone Safari / Android Chrome | Requires physical-device testing |
| P0 human reviews / final founder disposition | Owner/reviewer-dependent, open |
| Avatar implementation | Deferred to week commencing 4 Jan 2027 |
| External beta | NO-GO |

No user/private source contents or credentials are stored in this report.

## 22 December post-report completion update

Core PR #87 (https://github.com/Somos-Felices/veridical-mind-core/pull/87) subsequently merged at `ee99ab4cd3a6dd82061652eff0e42238685dcaaa`. It added the read-only PowerShell backup storage preflight and extended Core CI to parse it. PR-head Core CI #332 passed (650 tests) and Secret Scan #360 passed. The helper reports BitLocker volume state, ACL entries, local/cloud-sync path signals and the expected daily backup task presence, without changing the host.

Operator-side local checks remain:
1. `.\scripts\INSPECT_LOCAL_QDRANT_BACKUP_STORAGE.ps1`
2. `python scripts/rehearse_synthetic_qdrant_restore.py --execute`

No local restore, backup, ACL, scheduled task, private collection or participant source was accessed by these GitHub changes.

## 22 December 2026 — local Qdrant rehearsal timeout and corrected isolation

### First Windows attempt — failed, with a possible synthetic test collection left behind

The operator ran the first version of `scripts/rehearse_synthetic_qdrant_restore.py` with `--source-url http://127.0.0.1:6333`. The report identified local Qdrant **1.19.1** and a temporary collection named `vm_synthetic_restore_5089fad81dff`. The run timed out after the synthetic collection had been created but before snapshot metadata was recorded. The cleanup DELETE request also timed out. The script's report stated that no pre-existing collections were read or modified, no participant content was used, and no provider calls were made. It did not report a target container or completed snapshot.

The collection may or may not remain: a client timeout does not prove the server did not complete the DELETE. Check that exact name before deleting anything. The following PowerShell is deliberately scoped to that one generated test collection; it prints only aggregate status/count and asks for the exact name before deletion:

```powershell
$ErrorActionPreference = 'Stop'
$collection = 'vm_synthetic_restore_5089fad81dff'
$uri = "http://127.0.0.1:6333/collections/$collection"
$headers = @{}
if ($env:QDRANT_API_KEY) { $headers['api-key'] = $env:QDRANT_API_KEY }

$info = Invoke-RestMethod -Method Get -Uri $uri -Headers $headers -TimeoutSec 10
$info.result | Select-Object status, points_count

$confirm = Read-Host "Type $collection to delete this exact synthetic test collection"
if ($confirm -ceq $collection) {
    Invoke-RestMethod -Method Delete -Uri ($uri + '?wait=true') -Headers $headers -TimeoutSec 30
} else {
    Write-Output 'Deletion skipped.'
}
```

If the GET fails or times out, no deletion is attempted. Do not change any other collection.

### Corrected runner — merged in Core PR #88

Core PR #88, [Isolate synthetic Qdrant rehearsal from operator database](https://github.com/Somos-Felices/veridical-mind-core/pull/88), merged at `1cc9744a9fcddc6fdab2bbd23a50f12424bff5e3`.

The replacement no longer accepts `--source-url` and cannot contact the operator's Qdrant. It starts two disposable Qdrant 1.19.1 containers from the exact immutable image digest pinned in `compose.production.yaml`, connects them on an internal Docker network, uses tmpfs for Qdrant storage/snapshot paths, and binds test REST ports only to host loopback. It creates three synthetic points, snapshots them, restores into the second container, validates exact count/vector configuration, then removes both containers (including anonymous volumes) and the network. It records a precise failing stage and sanitized error; a failed run preserves only its synthetic snapshot and summary.

PR-head Core CI run #340 passed **650 tests**, including the PowerShell parser job. Secret Scan #368 passed. The post-merge Core CI and Secret Scan were queued at the time this status was recorded.

New operator command after pulling Core `main`:

```powershell
python scripts/rehearse_synthetic_qdrant_restore.py --execute
```

Do not pass `--source-url`. Docker Desktop/Engine must be running. This validates snapshot mechanics only; it is not recovery of the historic 1 December private snapshot and does not establish host backup encryption, ACL, schedule, retention or RPO/RTO.

### Backup storage inspection result

The first read-only inspection showed that the requested `qdrant-backups` directory did not yet exist; the ACL inspected was inherited from its existing parent `VeridicalMind`. It showed `Yashas` FullControl, `SYSTEM` and `BUILTIN\\Administrators` FullControl, and `CodexSandboxUsers` ReadAndExecute. The latter principal is not confirmed as part of the approved two-person boundary. No backup folder was created and no ACL was changed. The expected daily scheduled task was `NOT_FOUND`.

The initial BitLocker cmdlet call returned a `CimException`, so encryption status remains **unverified**, not failed and not proven encrypted. Core PR #88 also adds a read-only `manage-bde -status` fallback. Re-run the inspection after pulling main and review the full ACL. Do not create the backup destination or schedule backups until volume encryption and the owner-approved ACL are proven.

## 22 December 2026 — isolated Qdrant startup diagnostics corrected and merged

Core PR #89, [Preserve Qdrant rehearsal startup diagnostics](https://github.com/Somos-Felices/veridical-mind-core/pull/89), merged at `8b5e4c384acf935418e67bd6806fc14341813255`.

The operator's corrected isolated run reached internal Docker network creation, but the disposable source Qdrant container did not become HTTP-ready within the 90-second readiness window. No synthetic source collection or snapshot was created. The runner's cleanup reported no warnings. Subsequent Docker inspection found no containers with the run's label and no matching rehearsal network. The Docker environment was available (Docker Desktop 4.88.1, Engine 29.7.2, linux/x86_64); the pinned image was present with its expected digest for linux/amd64. TCP port 6333 on the host accepted a connection, but this does not establish Qdrant application health.

The prior runner deleted failed containers before preserving their logs, so the startup cause cannot be reconstructed from that attempt. PR #89 fixes this: a failed run now preserves the original stage and last HTTP probe failure, captures disposable-container state and published ports, and stores a bounded tail of combined container stdout/stderr before cleanup. Unit tests cover these diagnostics.

Validation is green: PR-head Core CI #342 and Secret Scan #370 passed; post-merge Core CI #343 and Secret Scan #371 passed. CI did not connect to local Qdrant or private sources.

Next local action: pull Core `main` and run the corrected script with `--execute`, without `--source-url`. On another readiness failure, inspect the run's `summary.json` under `%LOCALAPPDATA%\VeridicalMind\qdrant-recovery`; `container_diagnostics` should contain the startup evidence. The earlier GET for the exact possible orphan `vm_synthetic_restore_5089fad81dff` failed and no deletion was attempted, so its presence remains unverified. Do not touch other collections.

The independent backup-security blockers remain open: BitLocker status unverified, `CodexSandboxUsers` access boundary unresolved, daily backup task not found. No backup directory, ACL or scheduled task was created or modified. Historical private snapshot recovery remains unproven; external beta remains NO-GO.

## 22 December 2026 — isolated Qdrant networking correction merged

Core PR #90, [Run synthetic Qdrant control plane inside internal network](https://github.com/Somos-Felices/veridical-mind-core/pull/90), merged to Core main at `dc51dce4f7019f2f7f989168109d5ad83497de20`.

The second Windows attempt provided the missing evidence. The disposable Qdrant 1.19.1 process was healthy and listening on `0.0.0.0:6333`, but Docker reported `6333/tcp: []` (no published host port). The old harness had attached the container only to a Docker `--internal` network while asking Docker to publish a host port. That host-to-container path is not provided by an internal-only network; the host-side readiness probe therefore failed with `URLError`. This was a harness networking defect, not a Qdrant startup failure. The exact possible orphan collection `vm_synthetic_restore_5089fad81dff` returned HTTP 404 on the guarded GET; no deletion was attempted.

PR #90 removes host port publishing entirely and places a digest-pinned Python controller plus both disposable Qdrant containers on the same internal Docker network. All Qdrant REST operations now originate inside that network via the generated container names. The target fetches the synthetic source snapshot directly over the internal network, with SHA-256 verification and snapshot priority. Each container has only the internal network attached; Qdrant storage/snapshot paths and controller work area are tmpfs. No operator Qdrant, existing collection, private content, credentials or hosted provider is used. The Python 3.11 Alpine controller image is pinned by immutable digest. Docker pre-pulls the verified images before creating the internal network if they are not cached, then container starts use `--pull=never`.

PR-head validation: Core CI #348 passed; PowerShell parser passed; Secret Scan #376 passed. Post-merge Core CI #349 and Secret Scan #377 were queued immediately after merge and are not yet recorded as passed here.

Next local action after pulling Core main: rerun `python scripts/rehearse_synthetic_qdrant_restore.py --execute`. A successful run should verify a green restored collection with three exact synthetic points and clean up all three containers and the internal network. On failure, inspect the run's `summary.json`; diagnostic logs and controller stage are preserved, and any generated snapshot is copied out of tmpfs for diagnosis. No `--source-url` argument is accepted or needed.

Backup-storage blockers remain unchanged: BitLocker is unverified, `CodexSandboxUsers` membership in the two-person ACL boundary is unresolved, and the daily backup task is missing. No backup directory, ACL or schedule was modified. Historical 1 December private snapshot recovery remains unproven; external beta remains NO-GO.

### Post-merge CI confirmation

After Core PR #90 merged, post-merge Core CI run #349 completed successfully: **656 tests passed in 10.50 seconds**, and the PowerShell parser job passed. Post-merge Secret Scan #377 also passed. Core PR #90 is merged and the internal-network controller correction is now on `main`. The local Docker rehearsal remains the only next step for validating the live synthetic snapshot/restore path; CI does not run Docker or access an operator Qdrant service.
