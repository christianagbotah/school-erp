# Execution backlog

Use this backlog with REQUIREMENTS-MATRIX.md, which remains the detailed functional traceability source. Do not mark tasks complete without reproducible evidence. Keep private operational evidence outside this public repository.

## P0 — Release and operational readiness
- [x] Establish repository-specific storage policy in VPS_STORAGE_POLICY.md.
- [x] Identify existing hosted CI and check durable release inventory (no releases at initial review).
- [ ] Audit tracked configuration and data fixtures for secrets or personal data; rotate any exposed credentials, remove sensitive tracked material securely.
- [ ] Complete full project ownership inventory; verify deployment roots, processes, services, mounts, database/backup ownership and locks. Do not infer ownership from app branding.
- [x] Add explicit type-check, production build and standalone layout checks to hosted CI (implementation committed; execution certification pending).
- [ ] Verify new hosted CI gates pass; implement clean-room runtime smoke tests and require all gates before publication.
- [ ] Generate immutable runtime packages from certified commit, exclude sensitive files, publish GitHub release with SHA-256 manifest and release notes; verify download and recovery.
- [ ] Implement and test project-specific deployment/rollback and dry-run retention tool with shared deployment lock, validated current/previous release pointers, dependency and recovery checks. Integrate central monitoring only after authorized deployment root exists.
- [ ] Verify isolated production/staging DB architecture, migration safety, off-server backups and restore; validate authentication, API, workers, scheduled tasks, uploads and critical workflows before go-live.
- [ ] Record actual cleanup evidence; if no owned candidate is proven, remove nothing.

## P1 — Complete end-to-end school operations
- [ ] Admissions workflow, batch student import and student timeline.
- [ ] Early-care observations, feeding/sleep/pickup; curriculum provenance, lesson notes and teaching studio.
- [ ] Timetable conflicts/substitutions, attendance correction and guardian notifications.
- [ ] Assessment lifecycle, exam bank/online exams, BECE outputs, reports and transcripts.
- [ ] Daily service advance allocation, payment concurrency, Hubtel credential-dependent integration, till handovers and reconciliation.
- [ ] Accounting reversals, closing controls, payroll workflow, transport tracking.
- [ ] Inventory/procurement/library/canteen, announcements and provider adapters.
- [ ] Tenant administration, separate tenant databases, security threat model, CSV/XLSX import/export.
- [ ] Website templates, AI workflows, offline LAN/device revocation, desktop/mobile packaging.
- [ ] For every module implement data/API, permissions, responsive UI, applicable offline/native behavior, tests, CI, documentation and release verification.

## Checkpoint
Storage policy recorded; existing CI tests but does not itself establish a durable production release. Complete P0 prerequisites before any production deployment or irreversible cleanup. Respect separate legacy applications; do not recreate a VPS installation merely for cleanup. Continue remaining verified unblocked work; preserve explicit blockers.

### Storage policy checkpoint — 2026-12-03
- [x] Implement read-only release inventory with explicit ownership marker, existing shared lock, distinct current/previous pointers, manifest validation and fail-closed review status.
- [x] Add seven synthetic safety tests and wire them to hosted CI (execution result must still be checked).
- [x] Recheck hosted workflow definition: explicit TypeScript gate, production build and standalone layout checks are present.
- [ ] Verify CI results and add a clean-room runtime smoke test with isolated synthetic data; check package exclusions before publishing.
- [ ] Publish and download-verify durable versioned releases; establish an approved dedicated environment root and shared deployment lock before adding apply mode.
- [ ] Complete active-reference, nested-mount, backup/rollback and recovery verification; implement locked deletion, reporting, log rotation and post-deployment integration. Do not enable destructive retention on a shared or unapproved root.
- [ ] Resume functional P1 backlog after P0 deployment gates, continuing independent module work where possible.
No public operational paths, customer data, credentials or security evidence belong in this backlog. No production health or recovery certification is implied by the inventory.
