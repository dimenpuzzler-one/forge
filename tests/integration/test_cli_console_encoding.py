import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from forge.cli import main


class ConsoleEncodingTests(unittest.TestCase):
    """A legacy console code page (e.g. Korean Windows cp949) must not crash Forge output."""

    def test_inspect_survives_a_stdout_that_cannot_encode_skill_text(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            home = root / "home"
            skill = root / "skills" / "seo-audit"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: seo-audit\ndescription: Audit SEO — titles, meta, schema.\n---\n"
                "# SEO audit — checklist \U0001f50d\n",
                encoding="utf-8",
            )
            with redirect_stdout(io.StringIO()):
                self.assertEqual(0, main(["--forge-home", str(home), "import", str(root / "skills"), "--label", "t"]))

            raw = io.BytesIO()
            legacy = io.TextIOWrapper(raw, encoding="cp949", errors="strict")
            with redirect_stdout(legacy):
                code = main(["--forge-home", str(home), "inspect", "local/t/seo-audit"])
                legacy.flush()

            self.assertEqual(0, code)
            text = raw.getvalue().decode("cp949")
            self.assertIn("ID: local/t/seo-audit", text)
            self.assertIn("# SEO audit", text)
            self.assertIn("checklist", text)


if __name__ == "__main__":
    unittest.main()
