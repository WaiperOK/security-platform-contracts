import subprocess
import unittest
from pathlib import Path


class TestValidationScript(unittest.TestCase):
    def test_required_fields_validation(self) -> None:
        root = Path(__file__).resolve().parents[1]
        proc = subprocess.run(
            ["python3", "tools/validate_samples.py"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("passed", proc.stdout)


if __name__ == "__main__":
    unittest.main()
