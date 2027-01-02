# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error, and none cited by the review failed to open. `verify_citations.py` on `citations.json`: 10 of 11 records match; C-011 is a Zenodo DOI that Crossref does not index.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-011 (11 sources). The quotations for C-001 to C-004 and C-006 to C-010 were matched mechanically against the downloaded texts. C-005 rests on an abstract, used only for the Minor finding on C-06. C-011 was confirmed from the Zenodo record saved in this run. The added detail behind findings was checked in the texts: Yuan's post-pulse asymmetry proposal, 0.7 T anisotropy field, 83.8 % fraction and 4e9 A/m2; Yasuda's InP bilayer, fraction of about 0.4 and 2.5e10 A/m2. C-001 gained the claim ids B-07, B-08, C-01 and C-05 in `used_for`.

The names given for the paper's reference 7 (a note on the paper's reference list, not a source the review relies on) were checked by record lookup of doi:10.1088/0953-8984/15/4/201: Tsymbal and two others, 2003. References 27-29 are mentioned only as not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1 (SI Fig. S3b) | InP fraction near 0.2 | 0.19-0.21 | half-amplitude 3.9-4.4 kOhm / 20.8 | yes |
| E-01 (SI Figs. S1b, S2a) | STO fraction 0.4-0.5 at Vg0 | 0.44-0.5 | 0.8/1.8; 0.9/1.8 | yes |
| C-08, I-2 (Fig. 4b-e) | 3.1 and 4.0 kOhm; 0.027 and 0.036 T | same | gaps 4.0/3.1 = 1.29; 0.036/0.027 = 1.33 | yes |
| C-12, I-4 | (340) difference equals the trend | 4.0 and 4.3 points | 28.9 - 24.9; 24.9 - 20.6 | yes |
| C-12 | changes of 12, 5, 10, 4 points | 12.0, 5.4, 9.9, 4.3 | end values on p.10 | yes |
| E-04, I-6 | 0.63 and 0.56 h/e2; 71 % | same | 16.3/25.81; 14.5/25.81; 16.3/22.9 | yes |
| D-02 | factor 1.8 | 1.81 | 28.9/16.0 | yes |
| A-05 | 11.6 and 15.2 deg | 11.57, 15.21 | atan(2.972/14.521); atan(3.639/13.384) | yes |
| B-07 | Oersted field 47 uT | 47 uT | 4 pi e-7 x 1.5e-4 / (2 x 2e-6) | yes |
| E-06 | about 3e9 A/m2 | 2.5e9 to 3.6e9 | 5e-5 / (2e-6 x 10e-9 or 7e-9) | yes |

Figure values rechecked at 300 dpi or more: SI Figs. S1-S3 and Fig. 4b-i (they carry Major findings), and Fig. 2c-f.

## 3. Quotations

All 38 claim texts were matched against the paper's text by `build_claims.py`: 38 exact. Short quoted phrases used in Major findings ("difficult to characterize directly", "nearly identical", "significantly enhances") were matched too. Page locations of the Major claims were checked.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Fig. 2 post-pulse values lie below same-gate equilibrium values, so charging shows beyond one device | no | answered with evidence; confidence lowered | - (holds for (043), (343), (342), not (340); Major kept) |
| C-05 | A substrate charge acts first on the nearer surface | yes, in Alternatives | none | - |
| C-08 | Zero-gate gaps are small beside the gate-induced ones, and the order of coercive fields reverses | no | answered with evidence; confidence lowered | - (loops still differ by about 30 %; verdict and Major kept) |
| C-09 | The back gate moves the bottom-doped film more | yes: static gating of two films, not pulse charge | none | - |
| C-12 | Trends are monotonic and of the predicted sign | yes: no spread; (340) mismatch | none | - |
| D-01 | (343) switches in one step with the bottom layer's polarity | no | answered with evidence; Major kept | - |
| D-02 | The (342) result is measured whatever its cause; the explanation is a side remark | no | severity lowered, Major to Minor | abstract (p.1) and conclusion (p.10-11) do not use anisotropy; polarity and ratio are measured (Figs. 2e, 3c), so every headline conclusion stands with the explanation marked as a hypothesis |
| E-01 | A small InP fraction at neutrality is what near-symmetric surfaces should give | partly | answered with evidence; Major kept | - |
| E-02 | Opposite helicities require asymmetry, and charging adds to it | yes | none | - |
| E-03 | The abstract's list is collective, and Fig. 4f-i states are gate-set (p.9-10) | partly | answered; confidence lowered; Major kept since no gate value is given | - |
| E-04 | The authors' earlier work shows quantized reversal at lower temperature (SI section 3) | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated Major for a side explanation | Severity Minor; moved from main problem I-5 to the minor points | group_D, synthesis, claims.json | D-02 | no (severity) |
| 2 | C-03 ignored the indirect same-gate comparison | Added; I-3 reworded; confidence Medium | group_C, synthesis, claims.json | C-03 | no (confidence) |
| 3 | C-08 did not meet the authors' reply; High confidence on a judgement about "nearly identical" | Reply added; confidence Medium | group_C, synthesis, claims.json | C-08 | no (confidence) |
| 4 | E-03 confidence High although the reading of the abstract's list is arguable | Reply added; confidence Medium | group_E, synthesis, claims.json | E-03 | no (confidence) |
| 5 | E-01 and D-01 lacked the authors' best reply | Added | group_D, group_E | E-01, D-01 | no |
| 6 | Incomplete `used_for` for C-001; no note on the C-011 record check | Completed | citations.json | - | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprint versions were read for most sources; the Zenodo data files were not opened.
