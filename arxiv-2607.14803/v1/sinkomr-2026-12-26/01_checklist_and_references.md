# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (T1) c-axis uniaxial compression with resistive Tc and TCDW; (T2) strain calibration by force sensor and image correlation; (T3) elastoresistivity with symmetry decomposition; (T4) combination of two mounting geometries through sample elastic constants. Ad hoc items were written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available or a reason given? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Table I, Fig. 4 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Table I, Figs. 2, 4 |
| P-4 | Are calibration and constant uncertainties carried through? | C-UNCERTAINTY | Table I, Eqs. 1-5 |
| P-5 | Are force and strain calibrations described? | C-UNCERTAINTY | Sec. III |
| P-6 | Is there a control where the effect should vanish (strain release, symmetry-forbidden channel)? | C-CONTROLS | Figs. 2-4 |
| P-7 | Are alternatives (inhomogeneity, mounting, ρ0 change) tested? | C-CONTROLS | Secs. III, IV |
| P-8 | Is each processing step described (ρ0 subtraction, normalization, fits)? | C-PROCESSING | Figs. 2, 4 |
| P-9 | Do results survive reasonable analysis choices? | C-PROCESSING | Fig. 4(d,f), Table I |
| P-10 | Are independent lines of evidence given for headline claims? | C-EVIDENCE | Secs. III, IV |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | Abstract, Sec. V |
| P-12 | Are values consistent with established limits and independent measurements (hydrostatic pressure)? | C-EVIDENCE | Table I, Eq. 4 |
| P-13 | Same values in text, figures, tables, captions? | C-CONSISTENCY | whole paper |
| P-14 | Do derived numbers recompute from stated inputs? | C-CONSISTENCY | Table I, Eq. 4 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-16 | Number of independent samples stated? | C-STATISTICS | Sec. II |
| P-17 | Enough points to support a linear fit or an exponent? | C-STATISTICS | Figs. 2(h), 4(d,f) |
| P-18 | Is the strain in the sample measured or corrected, and is its homogeneity shown? | ad hoc (T1, T2); benchmark Frachet et al. and Qian et al., verified in Phase 7 | Sec. III |
| P-19 | Is TCDW defined consistently and tracked at several strains? | ad hoc (T1); benchmark Qian et al. 2021 | Fig. 2 |
| P-20 | Is the symmetry-forbidden combination (xx - yy under c compression) zero within error? | ad hoc (T3); benchmark Liu et al. 2024 (symmetry decomposition) | Figs. 3(c,d), 4(b) |
| P-21 | Does the out-of-plane strain used for a platform-clamped crystal follow σzz = 0 with the clamped in-plane strains? | ad hoc (T4); benchmark elastic constants of Frachet et al. and Eq. of Liu et al. | Eqs. 1, 2 |

No core card was dropped. Availability items about supplementary material apply (Supplemental Material missing).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 2026-12-26 for the references below that have DOIs; all matched and no notice was reported.

| Ref. | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [21] Frachet et al., PRL 132, 186001 | source of ν13, ν31; comparison values; ρ0 method; basis for decomposition | pp. 2, 4-6 | matches | high |
| [22] Yang et al., Chin. Phys. B 32, 127101 | sole source of the in-plane slopes | pp. 3, 4 | matches | high |
| [18] Qian et al., PRB 104, 144506 | c-axis role inferred from a-axis strain | pp. 1, 4, 5 | matches | medium |
| [19] Liu et al., PRX 14, 031015 | form of Eq. 1; A1g dominance | pp. 1, 2, 5 | matches | medium |
| [17] Nie et al., Nature 604, 59 | nematicity background; elastoresistance | pp. 1, 5 | matches | low |
| [23] Kuo et al. PRB 88, 085113; [27] Kuo et al. Science 352, 958 | method background | pp. 1, 5 | matches | low |
| [25] Park et al., RSI 91, 083902 | titanium platform | pp. 3, 5 | matches | low |
| [8] Ortiz et al., PRL 125, 247002 | Tc, TCDW background | p. 1 | matches | low |
| [26] | Supplemental Material | pp. 3, 4 | not found (not supplied) | high (missing) |

Background, low priority, record not checked (no identifier in the reference list): [1]-[7], [9]-[16], [20], [24].

### Incomplete or placeholder citations
- [26] reads "See supplementary information for details" and no such document accompanies the preprint.

### Relevant work not cited
- Measured hydrostatic-pressure phase diagrams (Chen et al., PRL 126, 247001; Yu et al., arXiv:2102.10987) would be expected as a test of Eq. 4, which predicts a hydrostatic response.
- Reports that the CDW transition is first order (Mu et al., CPL 38, 077402; Frachet et al.) bear on the mean-field exponent analysis.
