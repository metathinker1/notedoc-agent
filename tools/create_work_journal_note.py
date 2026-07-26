#!/usr/bin/env python3
"""
Create a work journal note following the NoteDoc schema.
This script creates a new Work Journal note (.nwdoc file) with the required formatting.
"""

import os
import sys
import datetime
import re
from pathlib import Path

def get_current_time_rounded():
    """Get current time rounded to nearest 15-minute interval."""
    now = datetime.datetime.now()
    minutes = (now.minute // 15) * 15
    rounded_time = now.replace(minute=minutes, second=0, microsecond=0)
    return rounded_time

def get_user_input():
    """Get required inputs from user."""
    # Get rounded time
    default_time = get_current_time_rounded()
    print(f"Current time (rounded to nearest 15 minutes): {default_time.strftime('%Y.%m.%d %H:%M')}")
    
    time_input = input(f"Enter note date/time (YYYY.MM.DD HH:MM) or press Enter for default: ")
    if time_input.strip():
        try:
            note_time = datetime.datetime.strptime(time_input, '%Y.%m.%d %H:%M')
        except ValueError:
            print("Invalid format. Using default time.")
            note_time = default_time
    else:
        note_time = default_time
    
    # Get metatext type
    print("Metatext block types:")
    print("1. Text Link")
    print("2. Data Link")
    print("3. Image Link")
    
    type_input = input("Choose metatext type (1-3) or press Enter for default (Text Link): ")
    metatext_type = "TextLink"
    if type_input == "2":
        metatext_type = "DataLink"
    elif type_input == "3":
        metatext_type = "ImageLink"
    
    # Get URL
    url_input = input("Enter URL for metatext block: ")
    
    return note_time, metatext_type, url_input

def create_work_journal_note(note_time, metatext_type, url, slack_channel=None):
    """Create a new work journal note file."""
    
    # Format the date/time for the note
    formatted_time = note_time.strftime('%Y.%m.%d %H:%M')
    
    # Create the note content
    note_content = f"<{formatted_time}>\n"
    
    # For work journal notes, the title is "Work: <description>"
    note_content += "Work: Journal Entry\n"
    
    # Add metatext block
    if slack_channel:
        # If there's a Slack channel from clipboard, create a TextLink with channel name
        note_content += f"{{TextLink:Slack:{slack_channel}:\n"
        if url:
            note_content += f"{{URL={url}}}\n"
        note_content += "   Work journal entry content here\n"
        note_content += "}\n"
    else:
        # No Slack channel from clipboard, just use URL in metatext block
        note_content += f"{{TextLink:URL: {url}:\n"
        note_content += "   Work journal entry content here\n"
        note_content += "}\n"
    
    # Create filename based on date
    filename = f"{formatted_time.replace('.', '-').replace(' ', '_')}.nwdoc"
    
    return note_content, filename

def main():
    """Main function to create work journal note."""
    print("=== Work Journal Note Creator ===")
    
    # Check for potential Slack content in clipboard (simplified approach)
    slack_channel = None
    try:
        # Try to get text from clipboard (this is the best we can do without image detection)
        import pyperclip
        clipboard_content = pyperclip.paste()
        
        if clipboard_content:
            print("Checking clipboard content...")
            # If clipboard contains what appears to be a Slack channel reference
            if 'slack' in clipboard_content.lower() or '#' in clipboard_content:
                # Extract channel name (simplified)
                match = re.search(r'#([a-zA-Z0-9_-]+)', clipboard_content)
                if match:
                    slack_channel = match.group(1)
                    print(f"Found Slack channel in clipboard: #{slack_channel}")
    except Exception as e:
        print(f"Could not check clipboard (pyperclip not available or error): {e}")
        slack_channel = None
    
    # Get user inputs
    note_time, metatext_type, url = get_user_input()
    
    # Create the note
    note_content, filename = create_work_journal_note(note_time, metatext_type, url, slack_channel)
    
    # Save the note
    try:
        with open(filename, 'w') as f:
            f.write(note_content)
        print(f"Work journal note created successfully: {filename}")
        print("Note content:")
        print(note_content)
    except Exception as e:
        print(f"Error creating note: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()