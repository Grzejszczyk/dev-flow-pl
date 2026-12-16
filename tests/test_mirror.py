"""Regression tests for the optional cross-check between the two editions."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.check_mirror import catalog, compare, manifest, markdown


class MirrorTests(unittest.TestCase):
    def test_translated_link_and_heading(self):
        pl = "# Tytuł\n[Opis](guide.md#start)\n1. Zrób to"
        en = "# Title\n[Details](guide.md#intro)\n1. Do this"
        self.assertEqual(markdown(pl), markdown(en))
        for changed in (en.replace("guide", "other"), en.replace("# Title", "## Title"),
                        en.replace("1.", "2.")):
            self.assertNotEqual(markdown(pl), markdown(changed))

    def test_edition_specific_links(self):
        en = "[Notes](https://github.com/Grzejszczyk/dev-flow-en/releases)"
        pl = en.replace("-en/", "-pl/")
        self.assertEqual(markdown(en, "en"), markdown(pl, "pl"))
        with self.assertRaises(ValueError):
            markdown(pl, "en")

    def test_wrong_edition_in_install_command(self):
        command = "codex plugin marketplace add Grzejszczyk/dev-flow-en --ref main"
        self.assertEqual(markdown(command, "en"), markdown(command.replace("-en", "-pl"), "pl"))
        with self.assertRaises(ValueError):
            markdown(command, "pl")

    def test_match_case_id_and_fixture_even_if_counts_match(self):
        case = dict(id="export", fixture="entries", expected=["ok"], forbidden=[], evidence=[])
        pack = dict(skill="aew-example", triggers={"positive": ["go"]}, cases=[case])
        original = catalog(pack)
        for field in ("fixture", "id"):
            changed = dict(pack, cases=[dict(case, **{field: "different"})])
            self.assertNotEqual(original, catalog(changed))

    def test_misdirected_installation(self):
        with self.assertRaises(ValueError):
            manifest({"extensions": {"com.openai": {"interface": {}}},
                      "repository": "https://github.com/Grzejszczyk/dev-flow-pl"}, "en")

    @patch("scripts.check_mirror.inventory")
    def test_missing_and_divergent_files(self, inventory):
        with TemporaryDirectory() as home:
            pl, en = Path(home) / "pl", Path(home) / "en"
            pl.mkdir()
            en.mkdir()
            inventory.side_effect = [{"LICENSE", "demo.py"}, {"demo.py"}]
            (pl / "demo.py").write_text("print(1)\n", encoding="utf-8")
            (en / "demo.py").write_text("print(2)\n", encoding="utf-8")
            self.assertEqual(["LICENSE: missing in EN", "demo.py: editions differ"], compare(pl, en))
