# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open.

Valid: C-001 to C-011 (11 sources). Records were confirmed with `verify_citations.py` (11 matches). C-001 to C-005 were checked against text copies of the full texts; C-006 to C-011 against abstracts re-fetched from OpenAlex. Every recorded quotation supports the statement attached to it. C-001 and C-002 (used by the Critical finding C-04) and C-011 (used by the Major finding B-05) were opened. One description of C-001 was imprecise (see correction 6). The "34 records match" line for the paper's reference list was not rerun.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 Tc at 1.54 nm (Erbe) | 0.70 K | 0.697 K | 6.71 × (1 − 1.38/1.54) | yes |
| C-04 Tc at 1.54 nm (Banerjee) | 0.39 K | 0.390 K | 7.5 × (1 − 1.46/1.54) | yes |
| C-04 zero of the log fit | near 10⁻⁷ K | 2 × 10⁻⁷ K | G0 = 150.0 − 9.33 ln 2 = 143.5 µS; T = exp(−G0/9.33) K | yes |
| B-01 Rs·d, six films 1.92–5 nm | 430, 545, 478, 444, 284, 428 µΩ·cm | same | Rs·d | yes |
| B-01 exponents | 1.04 ± 0.08, 1.09 ± 0.15, 1.32 ± 0.26 | 1.043, 1.094, 1.320 with the same errors | least squares in ln–ln | yes |
| B-01 thickness needed at 4.08 nm | "d ≈ 2.7–2.9 nm" and 6.3 nm | 6.3 nm | 437 µΩ·cm / 696 Ω/sq | no: 2.7–2.9 nm removed |
| B-04 Rs·d at 1.54 nm with ±0.2 nm | 481–625 µΩ·cm | 481–624 | 3589 × (1.34, 1.74 nm) | yes |
| B-05 inactive-layer fit | ρ = 316 µΩ·cm, d0 = 0.78 nm, rms 0.13 | 316, 0.78, 0.126 | own grid fit of ln[Rs(d − d0)] | yes |
| B-05 0.96-nm residual | within 4% | 4.5% | measured/model − 1 | rounded: now "within 5%" |
| A-04 Sq differences | 0.05–0.1 and 0.03–0.1 nm | 0.07–0.10 nm between neighbours | Table 1 | no: corrected |
| C-07 residuals | +0.6, −0.14, +0.35 µS | +0.42, −0.18, +0.46 µS against a refit | refit of the digitized points | partly: restated |
| C-09 prefactor | 0.76 | 0.757 | 9.33 / 12.33 | yes |
| C-11 rms of alternative forms | 0.18, 0.67, 0.96, 1.8 µS | same | refit of the digitized points | yes |

The digitized points are those saved in Phase 3; the digitization itself was checked only by eye against Fig. 7.

## 3. Quotations

All 46 claim texts were matched mechanically with `build_claims.py`. Six were not matched exactly (A-03, B-01, B-05, B-09, E-06, E-09) and were checked by hand against the layout text: all are verbatim, and the differences are hyphenation at line breaks and symbols. The B-08 claim text was replaced (correction 7). The recorded source quotations were checked as in section 1.

## 4. Consistency

`claims.json` is rebuilt from the registry and the blocks. No difference in verdict, severity or confidence was found between blocks and synthesis table before the changes below. Appendix A gave verdict sentences as the short claim for E-02 to E-10; these now name the claim.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Rs at 2 K (6.6 kΩ/sq) is above h/4e² and dR/dT < 0 where the thick film superconducts; a 2D logarithmic upturn may end in an insulator | no | answered in the block; Critical kept. The claim is a headline (abstract), and what survives (superconducting at 30 nm, not above 2 K at 1.54 nm) is already C-01, C-03 and C-13, not a narrower transition into an insulator. It is one abstract clause that the body does not repeat, and the rating follows the rubric's headline rule | — |
| B-01 (Major) | Exclusion disclosed; "generally" and "most films"; median unchanged; all-film exponent 1.2 standard errors from 1 | partly | answered in the block; Major kept, because the headline sentence holds only for most films in its range and the abstract and Conclusions omit the exception. A close judgement; confidence stays Medium | — |
| B-04 (Major) | The 0.96-nm film is below 1.5 nm and deviates fourfold, so the sentence is literally true with "approximately" | partly | Major kept (the 2 nm end of the range is not supported); confidence High → Medium | — |
| B-05 (Major) | The inactive-layer fit leaves 0.18 nm of conductor at 0.96 nm, which is not physical; d0 is set by one point | no | answered in the block; verdict and severity kept | — |
| A-04 (Major) | Line profiles repeat the ordering | yes | none | — |
| D-02 (Major) | The sentence claims only a thickness-sensitive regime, with no boundary or cause | no | verdict raised to Supported; severity removed (was Major) | Table 3 (p.7), Table 4 (pp.9–10) and Fig. 6 (p.12): Rs·d rises to 1778 µΩ·cm, with 0.96 and 1.54 nm grown at one setting, and R(T) differs qualitatively between 30 and 1.54 nm. The boundary and cause stay under B-04 and B-05 |
| D-03 (Major) | Abstract and Conclusions elsewhere say "heterostructures"; p.15 states the AFM limit; 0.96 against 1.54 nm is at one growth setting | partly | growth-setting objection withdrawn from D-03; Major kept, because the closing sentence attributes the smoothness to "ultrathin MoSi" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 judged on a boundary and cause its sentence does not state | Supported, no severity | group_D, synthesis, methods, claims.json | D-02 | yes |
| 2 | B-01 block gave two incompatible thicknesses for the 4.08-nm film | 6.3 nm only | group_B | B-01 | no |
| 3 | Sq differences misstated | 0.07–0.10 nm; heading now says "one value", since the paper does not state the number of images | group_A, synthesis | A-04 | no |
| 4 | Authors' replies missing for C-04, B-01, B-05, D-03 | Added | group_B, group_C, group_D, synthesis | those | no |
| 5 | Growth-power change presented without saying 0.96 and 1.54 nm share a setting | Stated | group_B, group_D, synthesis | B-04, D-03 | no |
| 6 | Erbe et al.'s thickness series described as "about Mo75–83" | It is Mo0.69Si0.31 | group_B, ref_27, citations.json | B-09 | no |
| 7 | B-08 quoted a sentence that is literally true, while the verdict judged the inference after it | Claim text is now that inference | registry, group_B, claims.json | B-08 | no |
| 8 | B-04 confidence too high for a judgement experts could weigh differently | Medium | group_B, synthesis, claims.json | B-04 | no |
| 9 | C-07 residual values; B-05 0.96-nm residual | Restated | group_C, group_B | C-07, B-05 | no |
| 10 | Broken figure path in group_B; short names in Appendix A and B | Fixed | group_B, group_E, synthesis | E-02 to E-10 | no |

Final sweep: no source was marked as an error, so none remains in use in any phase file.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 to C-011 were read as abstracts only. Statements marked in the files as field knowledge or unverified judgement rest on no source.
