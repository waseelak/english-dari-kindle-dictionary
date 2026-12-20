
# Functional Acceptance Test Results

## Release Information

| Property | Value |
|---|---|
| Dictionary version | 0.1.0 |
| Test completion date | December 20, 2026 |
| Tester | Waseel Akbari |
| Source baseline commit | 31650ca |
| Device | Kindle Scribe |
| Model | 1st generation, 2024 release |
| Firmware | 5.20.3.0.1 |
| Firmware build | 4995940002 |
| Compiler | Kindle Previewer 4 |
| Dictionary format | MOBI |
| File size | 151,773 bytes |
| English headwords | 100 |
| Inflection mappings | 101 |

## Test Objective

Verify that a custom English-to-Dari dictionary
supports native Kindle dictionary lookup, Dari
text rendering, and English word inflections
without requiring a jailbreak.

## Test Environment

The dictionary was compiled using Kindle Previewer 4
and transferred directly to the Kindle Scribe
through USB.

A dedicated functional test document was used
to perform repeatable dictionary lookups.

## Functional Test Cases

| ID | Selected Word | Expected Headword | Actual Headword | Result |
|---|---|---|---|---|
| TC001 | study | study | study | PASS |
| TC002 | went | go | go | PASS |
| TC003 | written | write | write | PASS |
| TC004 | spoke | speak | speak | PASS |
| TC005 | bought | buy | buy | PASS |
| TC006 | understood | understand | understand | PASS |
| TC007 | books | book | book | PASS |
| TC008 | children | child | child | PASS |
| TC009 | studying | study | study | PASS |
| TC010 | studies | study | study | PASS |
| TC011 | writing | write | write | PASS |
| TC012 | irritated | irritate | irritate | PASS |
| TC013 | better | good | good | PASS |
| TC014 | best | good | good | PASS |
| TC015 | Architecture | No definition | No definition found | PASS |

## Test Summary

| Metric | Result |
|---|---:|
| Positive lookup tests | 14 |
| Negative lookup tests | 1 |
| Total photographed test cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Sample test success rate | 100% |

## Additional Verified Functionality

| Requirement | Result |
|---|---|
| Native Kindle dictionary recognition | PASS |
| Custom dictionary name displayed | PASS |
| UTF-8 Dari rendering | PASS |
| Right-to-left text direction | PASS |
| Connected Dari characters | PASS |
| Afghan Dari vocabulary | PASS |
| Iranian Persian alternatives | PASS |
| Grammatical classification | PASS |
| Offline base-word lookup | PASS |
| Installation without jailbreak | PASS |

## Offline Testing

Airplane Mode was enabled on the Kindle Scribe.

The word "study" was selected and successfully
returned its Dari translation:

درس خواندن، مطالعه کردن

This confirms offline dictionary lookup for the
tested headword.

The network state of every individual inflection
test was not independently documented.

## Negative Testing

The word "Architecture" is intentionally absent
from the version 0.1.0 vocabulary.

Kindle displayed:

No definition found

No incorrect dictionary entry was returned.

## Known Limitations

- Testing covers selected representative words,
  not every vocabulary entry.
- All 100 translations require linguistic review.
- Not all 101 inflection mappings were tested.
- Other Kindle devices remain unverified.
- Inflected words return their base definitions.
- Multiple grammatical senses are limited.
- Dictionary popup formatting requires improvement.
- MOBI compilation is currently manual.

## Conclusion

Version 0.1.0 successfully demonstrates native
English-to-Dari dictionary functionality on the
tested Kindle Scribe device.

The proof of concept satisfies the core technical
objectives and establishes a working foundation
for future vocabulary expansion.
