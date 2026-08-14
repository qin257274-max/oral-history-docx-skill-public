# Oral History DOCX Editor Skill

A Codex skill for faithfully editing oral history and interview transcripts in Microsoft Word `.docx` files while preserving real tracked changes.

This skill is designed for Chinese-language and multilingual interview manuscripts where the editorial priority is:

- preserve the interviewee's voice;
- keep question-and-answer structure;
- avoid academic or promotional rewriting;
- make all edits reviewable through Word Track Changes;
- preserve existing revision history and set new revision authors deliberately.

## What This Skill Helps With

- Light cleanup of speech-to-text transcripts.
- Second-pass smoothing of already edited oral history drafts.
- Merging edited fragments back into a base Word manuscript.
- Normalizing speaker labels and removing timestamps.
- Producing revision-bearing `.docx` files, clean versions, comparison tables, and checklists.
- Validating `w:ins`, `w:del`, `w:comment`, revision authors, and `trackRevisions` in OOXML.

## Privacy Note

This repository contains no real interview manuscript, personal name, organization name, place name, project name, or private case material. All examples use generic placeholders.

## Install

Copy the `oral-history-docx-editor/` folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R oral-history-docx-editor ~/.codex/skills/
```

Restart Codex or start a new thread so the skill can be discovered.

## Example Prompt

```text
Please lightly edit this oral history transcript in the attached Word document.
Keep the Q&A structure, preserve the interviewee's voice, and output a .docx
with real Word tracked changes. Set all new revision and comment authors to
the reviewer name I provide. Do not accept existing revisions.
```

## License

MIT
