# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, but not the reasoning that produced them)
Web access: yes

## 1. Sources

Outside sources found by searching every phase file: C-001 to C-013, no others. The paper's own reference list (43 entries) was record-checked in Phase 1; only the references the review relies on carry citation ids. `verify_citations.py` on `citations.json`: 12 matches, 1 without identifier (C-011). Sources on which a Major finding or a Contradicted verdict rests (C-001, C-002, C-003, C-004, C-005, C-007) were reopened from the downloaded full texts, and every quotation the review attributes to them was matched in the source text (normalised for line breaks and hyphenation). The quotations for C-006 and C-012 were matched in the same way.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Xu X Y et al., PRB 112, 125163 (2025) [ref. 39] | full_text | error | other | patched: title in 04_references/ref_39.md abridged ("NMR study of spin supersolid phases in Na2BaCo(PO4)2"); full title from the Crossref record now used. Content and every quotation confirmed; no verdict affected |
| C-008 | Beeman and Pincus, Phys. Rev. 166, 359 (1968) | metadata | could not open | — | record confirmed by Crossref; publisher page returned 403. Stays unverified and marked so in the synthesis (I-3); D-08 rests on the paper's Fig. 5, not on this source |
| C-009 | Clogston and Jaccarino, Phys. Rev. 121, 1357 (1961) | metadata | could not open | — | record confirmed; stays unverified; used only for the Minor E-01 |
| C-010 | Xu X H et al., Chem. Mater. 36, 4157 (2024) [ref. 30] | metadata | could not open | — | record confirmed; no verdict rests on it |
| C-011 | Lu, Yin and Wang, to be published [ref. 37] | none | could not open | — | unpublished; A-01 stays Cannot Evaluate |
| C-013 | Cui Y et al., Science 380, 1179 (2023) [ref. 38] | metadata | could not open | — | record confirmed (doi:10.1126/science.adc9487); B-03 rests on the paper's data |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-012 (7 sources). C-007 is valid, but the review's sentence in I-6 and E-08 generalised the source's fit for Ba8CoNb6O24 to "the S = 1/2 triangular antiferromagnet"; it now names the material (source: "in the S = 1/2 system the phase boundary is fitted rather well … by the form Tm (H) ∝ (Hs − H)1/2").

## 2. Numbers

Fig. 5, Fig. 6, Fig. 7 and Fig. 8 were looked at again because Major findings rest on values read from them; the readings agree with the blocks (Fig. 8: 15 points, 0.38 at 10 T, 0.675 at 15.5 T, 0.76 at 18 T, 0.91 at 20 T, bars ≈ ± 0.04; Fig. 5: 8 T ≈ 9 s⁻¹ at 1.0 K and ≈ 0.6 s⁻¹ at 0.3 K, 6 T ≈ 4 and 0.9 s⁻¹ at 1.0 and 0.4 K, fit line ≈ 9 to 800 s⁻¹ over 1.0–2.3 K; Fig. 7(b) inset: 13.5, 17, 22, 28 K at 20–26 T).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-3 (Major) | activated ratio ≈ 4 × 10^7 | 3.98 × 10^7 | exp[7.5 × (1/0.3 − 1/1.0)] = exp(17.5) | yes |
| D-08, I-3 | α ≈ 2.2 (8 T), ≈ 1.6 (6 T) | 2.25; 1.63 | ln 15 / ln 3.33; ln(4/0.9) / ln 2.5 | yes |
| E-08, I-6 (Major) | slope 2.43 K/T, zero at 14.7 T, g ≈ 3.6, Δ(20 T) ≈ 4.9 K | 2.425 K/T; 14.70 T; 3.61; 4.85 K | Sxy = 48.5, Sxx = 20 for (20, 13.5), (22, 17), (24, 22), (26, 28); 23 − 20.125/2.425; 2.425/0.6717; 2.425 × 2 | yes |
| E-03, I-4 (Major) | finite-difference slopes 0.038 … 0.015 per T | 0.0375, 0.045, 0.0775, 0.0633, 0.0625, 0.0375, 0.034, 0.075, 0.0225, 0.0125, 0.015 | differences of the Fig. 8 values over 4–6, …, 24–26 T | yes |
| E-03 | slope errors ± 0.02–0.04; dip 0.025–0.03 ± 0.04 | ± 0.023–0.038; ± 0.036–0.040 | √2 × 0.04 / ΔH for ΔH = 2.5, 2, 1.5 T; quadrature of two slopes | yes |
| E-04, I-4 (Major) | 0.38 vs 1/3 is 1.2σ | 1.2σ | (0.38 − 0.333)/0.04 | yes |
| E-01, I-4 (orbital correction) | M/Ms 0.38, 0.70, 0.95, 1.00 at 10, 15.5, 20, 24 T | 0.379, 0.696, 0.948, 0.995 | Δforb = 0.0057 × 17.235 × H MHz; (x·12.0 − Δforb)/(12.0 − 2.55) | yes |
| E-05 (Contradicted) | maximum slope at 8–10 T, 0.078 per T | 0.0775 | (0.38 − 0.225)/2 | yes |
| D-04 (Contradicted) | differences 0.9–1.0 K | 0.9, 0.9, 1.0 K | 2.5 − 1.6; 3.1 − 2.2; 4.0 − 3.0 | yes |
| B-04 (Contradicted) | θCW/TN = 29 | 29.1 | 52.3/1.8 | yes |
| Random: C-03 | Δ ≲ 0.65 K (2 T), 1.2 K (1 T) | 0.651 K; 1.15 K | ln 3.2/(1/0.4 − 1/1.4); ln 1.54/(1 − 1/1.6) | yes |
| Random: D-07 | Δ ≈ 7.9 K | 7.94 K | ln(800/9)/(1 − 1/2.3) | yes |
| Random: E-02 | 0.10 ± 0.057 | ± 0.0566 | √2 × 0.04 | yes |
| Random: F-04 | Zeeman energy ≈ 1 K at 0.5 T | 1.0–1.3 K | g μB H/kB = (3–4) × 0.672 × 0.5 | yes |
| Random: C-01 | broadening ≈ 20–40 % | 20–40 % | 0.12/0.10, 0.14/0.10 | yes |

Note on E-08: the Zeeman-line extrapolation assumes Δ = gμB(H − Hs); the 20–26 T values are convex, and the 20–22 T slope alone (1.75 K/T) extrapolates to ≈ 12.3 T, so the conclusion that the gap does not single out 18 T holds either way. The wording "the gap does not point to 18 T" was replaced by what the data show: a change between 18 and 20 T.

## 3. Quotations

All 41 claim texts were matched mechanically by `build_claims.py`: 34 exact, 4 matched as words only (A-03, B-01, B-03, C-02) and 3 not found (A-02, E-06, E-07). All seven were checked by hand against `paper_plain.txt`: each is verbatim; the misses come from subscripts split by the extraction ("31 P", "Kn (T )", "θCW ", "1/T1 "), a stray "p" in A-02 from the equation layout, and figure-axis text interleaved in the line after E-06 ("2/3 MS") and E-07 ("corresponding field regions"). Every other quotation from the paper in 06_synthesis.md, 05_methods.md and 03_scrutiny was matched by a normalised search; those with an ellipsis (Fig. 3 caption "peaked feature … is seen at three fields", Fig. 9 caption "AFM2 … the 1/3-plateau", Sec. V B "polycrystalline nature … difficult to determine the phase boundaries precisely") were checked by hand and are correct. Two phrases set in quotation marks were not paper text: "gapless AFM1 versus gapped AFM2" (06_synthesis.md I-3, 05_methods.md Topic 2) and "gapless versus gapped" (D-08); they were rewritten without quotation marks. All quotations from the sources were matched in the downloaded texts.

## 4. Consistency

`build_claims.py --write` rebuilt `claims.json` from the registry and blocks: 0 problems. Appendix A of the synthesis was compared with `claims.json` row by row (tier, verdict, severity, confidence): no differences in 41 rows. The headline table (§9) lists the 10 headline claims of the registry. One inconsistency between files was found and fixed: §6 of the synthesis said all 39 reference records match, while the Phase 1 log records 43 references, of which refs. 10, 29 and 36 were not found as cited and ref. 37 is unpublished.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The abstract's next sentence says the order "is suppressed around 4 T", so 0.5–4 T names the region studied; a sharp 1/T1 peak at TN is the standard NMR signature of a transition | partly: the range point is weakened by the next sentence, but the review also finds a peak only at 0.5 T, a broad maximum at 1 T, a shoulder at 2 T, and no line-shape analysis below TN, so order vs freezing is open (I-1, C-01 block) | none | — |
| C-05 | "suggesting" and "candidate" are hedged; the paper says "further confirmation would require single-crystal measurements" and "powder NMR alone cannot determine the precise spin configurations" (Sec. III B, Sec. VI) | yes, in I-1: the caveat covers confirmation, not the absence of any specific evidence; the paper's own ab-plane argument (Sec. IV B) removes the U(1) symmetry a supersolid needs, ref. 41 does not concern supersolids, and ref. 39's identification used spectra. The abstract carries the suggestion without the caveat | none | — |
| D-01 | Fig. 6(a) is a compressed overview in which even the 8 T splitting is not resolved, so single lines at 6 and 18 T do not show absence; Fig. 9 gives spectral TN at 10–13.5 T | partly: answered with evidence in Phase 7. The objection is right about Fig. 6(a), and the review's wording was corrected; but no spectrum showing splitting at 6 or 18 T is given, and the paper gives three ranges (6–18, 4–18, 5–18 T), so the range of the claim exceeds the data | answered with evidence (wording of I-2, D-01 and Methods Topic 1 corrected) | — |
| D-08 | The 6–8 T points below 1 K sit near the phase boundary and may be dominated by impurity relaxation or spin diffusion; the 10–18 T drops of two to three decades are robust | yes, in the D-08 block (alternatives: impurity relaxation below 1 K) and I-3; even so the Summary's "5 T to 18 T" includes 6–8 T, and no data below 1 K exist at 10–18 T, so a full gap is not shown | none | — |
| E-03 | The paper states the derivative is "only as a guide to the eye" and "should be taken as qualitative" (Sec. VI, p. 5) | yes, in I-4: the caveat concerns the precision of positions; the abstract and Summary still treat the 15.5 T feature as real and assign it to 2/3, and finite differences do not resolve it within the plotted bars | none | — |
| E-04 | Δf/Δf(26 T) crosses 1/3 and 2/3 at ≈ 10 and 15.5 T, as the dashed lines in Fig. 8 show | yes, in I-4: M(10 T) and M(15.5 T) are confirmed; what fails is the existence of the second feature | none | — |
| E-05 | In a powder with anisotropic g a single-crystal plateau is smeared, so the slope maximum near M = 1/3 can mark entry into the 1/3 phase | partly: the review's reply that smearing "cannot turn it into the slope maximum at the plateau's own M" was overstated. Answered with evidence: smearing would leave the powder data silent on a plateau, while the claim states a stabilization of the measured magnetization at 10 T, where Fig. 8 shows it changing fastest (finite-difference maximum 0.078 per T at 8–10 T). Contradicted stands for the claim as written; a single-crystal plateau stays open | answered with evidence (wording of I-5 and E-05 corrected) | — |
| E-07 | Sec. V B concedes that "the transition fields among the 1/3-plateau, the 2/3-plateau, and the fully polarized phases are not determined", and Sec. VI asks for magnetization to verify the 2/3 phase | yes, in I-5: the introduction states the plateaus as revealed and tied to gaps without these caveats, and the gap is uniform over 8–18 T | none | — |
| E-08 | HC2 ≈ 18 T is only "suggested", the paper concedes the boundaries are not precisely determined in a powder, and an ordered phase at 15.5 T with FP above 20 T requires a transition in between | partly: the review accepts an approach to saturation between ≈ 18 and 22 T; the claim as written puts the QPT at the 18 T feature, which lies in the steepest rise (0.075 per T at 18–20 T), while the paper's own Fig. 9 caption puts FP "above 20 T", and no TN is measured at 15.5–20 T | none (wording on the gap extrapolation made precise) | — |

Re-rating on the rubric's tests alone: C-01, C-05, D-01, E-03, E-04 and E-08 are headline claims that hold only in a narrower form, which the rubric makes Major. D-08, E-05 and E-07 are not headline claims, but each narrows a conclusion that the introduction or Summary states without a caveat (a gapped high-field phase from 5 T; 1/3 and 2/3 plateaus tied to gaps), so Major stands. No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Title of ref. 39 abridged in the deep-dive | Full title from the Crossref record; C-001 status corrected (error class "other"; set by the main review after Phase 7, since the source itself was right) | 04_references/ref_39.md, citations.json, 06_synthesis.md (Appendix B) | C-05, C-01, F-03 (none in substance) | no |
| 2 | §6 of the synthesis said all 39 reference records match | Rewritten to the Phase 1 record: 43 references, 39 found and matching on first author and year (ref. 42 wrong authors, ref. 43 journal unconfirmed), refs. 10, 29, 36 not found as cited, ref. 37 unpublished | 06_synthesis.md | none | no |
| 3 | Fig. 6(a) single lines at 6 and 18 T presented as evidence against splitting, although the 8 T line is not resolved on that scale either | Restated as: splitting at 6 and 18 T not demonstrated | 06_synthesis.md (I-2), 03_scrutiny/group_D.md (D-01), 05_methods.md (Topic 1) | D-01 | no |
| 4 | Overstated claim that powder averaging cannot place a slope maximum at the plateau's M | Restated: smearing would leave the powder data silent; the measured M at 10 T is changing fastest | 06_synthesis.md (I-5), 03_scrutiny/group_E.md (E-05) | E-05 | no |
| 5 | C-007 generalised from a fit for Ba8CoNb6O24 to the S = 1/2 TLAFM; "the gap does not point to 18 T" stronger than the data | Names the material; states that the gap change lies between 18 and 20 T and the assumption behind the extrapolation | 06_synthesis.md (I-6), 03_scrutiny/group_E.md (E-08) | E-08 | no |
| 6 | Paraphrases in quotation marks ("gapless AFM1 versus gapped AFM2", "gapless versus gapped") | Quotation marks removed, wording kept | 06_synthesis.md (I-3), 05_methods.md (Topic 2), 03_scrutiny/group_D.md (D-08) | D-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001's error concerned its title only; the source as now cited supports every statement attached to it, and the abridged title no longer occurs in any file.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 (Beeman and Pincus): magnon processes give power-law 1/T1 (I-3, D-08, checklist P-25, Methods Topic 2); marked unverified in the synthesis; D-08 rests on Fig. 5.
- C-009 (Clogston and Jaccarino): K–χ linearity as the standard check (E-01, checklist P-26, Methods Topic 3); background only.
- C-010 (ref. 30): background for Rb2Co2(SeO3)3; no verdict rests on it.
- C-011 (ref. 37): the structure; A-01 is Cannot Evaluate.
- C-013 (ref. 38): the paper's citation for SRO in quasi-2D systems (B-03); B-03 rests on the paper's data.
No Contradicted verdict and no Critical severity rests on an unverified source.
