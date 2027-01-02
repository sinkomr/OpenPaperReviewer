# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All 14 DOI records in `citations.json` matched (`verify_citations.py`). No source was found misattributed, unsupported or nonexistent. Three could not be read well enough.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Macis 2024 [31] | abstract | could not open (publisher open link returned HTTP 403; repository refused by the network policy in Phase 4) | | C-06 stays Cannot Evaluate |
| C-016 | Dai 2003 [3] | metadata | could not open | | nothing rests on it; E-01 rests on the paper's bands |
| C-017 | Hooda 2021 [48] | abstract | could not open | | nothing rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-018, C-019 (11 sources). The abstracts of C-003, C-010, C-018, C-006 and C-017 were re-read through OpenAlex; quotations from full-text sources were matched against the copies Phase 4 read. The resistivities read from Fig. 2(e,f) of C-002 were checked on the figure.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-09, I-1 | A→B share 15% / 7% | 14.8% / 7.2% | integral of vector curves, 100-18000 cm^-1 | yes |
| E-09, I-1 | 23% near 10000 cm^-1 in PtTe2 | maximum 28% at 10340 cm^-1 | same curves | no; corrected |
| E-09, I-1 | 32% at 18000 cm^-1 in PtSe2 | 32% | same | yes |
| D-01, I-2 | PtTe2 1.86e3 measured, 0.51e3 calculated at 1131 cm^-1 | 1.86, 0.51 | vector curves | yes |
| D-01, I-2 | PtSe2 calculated peak about 7 times measured | 7.5 | 0.69/0.092 | yes |
| D-02 | 4e3 at 4920 and 6860 cm^-1, ratio 1.39 | 1.39 | 6860/4920 | yes (1.1 at the 2e3 level; now stated) |
| D-02 | spectra agree below about 3500 cm^-1 | agree only about 2500-3500 | 1.86 vs 0.51 at 1131; 1.02 vs 0.77 at 2000 | no; corrected |
| D-08 | σzz about half of σxx | factor of about 2 at high frequency; σzz/σxx about 5 (PtSe2, 4000 cm^-1) and 3 (PtTe2, 2000 cm^-1) | Fig. 7 vector curves | in part; corrected |
| B-05 | factors of about 2 to 5 | 1.6 to 4.7 | 132/28, 19/6, 370/225, 129/52 | wording tightened |
| B-01 | SW 2.0e6, 2.0e7 | 2.01e6, 2.00e7 | π ωp²/120 | yes |
| B-04 | 24.7, 44.4 | 24.7, 44.4 | (ωp/ωscr)² | yes |
| E-02 | 0.46 eV; 0.28 with shift | 0.46, 0.28 | 0.33+0.13; minus 0.18 | yes |
| B-09 | Drude term about 0.18e3 at 4148 cm^-1 | 0.180e3 | ωp²γ/[60(ω²+γ²)] | yes |
| B-08 | ratios 1.95, 2.19 | 1.95, 2.19 | 330/169, 536/245 | yes |

## 3. Quotations

All 38 claim texts were matched mechanically against the paper's text: 21 exact, 15 as words only, 2 not found (C-04, D-06; both interrupted by a column or page break). The two not found and the words-only matches were compared by eye with the layout text and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks; `build_claims.py` reports no problems. The synthesis table was updated for D-02, D-08 and E-07.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-09 | A→B is never the largest term, and Sec. IV says so while noting contributions near 1 and 1.4 eV | partly | answered with evidence (28% and 32% local shares); verdict and severity kept, because abstract and conclusions drop the qualification | — |
| E-10 | The Dirac nodes are Pauli blocked, so no signature of the cones appears at low energy | yes | none | — |
| D-01 | The C→D term has a maximum at the measured PtTe2 position | no | answered in D-01, D-04 and I-2: a hump of a fifth of the measured height; total has no peak. Severity kept | — |
| D-02 | The scaling is declared phenomenological and does not change assignments | no | severity lowered, Major to Minor | Sec. III, p.4: "We therefore treat the scaling as a phenomenological correction" and the next sentence. The continuum assignment (D-05) and the conclusions rest on the band decomposition, not on the unscaled agreement |
| D-04 | Same as D-01 | as above | none (headline claim, narrowed: Major) | — |
| E-04 | Band B gives 0.7 of the 0.8 eV overlap increase | no | answered in E-04 and I-3: overlap is not a Drude weight; severity kept | — |
| E-07 | Drude weight by definition comes from all bands crossing EF; the Dirac points are 0.8 eV below EF | no | severity lowered, Major to Minor | Sec. IV, p.4 (Dirac points at -0.80 eV); Conclusions, p.5, use only the damping of the plasmon (E-05, Supported), so every conclusion stands |

D-08 (Contradicted): the reply that a factor of two is weak anisotropy for a layered compound is fair at high frequency, not for the several-fold differences at low frequency. Verdict kept; confidence lowered to Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Published RRR values are higher": [8] gives about 5 for PtSe2 | range of published values given; summary reworded | group_A, citations | A-01 | no |
| 2 | Local A→B maximum in PtTe2 understated | 28% near 10300 cm^-1 | group_E, synthesis | E-09 | no |
| 3 | "Below about 3500 cm^-1 the two agree" | agreement limited to about 2500-3500 cm^-1 | group_D, synthesis | D-02 | no; severity Major to Minor (defence pass) |
| 4 | Methods said the PtTe2 calculation "lies below experiment" | it rises at lower energy, with higher conductivity | 05_methods | D-02 | no |
| 5 | Calculated PtTe2 total "rising monotonically" and C→D hump not weighed | shoulder near 1400 cm^-1 and C→D hump stated | group_D, synthesis | D-01, D-04 | no |
| 6 | E-07 severity above the rubric's test | Minor | group_E, synthesis | E-07 | no; severity Major to Minor |
| 7 | Anisotropy described only as a factor of two | low-frequency reversal added; confidence Medium | group_D, synthesis | D-08 | no; confidence High to Medium |
| 8 | Synthesis said all 44 reference records matched | 43 matched; [28] lacks a year | synthesis | none | no |
| 9 | Quotation for C-019 did not contain the "relatively poor" agreement attributed to it | quotation replaced from the same source | citations | none | no |
| 10 | [8] resistivity (130 µΩ cm for PtSe2) not noted | added | group_B, citations | B-05 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([31]; C-06, Cannot Evaluate), C-016 ([3]) and C-017 ([48]) (the part of "This shift agrees with earlier calculations" that cites them; E-01 rests on the paper's bands and C-010). No Critical or Major finding rests on them.
