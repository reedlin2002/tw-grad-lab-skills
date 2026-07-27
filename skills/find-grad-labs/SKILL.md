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

## Intake questions

Run a structured intake with `AskUserQuestion` (a few rounds is fine) before searching.
Cover all of the following:

1. **Research topic / subfield** — the concrete area(s) of interest (e.g. NLP/LLM,
   computer vision, MLSys, RL). Allow more than one.
2. **Student background — ask directly** — undergraduate **school name, major, and GPA /
   class ranking**, plus whether they have research / internship / competition experience.
   Ask for these explicitly; do not skip or leave them blank. This background **is** used to
   calibrate a realistic school spread (see Process). Frame every fit judgment as a hedged
   estimate — never an admission-odds percentage or a guarantee.
3. **Target schools and school type** — any specific schools they are eyeing, plus the
   type they prefer (national vs private, research-oriented vs applied).
4. **Target departments / programs** — which departments or graduate institutes they are
   open to (e.g. CSIE, EE, Data Science, an AI master's program, 資管). Do not assume;
   ask, because strong labs often sit outside the obvious department.
5. **Location** — preferred cities / regions.
6. **Working style** — desired advisor relationship and lab culture.
7. **Career goals** — e.g. industry R&D, PhD abroad, startup.
8. **Constraints** — funding / scholarship needs and any hard requirements.

## Process

1. Complete the intake questions above.
2. Drive the school and department search from the student's stated targets. If they gave
   specific schools or departments, search those first and thoroughly.
3. **Cast a wide net across school tiers — do not stop at 台成清交(政).** Even when the
   research topic clusters at a few elite schools, deliberately search and evaluate
   mid-tier national universities, 科技大學 (e.g. 台科大, 北科大, 雲科大), and relevant
   private schools (e.g. 元智, 長庚, 輔大, 淡江, 中原) within the student's region. The final
   shortlist **must span more than one tier** unless the student explicitly restricted to
   top-tier schools. If strong labs for the topic are genuinely scarce outside the top tier,
   say so explicitly — and still name the schools you searched and excluded, with the reason.
4. Use the student's school + GPA / ranking to calibrate a realistic mix of **reach / match /
   safety (衝刺 / 穩健 / 保底)** candidates, so the list is not all-reach. Treat these labels
   as hedged advisory estimates per EVIDENCE-RULES.md — never numeric odds or guarantees.
5. Use available web-search and web-fetch tools to find relevant departments, professors,
   and laboratories.
6. Prioritize official university pages, department pages, lab pages, recent research
   projects, and thesis records for factual claims.
7. Additionally consult community sources — Dcard 研究所版 / relevant school boards, and
   PTT (e.g. Graduate, school boards) — specifically for lab culture, advisor style, and
   student reputation. Treat these as unverified secondary evidence per EVIDENCE-RULES.md.
8. Build a shortlist of 5 to 8 candidates that spans tiers and the reach / match / safety mix.
9. Investigate the strongest candidates more deeply and collect evidence.
10. Produce an HTML report that highlights fit, evidence quality, unknowns, and next steps.

## Evidence rules

See EVIDENCE-RULES.md for the full policy. In short:

- Every displayed claim must have a source, community sources included.
- Base facts on official / first-party sources; separate them from inference.
- Use community sources (Dcard, PTT) for culture / advisor style / reputation, clearly
  labeled as unverified secondary evidence — never presented as confirmed fact.
- Reach / match / safety labels are hedged advisory estimates, never admission-odds
  percentages or guarantees; keep them visually distinct from confirmed facts.
- Mark missing information as unknown rather than guessing.
- Do not infer laboratory culture from publication counts alone.

## Output

Produce a single HTML report in a temporary directory and open it for the user. See
HTML-REPORT.md for the full structure. The report must include:

- a student preference summary, including undergraduate school, major, and GPA / ranking
- a coverage / transparency note: the tier and geographic spread of the shortlist, plus
  schools you searched but excluded and why
- candidate professor cards, each with a reach / match / safety tag (advisory estimate) and
  a "學生風評" (community reputation) mini-block clearly labeled as unverified
- a comparison matrix (fit, evidence strength, unknowns, reach/match/safety, recommendation)
- a research-area map
- top recommendations that deliberately span reach, match, and safety options
- a full, clickable References / Sources section, **grouped by professor**, with every source
  tagged by type and last-accessed date, plus inline citation markers on claims
