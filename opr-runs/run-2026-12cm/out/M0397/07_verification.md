# Verification log

Done in a fresh context: yes
Web access: yes

Scope: the synthesis, registry, scrutiny blocks and citation table; Figs. 3A, 4C, 5A–C, 6B, S3 and S5 re-read at 300–600 dpi; the model recomputed with a new script.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Irani et al. 2016 | full_text | error | other (quotation truncated to a fragment that supported nothing) | patched with the full sentence in citations.json and ref_32.md; verdicts unaffected |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources). Record lookup: 13 of 13 match. Full-text quotations were matched against the local copies (C-001 by hand, two-column layout); abstract quotations against the OpenAlex abstracts. The reference for C-005 was completed with its subtitle.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03, I-6 | max 0.67 G+ at Wi 5; min 0.21 G+ (0.37 as plotted) | 0.666 at 4.8; 0.207 at 250; 0.367 at 118 | Eq. 13 + σe at Wi/τ or Wi·τ, α 0.05, τ 2.4 s, G+ 360 Pa | yes |
| F-01, I-6 | exact law: 1.6 G+ at Wi 35; min 0.73 at 1900 | 1.607 at 35.3; 0.728 at 1890 | γ = W(Wi); σa/G+ = γ/(1+α·e^γ) | yes |
| F-01 | α about 0.3 needed | 0.675 G+ at α = 0.3 | same | yes |
| F-03 | upturn moves toward data | 347 → 1975 s⁻¹ | rate where σ regains σmax | yes |
| F-03 | rates 5.8× too high | 5.76 | τ² | yes |
| F-04 | 3 and 11 Pa vs 9 and 26 Pa | 3.1, 10.9; Fig. 5A 9, 26 | linear model at 10⁻³, 10⁻² s⁻¹ | yes |
| C-05 | G′ 2 to over 3×, G″ 3 to 10× | G′ 1.9×, 3.2×; G″ 7×, 12× | Fig. 3A at 10⁻², 10⁻¹ rad/s | no, corrected |
| E-03 | 50% at 3×10³, 20% at 10⁴ s⁻¹ | 39% at 2.4×10³, 14% at 6×10³, 29% at 1.1×10⁴, 26% at 1.8×10⁴, about 10% at 5×10⁴ | marker centres, Fig. 5A | no, corrected |
| E-05 | S5 high branch 20% below CR | 200 vs 250 Pa | Figs. S5, 5A | yes |
| E-06 | 25–35% below | 29%, 25%, 19% | 57/80, 86/114, 126/156 | no, corrected |
| E-09 | band rates 10 and 150–220 s⁻¹; "25× above onset" | 10–12 and 130–230 s⁻¹; 3× above the flat part's start | triangles, slopes of Fig. 5C | no, corrected |
| E-12 | τ0 varies 2–3 s; 25× with temperature | 2.0–3.1 s; 4.5/0.19 = 24 | Fig. 3C, 3D | yes |
| C-09 | 0.9 kBT per CH2 | 0.90 | 49/(2.48 × 22) | yes |

## 3. Quotations

build_claims.py: 41 of 45 claim texts found exactly. C-03, C-04, F-02 and F-03 contain subscripts or symbols the extraction garbles; each was checked by hand and is verbatim.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and claims.json after rebuilding. Counts: 23 Supported, 16 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate; 0 Critical, 8 Major, 14 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | At ω ≪ ω0 yielding matches the repulsive glass | partly | answered with evidence (G′, γy match at C = 8; G″ 2×); confidence to Medium | — |
| D-03 | G″ starts rising near 0.2, as in attractive glasses; two steps are clear near ω0 | yes | answered with evidence (rise is smooth from about 0.03) | — |
| E-03 | Curves nearly superimpose on the log axis; the model predicts a decaying residual | no | answered; confidence to Medium | — |
| E-04 | Slip at 0.5 s⁻¹ is above the stated onset γ̇a*; regime III matches a homogeneous control | no | slip objection withdrawn; high-rate gap stands | — |
| E-05 | Both stress-controlled sets skip the plateau, so the claim stands | no | severity lowered, Major to Minor | Fig. 5A (stars, grey bar) and Fig. S5 with caption, p. 40: both jump over about two decades; no headline conclusion rests on the jump stress |
| E-09 | The abstract says only "associated with"; slip explains departures from the lever rule | partly | answered in block and synthesis; Major kept for the gradient-banding reading (§IV) | — |
| E-12 | Five concentrations collapse at γ̇τ0 ≈ 1 | yes | answered with evidence (τ0 varies 1.6×) | — |
| F-01 | The solution is called approximate and Fig. 6B schematic | partly | answered: the text still matches its peak to 0.7 G+ (§III.F) and the abstract says "universal" | — |
| F-04 | The universal collapse is in the data (Fig. 5E) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Moduli ratios below ω0; C = 8 yielding reply missing | restated | group_C, 06 | C-05 | no |
| 2 | High-rate excess overstated | re-read values | 00, group_E, 06 | E-03 | no |
| 3 | Slip above the onset used against low-rate homogeneity | removed | group_E, 06 | E-04 | no |
| 4 | E-05 rated Major | Minor; moved to minor points; Major list renumbered | group_E, 05, 06 | E-05 | no |
| 5 | Local/macro offset overstated | 20–30% | group_E, 06 | E-06 | no |
| 6 | Band rates and distance from plateau start | corrected | 00, group_E, 06 | E-09 | no |
| 7 | F-03 judged Contradicted, though its sentence holds under the stated formulas; the error is in Figs. 6B and S6 | Partially Supported | group_F, 06 | F-03 | yes |
| 8 | D-03 did not say the 1.5 is the G″ peak | clarified | group_D, 06 | D-03 | no |
| 9 | C-004 quotation fragment | replaced; status corrected | citations, ref_32, 06 | G-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than C-004 with its corrected quotation.

## 7. Outcome

Citation verification: all (every entry in citations.json is confirmed or corrected; several on the abstract only).
Sources still unverified and the statements that rest on them: none in citations.json. The reference-form points ([10], [14], [23], [29], [66]) rest on registry records only, and the remark that DG usually denotes a double gap (05, Topic 1) is recollection and marked as such; neither carries a verdict.
