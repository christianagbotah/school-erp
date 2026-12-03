#!/usr/bin/env python3
"""Read-only School ERP release retention inventory. No deletion capability."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import stat

REPO = "christianagbotah/school-erp"
RELEASE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")


def regular_json(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("Missing or unsafe manifest")
    return json.loads(path.read_text())


def inventory(root):
    root = Path(root)
    if not root.is_absolute() or root.resolve(strict=True) != root or root == Path("/"):
        raise ValueError("Require an explicit canonical environment root")
    marker = regular_json(root / ".school-erp-environment.json")
    if marker.get("repository") != REPO or marker.get("environment") not in ("production", "staging"):
        raise ValueError("Unrecognized project or environment")
    lock = root / ".deployment.lock"
    fd = os.open(lock, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError("Deployment lock must be a regular file")
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        releases = root / "releases"
        if not releases.is_dir() or releases.is_symlink() or os.path.ismount(releases):
            raise ValueError("Unsafe release directory")
        retained = {}
        for name in ("current", "previous"):
            pointer = root / name
            if not pointer.is_symlink():
                raise ValueError("Missing verified release pointer: " + name)
            target = pointer.resolve(strict=True)
            if target.parent != releases or not target.is_dir():
                raise ValueError("Pointer escapes release root")
            retained[name] = target.name
        if retained["current"] == retained["previous"]:
            raise ValueError("Current and rollback releases must be distinct")
        rows = []
        for entry in sorted(releases.iterdir()):
            row = {"release": entry.name, "status": "protected-unverified"}
            if (not RELEASE.fullmatch(entry.name) or entry.is_symlink() or
                not entry.is_dir() or os.path.ismount(entry)):
                rows.append(row)
                continue
            try:
                meta = regular_json(entry / "release.json")
                if (meta.get("repository") != REPO or
                    meta.get("release_id") != entry.name or
                    not isinstance(meta.get("tag"), str) or not meta["tag"] or
                    not SHA256.fullmatch(str(meta.get("sha256", "")))):
                    raise ValueError("Unrecognized release manifest")
                row["status"] = ("retained" if entry.name in retained.values()
                                 else "review-required")
                row["tag"] = meta["tag"]
            except (OSError, ValueError, TypeError, AttributeError):
                pass
            rows.append(row)
        if any(not any(x["release"] == name and x["status"] == "retained" for x in rows)
               for name in retained.values()):
            raise ValueError("Retained release manifest validation failed")
        return {"repository": REPO, "environment": marker["environment"],
                "mode": "dry-run", "retained": retained, "releases": rows,
                "deletion_permitted": False,
                "next_gate": "Verify durable artifact, checksums, active references, mount boundaries and rollback before any deletion."}
    finally:
        os.close(fd)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(inventory(args.root), indent=2))
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        parser.exit(1, "Inventory refused: " + str(exc) + "\n")
