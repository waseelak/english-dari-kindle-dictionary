
"""Validate English-to-Dari dictionary vocabulary and inflections."""

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOCABULARY = ROOT / "data" / "vocabulary.csv"
INFLECTIONS = ROOT / "data" / "inflections.csv"

REQUIRED_COLUMNS = {
    "entry_id", "headword", "part_of_speech",
    "pronunciation", "dari", "persian",
    "definition_dari", "example_en", "example_dari",
    "source", "review_status"
}

VALID_PARTS_OF_SPEECH = {
    "noun", "verb", "adjective", "adverb",
    "pronoun", "preposition", "conjunction",
    "interjection", "determiner", "article",
    "numeral", "phrase"
}

VALID_REVIEW_STATUS = {
    "pending", "reviewed", "verified"
}

DARI_PATTERN = re.compile(
    r"[\u0620-\u063F\u0641-\u064A\u0671-\u06D3]"
)


def read_csv(path, required_columns):
    """Read and validate a UTF-8 CSV file."""

    with path.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        reader = csv.DictReader(file)

        missing = required_columns - set(
            reader.fieldnames or []
        )

        if missing:
            raise ValueError(
                f"{path.name}: Missing columns: {missing}"
            )

        return list(reader)


def validate():
    """Validate all dictionary records."""

    errors = []
    warnings = []

    vocabulary = read_csv(
        VOCABULARY, REQUIRED_COLUMNS
    )

    inflections = read_csv(
        INFLECTIONS,
        {"word_form", "entry_id", "headword"}
    )

    entries = {}
    seen_entries = set()
    seen_inflections = set()

    for row_number, row in enumerate(vocabulary, 2):

        prefix = f"Vocabulary row {row_number}"

        if None in row or any(
            value is None for value in row.values()
        ):
            errors.append(f"{prefix}: Malformed CSV row")
            continue

        entry_id = row["entry_id"].strip()
        headword = row["headword"].strip()
        pos = row["part_of_speech"].strip()
        dari = row["dari"].strip()
        source = row["source"].strip()
        status = row["review_status"].strip()

        if not re.fullmatch(r"E\d{6,}", entry_id):
            errors.append(f"{prefix}: Invalid entry ID")

        if entry_id in entries:
            errors.append(
                f"{prefix}: Duplicate ID {entry_id}"
            )

        if not headword:
            errors.append(f"{prefix}: Missing headword")

        if not dari:
            errors.append(f"{prefix}: Missing Dari meaning")

        elif not DARI_PATTERN.search(dari):
            errors.append(
                f"{prefix}: No Arabic-script letters found"
            )

        if "\ufffd" in dari:
            errors.append(
                f"{prefix}: Invalid replacement character"
            )

        if pos not in VALID_PARTS_OF_SPEECH:
            errors.append(
                f"{prefix}: Invalid part of speech: {pos}"
            )

        if not source:
            errors.append(f"{prefix}: Missing source")

        if status not in VALID_REVIEW_STATUS:
            errors.append(
                f"{prefix}: Invalid review status"
            )

        key = (headword.casefold(), pos, dari)

        if key in seen_entries:
            errors.append(
                f"{prefix}: Duplicate vocabulary entry"
            )

        seen_entries.add(key)
        entries[entry_id] = headword

    for row_number, row in enumerate(inflections, 2):

        prefix = f"Inflection row {row_number}"

        if None in row or any(
            value is None for value in row.values()
        ):
            errors.append(f"{prefix}: Malformed CSV row")
            continue

        word_form = row["word_form"].strip()
        entry_id = row["entry_id"].strip()
        headword = row["headword"].strip()

        if not word_form:
            errors.append(f"{prefix}: Missing word form")

        if entry_id not in entries:
            errors.append(
                f"{prefix}: Unknown entry ID {entry_id}"
            )

        elif entries[entry_id] != headword:
            errors.append(
                f"{prefix}: Headword does not match entry ID"
            )

        key = (word_form.casefold(), entry_id)

        if key in seen_inflections:
            errors.append(
                f"{prefix}: Duplicate inflection mapping"
            )

        seen_inflections.add(key)

    headwords = {
        row["headword"].strip().casefold()
        for row in vocabulary
        if row.get("headword")
    }

    pending = sum(
        row.get("review_status") == "pending"
        for row in vocabulary
    )

    if not vocabulary:
        errors.append("Vocabulary dataset is empty")

    if pending:
        warnings.append(
            f"{pending} entries require linguistic review"
        )

    print("=" * 55)
    print("ENGLISH-TO-DARI DICTIONARY VALIDATOR")
    print("=" * 55)
    print(f"Vocabulary entries : {len(vocabulary)}")
    print(f"Unique headwords   : {len(headwords)}")
    print(f"Inflection records : {len(inflections)}")
    print(f"Errors             : {len(errors)}")
    print(f"Warnings           : {len(warnings)}")
    print("=" * 55)

    for warning in warnings:
        print(f"WARNING: {warning}")

    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print("\nVALIDATION FAILED")
        return 1

    print("\nVALIDATION PASSED")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(validate())
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        print(f"VALIDATION FAILED: {error}")
        sys.exit(1)
