# Verification log

Done in a fresh context: yes
Web access: yes (restricted: several hosts not reachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Misra et al. 2010 | abstract | could not open (full text) | — | status set to unverified; marked in F-03 and the synthesis; F-03 rests on C-003 and the paper |
| C-009 | Khasanov et al. 1993 | metadata | could not open | — | kept unverified; used only as background to A-01 |
| C-012 | Altshuler and Kozyrev 1961 | none | could not open | — | kept unverified; no verdict rests on its content |
| C-013 | Aliev et al. 1989 | none | could not open | — | kept unverified; A-02 is Cannot Evaluate |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-010, C-011, C-014 (10 sources).

Record lookup (`verify_citations.py`): 10 match, 2 mismatch, 2 without identifier. The two mismatches are incomplete reference strings, not wrong records: C-003 lacked the year and C-010 the authors. Both were added. Full text of C-001, C-002, C-003 and C-005 was reopened from the downloaded copies and the statements attached to them checked. For the other valid sources the recorded quotations were compared with the statements; C-006, C-008 and C-014 rest on abstracts recorded in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, I-3 | hν/μB = 6721 G | 6721 G | 9407 MHz / 1.39962 MHz/G | yes |
| F-02, I-3 | g = 4.80, 4.27, 2.00 | 4.80, 4.27, 2.00 | 6721/1400, 6721/1575, 6721/3355 | yes |
| F-01, I-3 | lines at 1575 and 3355 Oe | 1574, 3355 Oe | Fig. 6 image: midpoints of derivative peak and trough (1550/1598; 3347/3363) | yes |
| D-02 | 26.8 Oe | 26.8 Oe | 12 × √(2/0.4) | yes |
| D-02 | 46 Oe (strip), 36 Oe (disk) | 45.8, 36.1 Oe | 12/tanh√(0.36×0.2) = 12/0.262; 12/tanh√(0.67×0.178) = 12/0.332 | yes |
| D-01, I-1 | crossings 8.9, 10.9, 14.9, 16.7 Oe | consistent | Fig. 3 overlay image viewed; 3.5, 4.3 and 5 K curves lie above the baseline at all fields | yes |
| D-01, I-1 | Hc1 of [11] about 21 to 24 Oe at 6 K, 12 Oe at 8.75 K | 20.8, 23.8, 12.3 Oe | Fig. 3 of the preprint viewed | yes |
| C-03, I-2 | width 0.4 to 0.8 K; 4 K is five to ten times that | 4/0.8 = 5, 4/0.4 = 10 | Fig. 1: onset 8.8 K, about 87 to 93% of full moment at 8.4 to 8.2 K | yes |
| B-07, C-06, I-4 | zero-field sign change "about 5.3 K" | about 5.1 K | Fig. 4 image: +20 px at 5 K, −138 px at 5.6 K; 5 + 0.6×20/158 | no; corrected |
| C-07 | 3.5 K value about a third of the peak | 0.34 | Fig. 4 pixels 232/675 | yes |

## 3. Quotations

All 37 claim texts were matched mechanically against the paper's text: 37 exact, 0 not found. No claim text was changed. Locations of the claims behind Critical and Major findings were checked against the text.

## 4. Consistency

`build_claims.py` and a comparison of Appendix A with `claims.json` found no claim whose verdict, severity or confidence differed. Counts: 6 Supported, 8 Partially Supported, 10 Unsupported, 12 Contradicted, 1 Cannot Evaluate; 5 Critical, 14 Major, 12 Minor.

## 5. Defence pass

No verdict or severity was changed, so no lowering passage is recorded. Each rating was re-tested against the rubric's severity definitions.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The equality with Hc1 is claimed only at about 6 K, where 12 Oe is plausible | yes: a quantity that is Hc1 must follow Hc1 at other temperatures, and Fig. 3 trends the other way | none | — |
| D-04 | The sign change is real, and a 180-degree relation is sharp by definition | yes: the field dependence is smooth over 10 to 20 Oe and absent at 3.5 to 5 K. "Not new in kind" was too strong | answered with evidence (positive at H = 0 at low T, against p. 6); novelty wording narrowed | — |
| D-05 | The method is demonstrated near 6 K and agrees with Eq. (1) and [11] | yes: D-01, D-02, D-03 | none | — |
| C-03 | A microwave or resistive width need not equal a magnetic one | yes: no resistance was measured, and full screening at about 8 K (Fig. 1) is incompatible with zero resistance only at 4 K (C-05) | none | — |
| F-03 | Iron in FeSe is nominally Fe2+ | yes: the nominal valence is not what these two lines show; no control places them in the crystal and g ≈ 4.3 is a usual Fe3+ mark | C-004 marked unverified | — |
| B-04 | The stated field ranges hold near 6 K | yes, in the block | none | — |
| B-05 | A sign change of a lock-in output is a 180-degree change | yes; hence Partially Supported | none | — |
| C-01 | The signal is largest inside the transition region, so it tracks a derivative | yes: no relation between dP/dH and dR/dT is given | none | — |
| C-02 | Only the general location of the transition is meant | yes: Fig. 1 and [11] put it above 8 K | none | — |
| C-04 | "≈ 8 K" agrees with Tc within the grid | partly credited: Partially Supported | none | — |
| C-05, C-06, C-07 | Fig. 5 is illustrative, not a fit | yes: the text claims complete correspondence and reads values from it | none | — |
| D-02 | Eq. (1) is a known geometrical-barrier estimate | yes: the input is not established and other fits give other factors | wording on [12] corrected | — |
| D-03 | The M(H) value of [11] at 6 K, 24 Oe, is close to 27 Oe | partly | answered with evidence in the block and synthesis; verdict and severity kept because the 27 Oe input is unestablished | — |
| E-01 | The signal vanishes above Tc, so it is the mixed state | yes: credited; mechanism not separated | none | — |
| F-01, F-02 | 1400 Oe is approximate | yes: 175 Oe is far outside reading error and moves g from 4.8 to 4.3 | none | — |
| F-04 | Fe3+ normally has g near 2 | yes: effective g = 4.3 is common (C-003) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Zero-field sign change put at about 5.3 K | about 5.1 K | 00_extraction.md, group_B.md, group_C.md, 06_synthesis.md | B-07, C-06 | no |
| 2 | Novelty of the phase change overstated as disproved | stated as not shown | group_D.md, 06_synthesis.md | D-04 | no |
| 3 | 25 Oe of [11] described as a 2 K value without saying which method; M(H) values near 27 Oe not weighed | method named, 24 Oe at 6 K discussed, D-03 summary reworded | group_D.md, ref_11.md, 06_synthesis.md | D-03, D-01 | no |
| 4 | Modulation said to prevent locating the feature by itself; offset explanation not qualified | softened and qualified | 06_synthesis.md | D-01 | no |
| 5 | Wording on the formula of [12] implied its absence from the source | says only the abstract was read | 06_synthesis.md | D-02 | no |
| 6 | C-004 listed as confirmed but not reopened for a Critical finding | unverified, marked where used | group_F.md, 06_synthesis.md, citations.json | F-03 | no |
| 7 | C-003 year and C-010 authors missing from reference strings | added | citations.json | — | no |

Final sweep: no source was marked as an error. C-004, unverified, is also named in the checklist (P-14) and in methods Topic 6 as a comparison source; no verdict depends on it alone.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-004: that high-spin Fe2+ is usually hard to observe at X-band (F-03, I-3).
- C-009: nothing beyond the title of [4] (A-01).
- C-012: what [1] says on g values and Fe3+ (F-02, F-04); the findings do not rest on it.
- C-013: the content of [6] (A-02, Cannot Evaluate).
