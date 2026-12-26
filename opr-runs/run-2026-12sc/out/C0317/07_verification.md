# Verification log

Done in a fresh context: yes. A separate agent with the phase files, the paper and the source copies, but not the reasoning behind the review.
Web access: yes

## 1. Sources

No source was found to be in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-014 (14 sources).

What was checked in this phase:

- Records: all 14 identifiers were looked up with `verify_citations.py`; all match (for C-010 the reference text had no title at first; it was added from the record).
- C-009 ([41]): marked unverified before this phase. doi:10.1038/s41467-025-67766-6 returns "Fast superconducting qubit control with subharmonic drives", Xia et al., Nature Communications 17, article 1024, published online 2025. Title and author surnames match the copy read (arXiv:2306.10162v2) and the paper's entry [41]. Status set to confirmed.
- C-012 ([37]): journal record found as doi:10.1103/zdpg-mhpc.
- Quotations: each recorded supporting quotation was found mechanically in the arXiv copy named for it. No Critical or Major finding and no Contradicted verdict rests on an outside source, so the sources were not reread beyond this. Published versions were not opened.
- The paper's background references listed in Phase 1 Part B are not cited by the review as support and have no entry.

## 2. Numbers

The reviewer's model was re-implemented in a second script (same equations: (S80)-(S81), Table S2 values, four transmon and two cavity levels), with and without the measured dephasing. The original scripts are not part of this folder.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, C-07 | T1 = 0.99, 1.47, 2.99 ms at 48, 65, 133 kHz | 0.986, 1.467, 2.990 (dephasing on: 0.983, 1.463, 2.985) | slowest Liouvillian eigenvalue | yes |
| C-06 | 6.9 ms at nth = 0 | 6.86 ms | same | yes |
| C-07 | f 0.54, g 0.44, h 0.013 | 0.540, 0.436, 0.013 | zero eigenvector | yes |
| C-07 | end −1.90, g −2.37, f +1.2 mV | −1.90, −2.375, +1.15 (first point +1.26) | pixel positions on a 600 dpi render of p.4, 202 px per mV | yes |
| C-07 | f population 0.12 ± 0.03 | 0.13 with trace end values; 0.11 with the Fig. 3f axis marks (−2.3, +1.3) | (end − g)/(f − g) | yes |
| C-07 | up about 55 s⁻¹, down about 400 s⁻¹ | 50-60 and 390-400 s⁻¹ | p_f/T1 and (1 − p_f)/T1, T1 = 2.22 ms | yes |
| C-07 | model rates about 190 and 120 s⁻¹ | 187 and 122 s⁻¹ | nth κge; κef κge/κgain | yes |
| B-05 | gain width κb/2 ≈ 429 kHz | 428.3 kHz | derived: offset δ in the pump shifts 2ωp by 2δ, so 1/(1 + (4δ/κb)²); also the eigenvalues of the \|e0⟩-\|f1⟩ pair with cavity loss | yes |
| B-06 | 830 kHz; 0.59 ms at 1 MHz | 828 kHz; 0.587 ms | full model at 155 kHz | yes |
| G-05 | E3 = 0.00024 % and 0.00025 % | 0.000238 % and 0.000254 % | 3E²(1−E) + E³ with E = 0.089 %, 0.092 % | yes |
| G-05, G-06 | E3 about 0.001 % at zero gain; Vp −50.7 % and −50.05 % | read from Figs. S12b, S14b (pp.40, 42) | figure reading | yes |
| C-03 | 1.07, 0.21, 1.96 ms | 1.07, 0.21, 1.96 ms | Eq. (3) | yes |
| C-10 | 38 % and 56 % | 38 %, 56 % | 0.279/0.202; 0.966/0.619 | yes |
| D-03 | shift about 7 MHz | 6.95 MHz | λ = √(χ/2α) = 0.0765; 4g/λ | yes |
| F-06 | peak about 16 ms near 330 kHz | 16.05 ms at 330 kHz | original script rerun | yes |
| E-04 | 0.53 %, 0.17 % | 0.53 %, 0.175 % | t/(3T2) | yes |

## 3. Quotations

All 49 claim texts were matched against the paper's text with `build_claims.py`: 41 matched exactly. A-03, A-04, B-01, B-03, C-01, D-01, F-04 and G-02 were not matched, because of symbols and column or page breaks. They were then compared with a second extraction, and their words agree with the paper. Page locations that were off by one were corrected (section 6). Other quotations inside the scrutiny blocks were not all compared.

## 4. Consistency

`claims.json` was built from the registry and the blocks; `build_claims.py` reports no problem. The synthesis table was updated for G-05 and G-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (Major) | nth is measured independently; the model has no free parameter and is within a factor of 1.35 at 133 kHz; p.32-33 attributes the rest to excitations out of the g-f states | partly | answered with evidence; Major and Unsupported kept | — |
| G-05 (was Major) | the sentence is true as written for the metrics; p.39 ties the advantage to κgain ≫ χ; the backaction advantage is the point of the gain and holds | partly | severity lowered to Minor | p.39 "This advantage requires κgain ≫ χ"; Figs. S11a, S12a, S13a: B and B3 fall with gain, so the advantage and the main-text use (p.6) stand; only the E3 comparison needs a caveat |
| G-06 (was Major) | the mechanism named is what Figs. S11a-S13a and S14a show; p.43 itself says E3 is below the undriven value over the whole simulated range | partly | severity lowered to Minor | p.43; Figs. S11a-S13a, S14a: the gain suppresses the propagation of loss errors, so the conclusion stands once "all three improvements" is narrowed |

Severity changes: G-05 and G-06 from Major to Minor. On the rubric's tests no conclusion about what the gain does for the logical qubit has to change; the E3 and Vp comparisons call for a correction and equal-resource references. The verdicts stay Partially Supported. The strength of the C-07 finding rests on the reading of Fig. 3d as a linear measure of the f population against the Fig. 3f reference marks; no level-resolved data exist to confirm that reading.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-05 claim text was a p.43 sentence that is literally true, while the block judged the p.39 inference | claim text and location replaced with the p.39 sentence | 02 | G-05 | no |
| 2 | G-05, G-06 rated Major | rated Minor; defence recorded; topic I-2 moved to the Minor points | 03 group G, 06 | G-05, G-06 | no (severity only) |
| 3 | G-06 block did not say that gain lowers E3 about fourfold against the same ancilla without gain | added; summary reworded | 03 group G | G-06 | no |
| 4 | Source for G-03 paraphrased as "bias approximately preserved" | "could be approximately preserved"; same nuance added to the synthesis | 03 group G, 06 | G-03 | no |
| 5 | C-07 did not answer the authors' likely reply | defence added; synthesis notes the p.32-33 explanation and that some thermal contribution is likely | 03 group C, 06 | C-07 | no |
| 6 | Page locations: "dominant limitation" is p.32, not p.33; D-06 is p.34; D-07 p.35; B-01's three contrasts p.31; G-07's leakage analysis p.38; Fig. S10 p.34 | corrected | 00, 02, 03 (B, C, D, G), 05, 06 | B-01, C-07, D-06, D-07, G-07 | no |
| 7 | C-009 listed as unverified | record confirmed; verification line set to all | 01, 04 ref_41, 06, run.json | E-01 | no |
| 8 | Figure caption did not say the time-axis labels were cropped | added | 06 | C-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: the cited works were read as arXiv versions, passages were located by text search, and the ancilla simulations of SI VI were not rerun.
