# Tracked DOCX Practices

Use this reference when real Word tracked changes must be preserved or generated.

## Inspect Existing Revisions

Read `word/document.xml`, `word/settings.xml`, and `word/comments.xml` from the `.docx` zip.

Check:

- insertion count: `<w:ins(?:\s|>)`;
- deletion count: `<w:del(?:\s|>)`;
- comment count: `<w:comment(?:\s|>)`;
- authors: `w:author="..."`;
- track revisions setting: `<w:trackRevisions`.

Do not rely only on `python-docx` paragraph text. It often hides deleted text and can show odd fragments when revision marks exist.

## Preserve Existing Revisions

If the user says existing revision traces must remain:

- Do not rebuild the whole document from accepted text.
- Do not run accept/reject on the deliverable.
- Use an accepted copy only as a temporary analysis file to compute visible text or verify output.
- Make final edits directly in the original revision-bearing XML.
- Copy unchanged XML elements unchanged.

Risky pattern to avoid:

1. Accept all old revisions.
2. Generate a new DOCX.
3. Add only new revisions.

This destroys earlier reviewer history even if the final visible text looks right.

## Generate Insertions and Deletions

Use the exact reviewer name requested by the user. In reusable examples, use `REVIEWER_NAME`.

Insertion:

```xml
<w:ins w:id="60001" w:author="REVIEWER_NAME" w:date="2026-01-01T00:00:00Z">
  <w:r><w:t>new text</w:t></w:r>
</w:ins>
```

Deletion:

```xml
<w:del w:id="60002" w:author="REVIEWER_NAME" w:date="2026-01-01T00:00:00Z">
  <w:r><w:delText>old text</w:delText></w:r>
</w:del>
```

Use fresh `w:id` values higher than existing IDs.

## Diff Strategy

For text editing:

- Use `difflib.SequenceMatcher` or equivalent character/paragraph diffing.
- Keep equal text as normal runs where possible.
- Put deleted source text in `w:del`.
- Put inserted target text in `w:ins`.
- For target paragraph structure, build one output paragraph per target paragraph and verify accepted text.

Validation:

- Temporarily accept revisions on a copy.
- Compare accepted text with the intended target.
- For merge tasks, compare paragraph-by-paragraph from the replacement boundary.

## Comments

Use comments for uncertain terms when the user asks for review notes:

- Add comments at the uncertain location when possible.
- Set comment `w:author` and initials to the requested reviewer name or initials.
- Do not use comments as a replacement for deletion/insertion revisions.
- If adding comments is technically risky, create a separate checklist and state the limitation.

## Speaker Normalization with Existing Revisions

For a pattern like:

```text
Speaker 1 00:01
utterance...
```

If preserving previous revisions:

1. Find marker paragraphs by accepted visible text.
2. Replace the marker paragraph's visible text with a `w:del` revision.
3. Insert the correct bold speaker label at the start of the next non-empty utterance paragraph.
4. Do not alter unrelated revision elements in the utterance paragraph.

For existing generic labels:

- Replace `Interviewer:` / `访谈者：` with the requested interviewer label.
- Replace `Interviewee:` / `受访者：` with the requested interviewee label.
- Represent the old label as `w:del` and the new label as `w:ins`.

## Bold Names

When the user asks for speaker names to be bold:

- Split runs containing the speaker name.
- Add `w:b` and `w:bCs` to the run properties for the name part only.
- Avoid touching deleted text unless explicitly requested.

## Common Failure Modes

- Old revisions lost: caused by rebuilding from accepted text.
- Author changed to tool name or machine user: caused by hardcoded defaults. Always set author explicitly.
- Accepted text correct but paragraph structure wrong: caused by character diff across a whole tail. Use target-paragraph segmented diffs.
- Visible text extraction weird: inspect OOXML when precision matters.
- Renderer unavailable: disclose this; do not claim visual QA passed.
