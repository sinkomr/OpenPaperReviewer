# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open in a way that changes a finding. Two records were added as unverified, and two existing unverified ones stand:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Matsumoto et al. 1969 [2] | abstract | could not confirm (70 ppm not in abstract) | — | added to the table; Invar figure in E-02 marked unverified |
| C-009 | Suzuki et al. 1999 [24] | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-011 | Watanabe et al. 1998 [26] | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-013 | Takenaka et al. 2014 [25] | abstract | not needed beyond record | — | added to the table; no statement attached |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-012 (9 sources). Record lookup: 13 of 13 match. C-010 ([3]) and C-012 ([7]) were cited by the review from the record only and were opened in this phase. Quotations of C-001, C-002, C-004, C-006, C-007 were matched against the downloaded texts; those of C-003 and C-005 were not re-fetched.

The reference triage in `01_checklist_and_references.md` also lists record lookups for background entries of the paper's own reference list. The review attaches no statement to them, so they have no entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | CW M/H at 270 K ≈ 0.032 | 0.0325 | 1.98/(270 − 209) | yes |
| A-02 | M/H at 270 K under 1% of low-T value | 0.6% | 0.033/5.5 | yes |
| A-02 (figure re-read) | data join the CW line at 270 K | ratio data/CW: 1.01 at 270 K, 1.10 at 260 K, 1.16 at 250 K, 1.31 at 240 K, 1.32 at 230 K | pixel positions of H/M in Fig. 2b against (T − 209)/1.98; reading error roughly ±10% where H/M is small | departure below 270 K added to the review |
| B-02 | −918 ppm | −918 | 2(−353) + (−212) | yes |
| B-03 | −374 ppm at 300 K | −374 | 2(−123) + (−128) | yes |
| C-02 | −2900 ppm | −2910 | 3 × (−0.97 × 10⁻³) | yes |
| C-02 | 88% weighting | 87.9% | (1.74 + 0.097)/(1.74 + 0.35) | yes |
| C-03 | a −0.41%, c +2.35%, v +1.52% | −0.41, +2.35, +1.53 | from Fig. 5a values | yes |
| D-01 | bulk −510 ppm, cell +530 ppm | −507, +531 | 2(−197) + (−113); 2(−0.001/4.042) + 0.006/5.848 | yes |
| D-01 | anisotropy 1250 ppm, ratio −0.83 | 1273 ppm, −0.82 | (−507 − 531)/1273 | corrected |
| D-01 | warming ratio −0.68 | −0.68 | (−0.28 − 0.98)/1.85 | yes |
| D-01 | (range not stated) | cell +200 to +860 ppm, ratio −0.54 to −1.13 | Δa = 0.001 ± 0.0005, Δc = 0.006 ± 0.0005 Å | added |
| D-02 | 102 shift −0.021°; 110 +0.012°; 002 −0.032° | −0.0210, +0.0117, −0.0321 | Bragg law, Cu Kα 1.5406 Å, a = 4.042, c = 5.848 Å | yes |
| D-02 | c alone 0.086%; isotropic 0.05% | 0.085%, 0.050% | solve for the same 102 shift | yes |
| D-02 | specimen movement 36 µm | 36 µm | 0.021° in rad × 185 mm / (2 cos 20.1°) | yes |
| Topic 3 | μeff = 3.98 μB | 3.98 | √(8 × 1.98) | yes |

Figures 2b, 3, 4, 5a and 5b were looked at again; the strain values at 5 T and 9 T and the lattice values agree with the extraction.

## 3. Quotations

18 of 19 claim texts match the paper's text exactly. E-01 was not matched because "c-axis" breaks across a line; checked by hand, verbatim and on p. 4. The paper quotations in the synthesis ("well below the Curie temperature", "indicating that microstructural effects are responsible for both", "consistent with", "rarely observed in crystalline solids") were checked against the text; the last was capitalised as a sentence start in the draft, which was reworded so that it now reads as printed.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks with `build_claims.py`; 0 problems. The synthesis appendix matched the blocks before this phase; the one change (A-02 verdict) was applied to both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | ZFC and FC separate below 270 K, H/M leaves the Curie–Weiss line there, and the rapid rise below 200 K is stated; a canted magnet can have a weak onset. The 153 K value is from another specimen analysed only near its own transition. | partly: the review conceded that a weak onset is not excluded, yet rated Contradicted | verdict lowered to Unsupported; severity stays Major | p. 3, "separate below 270 K upon cooling, followed by a rapid increase in magnetization below approximately 200 K", and Fig. 2b H/M departing from the fit below about 270 K. The data are compatible with an onset at 270 K, so they do not contradict the claim; they do not establish it. |
| B-05 (Major) | If TC is the 270 K onset, 180 K is far below it. | yes: blocked by A-02 | none | — |
| D-01 (Major) | The abstract says only "strongly suggests", and NTE plus the Cr-telluride precedent [5] support it. | yes, in the block and I-3 | none | — |
| D-02 (Major) | The values are "estimated", and the text speaks of peak shifts in the plural; other reflections were probably used. | yes, in I-2: none is shown or listed, no uncertainty given | none | — |
| D-03 (Major) | The body text claims only consistency. | yes: rated Partially Supported for that reason; the established narrower statement is now spelled out (the 102 reflection moves the same way as on warming) | none | — |

Severities re-rated on the rubric's tests: all five stay Major. A-02 and B-05 require the abstract's "well below the Curie temperature" to be removed or given evidence; D-01 to D-03 require the headline mechanism statements to be weakened. No headline claim fails outright, so there is no Critical finding.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Contradicted although the paper's data and text allow a weak onset at 270 K | Unsupported; block, summary, synthesis headline wording and I-1 reworded; departure from the Curie–Weiss fit below 270 K added | group_A.md, 06_synthesis.md, claims.json, ref_uncited-CrTeSb.md | A-02, B-05 | A-02: Contradicted → Unsupported |
| 2 | Anisotropy and ratio in D-01 slightly off; rounding range and "as large as" overstated the precision | 1270 ppm, −0.82; range added; "comparable to" | group_D.md, 06_synthesis.md | D-01 | no |
| 3 | D-03 narrower statement was only conditional | stated as what the 102 reflection shows | group_D.md | D-03 | no |
| 4 | [2], [3], [7], [25] mentioned but missing from the citations table | added as C-008, C-010, C-012, C-013; [3] and [7] opened; ZnCr2Se4 low-field contraction noted | citations.json, group_E.md, 06_synthesis.md | E-02, E-03 | no |
| 5 | Recorded quotations of C-002 and C-006 did not show the statement attached to them (TC = 153 K; 730 ppm expansion) | quotations replaced; earlier ones kept in the notes | citations.json | A-02, B-05, E-02, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [2] (C-008), the 70 ppm Invar value used in E-02's comparison; [24] (C-009), the literature basis of TC = 270 K; [26] (C-011), the field-XRD method; [25] (C-013), the strain-gauge method. No Critical severity or Contradicted verdict rests on any of them.
