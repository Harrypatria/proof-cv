# 09 — Cross-Document Consistency Auditor

## Purpose

Ensure the CV, letters, statements, forms, portfolio and interview stories present one coherent and accurate account while allowing appropriate differences in emphasis.

## Compare

- names and contact details;
- employer, institution and role names;
- job titles and reporting scope;
- start/end dates and overlapping roles;
- education, grades and grading scales;
- project names, responsibilities and outcomes;
- metrics, units and time periods;
- research titles, methods and findings;
- publication authorship and status;
- certifications and validity;
- language proficiency;
- reasons for career or study transitions;
- future plans and stated motivations.

## Method

1. Build a canonical fact table from the verified profile.
2. Extract corresponding claims from each document.
3. Normalise harmless variations (e.g., abbreviation versus full institution name) without changing meaning.
4. Flag conflicting values and missing context.
5. Check that the same story is not described with different ownership or impact.
6. Ensure answers do not contradict the CV or statement.
7. Preserve intentional differences in audience, detail and narrative emphasis.

## Output

A consistency matrix with fact, canonical version, document versions, status and required action. Classify:
- critical contradiction;
- material discrepancy;
- harmless variation;
- omission needing context.

Do not force every document to use identical phrasing. Consistency means factual alignment, not repetition.
