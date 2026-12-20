
# Changelog

All notable changes to the English-Dari Kindle Dictionary
project will be documented in this file.

This project follows Semantic Versioning.

## [Unreleased]

### Planned

- Expand vocabulary to 5,000 English headwords.
- Improve Afghan Dari translation quality.
- Support multiple meanings per headword.
- Add English pronunciation using IPA.
- Improve dictionary popup formatting.
- Increase Dari translation font size.
- Automate dictionary compilation.
- Expand automated regression testing.

## [0.1.0] - 2026-12-20
- Python source build automation.
- 20 automated regression tests.
- Automated SHA-256 checksum generation.
- Release artifact preparation.
- Installation and development documentation.
- Device compatibility documentation.
- Functional acceptance test documentation.

### Added

- Initial English-to-Dari dictionary proof of concept.
- 100 unique English headwords.
- 101 English word inflection mappings.
- Afghan Dari translations.
- Iranian Persian alternatives where applicable.
- UTF-8 vocabulary and inflection datasets.
- Python vocabulary validation script.
- Python Kindle dictionary generator.
- Kindle-compatible dictionary HTML and OPF metadata.
- Right-to-left Dari text formatting.
- Native Kindle dictionary integration.
- Offline dictionary lookup.
- Support for irregular English verbs.
- Support for regular and irregular plural nouns.
- Support for comparative and superlative adjectives.
- MIT software license.

### Verified
- All 20 automated regression tests passed.
- Complete automated source build pipeline passed.
- Release checksum generation passed.
- Kindle Scribe (1st generation, 2024 release).
- Kindle firmware 5.20.3.0.1.
- Firmware build 4995940002.
- Python 3.13.12 and 3.15.3.
- Kindle Previewer 4 MOBI compilation.
- Successful installation through USB.
- Native press-and-hold dictionary lookup.
- Offline base-word lookup in Airplane Mode.
- Correct right-to-left Dari rendering.
- 14 successful positive lookup test cases.
- 1 successful unsupported-word test case.
- Zero vocabulary validation errors.

### Known Limitations

- Vocabulary is limited to 100 English headwords.
- Translations are AI-generated drafts pending
  linguistic review.
- Most headwords contain only one grammatical sense.
- Pronunciation and example sentences are not yet populated.
- Inflected words return their base dictionary entries.
- Dari font size and popup formatting need improvement.
- Compilation requires manual export through Kindle Previewer.
- Compatibility with other Kindle devices is unverified.
- Full vocabulary and inflection testing remains outstanding.

### Build Information

- Version: 0.1.0
- Source baseline commit: 31650ca
- Format: MOBI
- Compiled file size: 151,773 bytes
- Compiler: Kindle Previewer 4
- Jailbreak required: No, on the tested device.
