
"""
English-to-Dari Kindle Dictionary Generator
Version: 0.1.0

Generates indexed dictionary HTML and OPF metadata
from UTF-8 vocabulary and inflection CSV files.
"""

import csv
import sys
from collections import defaultdict
from html import escape
from pathlib import Path

from validate_vocabulary import validate


VERSION = "0.1.0"
ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "dist" / "source"

VOCABULARY_FILE = DATA_DIR / "vocabulary.csv"
INFLECTIONS_FILE = DATA_DIR / "inflections.csv"

HTML_FILE = OUTPUT_DIR / "dictionary.html"
OPF_FILE = OUTPUT_DIR / "dictionary.opf"

DICTIONARY_TITLE = "English-Dari Dictionary"
AUTHOR = "Waseel Akbari"


def load_csv(path):
    """Load a UTF-8 CSV file."""

    with path.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))


def load_inflections():
    """Group inflections by dictionary entry ID."""

    mapping = defaultdict(set)

    for row in load_csv(INFLECTIONS_FILE):
        entry_id = row["entry_id"].strip()
        word_form = row["word_form"].strip()

        if word_form:
            mapping[entry_id].add(word_form)

    return mapping


def rtl_paragraph(text):
    """Format Dari or Persian text for RTL display."""

    return (
        '<p dir="rtl" lang="fa" '
        'style="direction:rtl;text-align:right;">'
        f'{escape(text)}</p>'
    )


def generate_entry(row, inflections):
    """Generate an indexed Kindle dictionary entry."""

    entry_id = escape(row["entry_id"].strip())
    headword = escape(row["headword"].strip())
    pos = escape(row["part_of_speech"].strip())

    pronunciation = escape(
        row["pronunciation"].strip()
    )

    dari = row["dari"].strip()
    persian = row["persian"].strip()
    definition = row["definition_dari"].strip()

    example_en = row["example_en"].strip()
    example_dari = row["example_dari"].strip()

    parts = [
        '<idx:entry name="headword" '
        'scriptable="yes" spell="yes">',
        '<idx:short>',
        f'<a id="{entry_id}"></a>',
        f'<idx:orth value="{headword}">',
        f'<b>{headword}</b>'
    ]

    forms = sorted(
        inflections.get(row["entry_id"], set()),
        key=str.casefold
    )

    if forms:
        parts.append("<idx:infl>")

        for form in forms:
            parts.append(
                f'<idx:iform value="{escape(form)}" />'
            )

        parts.append("</idx:infl>")

    parts.append("</idx:orth>")

    if pronunciation:
        parts.append(f"<p>{pronunciation}</p>")

    parts.append(f"<p><i>{pos}</i></p>")

    parts.append(rtl_paragraph(dari))

    if persian and persian != dari:
        parts.append("<p><i>Persian:</i></p>")
        parts.append(rtl_paragraph(persian))

    if definition:
        parts.append(rtl_paragraph(definition))

    if example_en:
        parts.append(f"<p>{escape(example_en)}</p>")

    if example_dari:
        parts.append(rtl_paragraph(example_dari))

    parts.extend([
        "</idx:short>",
        "</idx:entry>",
        "<hr />"
    ])

    return "\n".join(parts)


def generate_html(vocabulary, inflections):
    """Generate dictionary HTML."""

    vocabulary = sorted(
        vocabulary,
        key=lambda row: (
            row["headword"].casefold(),
            row["entry_id"]
        )
    )

    header = """<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:idx="https://kindlegen.s3.amazonaws.com/AmazonKindlePublishingGuidelines.pdf"
      xmlns:mbp="https://kindlegen.s3.amazonaws.com/AmazonKindlePublishingGuidelines.pdf">
<head>
    <meta http-equiv="Content-Type"
          content="text/html; charset=utf-8" />
    <title>English-Dari Dictionary</title>
</head>
<body>
<mbp:frameset>
"""

    footer = """
</mbp:frameset>
</body>
</html>
"""

    with HTML_FILE.open(
        "w", encoding="utf-8", newline="\n"
    ) as file:

        file.write(header)

        for row in vocabulary:
            file.write(generate_entry(row, inflections))
            file.write("\n")

        file.write(footer)


def generate_opf():
    """Generate Kindle dictionary package metadata."""

    content = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf"
         unique-identifier="DictionaryID"
         version="2.0">

    <metadata>
        <dc-metadata
            xmlns:dc="http://purl.org/dc/elements/1.1/">

            <dc:title>{escape(DICTIONARY_TITLE)}</dc:title>
            <dc:creator>{escape(AUTHOR)}</dc:creator>
            <dc:language>en</dc:language>
            <dc:identifier id="DictionaryID">
                english-dari-kindle-dictionary-{VERSION}
            </dc:identifier>
            <dc:description>
                English-to-Dari dictionary prioritizing
                Afghan Dari vocabulary.
            </dc:description>
            <dc:rights>MIT License</dc:rights>

        </dc-metadata>

        <x-metadata>
            <DictionaryInLanguage>en</DictionaryInLanguage>
            <DictionaryOutLanguage>fa</DictionaryOutLanguage>
            <DefaultLookupIndex>headword</DefaultLookupIndex>
        </x-metadata>

    </metadata>

    <manifest>
        <item id="dictionary"
              href="dictionary.html"
              media-type="application/xhtml+xml" />
    </manifest>

    <spine>
        <itemref idref="dictionary" />
    </spine>

</package>
"""

    OPF_FILE.write_text(
        content, encoding="utf-8"
    )


def main():
    """Validate data and generate dictionary source files."""

    print("Running vocabulary validation...\n")

    if validate() != 0:
        print("\nGeneration aborted.")
        return 1

    OUTPUT_DIR.mkdir(
        parents=True, exist_ok=True
    )

    vocabulary = load_csv(VOCABULARY_FILE)
    inflections = load_inflections()

    generate_html(vocabulary, inflections)
    generate_opf()

    print("\n" + "=" * 55)
    print("ENGLISH-TO-DARI DICTIONARY GENERATOR")
    print("=" * 55)
    print(f"Version      : {VERSION}")
    print(f"Entries      : {len(vocabulary)}")
    print(
        f"Inflections  : "
        f"{sum(len(v) for v in inflections.values())}"
    )
    print(f"HTML file    : {HTML_FILE}")
    print(f"OPF file     : {OPF_FILE}")
    print(f"HTML size    : {HTML_FILE.stat().st_size:,} bytes")
    print("=" * 55)
    print("GENERATION COMPLETED SUCCESSFULLY")

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        print(f"GENERATION FAILED: {error}")
        sys.exit(1)
