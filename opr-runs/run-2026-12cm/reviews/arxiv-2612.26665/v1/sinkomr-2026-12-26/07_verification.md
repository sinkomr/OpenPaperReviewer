# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup on `citations.json`: 7 of 7 match. Sources behind Critical and Major findings and Contradicted verdicts (C-001 to C-005) were opened again (C-005 at abstract level, via OpenAlex); the recorded quotations of C-006 and C-007 match the downloaded texts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Jung et al. 2002 | full_text (preprint) | error | unsupported | The review said most of the two-fold signal follows field against current "as in bulk". In the source the longitudinal MR (H ∥ a) is the largest. E-01, C-06 and I-3 redone. |
| C-003 | Hinlopen et al. 2022 | full_text (preprint) | error | unsupported | The review said the source gives no support for enhanced scattering at sharp corners. Appendix C says corners "could manifest in locally enhanced scattering rates or masses". D-03 re-judged. |
| C-004 | Müller et al. 2026 | full_text (preprint) | error | unsupported | α ≈ 2 is given below 20 K (RRR above 90), not below about 10 K; sharp edges and impeded orbital motion are not presented as unrelated. A-02, A-03, D-03, I-1 and ref_6 corrected. |

Valid: C-002, C-005, C-006, C-007 (4 sources). The three sources above are used with the corrected statements and have status corrected.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 | channel 2 share 0.098 | 0.0981 | 1.64×10^20×5710 / (7.8×10^21×1104 + 1.64×10^20×5710) | yes |
| D-06, I-1 | 11 % with channel 2 off; 17 % at most | 10.9 %; 17.4 % | 1/(1−f)−1; maximum at 7 T over the circle (σxx−f/2)²+σxy² ≤ (f/2)² added to a Drude channel 1 | numbers yes; wording no (see corrections) |
| D-06 | share needed for 65 % | about 0.30 | same maximisation, f varied (0.30 gives 68 %) | added |
| D-06, Topic 4 | two-band MR 6 % (5 K), 0.5 % (55 K); Rs(0) 0.172, 0.377 Ω | 6.3 %, 0.54 %; 0.172, 0.377 Ω | parallel Drude tensors, d = 38 nm | yes |
| C-04, I-3 | MR(90°)/MR(0°) 0.59, 0.81, 0.41 | 0.59, 0.81, 0.41 | 38.5/65; 48/59; 23/56 | yes |
| E-07, E-08 | Fig. 5 curves are exp[−(4πη sin θ)²] | 0.069 and 0.824 at 90° | η = 0.13 and 0.035; matches Fig. 5 | yes |
| I-3, E-01 | 33 and 11 points; bulk ratio 0.81 | 33, 11; 0.81 | Fig. 3; 0.127/0.157 from Jung Fig. 2 | yes |
| C-09, Topic 3 | four-fold/two-fold at 7 T 0.12, 0.15, 0.13, 0.06 | 0.12, 0.15, 0.14, 0.06 | rerun of the digitization | yes; low fields had not been fitted |
| C-09 (new) | θ⊥ four-fold/two-fold, MR % | 0.37/0.38, 0.52/0.13, 0.56/0.47, 0.57/1.24 at 1–4 T | harmonic fit of curves digitized from Fig. 3d, rms ≤ 0.07 | added |
| D-08 | μ2B = 1.86 | 1.86 | 0.266×7 | yes |
| E-09 | 402, 251, 405, 127 nm | 401.5, 251.5, 405, 127 | 1/(1/lf+1/rc) | yes |
| E-04 | 2°, 7° at 7 T | 1.9°, 6.9° | asin(d/2rc) | yes |
| C-13 | MR ratio 0.75 to 0.89 | 0.75, 0.82, 0.86, 0.89 | Fig. 4 at 0° | yes |

## 3. Quotations

All 45 claim texts were matched against the paper's text: 37 exact and 3 by words only (C-08, E-03, E-10: page numbers inside the sentence). The other five (A-01, A-02, B-06, C-13, D-02) failed on formulas, hyphenation or interleaved symbols; each was checked by hand and is verbatim, with "…" where a formula is left out. One quoted phrase in the synthesis summary was not verbatim ("in-plane isotropy and homogeneity") and was corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Before the corrections the rebuild was identical to the file. After them, the 45 rows of the synthesis table agree with `claims.json` in tier, verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | "Dominant" means dominant among carriers for the linear term; carrier 1 is masked (p. 9); the two-band fit is a first approximation (p. 4) | partly | answered with evidence: even the most favourable relaxation-time response of channel 2 gives 17 %; 65 % needs three times its share | — |
| D-09 (Critical) | Worded "are considered to be"; bulk crystals also show non-saturating MR | yes | none | — |
| E-07 (Critical) | Body and conclusion say "may" (pp. 10, 12) | partly: the abstract says "accounted for", and no narrower form is supported by Fig. 5 | severity kept; confidence High → Medium, since the angle definition rests on an abstract | — |
| C-04 (Major) | Fig. S5 may fit an offset plus a cosine; "∝" is loose wording | yes | none: the stated proportionality fails in Figs. 2–4 | — |
| C-09 (Major) | The four-fold term is visible in θ⊥ up to 4 T (p. 6, Figs. 3c,d) | no: only 7 T had been judged | verdict raised to Supported after fitting 1–4 T | p. 6 and Fig. 3c,d: four-fold equals or exceeds two-fold at 1–3 T |
| C-12 (Major) | Two geometries and two pieces agree | yes, I-4 | none | — |
| D-01 (Major) | Same fine structure from all contact geometries (p. 7) | yes | none | — |
| D-03 (Major) | "Can lead to" is a possibility, and the cited work raises it | no, the review said the opposite | verdict raised to Partially Supported; severity kept, as D-09 needs the link shown for CaVO3 | C-003 App. C supports only the possibility |
| E-01 (Major) | Films differ from bulk, where longitudinal MR is largest | no | answered with evidence: the paper itself ascribes the transverse–longitudinal difference to the Lorentz force (p. 10), not to size effects | — |
| E-02 (Major) | lf ≫ d, so surfaces must matter (p. 10) | yes | none | — |
| E-06 (Major) | Worded "suggests"; the symmetry matches | partly: the abstract says "accounted for" | text revised for the clear four-fold term; verdict and severity kept | — |
| E-08 (Major) | For B normal to the film, orbits lie in the film plane, so incidence is grazing | partly | answered: states with velocity along the normal still hit the surfaces at many angles | — |
| E-10 (Major) | Offered only as "may" for a small cusp; no abstract claim depends on it | no | severity lowered to Minor | p. 11 "may be attributed"; p. 12 "may originate": the headline statements (abstract) name only Fermi surface and surface scattering |
| F-02 (Major) | "Can induce" is modest | yes | none: "demonstrate" still needs a varied cause | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 17 % bound was described as holding for "any" Hall term or tensor up to the zero-field size; under that wording the maximum would be about 30 % | Condition stated: relaxation-time response on a four-fold sheet, ordinary first channel | group_D, synthesis | D-06 | no |
| 2 | C-09 judged from 7 T only; four-fold said not to be established | Low-field harmonics added | group_C, group_E, Topic 3, synthesis | C-09, E-06 | C-09 Partially Supported (Major) → Supported |
| 3 | Source C-003 misdescribed on sharp corners | D-03 rewritten; C-003 quotation replaced | group_D, ref_11, synthesis, citations | D-03, D-09 | D-03 Unsupported → Partially Supported |
| 4 | Source C-001 misused: "as in bulk" | Bulk ordering stated as the reverse | group_C, group_E, ref_9, synthesis, citations | C-06, E-01 | no |
| 5 | Source C-004 misreported (temperature; relation of sharp edges to impeded motion) | Corrected | group_A, group_D, ref_6, synthesis, citations | A-02, A-03, D-03 | no |
| 6 | E-10 rated Major | Minor; issue removed from section 3 | group_E, synthesis | E-10 | severity only |
| 7 | E-07 confidence High on an abstract-only source | Medium | group_E, synthesis | E-07 | confidence only |
| 8 | Non-verbatim phrase in the synthesis | Corrected | synthesis | C-12 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source in the form marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-005 was read as abstract only; C-001 to C-004 and C-006 as preprints. Refs. [22] and [23] of the paper could not be opened; no finding rests on them.
