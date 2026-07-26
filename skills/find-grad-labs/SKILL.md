---
name: find-grad-labs
description: Find Taiwanese graduate laboratories that match a student's research interests and preferred working style, investigate the strongest candidates, and present the results in an HTML report.
disable-model-invocation: true
---

# /find-grad-labs

Use this skill when a student wants to discover graduate labs that fit a research direction, preferred working style, and location constraints.

## Goals

1. Understand the student's research interests and constraints.
2. Search for relevant departments, professors, and laboratories.
3. Investigate a shortlist of the strongest candidates.
4. Generate a polished HTML report with evidence-backed recommendations.

## Process

1. Ask clarifying questions about topic, methods, preferred location, desired guidance style, and career goals.
2. Use available web-search and web-fetch tools to find relevant departments and professors.
3. Prioritize official university pages, department pages, lab pages, recent research projects, and thesis records.
4. Build a shortlist of 5 to 8 candidates.
5. Investigate the strongest candidates more deeply and collect evidence.
6. Produce an HTML report that highlights fit, evidence quality, unknowns, and next steps.

## Evidence rules

- Every factual claim must have a source.
- Separate confirmed facts from reasonable inferences.
- Mark missing information as unknown rather than guessing.
- Do not infer laboratory culture from publication counts alone.
- Prefer official and first-party sources over anonymous community posts.

## Output

Produce a single HTML report in a temporary directory and open it for the user. The report should include:

- student preference summary
- candidate professor cards
- a comparison matrix
- a research-area map
- top recommendations
