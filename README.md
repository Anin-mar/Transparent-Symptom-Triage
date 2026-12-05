# Transparent Symptom Triage: A Rule-Based Prototype
An educational comparison of editable rules and a keyword baseline on synthetic cases.

“Rule-based Python triage demo
A small, standard-library-only Python 3 project showing editable rules, a simple baseline, an evaluation script, and an interactive CLI.

## Files

- `rules.py` — ordered example red-flag rules as dictionaries in a list, including phrase variants and a fever-plus-symptom combination. Edit the phrases or illustrative thresholds here.
- `baseline.py` — simple keyword and temperature comparison method.
- `test_cases.json` — 30 fictional, AI-generated vignettes (10 routine, 10 urgent, 10 edge) with `expected_label` and rationale fields for manual audit.
- `evaluate.py` — reports accuracy, urgent sensitivity/recall, false negatives, and confusion matrices.
- `main.py` — interactive demo that displays the matching rule and its reason.

## Run

Use Python 3 from this folder:

```text
python evaluate.py
python main.py
```
## Important limitation

This is a programming example only. The vignettes are fictional, contain no real patient data, and have not been reviewed by a clinician. Their labels are AI-generated illustrative annotations, not validated ground truth. The demo rules are not clinically validated and may miss emergencies or flag harmless symptoms. Do not use it to make health decisions; for urgent concerns, tell a trusted adult and contact local emergency services. Public guidance used as inspiration for warning signs: [MedlinePlus emergency warning signs](https://medlineplus.gov/ency/article/001927.htm) and [NHS chest pain guidance](https://www.nhs.uk/symptoms/chest-pain/).

The keyword matcher only handles a few nearby negation words. It cannot understand context reliably, so it can still misread symptom descriptions. Its 38.5 C combination and 40.0 C standalone thresholds are programming examples, not recommended medical cutoffs.


##**AI Tools Disclosure**:
OpenAI Codex was used to scaffold the modular Python repository (evaluate.py, main.py, baseline.py) and initial synthetic test cases (test_cases.json). Google Gemini was used to brainstorm project scope, refine clinical red-flag triage rule ideas, and structure submission documentation. All clinical thresholds, rule logic (rules.py), and test-case audits were authored, reviewed, verified, and checked by the author.  The image in the cover was made using Codex in codes, no AI image generation involved.
