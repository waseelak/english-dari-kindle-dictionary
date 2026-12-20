
# English-Dari Dictionary for Kindle

**فرهنگ لغت انگلیسی به دری برای کیندل**

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/Python-3.13%2B-blue)
![Kindle](https://img.shields.io/badge/Kindle-Scribe-orange)
![Status](https://img.shields.io/badge/status-Proof%20of%20Concept-success)
![Offline](https://img.shields.io/badge/Offline-Supported-success)

## Overview

An open-source English-to-Dari dictionary for Amazon Kindle
devices, prioritizing Afghan Dari vocabulary and providing
native offline dictionary lookup.

The project aims to make English-language books more accessible
to Dari-speaking readers by allowing them to select English
words and immediately view their Dari meanings through the
native Kindle dictionary interface.

No jailbreak or internet connection is required for dictionary
lookup on the tested device.

## Features

- Native Kindle dictionary integration
- English-to-Dari word lookup
- Afghan Dari vocabulary as the primary translation
- Iranian Persian alternatives where useful
- Offline dictionary lookup
- Right-to-left Dari text rendering
- Support for irregular English verbs
- Support for regular and irregular plural nouns
- Support for English word inflections
- Support for comparative and superlative adjectives
- UTF-8 vocabulary datasets
- Python-based dictionary generation
- No jailbreak required on the tested device

## Current Version

Version 0.1.0 is the initial technical proof of concept.

| Metric | Value |
|---|---:|
| English headwords | 100 |
| Inflection mappings | 101 |
| Physical device lookup tests passed | 15 of 15 |
| Data validation errors | 0 |
| Compiled MOBI size | 151,773 bytes |

## Example Lookups

| English | Afghan Dari |
|---|---|
| study | درس خواندن، مطالعه کردن |
| school | مکتب |
| child | طفل، کودک |
| speak | گپ زدن، صحبت کردن |
| understand | فهمیدن، درک کردن |
| resilient | مقاوم، استوار، تاب‌آور |
| write | نوشتن |

### Word Inflections

| Selected Word | Dictionary Headword |
|---|---|
| went | go |
| written | write |
| children | child |
| studying | study |
| studies | study |
| better | good |
| best | good |

## Verified Device Compatibility

| Property | Value |
|---|---|
| Device | Amazon Kindle Scribe |
| Model | 1st generation, 2024 release |
| Firmware | 5.20.3.0.1 |
| Firmware build | 4995940002 |
| Dictionary format | MOBI |
| Compiler | Kindle Previewer 4 |
| Offline lookup | Verified |
| Jailbreak required | No |

Compatibility with other Kindle devices and firmware
versions has not yet been verified.

## Installation

Once a compiled release is available:

1. Download the MOBI dictionary from GitHub Releases.
2. Connect your Kindle to your computer using USB.
3. Copy the MOBI file into:

   documents/dictionaries/

4. Disconnect your Kindle.
5. Open Settings.
6. Navigate to Language & Dictionaries.
7. Select Dictionaries, then English.
8. Select English-Dari Dictionary.
9. Open an English book and select a supported word.

See [Installation Guide](docs/installation.md)
for detailed instructions.

## Development

### Prerequisites

- Python 3.13 or later
- Git
- Kindle Previewer 4
- Visual Studio Code (recommended)

The vocabulary validator and dictionary generator
use Python's standard library.

Python 3.13 and 3.15 have been used successfully
during development.

### Clone the Repository

```powershell
git clone https://github.com/waseelak/english-dari-kindle-dictionary.git

cd english-dari-kindle-dictionary
```

### Create a Virtual Environment

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

### Validate the Vocabulary

```powershell
python .\src\validate_vocabulary.py
```

### Generate Dictionary Source Files

```powershell
python .\src\generate_dictionary.py
```

The generated files are located in:

```text
dist/source/dictionary.html
dist/source/dictionary.opf
```

### Compile the Dictionary

1. Open dictionary.opf in Kindle Previewer 4.
2. Allow the conversion to complete.
3. Export the dictionary as a MOBI file.
4. Transfer the MOBI file to a Kindle for testing.

## Build Automation

Run the complete source build pipeline:

```powershell
python .\src\build_dictionary.py
```

The build pipeline performs:

1. Vocabulary validation
2. Automated regression testing
3. Kindle dictionary source generation
4. Generated file verification

After compiling the MOBI using Kindle Previewer
and completing physical device testing, prepare
the release artifacts:

```powershell
python .\src\build_dictionary.py --release
```

This generates the SHA-256 checksum file.

MOBI compilation currently requires Kindle
Previewer 4 and remains a manual step.

## Quality Assurance

| Test Category | Passed | Failed |
|---|---:|---:|
| Automated regression tests | 20 | 0 |
| Physical Kindle lookup tests | 15 | 0 |
| Total | 35 | 0 |

Run automated regression tests:

```powershell
python -m unittest discover -s tests -v
```

See [Acceptance Test Results](tests/acceptance_results.md)
for physical device testing details.

These tests represent functional sample testing.
They do not establish complete linguistic accuracy
or exhaustive vocabulary coverage.

## Project Roadmap

| Version | Target Headwords | Status |
|---|---:|---|
| v0.1.0 | 100 | Proof of concept tested |
| v0.2.0 | 5,000 | Planned |
| v0.5.0 | 25,000 | Planned |
| v1.0.0 | 150,000+ | Planned |

## Translation Quality

The initial vocabulary contains AI-generated draft
translations.

All translations remain subject to linguistic review
by fluent Dari speakers.

The project prioritizes Afghan Dari terminology while
including Iranian Persian alternatives where useful.

Additional vocabulary sources must be reviewed for
licensing compatibility before inclusion.

## Contributing

Contributions are welcome, particularly in:

- Afghan Dari translation review
- Vocabulary expansion
- Translation corrections
- English word inflections
- Python development
- Kindle device compatibility testing
- Documentation

## License

The original project software is licensed under the
MIT License.

Third-party vocabulary datasets may be subject to
separate licensing requirements.

See [LICENSE](LICENSE) for details.

## Disclaimer

This is an independent open-source project.

It is not affiliated with, endorsed by, or sponsored
by Amazon.

Kindle is a trademark of Amazon.

## Author

**Waseel Akbari**

GitHub: https://github.com/waseelak

## Mission

Making English-language reading more accessible
to Dari-speaking communities through free,
open-source dictionary technology.

**دسترسی آسان‌تر به کتاب‌های انگلیسی برای دری‌زبانان**
