
"""
English-Dari Kindle Dictionary
Build Automation Script

Version: 0.1.0

Automates validation, regression testing,
source generation, and release checksums.

MOBI compilation currently requires
Amazon Kindle Previewer 4.
"""

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path


VERSION = "0.1.0"

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

SOURCE_DIR = DIST / "source"

MOBI_FILE = DIST / (
    f"english-dari-dictionary-v{VERSION}.mobi"
)

CHECKSUM_FILE = DIST / "SHA256SUMS.txt"


def print_section(title):
    """Print a formatted build section."""

    print("\n" + "=" * 60, flush=True)
    print(title, flush=True)
    print("=" * 60, flush=True)


def run_command(command):
    """Execute a command and stop on failure."""

    subprocess.run(
        command,
        cwd=ROOT,
        check=True
    )


def validate_vocabulary():
    """Validate vocabulary and inflection datasets."""

    print_section("STEP 1: VALIDATE VOCABULARY")

    run_command([
        sys.executable,
        str(SRC / "validate_vocabulary.py")
    ])


def run_tests():
    """Execute automated regression tests."""

    print_section("STEP 2: RUN REGRESSION TESTS")

    run_command([
        sys.executable,
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests",
        "-v"
    ])


def generate_source():
    """Generate Kindle dictionary source files."""

    print_section("STEP 3: GENERATE DICTIONARY SOURCE")

    run_command([
        sys.executable,
        str(SRC / "generate_dictionary.py")
    ])

    required_files = [
        SOURCE_DIR / "dictionary.html",
        SOURCE_DIR / "dictionary.opf"
    ]

    for path in required_files:
        if not path.is_file():
            raise FileNotFoundError(path)

        if path.stat().st_size == 0:
            raise ValueError(
                f"Generated file is empty: {path}"
            )

        print(f"Verified: {path.name}")


def calculate_checksum(path):
    """Calculate SHA-256 for a file."""

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for block in iter(
            lambda: file.read(65536),
            b""
        ):
            digest.update(block)

    return digest.hexdigest()


def prepare_release():
    """Verify the existing MOBI and generate checksum."""

    print_section("RELEASE ARTIFACT PREPARATION")

    if not MOBI_FILE.is_file():
        raise FileNotFoundError(
            f"MOBI file not found: {MOBI_FILE}"
        )

    if MOBI_FILE.stat().st_size == 0:
        raise ValueError("MOBI file is empty")

    checksum = calculate_checksum(MOBI_FILE)

    CHECKSUM_FILE.write_text(
        f"{checksum}  {MOBI_FILE.name}\n",
        encoding="ascii"
    )

    print(f"Dictionary version : {VERSION}")
    print(f"Filename           : {MOBI_FILE.name}")
    print(f"File size          : {MOBI_FILE.stat().st_size:,} bytes")
    print(f"SHA-256            : {checksum}")
    print(f"Checksum file      : {CHECKSUM_FILE}")

    print("\nRELEASE ARTIFACTS PREPARED")
    print(
        "Physical device testing is required "
        "before publishing."
    )


def build():
    """Execute the source build pipeline."""

    print_section(
        f"ENGLISH-DARI DICTIONARY BUILD v{VERSION}"
    )

    validate_vocabulary()
    run_tests()
    generate_source()

    print_section("SOURCE BUILD COMPLETED")

    print("Validation       : PASSED")
    print("Regression tests : PASSED")
    print("Source generation: PASSED")

    print("\nNext steps:")

    print(
        "1. Open dist/source/dictionary.opf "
        "in Kindle Previewer 4."
    )

    print("2. Export a new MOBI file.")
    print(f"3. Save it as dist/{MOBI_FILE.name}")
    print("4. Test the new MOBI on Kindle.")
    print(
        "5. Run python src/build_dictionary.py "
        "--release"
    )

    print(
        "\nExisting MOBI files were not modified."
    )


def main():
    """Command-line entry point."""

    parser = argparse.ArgumentParser(
        description=(
            "Build the English-Dari Kindle Dictionary"
        )
    )

    parser.add_argument(
        "--release",
        action="store_true",
        help=(
            "Generate release checksum for an "
            "existing compiled MOBI"
        )
    )

    args = parser.parse_args()

    if args.release:
        prepare_release()
    else:
        build()

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())

    except (
        subprocess.CalledProcessError,
        OSError,
        ValueError
    ) as error:

        print(f"\nBUILD FAILED: {error}")
        sys.exit(1)
