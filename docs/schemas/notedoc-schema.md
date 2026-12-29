

## Custom Note Schema
- each file is a NoteDoc, which is a collection of Notes
- NoteDocs are structured either as Time-oriented Notes or as an Outline Notes. 
- your primary job is to prepare new notes to be added to NoteDoc files

## NoteDocs
- NoteDoc filenames have 3 parts, each separated by a single '.'
  - First part: the NoteDoc's Entity Type
  - Second part: the NoteDoc's Entity Name
  - Third part: an abbreviation of the NoteDoc's Entity Aspect

- There are 7 NoteDoc Entity Aspects that are organized by datetime.  Here they are with their Entity Aspect abbreviations:
  - Work Journal: nwdoc
  - Design Journal: ndsdoc
  - Development Work Journal: ndvdoc
  - Meeting Journal: njdoc
  - Support Journal: nwsupp
  - Training Journal: ntrain
  - Learning Journal: nlearn

- There are 6 NoteDoc Entity Aspects that are organized as Outlines.Here they are with their Entity Aspect abbreviations:
  - Reference Outlines: nodoc
  - Extended Reference Outlines: noxdoc
  - Toolbox Outlines: ntlbox
  - Client Support Outlines: nosupp
  - Summarize / Visualize: nzdoc
  - Process Flows: nflows


## Notes
- Notes start with a formatted line, which depends on the NoteDoc type
  - Notes in time-oriented NoteDocs start with a line that only has a formatted Note date time
    - the first line is the formatted Note date time, which starts with demarcation character '<' and ends with demarcation character '>'
      - the Note date time inside the demarcation characters is in ISO standard (the 'T' is dropped), following this convention: "<YYYY.MM.DD hh:mm>" 
      - here is an example: "<2026.04.26 19:58"

    - the next line is the Note title
      - For Meeting Journal NoteDocs the title is always: "Meeting: < the meeting title >"

    - the remaining lines are the Note body

  - Notes in outline NoteDocs start with a line that only has text indicating the level the Note has in the outline
      - here is an example: "<Note 1>"
    - the next line is the Note title
    - the remaining lines are the Note body


## Metatext Blocks
- A Metatext Block provides context around a segment of regular text
- Metatext Blocks are embedded within Note body text
- Metatext Blocks have 6 Metatext types
- Each Metatext Block starts with its Metatext type token
- This is the list of Metatext types, with their Metatext type starting tokens:
  - Text Tag, which always starts with token "TextTag:"
  - Data Tag, which always starts with token "DataTag:"
  - Text Link, which always starts with token "TextLink:"
  - Data Link, which always starts with token "DataLink:"
  - Video Link, which always starts with token "VideoLink:"
  - Image Link, which always starts with token "ImageLink:"

- All Metatext types have one of these two Metatext Block formats:
  - Single line format
  - Multi-line format
- All Metatext Block types have common demarcation characters that start and end the Metatext Block
- Single line Metatext Block format:
  - the start demarcation character is '{' 
  - the end demarcation character is '}'
  - Example single line Metatext Block:
{TextTag:KeyInfo:some key info details}

- Multi-line Metatext Block format:
  - the Metatext Block start demarcation character is '{' 
  - the end demarcation of the first line of Metatext Block format is ':'
  - the Metatext Block end demarcation characters are '}\', always on a separate line with no other text
  - Example multi-line Metatext Block:
{TextTag:KeyInfo:some key info details:
   some text
}\


## Meta Tags
- All Metatext types may have Meta Tags
- All Meta Tags have a name and a value
- There are two types of Meta Tags, based on how they are placed in the Metatext Block:
  - Freeform Meta Tags
  - Headline Meta Tags

- Freeform Meta Tags
  - All Metatext types may have Freeform Meta Tags
  - Freeform Meta Tags, when included, are always on the second line of the Metatext Block
  - The Freeform Meta Tag list starts demarcation character is '{', and the end demarcation character is '}'
  - The Freeform Meta Tags are separated by the demarcation '|'
  - Each Freeform Meta Tag has a Name and a Value, separated by the demarcation character '='
  - Example Metatext Block:
{TextTag:KeyInfo:some key info details:
{Date=2026.05.06 | URL=https://some-domain.com}
   some text
}\
    - Expected Freeform Meta Tags (Name=Value): Date=2026.05.06, URL=https://some-domain.com

- Headline Meta Tags
  - All Metatext types have at least one Headline Meta Tag, and may have more.  
  - Headline Meta Tags are derived from the Headline Meta Tag Text Segment part of the first line of the Metatext Block:
  the text segment following the Metatext type token
  - There are 3 Headline Meta Tags Formats: Simple, Patterned, and Linked
    - Metatext types Text Tag and Data Tag: have either a Simple or a Patterned Headline Meta Tag Format
    - Metatext types Text Link, Data Link, Video Link, and Image Link: have a Linked Headline Meta Tag Format

- Patterned Headline Meta Tag Format:
  - Headline Meta Tags are derived from a Pattern applied to the Headline Meta Tag Text Segment
  - Each Pattern defines the PLACEHOLDER values in the Headline Meta Tag Text Segment and how these map into Meta Tags
  - This is the list of currently support Patterns.  More can be added in the future:
    - Simple Status Pattern:
      - Pattern: Status:[THE_STATUS]
      - Headline Meta Tag mapping: Status: THE_STATUS
      - Example Metatext Block:
{TextTag:Status: status details:
   some text
}\
        - Expected Headline Meta Tags (Name=Value): Status=status details

    - Entity Status Pattern:
      - Pattern: Status:[STATUS_STATE] [ENTITY_TYPE]:[ENTITY_ID]:[ENTITY_TITLE]
      - Headline Meta Tag mapping: Status: STATUS_STATE, EntityType: ENTITY_TYPE, EntityId: ENTITY_ID, EntityTitle: ENTITY_TITLE
      - Example Metatext Block:
{TextTag:Status:Completed Story:US335216: Migrate OMS Stack metadata harvesting to new microservice:
{URL=https://some-domain.com}
  some text
}\
        - Expected Headline Meta Tags (Name=Value): Status=Completed, EntityType=Story, EntityId=US335216, EntityTitle=Migrate OMS Stack metadata harvesting to new microservice


    - Entity Status Update Pattern:
      - Pattern: Status:[ENTITY_TYPE] Update:[ENTITY_ID]:[ENTITY_TITLE]
      - Headline Meta Tag mapping: Status: Update, EntityType: ENTITY_TYPE, EntityId: ENTITY_ID, EntityTitle: ENTITY_TITLE
      - Example Metatext Block:
{TextTag:Status:Story Update:US335216: Migrate OMS Stack metadata harvesting to new microservice:
{URL=https://some-domain.com}
  some text
}\
        - Expected Headline Meta Tags (Name=Value): Status=Update, EntityType=Story, EntityId=US335216, EntityTitle=Migrate OMS Stack metadata harvesting to new microservice

- Simple Headline Meta Tag Format:
  - When the Headline Meta Tag Text Segment does not match a defined Pattern, it is processed as a Simple Headline Meta Tag
  - A single Headline Meta Tag is derived from the Headline Meta Tag Text Segment as follows:
    - The Headline Meta Tag name is derived from the part of the Headline Meta Tag Text Segment before the first demarcation character ':'
    - The Headline Meta Tag value is derived from the remainder of the Headline Meta Tag Text Segment, and may be zero length
  - Example Metatext Block:
{TextTag:Design Decision: the decision:
  some text
}\
        - Expected Headline Meta Tags (Name=Value): Design Decision=the decision

- Linked Headline Meta Tag Format:
  - In most cases: two Headline Meta Tags are derived from the Headline Meta Tag Text Segment as follows:
    - a Headline Meta Tag with name 'LinkType' and value derived from the part of the Headline Meta Tag Text Segment before the first demarcation character ':'
    - a Headline Meta Tag with name 'LinkValue' and value is derived from the remainder of the Headline Meta Tag Text Segment
    - Example:
{TextLink:Slack:#slack-channel:
  some text
}\
        - Expected Headline Meta Tags (Name=Value): LinkType=Slack, LinkValue=#slack-channel

  - Exception: in some cases, where the LinkType is Note, a date time is included, so that 3 Headline Meta Tags are derived from the Headline Meta Tag Text Segment. This is done as follows:
    - a Headline Meta Tag with name 'LinkType' and value derived from the part of the Headline Meta Tag Text Segment before the first demarcation character ':'
    - a Headling Meta Tag with name 'NoteDate', and value derived from the Headline Meta Tag Text Segment after the last demarcation character ':', which is a date time in ISO standard (the 'T' is dropped), following this convention: "YYYY.MM.DD hh:mm"
    - a Headline Meta Tag with name 'LinkValue' and value is derived from the remaining middle part of the Headline Meta Tag Text Segment
    - Example:
{TextLink:Note:App.apm-oms-service.nwdoc: 2026.05.07 09:00:
  some text
}\
        - Expected Headline Meta Tags (Name=Value): LinkType=Note, LinkValue=App.apm-oms-service.nwdoc, NoteDate=2026.05.07 09:00
