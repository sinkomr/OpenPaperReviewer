# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: AFM roughness, four-point sheet resistance and thickness scaling, low-temperature magneto-free transport. The ad hoc items on AFM rest on unverified judgement.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | all |
| P-2 | Do Rs, d, roughness and fit values carry uncertainties, propagated? | C-UNCERTAINTY | Tables 1–4, fits |
| P-3 | Is thickness calibration described and checked? | C-UNCERTAINTY | p.3 |
| P-4 | Are there controls (same growth conditions across the series, reference surfaces)? | C-CONTROLS | p.3, Table 1 |
| P-5 | Are alternatives to the headline interpretations tested by measurement? | C-CONTROLS | Discussion |
| P-6 | Is processing (AFM background, scaling of R(T)) described and robust? | C-PROCESSING | pp.3–4 |
| P-7 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do independent lines of evidence support each headline? | C-EVIDENCE | all |
| P-9 | Are samples and values consistent between text, tables and figures? | C-CONSISTENCY | all |
| P-10 | Do derived numbers recompute? | C-CONSISTENCY | Tables 3–4 |
| P-11 | How many independent samples or images stand behind each result? | C-STATISTICS | AFM, Rs |
| P-12 | Are point exclusions disclosed and justified? | C-STATISTICS | p.8 |
| P-13 | Roughness from several areas per sample, tip and resolution stated? | ad hoc (unverified judgement) | p.3–6 |
| P-14 | Is an electrically inactive interface layer (Rs = ρ/(d − d0)) or discontinuity considered? | ad hoc; benchmark C-011 for intermixing at Mo/Si interfaces | pp.8–9 |
| P-15 | Is an insulating or SIT assignment backed by measurements below the expected Tc? | ad hoc; benchmark C-001, C-002 (Tc(d) laws) | abstract, p.13 |
| P-16 | Are conductance-law comparisons shown with residuals? | ad hoc; benchmark C-008 | p.14–15 |

No core card was dropped.

## Part B: Reference triage

Record check: all 34 DOIs or arXiv identifiers were looked up with `verify_citations.py`; all match (ref. 4's DOI was split across a line in my extraction and matches when rejoined). No notices were reported.

| Ref | Role | Where | Priority |
|---|---|---|---|
| 27 Erbe | comparison for exponent; dc values | p.8, p.13 | high |
| 7 Banerjee | structural length scales; dc | p.2, p.13 | high |
| 9 Korneeva | support for amorphous state; 4-nm detector | p.1, p.3 | medium |
| 32 Liu | prior hopping transport | p.15 | medium |
| 28 Graybeal | comparison (MoGe) | p.13 | medium |
| 29 Altshuler; 21 Lee | theory of ln T corrections | p.14 | medium |
| 31 Buchstab | Mo/Si multilayer comparison | p.14 | medium |
| 13 Krause | crystallization with thickness | p.2–3 | medium |
| 15 Ceccarelli | Pearl model in MoSi | p.2 | low |

Background, low priority (records match, no notices): 1–6, 8, 10–12, 14, 16–20, 22–26, 30, 33, 34.

Incomplete citations: none found. Uncited work: none that changes a verdict.
