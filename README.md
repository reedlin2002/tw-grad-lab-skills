# tw-grad-lab-skills

A starter agent-skills repository for helping students find and investigate Taiwanese graduate labs and professors.

## What this repo contains

- /find-grad-labs: discover graduate labs that fit a student's research interests and working-style preferences.
- /investigate-grad-lab: investigate a specific professor or lab and produce an evidence-backed HTML profile.

## How to generate reports

Run the scripts from the repository root:

```bash
python scripts/generate_find_grad_labs_report.py --input examples/find-grad-labs-sample.json --output output/find-grad-labs-report.html
python scripts/generate_investigate_grad_lab_report.py --input examples/investigate-grad-lab-sample.json --output output/investigate-grad-lab-report.html
```

## Repository structure

- skills/find-grad-labs/SKILL.md
- skills/find-grad-labs/HTML-REPORT.md
- skills/find-grad-labs/EVIDENCE-RULES.md
- skills/find-grad-labs/examples/report-example.html
- skills/investigate-grad-lab/SKILL.md
- skills/investigate-grad-lab/HTML-REPORT.md
- skills/investigate-grad-lab/EVIDENCE-RULES.md
- skills/investigate-grad-lab/examples/report-example.html
- scripts/report_templates.py
- scripts/generate_find_grad_labs_report.py
- scripts/generate_investigate_grad_lab_report.py
- examples/find-grad-labs-sample.json
- examples/investigate-grad-lab-sample.json
