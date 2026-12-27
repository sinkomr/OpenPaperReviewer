# Verification log

Done in a fresh context: yes (a separate agent with the phase files and outputs, not the reasoning behind them)
Web access: yes (limited to a few hosts)

## 1. Sources

Record lookup (`verify_citations.py`): 9 of 9 records match. Quotations were matched against the source text or abstract: C-001 to C-006, C-008 and C-009 found; C-002, C-008 and C-009 in the full-text XML. The quotation for C-007 is null (record only); a second fetch of its record returned HTTP 429, and the script's lookup matched.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Smith et al. 2005 | abstract | could not open (cited point not in the abstract) | — | stays unverified; no verdict rests on it |
| C-005 | Sun and Zheng 2009 | abstract | could not open (wavenumbers not in the abstract) | — | stays unverified; C-01 stays Cannot Evaluate |
| C-007 | Kumano et al. 2007 | metadata | could not open | — | stays unverified; D-04 does not rest on it |

Valid: C-001, C-002, C-003, C-006, C-008, C-009 (6 sources).

Phase 1 also lists record checks of references [1], [5], [6] and [8] of the paper, and [10] without identifier. The review cites none of them for any statement, so they have no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, LN Iasym/Isym | 0.62, 0.63, 0.75, 1.51, 1.49 | same | printed areas of Fig. 5 | yes |
| B-07, CaCl2 ratio | 1.44, 1.62, 0.72, 1.63, 1.71 | same | printed areas of Fig. 6 | yes |
| I-1, C-05 | Isym up six-fold, down seven-fold | 6.2, 7.2 | 7.15/1.15; 7.15/0.99 | yes |
| I-3, E-01 | total area 6.3-fold | 6.34 | 25.9/4.09 | yes |
| D-01, D-02 slopes (1e6 per K) | +0.60, +0.60, -1.23, -0.03; +0.09, +0.58, -0.47, -0.14 | same | area differences / 5 K | yes |
| D-03 fit | H = 0.012 ∫(Isym - c) dT, c ≈ 3.1e6, 2.3e6 | k = 0.0120, 0.0119; c = 3.12e6, 2.29e6; residuals ≤ 0.003e5 | least squares against values read from Fig. 9 | yes with the finer c; rounded c misses by up to 0.05e5, so c restated |
| I-1, D-04 | axis about 3e4 times 6.01 kJ/mol | 3.3e4 | 2.0e5/6.01 | yes |
| D-04 Summary | about 1e4 times too large | 3.3e4 | as above | no, corrected |
| C-03 | h c ν/k = 4532 K; factor changes < 1e-6 | 4532 K; exp(-17.23) = 3e-8, exp(-16.01) = 1e-7 | 1.4388 × 3150 | yes |
| D-06 | 22 J/(mol K) | 22.0 | 6010/273.15 | yes |
| Methods, Topic 3 | LN ratio at 10 C 1.49 to 1.72 | 1.73 | subtract 2350 × 120 from each area (baseline read by eye) | yes, within reading error |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 29 exactly and D-01 as words only. D-01 was compared by hand with pp. 7-8 and is verbatim. The phrases quoted in the blocks of Critical and Major findings were checked against the same text; none was mislocated.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` (rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Critical) | The label means a frozen CaCl2 solution; a brine may well be liquid below 0 C. | yes: liquid at -10 and -5 C is then no melting of ice, and the ice-like 0 C spectrum stays unexplained | none | — |
| C-04 (Critical) | Eqs. (1)-(9) give the framework; it is a first proposal. | yes (I-1) | none | — |
| C-05 (Critical) | Isym is only a proxy, to be checked by DSC (p. 9). | partly: the caveat was not addressed | answered with evidence in I-1: either sign of c1 makes entropy fall on heating somewhere in Fig. 5 | — |
| D-04 (Critical) | p. 9 says the results only "suggest" a lower latent heat and asks for DSC. | partly | answered with evidence in I-1: p. 8 says "shows that", and no calibrated quantity supports even the suggestion | — |
| D-05 (Critical) | The wording is "apparent" signature, and the curves differ. | yes: one series per sample and no calibration, so the difference cannot be assigned to CaCl2 | none | — |
| E-01 (Critical) | Both series peak at 0 C, and the sentence says "point towards". | yes (I-3): intensity varies as much without a transition and causes are untested | none | — |
| E-03 (Critical) | p. 9 calls Raman an "indirect probe". | partly: the abstract says "quantitative" | answered with evidence in I-1 | — |
| B-02 (Major) | Both samples peak at 0 C, so the trend repeats. | yes: CaCl2 is a different composition, not a repeat | none | — |
| B-08 (Major) | "Larger drop" means a lower value relative to the neighbouring points. | yes: the LN ratio has no dip | none | — |
| B-10 (Major) | The ratio does fall at 0 C in the CaCl2 sample. | yes (I-5) | none | — |
| C-02, C-03 (Major) | p. 4 offers a qualitative mechanism ("may"). | yes: the text goes on to claim a quantitative pathway | none | — |
| D-01, D-02, D-06 (Major) | Fig. 8 shows the features described. | yes: they are slopes of five unrepeated points | none | — |
| D-03 (Major) | A baseline was removed in the script. | yes: none is stated and Eq. (9) has none. Rated Major, not Critical: recomputing by Eq. (9) alone would not reverse the LN/CaCl2 ordering | none | — |
| E-02 (Major) | p. 9 states a general principle. | yes: no shifts are reported | none | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 block called 0 C the temperature where ice was least likely (5 and 10 C are less likely still) | reworded | 03_scrutiny/group_A.md | A-02 | no |
| 2 | D-04 Summary said the curves were about 1e4 times too large | 3e4 times the latent heat of ice | 03_scrutiny/group_D.md, claims.json | D-04 | no |
| 3 | D-03 fit constants rounded too far for the stated reading error | c ≈ 3.12e6 and 2.29e6 | 03_scrutiny/group_D.md | D-03 | no |
| 4 | The paper's own caveats on p. 9 were not addressed | added to I-1 with the answer | 06_synthesis.md | C-05, D-04, E-03 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (what [7] supports, reference section only); C-005 (the four ice frequencies, C-01, Cannot Evaluate); C-007 (what [12] reports; mentioned under D-04, no verdict rests on it). Each is marked as unread where it appears.
