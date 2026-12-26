# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: C-CONTROLS 2 (blinding, randomisation: not meaningful for a spectroscopy sweep) and C-CONSISTENCY 4 (no repeated panels presented as separate measurements beyond the data shared between Figs. 4 and 5, which is checked under P-4).

Techniques: (i) continuous-wave PL lineshape fitting; (ii) excitation-power-law analysis; (iii) collision-broadening analysis with a mass-action (Saha) model. Ad hoc items are written for all three.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted quantities carry uncertainties, propagated from model assumptions? | C-UNCERTAINTY | ΓL, β, Ex, T2, n |
| P-3 | Is the spectrometer calibration and resolution described? | C-UNCERTAINTY | Sec. III |
| P-4 | Are the same data and conditions consistently reported across text and figures? | C-CONSISTENCY | Figs. 4-7, abstract |
| P-5 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY | exponents, T2 |
| P-6 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 5, 6, 7 |
| P-7 | Is there a comparison in which the claimed mechanism is absent, and are alternatives tested by measurement? | C-CONTROLS | collider identification |
| P-8 | Are processing and fitting steps described and robust to choices? | C-PROCESSING | lineshape fits, power-law fits |
| P-9 | Are sample and spectrum numbers and point selection stated? | C-STATISTICS | Figs. 3-7 |
| P-10 | Do independent lines of evidence support the headline? | C-EVIDENCE | Sec. V, VI |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | Secs. VII, VIII |
| P-12 | Are electronic temperature and excitation volume controlled or measured along the power series? | ad hoc (benchmark: Schmidt et al. 1992, power-law PL analysis) | Figs. 4-6 |
| P-13 | Is the lineshape model complete (forbidden components, band nonparabolicity) for the quantities taken from it? | ad hoc (benchmark: Thomas, Blount, Capizzi 1979; Frova et al. 1975) | Sec. IV |
| P-14 | Are the collision-theory validity conditions (impact limit, density) checked? | ad hoc (benchmark: Foley 1946) | Sec. VII |
| P-15 | Does the thermal-ionisation fit state every parameter, including total pair density? | ad hoc (mass-action law; unverified judgement) | Sec. VI |

## Part B: Reference triage

Records were checked with `verify_citations.py` on 2026-12-26; mismatches caused by identifiers guessed for this check were rerun with corrected ones.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [9] Thomas 1976 | comparison; lineshape selection rules; theory | Intro, IV A, VI | matches | high |
| [10] Schultheis 1986 | number (10x) | Intro, II | matches | high |
| [11] Honold 1989 | number (8x); support | Intro, II C | matches | high |
| [16] Palleti 2024 | sample growth | III | matches | medium |
| [17] Jacoboni 1981 | support (diffusion length) | III | matches | medium |
| [18] Smirl 1982 | support (diffusion length) | III | matches | medium |
| [19] Lieten 2012 | comparison (LO position) | IV | matches | medium |
| [21] Lipari 1971 | theory (fine structure) | IV B | matches | medium |
| [25] Frova 1975 | comparison (∆X) | IV B | matches | high |
| [29] Thomas 1979 | comparison (replicas) | IV E | matches | high (selection rules) |
| [30], [31] Nilsson | numbers (phonon energies) | IV E | matches | medium |
| [32] Schmidt 1992 | basis of power-law method | V | matches | high |
| [33] Spindler 2019 | basis of power-law method | V | matches | medium |
| [34] Schenk 1992 | support (lifetime compensation) | VI | matches | medium |
| [12] Weisskopf 1932 | theory | II B | mismatch: paper gives volume 77; record is Z. Phys. 75, 287 | low |

Background, low priority, record checked: [1]-[8], [13]-[15], [20], [22]-[24], [26]-[28]. [1] record year 2020 (online) against 2021 (issue), not an error. [14], [15] (books) and [24] (JETP Lett.) not checked, no DOI. No correction or retraction notices were reported for any reference checked.

Incomplete or placeholder citations: none.

Relevant work not cited: G. W. Kamerman and B. J. Feldman, Phys. Rev. B 15, 1209 (1977), a Ge free-exciton lineshape study at varied temperature and exciton density whose model includes nonparabolicity, collision and Gaussian broadening (abstract read).
