# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Are quantities given with uncertainties and calibration? | C-UNCERTAINTY | Figs. 3, 5, 6 |
| P-3 | Are there controls or nulls for the screening and connectivity analysis? | C-CONTROLS | Fig. 6, S1, S2 |
| P-4 | Are smoothing, background subtraction and digitisation described and benign? | C-PROCESSING | Fig. 3a inset, 6a, Table I |
| P-5 | Is the evidence in proportion to the claims? | C-EVIDENCE | abstract, Sec. V |
| P-6 | Do values agree between text, figures, tables and equations? | C-CONSISTENCY | whole paper |
| P-7 | Are sample size and fit statistics adequate? | C-STATISTICS | one BSCCO film |
| P-8 | Is Cs from R(T) consistent with effective-medium / percolation theory (benchmark: Bucheli, Caprara, Grilli et al., EMT section, C-001)? | ad hoc (resistive transition) | Eq. 2–5 |
| P-9 | Is an Arrhenius slope compared with the right barrier for a T-dependent AH junction (benchmark: AH resistance as Eq. 6, C-004; the slope is derived in this review)? | ad hoc (AH) | Fig. 5 |
| P-10 | Is shielding onset interpreted as is usual in two-coil work, where global shielding appears with zero resistance (benchmark: C-002)? | ad hoc (two-coil) | Fig. 6, 7 |
| P-11 | Are two-coil data converted to an absolute quantity before extracting lengths? | ad hoc (two-coil; C-002 works with mutual inductance) | Sec. II, IV C |
| P-12 | Does the effective-medium susceptibility model use each input non-trivially (benchmark: C-003)? | ad hoc (CS model) | Eq. 7–10 |

Techniques with ad hoc items: resistive-transition fitting, AH analysis, two-coil susceptibility, Choy–Stoneham model. No core card was dropped.

## Part B: Reference triage

Records were checked with verify_citations.py after DOIs were supplied by the reviewer and corrected by Crossref title search; all 48 listed records match. No notice (correction or retraction) was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [22] Bucheli et al. 2013 | basis for inhomogeneity picture | Sec. I | matches | high (theoretical basis of Cs) |
| [23] Ambegaokar–Halperin | theoretical basis of AH fit | Sec. III B | matches | high |
| [27] Kumar et al. 2013 | two-coil method; NbN data (supplement [3]) | Sec. II, S | matches | high |
| [42] Choy–Stoneham | basis of susceptibility model | Sec. III C | matches | high |
| [46] Waldmann, [47] Ma | source of λ0 ≈ 400 nm | Sec. IV C | matches | high (key number) |
| [43] Presland et al. | relation used for p | Sec. IV A | matches | medium |
| [53] Lee et al. | λ0 for NbTiN | S | matches | medium |
| [9] Han et al. | one of several for "strong anisotropy" | Sec. I | matches | low (checked: see Phase 4) |
| [15–19, 48–52] | Table I data | Sec. V | matches | low |

Background, low priority (records match): [1], [2], [3], [5]–[8], [10]–[14], [20], [21], [24]–[26], [28]–[30], [32]–[34], [37]–[41], [44], [45]. Not checked (no DOI): [4], [35], [36] (books), [31] (the supplement). [18] is the same article as [8].

Citation form: [8] and [18] are one article (Sci. Rep. 15, 11855) listed twice with different titles. In the supplement, [1] and [3] are one article, as are [2] and [4]. No placeholder citations.

Relevant work not cited: none named. The point that effective-medium resistance vanishes at percolation is in the paper's own ref [22].
