import tempfile
import unittest
from pathlib import Path
from repolens.checker import inspect_repository

class RepoLensTests(unittest.TestCase):
    def test_detects_existing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("hello")
            results = inspect_repository(root)
            self.assertTrue(results[0]["present"])
            self.assertFalse(results[1]["present"])
    def test_missing_directory(self):
        with self.assertRaises(NotADirectoryError):
            inspect_repository("/path/that/does/not/exist/hopefully")

if __name__ == "__main__":
    unittest.main()
