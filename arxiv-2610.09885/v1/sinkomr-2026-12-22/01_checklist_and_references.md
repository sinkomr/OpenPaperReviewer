# Checklist and reference triage

## A. Checklist

Techniques: MBE growth and XRD; magnetometry; anomalous Hall and magnetoresistance transport; pulsed-current SOT switching; harmonic Hall; macrospin LLG. Ad hoc items are written for switching, harmonic Hall and macrospin modelling.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data, and how to obtain them, stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis and simulation code available or fully described? | C-AVAILABILITY 2 | Figs. 3, 4 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | J, χ, θSH, Ms |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | θSH, T |
| P-5 | Are calibrations described? | C-UNCERTAINTY 3 | R(T), magnetometry |
| P-6 | Is the effect shown absent where it should be? | C-CONTROLS 1 | switching |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | switching origin |
| P-8 | Are processing steps described? | C-PROCESSING 1 | background subtraction, fits |
| P-9 | Do results survive reasonable processing choices? | C-PROCESSING 3 | harmonic fits |
| P-10 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-11 | Is each headline claim backed by independent measurements? | C-EVIDENCE 2 | mechanism |
| P-12 | Same samples, values and units everywhere? | C-CONSISTENCY 1 | text, supplement |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | XRD, J, θSH, fits |
| P-14 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4, S1, S4, S7 |
| P-15 | Are device and sample numbers stated? | C-STATISTICS 1 | all |
| P-16 | Is scatter consistent with stated precision? | C-STATISTICS 4 | Figs. 3, S4 |
| P-17 | Is the spin-current source isolated by a source-free reference stack? | ad hoc (switching), benchmark C-005: MnGa single layer with cap measured beside bilayer | Fig. 2 |
| P-18 | Are planar Hall corrections applied to harmonic fields? | ad hoc (harmonic), benchmark C-003 | S7 |
| P-19 | Are thermoelectric signals separated from the damping-like signal? | ad hoc (harmonic), benchmark C-002 | S7 |
| P-20 | Is the moment used to convert effective field to spin Hall angle stated, including which sublattice is torqued? | ad hoc (harmonic), benchmark C-011 | Eq. (2), Table 1 |
| P-21 | Do model thresholds agree with analytic or numerical estimates and with experiment? | ad hoc (macrospin), unverified judgement | Fig. 4 |

Dropped: C-AVAILABILITY has no other items; C-CONTROLS 2 (blinding), C-PROCESSING 2 (raw data, the plotted loops are close to raw), C-EVIDENCE 1 and 4 (no tier-3 claim or record value), C-CONSISTENCY 4 (no apparently duplicated data; Figs. 1(e)/S4(a), 3(d,e)/S7(b,d) are openly the same data), C-STATISTICS 2 and 3 (no significance testing).

## B. Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [13] Leiva 2021 | comparison for θSH | p. 9 | matches | none | high |
| [30] Zhang 2021 | intrinsic AHE, L21 | pp. 3, 4 | matches | none | medium |
| [33] Sato 2019 | AMR meaning | p. 5 | matches | none | high |
| [34] Sato 2018 | AMR meaning | p. 5 | matches | none | medium |
| [35] Aoki 2023 | contrast for isotropy; self-induced SOT | p. 6 | matches | none | high |
| [36] Li 2020 | comparison of Jc | p. 8 | matches | none | high |
| [37] Jono 2021 | comparison of Jc | p. 8 | matches | none | high |
| [38] Je 2018 | basis of coupled LLG model | p. 9 | matches | none | high |
| [16] Tang 2021 | SOT from CMG | p. 2 | matches | none | medium |
| [23], [24] | basis of SAF and Jex | pp. 2, 10 | matches (Crossref) | none | medium |
| [19], [40] | damping values | p. 10 | matches | none | medium |

Background, low priority, record not checked in this run: [1–12], [14], [15], [17], [18], [20–22], [25–29], [32], [39]. Records above were checked with Crossref searches (authors, year, volume, article number).

Incomplete citations: [31] has a blank address ("See Supplemental Material at    for").

Relevant work not cited: C. O. Avci et al., Phys. Rev. B 90, 224427 (2014), on thermoelectric signals in harmonic Hall analysis (C-002); M. Hayashi et al., Phys. Rev. B 89, 144425 (2014), on planar Hall corrections (C-003). A reader would expect these because the paper's θSH comes from a harmonic Hall analysis.
