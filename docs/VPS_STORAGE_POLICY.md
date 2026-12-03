# School ERP VPS storage and release policy

Scope: this greenfield repository only. Legacy iEduPro, iEduPro Next and SchoolManager are independent and must never be modified by this project. Until a dedicated deployment root and service inventory are approved, this project has no authorized cleanup target.

## Release lifecycle
- GitHub is authoritative for source, tests, tagged releases, durable runtime packages, supported platform installers, checksums, release notes and rollback instructions. Expiring Actions artifacts are not a recovery source.
- Build/test/package on GitHub-hosted runners; deploy only verified immutable artifacts. Never package databases, uploads, secrets, private settings or real user data.
- Per environment retain current health-verified release and previous known-good release. Document any additional migration/investigation exception with owner and expiry.
- Verify release provenance, downloadable durable package, SHA-256, compatible schema and tested rollback before retiring an older release. Preserve all unique local changes and unpushed commits securely. No dirty worktree force removal.
- Deployment and maintenance must share an exclusive project lock. Verify health and atomically update current/previous pointers before invoking maintenance. Never rotate pointers merely on directory age.

## Maintenance contract
Dry-run by default; apply only after exact ownership, resolved path, mount boundary, active references, release recovery and shared lock are verified. Require an explicit environment root and validated release manifest. Reject symlink traversal, unknown directories, overlapping roots, mounted volumes and non-release data. Check processes/open files, PM2, systemd, reverse proxy/Webuzo, containers, cron, CI and deployment references. Git worktrees require Git-aware removal. Audit exact paths, bytes, reasons, verification results and before/after disk usage in protected operational storage. Expire only approved project temp artifacts; rotate/compress only dedicated logs without breaking audit retention. Integrate with existing deployment and central monitoring; no global pruning or competing scheduled jobs.

## Protected resources
Never delete databases, transaction history, volumes, customer/media/financial records, audit logs, active configuration, credentials, SSL, active dependencies, required models/data, required backups, production/staging or unique development work. No backup expiry without verified recovery and secure off-server copy. Never change repository visibility.

## Shared disk thresholds
<65% healthy; 65–<75% monitor; 75–<85% warning; 85–<90% mandatory verified cleanup; >=90% critical. Targets do not override data protection.

## Verification
Check website, APIs, DB, workers, schedules, authentication, media, critical workflows, backup restore, CI, deployment and emergency rollback. If no deployment exists, mark checks not applicable/unverified rather than claiming health. Maintain actionable blockers in EXECUTION_BACKLOG.md. No deployment or cleanup is authorized merely by this document.

## Read-only inventory implementation
Run `python3 scripts/vps_storage_inventory.py --root /absolute/approved/environment` only on a dedicated authorized root. The deployment controller must create a regular shared `.deployment.lock`, a `.school-erp-environment.json` marker identifying this repository and production/staging, and distinct relative current/previous symlinks into the release directory. Each release requires a regular release.json identifying repository, release_id, tag and SHA-256. The inventory takes a nonblocking exclusive lock, validates markers and pointers, and emits JSON to stdout; it never deletes. Unknown directories are protected. A declared digest is not artifact verification. A review-required entry is not approval to remove it. Before implementing apply mode, verify nested mounts, active open-file/process and service references, independent recovery downloads/checksums, and rollback under the same deployment lock. Store actual audit output only in protected operational storage.

The inventory tests run on GitHub-hosted CI. No VPS scheduled job or automated deletion is enabled while the deployment architecture and rollback evidence remain unverified.
