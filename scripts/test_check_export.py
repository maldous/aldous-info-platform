"""Exercise the export checker entry point against isolated synthetic fixtures."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class CheckExportTests(unittest.TestCase):
    def run_checker(self, reference="asset.txt", *, mismatched=False, outside_symlink=False, candidate=False, candidate_mismatch=False, published=False, source_symlink=False):
        script = Path(__file__).with_name("check-export.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("scripts", "docs", "dist"):
                (root / name).mkdir()
            shutil.copyfile(script, root / "scripts/check-export.py")

            files = {
                "index.html": f'<a href="{reference}">Synthetic asset</a>'.encode(),
                "asset.txt": b"synthetic runtime asset",
            }
            for name, content in files.items():
                (root / "dist" / name).write_bytes(content)
            external = b"synthetic out-of-export asset"
            (root / "synthetic-external.txt").write_bytes(external)
            if outside_symlink:
                (root / "dist" / "linked.txt").symlink_to(root / "synthetic-external.txt")
                files["linked.txt"] = external
            manifest = {name: hashlib.sha256(content).hexdigest()
                        for name, content in files.items()}
            if mismatched:
                manifest["asset.txt"] = hashlib.sha256(b"different synthetic bytes").hexdigest()
            (root / "docs/published-assets.sha256.json").write_text(json.dumps(manifest))
            if candidate:
                replacement = b"intentional unpublished source candidate"
                (root / "dist/asset.txt").write_bytes(replacement)
                source = dict(manifest)
                if not candidate_mismatch:
                    source["asset.txt"] = hashlib.sha256(replacement).hexdigest()
                (root / "docs/source-assets.sha256.json").write_text(json.dumps(source))
            if source_symlink:
                (root / "docs/source-assets.sha256.json").symlink_to(root / "synthetic-external.txt")
            return [subprocess.run(
                [sys.executable, "-I", *flags, "scripts/check-export.py", *(["--published"] if published else [])],
                cwd=root, text=True, capture_output=True, check=False, timeout=10,
            ) for flags in ([], ["-O"])]

    def test_valid_export(self):
        for result in self.run_checker():
            with self.subTest(optimized="-O" in result.args):
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("PASS: 2 published runtime files", result.stdout)

    def assert_rejected_in_both_modes(self, results, reason):
        for result in results:
            with self.subTest(optimized="-O" in result.args):
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("PASS:", result.stdout)
                self.assertIn(reason, result.stderr)

    def test_manifest_mismatch(self):
        self.assert_rejected_in_both_modes(self.run_checker(mismatched=True),
                                           "Runtime bytes differ")

    def test_reference_outside_export(self):
        self.assert_rejected_in_both_modes(self.run_checker("../synthetic-external.txt"),
                                           "Local reference is outside the runtime export")

    def test_outside_symlink_rejected(self):
        self.assert_rejected_in_both_modes(
            self.run_checker(outside_symlink=True),
            "Runtime file resolves outside the runtime export",
        )

    def test_unpublished_source_candidate_not_published_parity(self):
        for result in self.run_checker(candidate=True):
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("selected source runtime files", result.stdout)
            self.assertIn("no published-state claim", result.stdout)
        self.assert_rejected_in_both_modes(
            self.run_checker(candidate=True, published=True), "published snapshot")

    def test_invalid_candidate_never_falls_back_to_published(self):
        self.assert_rejected_in_both_modes(
            self.run_checker(candidate=True, candidate_mismatch=True), "selected source manifest")
        self.assert_rejected_in_both_modes(
            self.run_checker(source_symlink=True), "not a contained regular file")

    def test_candidate_still_checks_reference_and_confinement(self):
        self.assert_rejected_in_both_modes(
            self.run_checker(candidate=True, reference="../synthetic-external.txt"),
            "Local reference is outside the runtime export")
        self.assert_rejected_in_both_modes(
            self.run_checker(candidate=True, outside_symlink=True),
            "Runtime file resolves outside the runtime export")

    def test_missing_local_reference(self):
        self.assert_rejected_in_both_modes(self.run_checker("missing.txt"),
                                           "Local reference is missing from the runtime export")


if __name__ == "__main__":
    unittest.main()
