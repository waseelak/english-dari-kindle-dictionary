
# Development Guide

## Overview

The English-Dari Kindle Dictionary is developed using Python
and maintained through GitHub source control.

The project separates vocabulary data, dictionary generation,
validation, documentation, and testing to support future growth
to more than 150,000 English headwords.

## Development Environment

### Required Software

- Git
- Python 3.13 or later
- Amazon Kindle Previewer 4

### Recommended Software

- Visual Studio Code
- Python extension for Visual Studio Code
- Rainbow CSV extension for Visual Studio Code

### Tested Python Versions

- Python 3.13.12
- Python 3.15.3

No third-party Python packages are currently required.

## Repository Structure

| Directory | Purpose |
|---|---|
| data/ | Vocabulary and inflection datasets |
| src/ | Python source code |
| docs/ | Project documentation |
| tests/ | Automated and manual testing |
| dist/ | Generated dictionary files |

The dist directory is generated locally and excluded
from Git source control.

## Windows Development Setup

Clone the repository:

```powershell
git clone https://github.com/waseelak/english-dari-kindle-dictionary.git
cd english-dari-kindle-dictionary
```

Create and activate the virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Vocabulary Data

The primary vocabulary dataset is:

data/vocabulary.csv

All vocabulary files must use UTF-8 encoding.

### Vocabulary Schema

| Field | Description |
|---|---|
| entry_id | Unique dictionary entry identifier |
| headword | English dictionary word |
| part_of_speech | Grammatical classification |
| pronunciation | English IPA pronunciation |
| dari | Primary Afghan Dari meaning |
| persian | Optional Iranian Persian alternative |
| definition_dari | Detailed Dari definition |
| example_en | English example sentence |
| example_dari | Dari example translation |
| source | Translation provenance |
| review_status | Linguistic review status |

### Translation Standards

- Prioritize natural Afghan Dari terminology.
- Include Iranian Persian alternatives where useful.
- Avoid unnecessarily literal translations.
- Preserve UTF-8 character encoding.
- Record the source of each translation.
- Mark unreviewed translations as pending.
- Verify third-party vocabulary licenses before use.

### Review Status

- pending: Translation requires linguistic review.
- reviewed: Translation has received linguistic review.
- verified: Translation has completed the project's
  verification process.

## Word Inflections

Inflection mappings are stored in:

data/inflections.csv

| Field | Description |
|---|---|
| word_form | Inflected English word |
| entry_id | Associated dictionary entry ID |
| headword | Base English dictionary word |

Example:

```csv
word_form,entry_id,headword
went,E000044,go
children,E000022,child
written,E000100,write
```

## Validate the Vocabulary

```powershell
python .\src\validate_vocabulary.py
```

Resolve all validation errors before generating
a dictionary.

Linguistic review warnings are expected for
unreviewed translations.

## Generate Dictionary Source Files

```powershell
python .\src\generate_dictionary.py
```

Generated output:

- dist/source/dictionary.html
- dist/source/dictionary.opf

The generator uses Kindle dictionary indexing elements:

- idx:entry
- idx:orth
- idx:infl
- idx:iform

## Dictionary Compilation

Version 0.1.0 uses manual MOBI compilation.

1. Open Kindle Previewer 4.
2. Open dist/source/dictionary.opf.
3. Allow conversion to complete.
4. Review conversion errors and warnings.
5. Export the dictionary as a MOBI file.
6. Save the compiled file in dist/.

Automated MOBI compilation is planned for
a future development milestone.

## Physical Device Testing

Transfer the compiled dictionary to:

documents/dictionaries/

Test the following functionality:

- Exact headword lookup
- Irregular verb lookup
- Regular and irregular plurals
- Verb inflections
- Comparative and superlative adjectives
- Afghan Dari and Persian alternatives
- Right-to-left text rendering
- Offline dictionary lookup
- Unsupported vocabulary handling

See tests/acceptance_results.md for recorded results.

## Release Process

1. Validate all vocabulary records.
2. Generate dictionary source files.
3. Compile the MOBI dictionary.
4. Perform regression testing.
5. Perform physical Kindle testing.
6. Update project documentation.
7. Update CHANGELOG.md.
8. Generate a SHA-256 checksum.
9. Commit and push source changes.
10. Create a GitHub release.
11. Upload the MOBI and checksum files.

## Versioning

The project follows Semantic Versioning:

MAJOR.MINOR.PATCH

Development roadmap:

- v0.1.0: 100 headwords
- v0.2.0: 5,000 headwords
- v0.5.0: 25,000 headwords
- v1.0.0: 150,000+ headwords

## Contributing

Contributors are encouraged to submit pull requests
for translation corrections, vocabulary expansion,
Python improvements, documentation, and device testing.

Do not commit virtual environments, generated build
files, credentials, or private device identifiers.
