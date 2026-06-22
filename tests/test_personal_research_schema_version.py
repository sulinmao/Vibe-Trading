"""Test v109.1: Schema Version Runtime."""
import sys, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_schema_version import (
    get_schema_version, validate_schema_version, build_version_summary,
    compare_versions, get_object_schema,
)

class TestSchemaVersion(unittest.TestCase):
    def test_current_version(self):
        self.assertEqual(get_schema_version(), "1.0.0")

    def test_validate_supported(self):
        self.assertTrue(validate_schema_version("1.0.0"))
        self.assertFalse(validate_schema_version("9.9.9"))

    def test_version_summary(self):
        s = build_version_summary()
        self.assertIn("current_version", s)
        self.assertGreater(len(s["objects"]), 0)

    def test_compare_same(self):
        self.assertEqual(compare_versions("1.0.0", "1.0.0"), "same")

    def test_compare_older(self):
        self.assertEqual(compare_versions("0.9.0", "1.0.0"), "older")

    def test_compare_newer(self):
        self.assertEqual(compare_versions("2.0.0", "1.0.0"), "newer")

    def test_get_schema(self):
        s = get_object_schema("session")
        self.assertIn("session_id", s["required"])

if __name__ == "__main__":
    unittest.main()
