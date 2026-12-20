
# Installation Guide

## English-Dari Dictionary for Kindle

This guide explains how to install the custom
English-to-Dari dictionary on an Amazon Kindle device.

## Requirements

- A compatible Amazon Kindle device
- A Windows or macOS computer
- A USB data cable
- The compiled English-Dari MOBI dictionary

No jailbreak is required on the verified device.

## Verified Compatibility

| Property | Value |
|---|---|
| Device | Kindle Scribe |
| Model | 1st generation, 2024 release |
| Firmware | 5.20.3.0.1 |
| Dictionary version | 0.1.0 |
| Format | MOBI |
| Offline lookup | Supported |

Other Kindle devices and firmware versions have
not yet been tested.

## Step 1: Download the Dictionary

Visit the GitHub Releases page:

https://github.com/waseelak/english-dari-kindle-dictionary/releases

Download:

- english-dari-dictionary-v0.1.0.mobi
- SHA256SUMS.txt

These files will be available once the release
has been published.

## Step 2: Verify the Download

On Windows, open PowerShell in the download folder
and run:

```powershell
Get-FileHash .\english-dari-dictionary-v0.1.0.mobi -Algorithm SHA256
```

Compare the resulting checksum with SHA256SUMS.txt.

## Step 3: Connect Your Kindle

1. Connect your Kindle using a USB data cable.
2. Open your computer's file manager.
3. Locate the Kindle device.
4. Open its internal storage.
5. Open the documents directory.
6. Locate the dictionaries directory.

The tested Kindle Scribe uses:

```text
Internal Storage/
└── documents/
    └── dictionaries/
```

## Step 4: Install the Dictionary

Copy the MOBI file into:

```text
documents/dictionaries/
```

Do not delete existing Amazon dictionaries.

Disconnect the Kindle after the transfer completes.

## Step 5: Select the Dictionary

On your Kindle:

1. Open Settings.
2. Open Language & Dictionaries.
3. Select Dictionaries.
4. Select English.
5. Select English-Dari Dictionary.

Menu names may vary depending on firmware.

## Step 6: Test Dictionary Lookup

Open an English-language book or compatible document.

Press and hold a supported English word.

Example:

**study**

درس خواندن، مطالعه کردن

The dictionary popup should display
English-Dari Dictionary as its source.

## Step 7: Test Offline Lookup

1. Enable Airplane Mode.
2. Open an English-language document.
3. Select the word study.
4. Verify that its Dari translation appears.

The dictionary does not require an internet
connection for supported word lookups.

## Troubleshooting

### Dictionary does not appear

- Confirm that the MOBI file was copied correctly.
- Check the dictionaries directory.
- Restart your Kindle.
- Check the dictionary selection settings.

### No definition found

Version 0.1.0 contains only 100 English headwords.

Words outside the current vocabulary may display
"No definition found."

### Dari text appears incorrectly

Report the issue on GitHub with:

- Kindle model
- Firmware version
- Dictionary version
- Selected English word
- Screenshot of the dictionary popup

Remove personal device identifiers before
sharing screenshots.

## Uninstallation

1. Connect your Kindle to your computer.
2. Open documents/dictionaries/.
3. Delete the custom English-Dari MOBI file.
4. Disconnect your Kindle.
5. Select another English dictionary if necessary.

## Support

Report issues at:

https://github.com/waseelak/english-dari-kindle-dictionary/issues
