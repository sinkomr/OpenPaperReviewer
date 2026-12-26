# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: (1) uniaxial compression between permanent-magnet platens, (2) Hall-probe field mapping and pull-force subtraction, (3) hyperelastic/magnetoelastic calibration. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 14 |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY | Secs. 4–6 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | Figs. 3–5, Table 1 |
| P-4 | Are uncertainties carried through corrections? | C-UNCERTAINTY | pull-force subtraction |
| P-5 | Are instrument calibrations described? | C-UNCERTAINTY | load cell, gaussmeter |
| P-6 | Is there a control where the effect is absent? | C-CONTROLS | 0% specimens |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | scenario differences |
| P-8 | Is every processing step described? | C-PROCESSING | Sec. 5 |
| P-9 | Are unprocessed data shown? | C-PROCESSING | Figs. 3–5 |
| P-10 | Do conclusions survive processing choices? | C-PROCESSING | interpolation, subtraction |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. 7 |
| P-12 | Is there an independent line of evidence? | C-EVIDENCE | headline claims |
| P-13 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | Sec. 6, Table 1 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3–5 |
| P-16 | Is the number of independent samples stated per result? | C-STATISTICS | Figs. 3–5 |
| P-17 | Are effect sizes given with uncertainty? | C-STATISTICS | Sec. 6 |
| P-18 | Is the field at the specimen reported, and is the applied field distinguished from the field in the material? | ad hoc (benchmark: C-002) | Eq. 1, Sec. 4.2 |
| P-19 | Is the parasitic magnet–magnet force reported, with its uncertainty, against the size of the effect? | ad hoc (unverified judgement) | Sec. 4.3 |
| P-20 | Is the constant-field reconstruction checked against a direct fixed-gap test? | ad hoc (unverified judgement: ordinary method validation) | Sec. 5 |
| P-21 | Do the fitted parameters reproduce the fitted curves, with residuals and identifiability shown? | ad hoc (unverified judgement; C-006 is the related literature, not opened) | Table 1 |

Not dropped: no core card was dropped. Card items on blinding and randomisation have little bearing on a mechanical test and are not listed separately.

## Part B: Reference triage

Record checks by DOI (registry lookup, doi.org handle lookup, and Crossref searches), run in this session.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [19] Zhao et al. 2019 | sole support for particle-interaction states and memory | p. 2–3 | matches (JMPS 124, 244) | high |
| [22] "Ogden, J. Elast. 6(1), 1–24 (1976)" | cited for Eq. 1 and for the calibration | pp. 3, 5, 12 | **mismatch**: DOI 10.1007/BF00045749 resolves to a 1988 Vegetatio article on time series; no matching J. Elasticity article found | high |
| [20] Johari et al. 2021 | load paths; one of the "Dorfmann and Ogden" citations | pp. 2, 3 | **not found**: DOI does not resolve; no article at 30, 095003 found | high |
| [21] Feng & Sun 2025 | same | pp. 2, 3 | **mismatch**: DOI does not resolve; matching work is Materials 18, 1187, doi:10.3390/ma18051187 (C-014) | high |
| [23] Ogden, Saccomandi, Sgura 2004 | theory basis of Eq. 1 | pp. 3 | matches | high |
| [24] Truesdell & Noll 1965 | theory basis | pp. 3, 5 | **mismatch**: DOI does not resolve; the 1965 chapter is at 10.1007/978-3-642-46015-9_1 | medium |
| [9] Koo et al. 2010 | method precedent | pp. 2, 3 | matches | medium |
| [12] Qiao et al. 2020 | field-range statement | p. 2 | **mismatch**: DOI does not resolve; correct is 10.3390/polym12112435, Polymers 12(11) (C-004) | medium |
| [18] Chen et al. 2023 | load paths | p. 2 | **mismatch**: DOI does not resolve; correct is 10.1088/1361-665x/acdcd5 (C-008) | medium |
| [28], [29] Mullins; Elías-Zúñiga et al. | conditioning protocol | p. 7 | [28] matches; [29] **mismatch**: DOI resolves to an unrelated proteomics article; correct is 10.3390/ijms21155318 (C-009) | medium |

Background (low): [1]–[8], [10], [11], [14] match or are not checkable here; [3], [4], [25]–[27] were not checked. Other background records that do not match: [13] DOI resolves to an article on flax/hemp composites (correct: …01.011, C-010); [15] DOI does not resolve (correct: 10.1088/1361-665x/aa6126, C-011); [16] DOI resolves to an article on PLA–clay nanocomposites (correct: …01.008, C-012); [17] DOI does not resolve (correct: 10.3233/jae-220023, C-013). No retraction or correction notice was seen on any matched record.

Incomplete or placeholder citations in the text: none. Several statements carry no citation (Eq. 1 to Dorfmann and Ogden's own papers; "The MR effect increases nonlinearly with magnetic field strength", p. 11).

Relevant work not cited:

- Dorfmann and Ogden's magnetoelasticity papers, which the text names as the source of Eq. 1: Q. J. Mech. Appl. Math. 57, 599 (2004), doi:10.1093/qjmam/57.4.599 (C-001), and Acta Mech. 167, 13 (2004), doi:10.1007/s00707-003-0061-2 (C-007, record only).
