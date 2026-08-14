---
name: oral-history-docx-editor
description: Use when editing, merging, cleaning, or formatting oral history or interview Word documents, especially transcripts where Codex must preserve Q&A structure, speaker voice, original meaning, and real Word tracked changes with controlled revision authors.
---

# Oral History DOCX Editor

Use this skill for oral history or interview transcript work in Word: light editing, second-pass smoothing, merging edited fragments into a base manuscript, normalizing speaker labels, creating clean/readable versions, producing comparison/checklist files, or validating real Word tracked changes.

Always prefer faithful, reversible editing over beautiful rewriting.

## Core Principles

- Preserve truth before fluency: do not add facts, reorder events, change relationships, or make uncertain memories sound certain.
- Preserve voice: keep the interviewee's idioms, emotional tone, hesitation, uncertainty, subjective judgments, and meaningful repetition.
- Edit lightly: remove obvious filler, mechanical repetition, transcription noise, broken punctuation, and clear speech-recognition errors.
- Avoid academic/professional rewriting: do not convert oral statements into research summaries, institutional language, promotional copy, or evaluative prose.
- Preserve Q&A structure. Do not invent interviewer questions. Do not infer unknown speakers; mark them for checking.
- Treat proper nouns, dates, numbers, institutions, projects, dialectal expressions, and occupational terms conservatively. If uncertain, leave the source wording and add a check note or comment.
- Protect privacy: do not include real interview content, names, places, organizations, file paths, or identifying details in reusable scripts, examples, public repositories, or final explanations unless the user explicitly asks and has permission.

## Non-Negotiable: Tracked Changes

When the user requests revision traces, generate real Word tracked changes:

- Use `.docx` OOXML revision elements (`w:ins`, `w:del`) for insertions and deletions.
- Use `w:comment` for comments when needed, with the requested author.
- Preserve `word/settings.xml` `<w:trackRevisions/>`.
- Preserve existing revision authors unless the user explicitly asks to change them.
- Set every new revision/comment author exactly to the user's requested reviewer name. If none is supplied, ask before generating public-facing revision traces.
- Do not use color, highlighting, comments, strikethrough, or side-by-side text as a substitute for tracked changes.
- Do not accept existing revisions unless the user explicitly asks for a clean baseline.
- If an accepted copy is needed for comparison, use it only as a temporary analysis artifact and perform final edits against the original revision-bearing XML.
- After generation, validate revision counts, authors, comments, `trackRevisions`, and accepted-output text.

For fragile OOXML details, read `references/tracked-docx-practices.md`.

## Standard Workflow

1. Inspect the source `.docx`: paragraph count, tables, existing `w:ins`/`w:del`, `w:comment`, `trackRevisions`, revision authors, speaker labels, timestamps, colors/highlights, and rough text boundaries.
2. Back up the source before modifying.
3. Decide scope:
   - whole-document light editing;
   - second-pass smoothing on an already edited draft;
   - merge/replace a fragment into a base manuscript;
   - speaker/timestamp normalization only;
   - clean version, comparison table, checklist, or processing note.
4. If existing revisions matter, edit the original revision-bearing XML. Use an accepted copy only to locate visible text or compare final accepted text.
5. Make minimal, traceable changes:
   - deletions as `w:del`;
   - insertions/replacements as `w:ins`;
   - uncertain terms as comments or checklist entries;
   - formatting-only changes should preserve text and existing revision structure where possible.
6. Produce requested outputs.
7. Validate:
   - `.docx` zip integrity;
   - `w:ins`/`w:del`/`w:comment` counts;
   - author list, including exact new author;
   - no unwanted author names from the tool or machine;
   - accepting revisions yields the intended target text;
   - speaker labels and timestamps match the user's mapping;
   - visual render when available; if rendering fails, disclose the reason.

## Editing Scale

Allowed edits:

- Remove filler such as meaningless hesitation, accidental fragments, or repeated discourse markers.
- Remove mechanical repetition such as duplicated words or phrases caused by speech recognition.
- Fix obvious ASR errors and homophones when context is strong.
- Add punctuation, paragraph breaks, and light connectors for readability.
- Normalize speaker labels, timestamps, font, black/white text, and plain archive formatting.

Avoid:

- Rephrasing into polished literary, academic, legal, or institutional language.
- Removing meaningful hesitation, emotional repetition, self-correction, uncertainty, or contradiction.
- Changing uncertain language into certainty.
- Collapsing complex experience into a smooth narrative.
- Deleting details because they seem messy.
- Adding background information, interpretation, or analysis not spoken by the participant.

## Speaker Handling

Use the user's requested labels and mappings.

Generic pattern:

- `Speaker 1` / `说话人 1` -> user-provided interviewer or interviewee label.
- `Speaker 2` / `说话人 2` -> user-provided interviewer or interviewee label.
- Timestamps may be removed when the user requests a readable manuscript.
- Speaker names may be bolded when requested, but this should not replace tracked textual edits.

If speaker identity is unclear, do not guess. Leave a comment or add it to a checklist.

## Merge and Replace Tasks

When replacing part of a manuscript with an edited target version:

- Locate the boundary by visible accepted text, but perform final edits against the original `.docx` XML if existing revisions must remain.
- Avoid one giant delete plus one giant insert when the user wants "modify to target version." Prefer paragraph/character-level diffs so Word shows local edits.
- If the target version has a different paragraph structure, make accepted revisions match the target structure and verify paragraph-by-paragraph.
- Preserve unchanged sections exactly, including existing revision marks and authors.

## Public/Portfolio Preparation

When turning a client-specific workflow into a public skill or repository:

- Remove all real names, organizations, places, projects, dates, file paths, and private examples.
- Replace reviewer names with placeholders such as `REVIEWER_NAME`.
- Replace transcript snippets with generic examples.
- Do not publish generated scripts that embed real document text or paths.
- Run a privacy scan before committing.

## Required Checks Before Final

Report concise results:

- Output path or repository path.
- Whether real Word tracked changes are present when requested.
- Whether existing revision authors were preserved.
- Whether all new revision/comment authors match the requested reviewer name.
- Whether accepting revisions matches the intended clean target.
- Any unresolved items requiring human/audio review.
- Any inability to render visually due to environment issues.

Do not claim visual QA passed unless page images were actually rendered and inspected.
