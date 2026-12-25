# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's files, without the reasoning that produced them; same model and effort)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Nambu et al., PRB 79, 214108 (ref. [45]) | abstract | error | unsupported | The review said the abstract discusses no stacking fault; it reports a partial superlattice-like stacking fault. E-08 re-judged, E-01 updated, synthesis and ref_45 corrected. |
| C-014 | Rodriguez-Carvajal, Physica B 192, 55 (checklist only) | metadata | could not open | — | Left unverified; used only as judgement. |
| C-015 | Suter and Wojek, Physics Procedia 30, 69 (checklist only) | abstract | could not open (does not state the benchmark) | — | Left unverified; used only as judgement. |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-012, C-013 (10 sources).

Record lookup: 9 matched; C-003, C-005, C-007 and C-014 were rate-limited (HTTP 429) and were confirmed by title, venue and volume through OpenAlex. Quotations were compared with the OpenAlex abstracts (C-003 to C-009, C-013; spacing and LaTeX markup aside), the opened full texts (C-001, C-002) and the saved article page (C-012). C-001 (text and Fig. 6) and C-002 (text and SM Figs. S4, S5) were re-read for the statements attributed to them.

Ref. [31] of the paper (not cited by the review): the DOI inferred for it returned no record and a title search found none; the review had said no identifier was located.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | 7.162 Å | 7.1625 Å | sqrt((5.5182/√3)² + (19.2447/3)²) | yes |
| B-06 | χ0 ≈ −2.6e-4 (ab), −8.7e-4 (c) | −2.8 to −3.2e-4, −9.0e-4 | χ(300 K) read from Fig. 3(a,b) minus µ²/8/(300 − Θ) | yes, within reading error |
| B-04 | |D| 60-75 K for 28 K | 62-74 K | Schottky maxima at 0.377 D and 0.449 D (numerical) | yes |
| B-04 | |D| ≤ about 31 K | 31 K | D = −2(Θc − Θab) | yes, only for isotropic exchange (wording fixed) |
| B-08 | 11.4, 13.9 | 11.40, 13.90 | 70.7/6.2, 86.2/6.2 | yes |
| D-02 | 0.044 in H; 0.077 = √3 × 0.044 | 0.0444; 0.0769 | pixel width of the red curve in Fig. 5(a) at 600 dpi | yes |
| D-05, I-1 | ±0.098 Å⁻¹; in-plane 0.10 Å⁻¹ | same | 0.3 × 2π/19.21; 0.044 × 2.28 | yes |
| D-11 | 0.012 and 0.004-0.005 above background | 0.011, 0.005 | Fig. 5(c) insets | yes |
| E-02/E-03 cancellation | phases 2π/3, 0, −2π/3 | same | k·r for offsets (2/3,1/3), (−1/3,1/3), (−1/3,−2/3) | yes, for the commensurate 120° state |
| B-07 | A: about 1.3; B: 1.05-1.1; H‖c B about 20% above A | 1.29; 1.08-1.10; 21% | Fig. 3 | yes |
| C-02, C-03 | Vmag 1.5, 6, 20, 59% | same | Fig. 4(b) | yes |

New estimates added in this phase (D-07 collinear moment 3.1 or 2.7 µB; D-08 nearest-layer modulation under 10%) are review derivations.

## 3. Quotations

All 40 claim texts were matched mechanically: 32 exactly, 6 as words only (A-01, B-01, B-12, E-02, E-03, E-06; symbols), 2 not found (B-05, D-08). B-05 and D-08 were checked by hand against the text: both are verbatim apart from line-break hyphenation. Page locations were wrong for C-02, C-04, D-06, D-07, D-08, D-10, D-11, E-01, E-02, E-03, E-04, E-07 and E-08 and were corrected.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | Both of the paper's samples show χab > χc; [46] is a preprint whose g values disagree between methods | yes (Topic 3.2, I-4) | none; Major kept because the in-plane moment assumption of the powder fit rests on this sign | — |
| C-03 | Zero-field relaxation is still enhanced at 6.25-6.5 K, so correlations above TN are seen | no | answered in part: added to C-03; the separate 7 K scale is still not resolved, verdict and severity kept | — |
| D-06 | Discrete 3D Bragg peaks cannot give a continuous asymmetric tail, and the L scan has no peak at L = 0, whatever the moment direction | no | verdict lowered to Supported, severity removed | Fig. 5(b), 5(c), p.6 and Fig. S2: the conclusion survives for any long-range single-k 3D order, not only the two refined models |
| D-07 | The claim is "well described", and a one-parameter fit with a physical moment does describe the data; uniqueness is not claimed by those words | no | verdict lowered to Supported, severity removed; uniqueness stays under D-08 | Fig. 5(c) and p.6-7 (widths fixed to (003), M the only magnetic parameter, M = 2.2(3) µB): the description holds |
| D-08 | A fully uncorrelated model fits, and the paper admits the length is not determined | yes | none; the title, abstract and conclusion go on to say "vanishing" | — |
| E-01 | Narrow, well-fitted reflections and very different ion sizes argue against disorder | no | verdict changed to Partially Supported; Major kept, since average refinement does not exclude faults (cf. C-006) | — |
| E-02 | [34] states long-range order with Bragg peaks | partly | verdict changed to Partially Supported; Major kept, since E-03 needs coherent stacking | — |
| E-03 | The sentence says only "is associated with" | yes | none | — |
| E-04 | A finite-temperature transition in a layered Heisenberg magnet is usually attributed to weaker couplings | yes (nothing measures them) | none | — |
| E-06 | A "platform for exploring" does not require exactly zero coherence | partly | none; Major kept for a headline claim that holds in a narrower form | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Abstract of [45] said to report no stacking fault; it reports one | Rewritten | group_E, ref_45, ref_44, synthesis, citations | E-08, E-01 | E-08 Unsupported → Partially Supported |
| 2 | Untested-model objection did not bear on the 3D exclusion | Re-judged | group_D, synthesis, methods | D-06 | Partially Supported/Major → Supported; confidence High → Medium |
| 3 | "Well described" judged as if uniqueness were claimed; "fit does not single out 120° spins" ignored the moment size; angular factor wrongly said to be absorbed by M | Re-judged; text fixed | group_D, synthesis, methods | D-07 | Partially Supported/Major → Supported |
| 4 | Stacking-fault finding stronger than the evidence allows | Narrower statement given | group_E, synthesis | E-01 | Unsupported → Partially Supported |
| 5 | Long-range order stated in [34] omitted | Added | group_E, ref_34, synthesis | E-02 | Unsupported → Partially Supported |
| 6 | Rods in K compound used as evidence of weak static correlation although their authors attribute them to inelastic scattering | Reworded; nearest-layer estimate added | group_D | D-08 | no |
| 7 | Zero-field relaxation above TN said not to show correlations | Added Fig. 4(c,e) | group_C, synthesis | C-03 | no |
| 8 | |D| bound given without its isotropic-exchange assumption | Assumption stated | group_B, synthesis | B-04 | no |
| 9 | "Spike slightly above the hump"; fit range 2-5 K | About as high as the hump; 2-5.5 K | group_B | B-01, B-05 | no |
| 10 | Page locations; ref. [31] record note | Corrected | registry, blocks, extraction, checklist, synthesis | listed in section 3 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 and C-015, used only as benchmarks for checklist items P-23 and P-24, which are treated as judgement. No verdict or severity rests on them.
