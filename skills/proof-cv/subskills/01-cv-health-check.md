# 01 — CV / Résumé Health Check

## Purpose

Evaluate an existing résumé, CV or profile document before editing it. Identify content, structure, accessibility, privacy and machine-readability issues while preserving the user's original meaning.

## Inputs

- Original PDF, DOCX or text.
- Target opportunity if available.
- Target country, sector and application channel if relevant.
- Any explicit formatting requirements.

If no target is supplied, perform a general diagnostic and label target-specific observations as provisional.

## Procedure

### A. Preserve and inspect the source

1. Keep the original unchanged; work on a copy.
2. Extract text from the document and inspect visual pages where possible.
3. Compare extracted text with visible content. Record missing, duplicated, reordered or corrupted sections.
4. Identify whether the file is scanned, image-only, password-protected or otherwise inaccessible. Do not pretend to have inspected content that could not be read.
5. Check page count, headings, section order, date formats, link visibility and consistency.

### B. Structure and reading order

Review:
- one- or multi-column layout;
- tables, nested tables, text boxes and floating objects;
- headers and footers containing essential contact details;
- section headings and heading hierarchy;
- chronology and alignment of dates;
- bullet consistency and indentation;
- page breaks, orphaned headings and split entries;
- use of icons, charts, progress bars and decorative graphics;
- selectable text and logical reading order.

A two-column design is not automatically defective. The test is whether the target system and human reader can reliably interpret the content. If extraction is uncertain, recommend a simpler alternative and show the evidence.

### C. Content quality

Assess:
- relevance to the target;
- clarity of role, scope and contribution;
- action and outcome in experience bullets;
- unexplained acronyms;
- generic claims without examples;
- unsupported skills;
- repetition;
- unexplained gaps or overlapping dates;
- missing context for projects, research or career transitions;
- whether the first page prioritises the strongest relevant evidence.

### D. Privacy and context

Flag potentially unnecessary personal data, including full residential address, government identifiers, passport numbers, birth date, family details, health information, photographs and other sensitive details. Do not automatically delete information that the target process explicitly and legitimately requires. Explain the trade-off and ask the user before including or removing sensitive material.

### E. Target alignment

If a target is available, compare the document against essential criteria, preferred criteria, responsibilities and evidence. Separate:
- demonstrated match;
- partial or transferable match;
- missing evidence;
- actual eligibility uncertainty.

Do not confuse keyword presence with competence.

## Output

Provide:
1. Overall assessment: **Strong / Needs targeted revision / Significant issues**.
2. Findings table: location, issue, severity, why it matters, recommended fix.
3. Text-extraction observations, including examples of incorrect order if found.
4. Privacy flags.
5. Three to seven prioritised actions.
6. Items that require user confirmation.

Severity:
- **Critical:** missing or corrupted essential information, misleading claim, unreadable file, or clear violation of explicit instructions.
- **High:** likely to impair interpretation or target fit.
- **Medium:** reduces clarity or polish.
- **Low:** optional refinement.

## Guardrails

Do not claim that a particular ATS will reject a document unless there is direct evidence. Do not promise that a format is universally ATS-compatible. Never rewrite claims during diagnosis without marking the proposed change.
