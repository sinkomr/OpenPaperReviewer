# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: one-photon two-electron coincidence ARPES (ad hoc items written), single-electron ARPES (ad hoc items written), model calculations (covered by core cards).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.6, p.16 |
| P-2 | Do reported quantities carry uncertainties, with data-point errors carried into fits? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is the energy zero and calibration described? | C-UNCERTAINTY | p.3 |
| P-4 | Is there a control where the effect should be absent, with matched statistics? | C-CONTROLS | 200 K data |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3, 4 |
| P-6 | Is each processing step (binning, interpolation, squaring) described and the raw result shown? | C-PROCESSING | P(2) |
| P-7 | Do features survive other processing choices? | C-PROCESSING | Figs. 3, 4 |
| P-8 | Is evidence in proportion to tier-3 claims, with replication? | C-EVIDENCE | abstract |
| P-9 | Do text, figures and captions agree? | C-CONSISTENCY | all |
| P-10 | Are counts, sample size and analysis choices (window, offsets) stated? | C-STATISTICS | Figs. 3, 4 |
| P-11 | Does the scatter fit the measurement noise? | C-STATISTICS | Figs. 3, 4, S5 |
| P-12 | Is the coincidence excess shown in counts against accidentals, with significance? | ad hoc (benchmark C-001) | Fig. 3 |
| P-13 | Is the energy resolution measured in the configuration used, and compared with fitted widths? | ad hoc (benchmark C-001) | p.2, Fig. 4 |
| P-14 | Is the momentum signature compared with a reference condition and with the momentum acceptance? | ad hoc (benchmark C-004) | Fig. 3(d) |
| P-15 | Is the signal compared with theory's other expected features (normal-state and two-pair continuum)? | ad hoc (benchmark C-004) | Fig. 3 |
| P-16 | Is a single-electron Fermi edge shown that fixes resolution and zero? | ad hoc (benchmark C-001) | Fig. S1 |

No core card dropped; the image-duplication item of C-CONSISTENCY was checked (Fig. 3a, 3b differ).

## Part B: Reference triage
Record checks: Crossref lookup plus `verify_citations.py` (2026-12-22).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 29 Zwettler 2024 | sole support for resolution claim | p.2 | DOI found; a corrigendum is attached (10.1016/j.elspec.2024.147440) | high |
| 20 Kouzakov and Berakdar 2003 | theoretical basis of the zero-energy peak and K = 0 | pp.3-4, SI | matches | high |
| 33 Mahmood et al. 2022 | theoretical basis | pp.3-4, SI | matches | high |
| 40 Corson et al. 2000 | order-parameter fluctuations as scattering source | p.5 | matches | medium |
| 10 Daix et al. 2026 | cited for access to interactions through pair energies | p.2 | matches | medium |
| 22 Wong et al. 2024; 23 Wong et al. 2025 | theory of 2e-ARPES | p.2 | matches | medium |

Background, low priority (records match or not checked; none retracted as far as the lookups show): 1-9, 11-19, 21, 24-28, 30-32, 34-39, 41-44. Ref. 2 (book) not checked; Crossref returned 429 for some lookups (5, 19, 32, 43, 29 in one pass), whose DOIs were then confirmed through OpenAlex; ref. 44 differs only in a year the paper does not give.

Incomplete citations: ref. 44 lacks a year. Relevant uncited work: none named.
