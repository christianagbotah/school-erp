import fcntl
import json
from pathlib import Path
import tempfile
import unittest
from scripts.vps_storage_inventory import inventory, REPO


class InventoryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        (self.root / ".school-erp-environment.json").write_text(json.dumps({
            "repository": REPO, "environment": "staging"}))
        (self.root / ".deployment.lock").touch()
        releases = self.root / "releases"
        releases.mkdir()
        for name in ("v1", "v2", "v3"):
            path = releases / name
            path.mkdir()
            (path / "release.json").write_text(json.dumps({
                "repository": REPO, "release_id": name, "tag": name,
                "sha256": "a" * 64}))
        (self.root / "current").symlink_to("releases/v3")
        (self.root / "previous").symlink_to("releases/v2")

    def tearDown(self):
        self.tmp.cleanup()

    def test_two_retained_and_no_deletion(self):
        result = inventory(self.root)
        self.assertFalse(result["deletion_permitted"])
        self.assertEqual(result["retained"], {"current": "v3", "previous": "v2"})
        self.assertEqual(result["releases"][0]["status"], "review-required")
        self.assertTrue((self.root / "releases/v1").exists())

    def test_unknown_directory_protected(self):
        (self.root / "releases/unknown").mkdir()
        rows = inventory(self.root)["releases"]
        self.assertEqual(next(x["status"] for x in rows if x["release"] == "unknown"),
                         "protected-unverified")

    def test_active_lock_refuses(self):
        with (self.root / ".deployment.lock").open() as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(BlockingIOError):
                inventory(self.root)

    def test_wrong_owner_refuses(self):
        (self.root / ".school-erp-environment.json").write_text("{}")
        with self.assertRaises(ValueError):
            inventory(self.root)

    def test_external_pointer_refuses(self):
        (self.root / "previous").unlink()
        (self.root / "previous").symlink_to("/tmp")
        with self.assertRaises(ValueError):
            inventory(self.root)

    def test_missing_rollback_refuses(self):
        (self.root / "previous").unlink()
        with self.assertRaises(ValueError):
            inventory(self.root)

    def test_release_symlink_protected(self):
        (self.root / "releases/linked").symlink_to("/tmp")
        rows = inventory(self.root)["releases"]
        self.assertEqual(next(x["status"] for x in rows if x["release"] == "linked"),
                         "protected-unverified")


if __name__ == "__main__":
    unittest.main()
