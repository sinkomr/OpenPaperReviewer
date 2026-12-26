# Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: scanning SQUID microscopy; DC SQUID Ic readout; flux-coupling simulation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, layouts and code available, and is missing information listed? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted Ic and flux values carry uncertainties that cover repeat scatter and reading? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is there a zero-flux reference and a control for the proposed cause (no bias line, no via array, field reversal)? | C-CONTROLS | Figs. 4–6 |
| P-4 | Are image processing and line-cut subtraction stated and not circular? | C-PROCESSING | Fig. 4 |
| P-5 | Does the evidence match the strength of the wording? | C-EVIDENCE | abstract, Sec. III, IV |
| P-6 | Do text, figures and captions agree? | C-CONSISTENCY | whole paper |
| P-7 | How many cooldowns and devices stand behind each statement? | C-STATISTICS | Figs. 2, 4–6 |
| P-8 | Is moat occupancy established from images where Ic cannot distinguish configurations? | ad hoc (SSM; benchmark ref. 35, unverified beyond abstract) | Fig. 2 |
| P-9 | Is the sensor point spread and registration accounted for when assigning positions? | ad hoc (SSM; benchmark ref. 47, C-006) | Figs. 4–6 |
| P-10 | Does a standard two-junction SQUID model reproduce the measured Ic(flux)? | ad hoc (SQUID readout; benchmark ref. 48, unverified) | Figs. 3, 4 |
| P-11 | Are solver inputs stated and the sensitivity of the couplings given? | ad hoc (simulation; benchmark ref. 26, C-002) | Sec. III |

No core card was dropped.

## Part B: Reference triage
Record check by `verify_citations.py` (identifiers found through Crossref and OpenAlex); no notices reported.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 25 | prediction that a crossing line divides a moat | Sec. III | matches | high |
| 26 | simulation the measurement is said to match; device source | Sec. II, III | matches | high |
| 40 | device source; prior electrical verification | Sec. II | matches | high |
| 30 | support for slit moats; prior moat imaging | Sec. I | matches | medium |
| 31 | support for slit moats | Sec. I | matches | medium |
| 35 | prior SSM on circuits (novelty) | Sec. I | matches | medium |
| 43 | instrument | Sec. II | matches | medium |
| 41 | fabrication process | Sec. II | matches | medium |
| 46, 47 | point-spread elongation | Sec. III | 46: author names reversed in the list; 47 matches | medium |
| 48 | SQUID theory | Sec. III | matches | medium |

Background, low priority: refs 15, 20, 23, 24, 28, 32, 33, 34 match their records; refs 1–14, 16–19, 21, 22, 27, 29, 36–39, 42, 44, 45 not checked (no identifier given); ref 49 is a disclaimer.

- Placeholder or missing citations: none found.
- Uncited relevant work: none that can be named with a source opened in this run.
