# Work Journal Note Creator

This tool creates new Work Journal notes following the NoteDoc schema for the notedoc-agent project.

## Features

- Creates new Work Journal notes (.nwdoc files) with proper formatting
- Automatically rounds time to nearest 15-minute interval
- Supports Slack channel detection from clipboard (simplified)
- Allows user to specify metatext type and URL
- Follows the NoteDoc schema exactly

## Usage

```bash
cd /Users/robertwood/Projects.ThoughtPal/notedoc-agent/tools
python create_work_journal_note.py
```

## Requirements

- Python 3.x
- pyperclip (optional, for clipboard detection)

To install pyperclip:
```bash
pip install pyperclip
```

## Workflow

1. The tool will detect if there's Slack content in the clipboard (simplified detection)
2. It prompts for:
   - Note date/time (defaults to rounded current time)
   - Metatext type (TextLink, DataLink, or ImageLink)
   - URL for the metatext block
3. Creates a properly formatted Work Journal note file with the .nwdoc extension

## Note Format

The created note follows the NoteDoc schema:

```
<2026.04.26 19:58>
Work: Journal Entry
{TextLink:Slack:#channel-name:
{URL=https://example.com}
   Work journal entry content here
}
```

The tool will create a file with the timestamp in the filename (e.g., `2026-04-26_19:58.nwdoc`).