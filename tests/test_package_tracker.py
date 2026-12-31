from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import package_tracker as tracker


class PackageTrackerTests(unittest.TestCase):
    def test_parse_srcinfo_collects_package_version_and_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            srcinfo = Path(directory) / ".SRCINFO"
            srcinfo.write_text(
                "pkgbase = sample\n"
                "\tpkgver = 1.2.3\n"
                "\tsource = https://github.com/acme/sample/archive/v1.2.3.tar.gz\n"
                "\tsource_amd64 = https://example.org/sample.deb\n",
                encoding="utf-8",
            )
            parsed = tracker.parse_srcinfo(srcinfo)
            self.assertEqual(parsed["pkgver"], ["1.2.3"])
            self.assertEqual(parsed["source"], ["https://github.com/acme/sample/archive/v1.2.3.tar.gz"])
            self.assertEqual(parsed["source_amd64"], ["https://example.org/sample.deb"])

    def test_detects_github_archive_and_raw_content_urls(self):
        self.assertEqual(
            tracker.github_repo("https://github.com/aristocratos/btop/releases/download/v1.0/btop.tar.gz"),
            "aristocratos/btop",
        )
        self.assertEqual(
            tracker.github_repo("https://raw.githubusercontent.com/godotengine/godot/refs/heads/4.8/file"),
            "godotengine/godot",
        )

    def test_detects_repository_in_source_filename_prefix(self):
        package = tracker.Package(
            "thing", "1.0",
            ("@thing::https://github.com/example/thing/archive/v1.0.tar.gz",),
            None,
        )
        self.assertEqual(tracker.detect_repo(package), "example/thing")

    def test_does_not_guess_between_multiple_github_sources(self):
        package = tracker.Package(
            "thing", "1.0",
            (
                "https://github.com/example/one/archive/v1.tar.gz",
                "https://github.com/example/two/archive/v1.tar.gz",
            ),
            None,
        )
        self.assertIsNone(tracker.detect_repo(package))

    def test_legally_unavailable_upstream_is_treated_as_untracked(self):
        url = "https://api.github.com/repos/example/restricted/releases/latest"
        error = tracker.HTTPError(url, 451, "Unavailable For Legal Reasons", None, None)
        with patch.object(tracker, "urlopen", side_effect=error):
            self.assertIsNone(tracker.fetch_json(url, None, {}))

    def test_version_regex_extracts_numeric_version_from_tag(self):
        version = tracker.normalise_version(
            "4.8-stable",
            {"version_regex": r"^(?P<version>[0-9]+(?:\.[0-9]+)+)(?:-stable)?$"},
        )
        self.assertEqual(version, "4.8")

    def test_github_release_provider_reads_tag_and_url(self):
        payload = {
            "tag_name": "v1.2.0",
            "html_url": "https://github.com/acme/tool/releases/tag/v1.2.0",
        }
        with patch.object(tracker, "fetch_json", return_value=payload):
            release = tracker.get_release("github-release", {}, "acme/tool", None, {})
        self.assertEqual(release, tracker.Release("1.2.0", payload["html_url"]))

    @unittest.skipUnless(shutil.which("dpkg"), "dpkg is required")
    def test_dpkg_version_comparison_handles_prereleases(self):
        self.assertEqual(tracker.compare_versions("1.0", "1.1"), -1)
        self.assertEqual(tracker.compare_versions("1.0~rc1", "1.0"), -1)
        self.assertEqual(tracker.compare_versions("1.0", "1.0"), 0)

    @unittest.skipUnless(shutil.which("dpkg"), "dpkg is required")
    def test_rejects_non_version_release_tags(self):
        with self.assertRaises(ValueError):
            tracker.compare_versions("1.0", "web-v2026.11.6")

    def test_report_lists_only_outdated_packages(self):
        results = [
            tracker.Result("old-tool", "1.0", "outdated", "1.2", "https://example.org/release"),
            tracker.Result("new-tool", "2.0", "up_to_date", "2.0", "https://example.org/release"),
        ]
        report = tracker.render_report(results)
        self.assertIn("[old-tool](packages/old-tool)", report)
        self.assertNotIn("[new-tool](packages/new-tool)", report)
        self.assertIn("1 outdated", report)

    def test_readme_update_preserves_content_outside_markers(self):
        content = "before\n" + tracker.START + "\nplaceholder\n" + tracker.END + "\nafter\n"
        updated = tracker.update_readme(content, "generated report")
        self.assertTrue(updated.startswith("before\n"))
        self.assertTrue(updated.endswith("\nafter\n"))
        self.assertIn("generated report", updated)
        self.assertNotIn("placeholder", updated)


if __name__ == "__main__":
    unittest.main()
