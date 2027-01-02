# Verification log

Done in a fresh context: yes
Web access: yes (copies of sources fetched earlier in the review were re-read; no new source was opened)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Ueda and Moriya (1975) | metadata | could not open | — | unverified; no verdict rests on it |
| C-010 | Lonzarich and Taillefer (1985) | metadata | could not open | — | unverified; no verdict rests on it |
| C-011 | Kimbell et al. (2022) | full_text | error | unsupported | patched: "sample differences" was attributed to it; E-04 now quotes its causes (material inhomogeneity, experimental issues). E-04 stands |
| C-013 to C-019 | references of the paper [38], [66], [20], [51], [57], [61], [65] | metadata | could not open (record only) | — | entries added as unverified; no verdict rests on them |
| C-020 | reference [54] | none | could not open | — | no identifier; unverified |

Valid: C-001 to C-008 and C-012 (9 sources). C-001 to C-006, C-011 and C-012, which Major or Critical findings or Contradicted verdicts rest on, were re-read in the stored copy; their quotations were matched against the text. The C-003 quotation was replaced by the exact wording of the version read. The records of C-001 to C-019 matched (`verify_citations.py`); where a title was reported as not matching, the record holds markup or a formula.

Not given entries: other references of the paper that the review only names as unread ([55], [56], [59], [60], [62], [63]) and about which it states nothing.

A wrong transcription from C-001 in `04_references/ref_24.md` (an intercept written as -21.9; the preprint prints "∼ 21.9") was corrected. No verdict used it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, D-06: paper-like split at 2 K | skew ≈ 46, intrinsic ≈ -20 (Ω cm)⁻¹ | 45.9, -19.9 | fit y = a + bρ to 110 K: a = 3.53×10⁻⁴ | yes |
| D-06: R² of σint against MS | 0.95, 0.97, 0.997, 0.999 | 0.952, 0.974, 0.997, 0.999 | σint = σ - aM/ρ; a = 1×10⁻⁴ and 2×10⁻⁴ give 0.92 and 0.56, which were omitted | yes, incomplete |
| Synthesis 3.1: residual-resistivity form "fitted to all ten" | +1 to +4 | +3.7 (2 K) to +2.2 (170 K) with all ten; +1.1 to +1.7 at 2 K up to 90 and 110 K | c2·M | no: corrected |
| D-04 (added): rms residual in ρAHE/M, residual-resistivity against two-term form | 9, 18, 37 % smaller | 2.81/3.08, 2.96/3.60, 5.51/8.71 (×10⁻¹⁰) | least squares to 90, 110, 170 K; up to 70 K 2.20/1.97, two-term closer | new |
| D-06: line misses 130-170 K points | up to 11 % | 10.9 % at 170 K | residual 18.6×10⁻⁶ / 1.70×10⁻⁴ | yes |
| B-09: best exponent | 0.9, 1.2, 2.1, 2.7 | same from Fig. 5f values; 1.26, 1.58, 2.05, 2.35 from Fig. 2b inset | MS = M0 - cTⁿ | yes; second reading added |
| C-02: free exponent | 1.61, 1.65 | 1.61, 1.65 | ρ = ρ0 + cTⁿ on Fig. 5d abscissae | yes |
| E-04: rescaled field | ≤ about 0.1 μΩ cm | 0.09 | observed(H) - calculated(1.25H), 20 K | yes |
| B-07: μeff "too small" for 7.4 μB | required moment above 5.9 μB | 5.5 μB expected per formula unit | 3.6 ions × 2.07 μB; (3.6 × 2.07 × 4.07)^½ | no: the argument treated the formula unit as one spin |
| D-03: RS in SI | 7.9×10⁻⁸ m³/C (2 K), 2.6 × plotted | 7.88×10⁻⁸ | 2.93×10⁻⁸ Ω m / 0.372 T | yes |
| D-09: SH in SI | 0.0088, 0.0058 V⁻¹ | 0.0088, 0.0058 | σ/M | yes |
| B-06: c/ab ratio of FC M/H | about ten | about sixteen | 21/1.3 | no: corrected |
| E-01 | 20.9 % | 20.9 % | 0.611/2.93 | yes |

Figure values re-viewed: Figs. 2b, 3, 4, 5 and 6.

## 3. Quotations

All 35 claim texts were matched with the paper's text by `build_claims.py`: 34 exact. C-05 was not found only because "non-saturating" breaks across two lines; checked by hand, verbatim. The "Claim (verbatim)" lines in the scrutiny blocks were matched in the same way.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks and synthesis before the changes below; `claims.json` was built from the registry and blocks. A-04's basis line was reworded so that it records a paper location. Phase 0 lists the single crystals and the topological Hall signal among headline claims, while the registry does not mark A-01 or E-04 as headline; neither the abstract nor the title depends on the topological Hall signal, and the registry was left as it is.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | Fig. 5d is linear to 110 K, which tests constant a and b; p. 12 admits non-uniqueness; the remainder passes near the origin, as in Zeng et al. | partly | answered with evidence: a residual-resistivity form fits the same points at least as closely; passage through the origin follows from σint = bM; the abstract does not carry the p. 12 caveat. Critical kept | — |
| D-07 | The abstract says only "is in line with", and M ∝ T² supports it | yes | none; rests on D-06 and B-10. Critical kept | — |
| D-08 | Some intrinsic term survives in either form | yes | none: the sign differs between forms and the remainder is near zero for a ≈ 2×10⁻⁴, so it is not "well-defined". Critical kept | — |
| B-04 | p. 7 says "probably"; p. 5 notes Fe/Cr mixing | yes | none; the abstract says "indicating". Major kept | — |
| B-09 | The claim is limited to 150 K, over which T² beats T^(3/2) | yes | none; the block concedes this. Major kept | — |
| B-10 | p. 8 says "typically linked to" and names interacting spin waves | yes | none; the abstract says "indicating". Major kept | — |
| C-02 | The two-term fit is better than T² and the T^(3/2) term is numerically larger | yes | none. Major kept | — |
| C-03 | Negative MR and the kink at TC show magnetic scattering | yes | none; strength is not measured. Major kept | — |
| D-04 | Either form leaves a large extrinsic part | yes | none; "skew" is not identified. Major kept | — |
| D-05 | The conclusion says "probably" | yes | none; the abstract does not. Major kept | — |
| E-04 | p. 15 and p. 16 say microscopy or neutrons are needed to establish textures | yes | strengthened: the caveat concerns textures, not the residual, and the calculated curve disagrees with the paper's own M(H). Major kept | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 compared a per-formula-unit μeff with the total saturation moment as if one spin | Argument replaced; remaining caveats are the fit window and 11 % anisotropy | group_B, 05_methods, 06_synthesis | B-07 | yes: Unsupported → Partially Supported (Minor); confidence High → Medium |
| 2 | D-03 judged Contradicted for a magnitude its claim text does not state | Judged as written (sign and rise); magnitude kept as a note | group_D, 06_synthesis | D-03 | yes: Contradicted (Minor) → Supported; confidence Medium → High |
| 3 | D-02 did not say that it depends on the plotted RS | Note added | group_D, 06_synthesis | D-02 | no; confidence High → Medium |
| 4 | Residual-resistivity result misstated as "all ten temperatures: +1 to +4" | Ranges by window given | 06_synthesis, group_D | D-04, D-06 | no |
| 5 | R² list left out the value that disagrees | 0.92 and 0.56 added and the sentence narrowed | group_D, 06_synthesis | D-06 | no |
| 6 | MS values differ between Fig. 2b and Fig. 5f | Both fits reported; summary range reworded | group_B, 06_synthesis | B-09 | no |
| 7 | E-04 attributed the mismatch mainly to sample shape | Added that the calculated curve saturates later than the paper's M(H); summary reworded | group_E, 05_methods, 06_synthesis | E-04 | no |
| 8 | C-011 wording | See section 1 | group_E | E-04 | no |
| 9 | "About ten times" | "About sixteen times" | group_B | B-06 | no |
| 10 | E-03 did not say that the direction of peak shift agrees | Added | group_E | E-03 | no |
| 11 | ref_24 intercept sign; ref_49 lacked the passage on ferromagnetic ordering | Corrected; quotation added | 04_references | C-02, C-03 | no |
| 12 | Checklist P-1 and P-6 listed wrong claim ids | A-04 → A-03; B-07 removed | 05_methods | — | no |
| 13 | Paper references named in the review had no citation entries | C-013 to C-020 added | citations.json, 06_synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-011 remains in use only for what it says.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 and C-010 (the T² theory the paper cites; only that the review could not read them); C-013 to C-020 (reference triage; the cosmetic remark on reference 66 rests on its title). No verdict or severity rests on an unverified source. Not checked: the CrTe2 lattice parameters (A-03 is judged against C-001 only).
