# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the outputs, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source was in error or could not be opened.

Valid: C-001 to C-009 (9 sources). Records: all 9 matched by identifier lookup (`verify_citations.py`); corrections are on record for C-008 and C-009 and do not touch the uses made of them. Reopened: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (abstract and captions), C-008 (abstract), C-009 (abstract and correction record). C-009 (ref. 28) was mentioned in the synthesis without a table entry and was added. C-005's quotation was made verbatim ("pre-melting"). C-004: the arXiv text has no 830–1000 GPa window. C-007: Extended Data Fig. 6 caption confirms the overlay of ambient and compressed phases used in P-17.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | (310), (130), (301) structure factor zero | 0 | sum of exp(2πi h·r) over the 16 sites of Ia-3, x = 0.08, 0.10, 0.12 | yes |
| D-01, synthesis | five spots with forbidden indices | four | G1 (130); G4 (-310), (-3-10); G6 (-1-30) | no, corrected |
| C-05, I-3 | (-200) spots 64° apart | 64.4° | q(2θ, φ) = (cos θ cos φ, cos θ sin φ, −sin θ) for (49.2, 109.0) and (49.3, 37.2) | yes |
| C-05 (added) | (200) G6 to (002) G5 | 130.4° (one crystal: 90°) | same, (47.6, 100.7) and (51.5, −78.9) | added |
| C-01, synthesis | triplet chance about 1e-4; 0.005 over 35 | 1.3e-4; 0.0045 | 10⁶ random azimuth sets, families 200/112/220, RMS ≤ 0.52° | yes |
| C-01, synthesis | pair chance 0.12–0.35 "allowed" | allowed 0.12–0.20; 0.35 uses (310) | 2×10⁵ random azimuth pairs, RMS ≤ 2° | no, corrected |
| D-03 | 7.19 and 7.20 g/cm³ | 7.19, 7.20 | least squares of 1/d² on (h², k², l²), λ = 1.481 Å, Z = 16; 9 and 5 grouped spots | yes |
| D-03 (added) | without forbidden-index spots | 7.20, 7.20 | same fit on 6 and 4 spots | added |
| D-02 | reference lines at 7.19 g/cm³ | a = 3.541 Å | (16 × 12.011 / N_A / 7.19)^(1/3) | yes |
| D-08 | {200} spread about 8% | 8% | 1.84 / 1.70 | yes |
| D-05 | 2σ lower end 6.74, about 2σ above liquid | 6.74 | 7.19 − 0.45 | yes |
| B-01 | Fig. 1B path about 1155 to 770 GPa | about 1155 to 772 | re-read at 300 dpi | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text. A-02 and A-04 had lost the symbol φ and were restored in the registry. D-01 (page break) and E-02 (hyphenated line break) are not matched by the script and were confirmed by hand on pp.3–4 and in the abstract. A-02 matches as words only because the paper's φ is a symbol-font character. Other quotations in the phase files were matched mechanically; the only misses were a figure legend label ("lattice-fit only", confirmed on Fig. 2), one quotation in ref_15 written with "approximately" for "≈" (fixed), and source quotations checked against the sources. E-01 had "provisionally" in quotation marks; replaced by the paper's "provisional BC8 Miller indices".

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for the two confidence changes (B-04, E-08).

## 5. Defence pass

Severity was re-rated on the rubric's tests; no severity changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The record is in Materials and Methods; text says "VISAR-constrained" | partly | reworded: absent from the supplied material; Cannot Evaluate, Major kept | — |
| B-04 | Fig. 1B path starts in the liquid, so a new phase grew from melt | no | answered with evidence; confidence High to Medium (model-based inference experts may weigh differently; blocked by E-01) | — |
| C-01 | Pairs are stated to be tentative (p.3) | no | answered: abstract drops the qualification; Major kept | — |
| C-02 | G1 is only "a candidate group", "approximately compatible" (p.3) | no | answered: the caveat does not cover the forbidden index; Major kept | — |
| C-05 | "Single crystal" means each domain (p.3) | no | answered: p.2 says "a single BC8 crystal lattice"; Critical kept | — |
| D-01 | Orthorhombic distortion allows (310); other families still fit | partly | answered; closeness of the other families is judged in D-02 | — |
| D-02 | Ratios between families do not depend on density | yes | none | — |
| D-03 | Densities do not change without the forbidden spots | no | answered with evidence; verdict kept because the rest still rests on the BC8 assignment | — |
| D-04 | Two shots are independent experiments | yes | wording about the selection rule softened | — |
| D-08 | The origin is stated to be unresolved (p.4) | partly | answered: the caveat concerns the cause of distortion, not whether it is distortion; Major kept | — |
| E-01 | G5 is allowed, fits, is rarely matched by chance; two shots agree; supplement may hold tests | partly | answered in the block and I-1 | — |
| E-02, E-03, E-04 | Follow if E-01 holds | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Five" spots with forbidden indices | four | group_D, group_E, synthesis | D-01, E-01 | no |
| 2 | Pair chance range included a forbidden family as "allowed" | 0.12–0.2 for allowed families | synthesis | C-01 | no |
| 3 | B-01 and I-5 said text, caption and figure all differ, and "no VISAR record" without limiting it to the supplied material | text and caption agree to rounding; the plot differs; supplement may hold the record | group_B, synthesis, methods, extraction | B-01 | no |
| 4 | Fig. 1C labels (020), (121) said not to appear in Fig. 2B | Fig. 2B has unlabelled lattice-fit frames that may be them | synthesis, extraction | none | no |
| 5 | D-03 implied the densities depend on the forbidden spots | they do not; they depend on the BC8 assignment | group_D | D-03 | no |
| 6 | Unshown or overstated assertions ("explains it equally well", "any such selection") | softened | group_D | D-04, D-08 | no |
| 7 | E-08 High confidence on an abstract and captions | Medium | group_E, synthesis | E-08 | no |
| 8 | Defences not answered | added | group_B, group_C, group_D, group_E, synthesis | B-04, C-01, C-02, C-05, D-01, D-08, E-01 | no |
| 9 | Ref. 28 missing from the citations table | C-009 added | citations.json, synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-008 and C-009 were read as abstracts only, and C-007 as abstract and captions.
