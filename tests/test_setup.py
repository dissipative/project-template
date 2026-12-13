import pathlib
import subprocess
import sys
import tempfile
import unittest

SETUP = pathlib.Path(__file__).resolve().parents[1] / "setup.py"
PROFILES = {
    "go": "go test",
    "python": "pytest",
    "typescript": "npm run",
    "php": "phpunit",
}


class TestSetup(unittest.TestCase):
    def invoke(self, target, profile, *extra):
        return subprocess.run(
            [sys.executable, str(SETUP), str(target), "--profile", profile, *extra],
            capture_output=True,
            text=True,
        )

    def test_profiles_emit_only_their_own_checks(self):
        for profile in PROFILES:
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as root:
                target = pathlib.Path(root) / "my-project"
                result = self.invoke(target, profile)
                self.assertEqual(result.returncode, 0, result.stderr)
                makefile = (target / "Makefile").read_text()
                self.assertIn(PROFILES[profile], makefile)
                for other in PROFILES.keys() - {profile}:
                    self.assertNotIn(PROFILES[other], makefile)
                self.assertIn("make check", (target / ".github/workflows/quality.yml").read_text())
                self.assertTrue((target / "PROFILE.md").exists())
                self.assertFalse((target / "profiles").exists())
                self.assertFalse((target / "setup.py").exists())

    def test_neutral_and_custom_name(self):
        with tempfile.TemporaryDirectory() as root:
            target = pathlib.Path(root)
            result = self.invoke(target, "none", "--name", "My Project")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((target / "README.md").read_text().startswith("# My Project"))
            self.assertFalse((target / ".github").exists())
            self.assertFalse((target / "Makefile").exists())
            self.assertFalse((target / "PROFILE.md").exists())

    def test_task_workflow_files(self):
        with tempfile.TemporaryDirectory() as root:
            target = pathlib.Path(root) / "my-project"
            result = self.invoke(target, "none")
            self.assertEqual(result.returncode, 0, result.stderr)
            tasks = target / "tasks"
            for name in ("README.md", "TEMPLATE.md", "REPORT-TEMPLATE.md"):
                self.assertTrue((tasks / name).is_file(), name)
            for status in ("todo", "in-progress", "done"):
                self.assertTrue((tasks / status / ".gitkeep").is_file(), status)

    def test_repeat_does_not_change_existing_work(self):
        with tempfile.TemporaryDirectory() as root:
            target = pathlib.Path(root)
            readme = target / "README.md"
            readme.write_text("untouched")
            self.assertNotEqual(self.invoke(target, "go").returncode, 0)
            self.assertEqual(readme.read_text(), "untouched")
            self.assertEqual(list(target.iterdir()), [readme])

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            target = pathlib.Path(root) / "preview"
            result = self.invoke(target, "go", "--dry-run")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Makefile", result.stdout)
            self.assertFalse(target.exists())

    def test_rejects_symlink_destination(self):
        with tempfile.TemporaryDirectory() as root:
            path = pathlib.Path(root)
            real = path / "real"
            real.mkdir()
            alias = path / "alias"
            alias.symlink_to(real, target_is_directory=True)
            self.assertNotEqual(self.invoke(alias, "go").returncode, 0)
            self.assertEqual(list(real.iterdir()), [])
