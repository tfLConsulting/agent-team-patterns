from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class InstallTest(unittest.TestCase):
    def test_first_install_existing_instructions_and_repeat(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", root], check=True)
            command = [sys.executable, str(Path(__file__).with_name("install.py"))]
            guide = root / "PROJECT-ADOPTION.md"
            nested = root / "nested"
            nested.mkdir()
            rejected = subprocess.run([*command, nested], capture_output=True)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertFalse((nested / guide.name).exists())

            subprocess.run([*command, root], check=True, capture_output=True)
            self.assertIn("## New project", guide.read_text())
            self.assertIn("## Existing project", guide.read_text())
            self.assertFalse((root / "AGENTS.md").exists())

            guide.unlink()
            instructions = root / "AGENTS.md"
            instructions.write_text("Local instructions\n")
            subprocess.run([*command, root], check=True, capture_output=True)
            self.assertEqual(instructions.read_text(), "Local instructions\n")
            guide.write_text("Local changes\n")
            subprocess.run([*command, root], check=True, capture_output=True)
            self.assertEqual(guide.read_text(), "Local changes\n")
            indexed = subprocess.check_output(["git", "-C", root, "ls-files"])
            self.assertEqual(indexed, b"")
