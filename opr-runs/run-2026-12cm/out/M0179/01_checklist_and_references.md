# 01 Checklist and references

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and fitting code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each derived quantity carry an uncertainty that covers model and analysis choices? | C-UNCERTAINTY | p. 5-6 |
| P-3 | Are spectrometer resolution, peak-position uncertainty and field calibration given? | C-UNCERTAINTY | Sec. II.B |
| P-4 | Are fit procedure, weighting and line shape stated? | C-PROCESSING | Sec. II.B, III |
| P-5 | Do the features survive other reasonable fit choices (weighting, window, model)? | C-PROCESSING | Sec. III.B, III.C |
| P-6 | Are unprocessed spectra shown for the headline results? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Are alternatives to each headline interpretation tested? | C-CONTROLS | Sec. III, IV |
| P-8 | Is there a comparison case (another dot, another line) in which the effect should differ or be absent? | C-CONTROLS | whole paper |
| P-9 | Is the number of dots behind each result stated, and do conclusions stay within it? | C-STATISTICS | Sec. III-V |
| P-10 | Do quoted numbers follow from the plotted data and equations? | C-CONSISTENCY | p. 5-6 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-5 |
| P-12 | Does evidence match the size of each claim, and do abstract and conclusions match results? | C-EVIDENCE | abstract, Sec. V |
| P-13 | Is the multiexciton assignment established for this dot (power dependence, cascade correlation)? | ad hoc, single-dot spectroscopy; benchmark: ref. [21] (C-001) | Sec. III.A |
| P-14 | Are Fock-Darwin parameters identifiable: does each data set alone give consistent values? | ad hoc, Fock-Darwin fitting; unverified judgement (parameter identifiability) | Sec. III.B |
| P-15 | Is a nonlinear Zeeman form checked against residuals and alternatives, and tied to a mechanism? | ad hoc, magneto-PL; benchmark: ref. [17] (C-002) | Sec. III.C |

No core-card item on randomization, blinding or clinical design applies; those parts of C-CONTROLS are dropped. Techniques given ad hoc items: single-dot µ-PL assignment, Fock-Darwin fitting, nonlinear Zeeman analysis.

## Part B: Reference triage

Record checks were made by DOI lookup (scripts/verify_citations.py). The paper prints no DOIs; the DOIs were supplied for this check, so a lookup failure can be a wrong DOI on the review's side. No retraction or correction notice was reported for any record found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [21] | main support for 3X assignment and fine structure | Secs. I, III.A | matches | high |
| [7] | basis of the Fock-Darwin treatment and comparison | Secs. I, III.B | matches | high |
| [17] | form of g(B) and HH-LH mechanism | Sec. III.C | matches | high |
| [15] | support for multiband claims | Sec. III.C | matches | high |
| [16] | co-support for multiband claims | Sec. III.C | matches | medium |
| [37] | comparison of confinement energy | Sec. III.B | matches | medium |
| [38] | comparison of reduced mass | Sec. III.B | matches | medium |
| [26] | excitation condition | Sec. II.B | matches | medium |
| [25] | co-support for assignment (conference-journal article) | Sec. III.A | not checked | medium |
| [35] | σ+/σ- assignment (PhD thesis) | Sec. II.B | not checked | medium |

Background, low priority: [1]-[4], [6], [8]-[14], [18]-[19], [22]-[23], [29]-[31], [33]-[34], [36], [39]-[40]: records match where a DOI was looked up. [5], [20], [24], [27], [28], [32]: not checked (no DOI found or looked up).

Incomplete citations: none seen. Uncited work a reader would expect: none named.
