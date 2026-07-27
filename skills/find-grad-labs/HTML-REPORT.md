# HTML report structure for /find-grad-labs

The report should look like a compact research brief rather than a dashboard.

## Recommended sections

1. Header
   - research focus
   - student preferences
   - generated date
2. Preference summary
   - topic, method, location, and career expectations
   - a student-background line: undergraduate **school, major, and GPA / class ranking**,
     plus research / internship experience. This drives the reach / match / safety
     calibration. Show it as context, and keep all fit labels hedged (no admission-odds %).
3. Coverage / transparency note (required)
   - the tier and geographic spread of the shortlist (how many top-tier vs mid-tier vs
     private / 科大, and which regions)
   - a short list of schools you searched but did **not** shortlist, with the reason —
     so it is never "又全是四大" without explanation
4. Candidate professor cards
   - why each candidate is included
   - research-topic distribution
   - evidence quality badge
   - a reach / match / safety (衝刺 / 穩健 / 保底) tag, clearly marked as an advisory estimate
   - a "學生風評" (community reputation) mini-block: a short, visually distinct summary of
     Dcard/PTT sentiment on culture and advisor style, tagged "未經查證" (unverified), with
     links to the source threads. Omit the block if no community source was found, and say
     so rather than inventing sentiment.
5. Comparison matrix
   - fit, evidence strength, unknowns, reach / match / safety, and recommendation status
6. Top recommendations
   - deliberately span reach, match, and safety (not all top-tier): best fit, worth
     confirming, backup / safety options
7. References / Sources (mandatory)
   - **grouped by professor**: each candidate has their own sub-list of the sources used for
     them; add a final "General / cross-cutting sources" group for anything not tied to a
     single professor
   - each entry tagged by type: official / academic / community, with a last-accessed date
   - claims throughout the report carry inline citation markers that point into the correct
     professor's source group

## Visual design

- Use Tailwind CSS from a CDN.
- Use cards, tags, and a simple status legend.
- Highlight confirmed facts in green, uncertain points in amber, and missing information
  in gray. Give community "學生風評" blocks their own distinct treatment (e.g. amber/gray
  with the 未經查證 tag) so they never read as confirmed fact.
- Show reach / match / safety as a small tag (e.g. 衝刺 rose / 穩健 sky / 保底 emerald),
  labelled as an advisory estimate so it is not confused with a confirmed fact.
