
"""
English-Dari Kindle Dictionary
Automated Regression Tests

Version: 0.1.0
"""

import csv
import sys
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from html import escape

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DATA = ROOT / "data"

sys.path.insert(0, str(SRC))

import generate_dictionary as generator
from validate_vocabulary import validate


class TestDictionary(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Load dictionary datasets."""

        with (DATA / "vocabulary.csv").open(
            encoding="utf-8-sig", newline=""
        ) as file:
            cls.vocabulary = list(csv.DictReader(file))

        with (DATA / "inflections.csv").open(
            encoding="utf-8-sig", newline=""
        ) as file:
            cls.inflections = list(csv.DictReader(file))

        cls.headwords = {
            row["headword"]: row
            for row in cls.vocabulary
        }

        cls.entry_ids = {
            row["entry_id"]: row
            for row in cls.vocabulary
        }

        cls.forms = {
            (row["word_form"], row["headword"])
            for row in cls.inflections
        }

    def test_01_vocabulary_exists(self):
        self.assertTrue(
            (DATA / "vocabulary.csv").is_file()
        )

    def test_02_inflections_exist(self):
        self.assertTrue(
            (DATA / "inflections.csv").is_file()
        )

    def test_03_vocabulary_count(self):
        self.assertGreaterEqual(
            len(self.headwords), 100
        )

    def test_04_inflection_count(self):
        self.assertGreaterEqual(
            len(self.inflections), 101
        )

    def test_05_unique_entry_ids(self):
        self.assertEqual(
            len(self.vocabulary),
            len(self.entry_ids)
        )

    def test_06_nonempty_headwords(self):
        for row in self.vocabulary:
            self.assertTrue(row["headword"].strip())

    def test_07_nonempty_dari(self):
        for row in self.vocabulary:
            self.assertTrue(row["dari"].strip())

    def test_08_valid_utf8(self):
        for path in DATA.glob("*.csv"):
            content = path.read_text(
                encoding="utf-8-sig"
            )
            self.assertNotIn("\ufffd", content)

    def test_09_afghan_dari_school(self):
        self.assertIn(
            "مکتب",
            self.headwords["school"]["dari"]
        )

    def test_10_afghan_dari_speak(self):
        self.assertIn(
            "گپ زدن",
            self.headwords["speak"]["dari"]
        )

    def test_11_persian_alternative(self):
        self.assertIn(
            "مدرسه",
            self.headwords["school"]["persian"]
        )

    def test_12_study_translation(self):
        self.assertIn(
            "درس خواندن",
            self.headwords["study"]["dari"]
        )

    def test_13_irregular_verbs(self):
        mappings = {
            "went": "go",
            "written": "write",
            "spoke": "speak",
            "bought": "buy",
            "understood": "understand"
        }

        for form, headword in mappings.items():
            with self.subTest(form=form):
                self.assertIn(
                    (form, headword), self.forms
                )

    def test_14_plural_nouns(self):
        mappings = {
            "children": "child",
            "books": "book",
            "schools": "school",
            "friends": "friend"
        }

        for form, headword in mappings.items():
            with self.subTest(form=form):
                self.assertIn(
                    (form, headword), self.forms
                )

    def test_15_verb_inflections(self):
        mappings = {
            "studying": "study",
            "studies": "study",
            "writing": "write",
            "irritated": "irritate"
        }

        for form, headword in mappings.items():
            with self.subTest(form=form):
                self.assertIn(
                    (form, headword), self.forms
                )

    def test_16_comparative_adjectives(self):
        self.assertIn(
            ("better", "good"), self.forms
        )

    def test_17_superlative_adjectives(self):
        self.assertIn(
            ("best", "good"), self.forms
        )

    def test_18_valid_inflection_references(self):
        for row in self.inflections:
            entry_id = row["entry_id"]

            self.assertIn(
                entry_id, self.entry_ids
            )

            self.assertEqual(
                row["headword"],
                self.entry_ids[entry_id]["headword"]
            )

    def test_19_vocabulary_validation(self):
        self.assertEqual(validate(), 0)

    def test_20_dictionary_generation(self):
        """Generate source files in an isolated directory."""

        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)

            html_file = output / "dictionary.html"
            opf_file = output / "dictionary.opf"

            with patch.multiple(
                generator,
                OUTPUT_DIR=output,
                HTML_FILE=html_file,
                OPF_FILE=opf_file
            ):
                self.assertEqual(generator.main(), 0)

            self.assertTrue(html_file.is_file())
            self.assertTrue(opf_file.is_file())

            html = html_file.read_text(
                encoding="utf-8"
            )

            opf = opf_file.read_text(
                encoding="utf-8"
            )

            # Kindle dictionary indexing
            self.assertIn("<idx:entry", html)
            self.assertIn("<idx:orth", html)
            self.assertIn("<idx:infl>", html)
            self.assertIn("<idx:iform", html)

            # Right-to-left rendering
            self.assertIn('dir="rtl"', html)

            # Dari translation
            self.assertIn("درس خواندن", html)

            # English dictionary metadata
            self.assertIn(
                "<DictionaryInLanguage>en"
                "</DictionaryInLanguage>",
                opf
            )

            # Dari/Persian language metadata
            self.assertIn(
                "<DictionaryOutLanguage>fa"
                "</DictionaryOutLanguage>",
                opf
            )

            # Default dictionary lookup index
            self.assertIn(
                "<DefaultLookupIndex>headword"
                "</DefaultLookupIndex>",
                opf
            )

            # Verify every vocabulary entry is indexed
            self.assertEqual(
                html.count("<idx:entry "),
                len(self.vocabulary)
            )

            # Verify every mapped inflection is generated
            for row in self.inflections:
                form = escape(row["word_form"].strip())
                self.assertIn(
                    f'<idx:iform value="{form}"',
                    html
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
