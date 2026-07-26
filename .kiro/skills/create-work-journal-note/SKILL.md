---
name: create-work-journal-note
description: Standard workflow for creating a Work Journal note to be added in the NoteDoc repository. Use when asked to create a meeting note
---

## Workflow Instructions
1. Check if there is an image in the system clipboard.  If found, capture this as the Slack channel name, to be used in a metatext block
2. Execute the create_work_journal_note.py tool which will:
   - Prompt the user for 2 inputs.  Provide defaults, and allow user to override any of them.
   - 2.1 note date and time, providing the as default the closest 15 minute time (00, 15, 30, 45), either before or after current system time.
   - 2.2 if the metatext block is a Text Link or a Data Link, providing Text Link as default.
   - Prompt user for a URL, to be used in a metatext block
   - Start the Work Journal note following schema in notes-schema with the date time
   - A metatext block following schema in notes-schema, with a multi-line format
   - 5.1. if a image was provided then derive the channel name and create the metatext block with Link title: "Slack:< the-slack-channel-name >", followed by a meta tag: "URL=< the URL provided >"
   - 5.2. if no image was provided, the create the metatext block with Link title: "URL: < the URL provided >".  Do not add a meta tag
   - Save the note into a new file, so any existing note are not lost.