# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder, the paper and the source copies; claude-sonnet-5-6)
Web access: yes (record lookup by `verify_citations.py`; source contents checked against the copies saved during the review)

## 1. Sources

No source was found in error. Listed below are those not verified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Addiego et al. 2023 [35] | abstract | could not open (full text) | — | stays unverified; no verdict rests on it |
| C-008 | Read 1953 [33] | none | could not open | — | stays unverified; A-07 (Cosmetic) rests only on the date and title given in the reference list |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records C-001 to C-007 matched the lookup on first author, year and title; C-008 has no identifier. Quotations for C-001 to C-005 were matched against the saved full texts, and C-006 and the C-007 abstract likewise.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 | 7.4 nm | 7.38 nm | 0.515/(2 sin 2°) | yes |
| F-01 | 4.3 nm | 4.26 nm | 0.297/(2 sin 2°) | yes |
| B-04 | u_t = 16 pm; ω = 2.0° | 16.0 pm; 2.0° | (√3/12π)(5)(0.0698); q = 4π/(√3·5) = 1.451; 3q·u_t/2 = 0.0349 rad | yes |
| F-03 | 14.2 nm | 14.2 nm | 0.1946/0.01374 | yes |
| F-03 | 11–19 nm for 21.0 ± 0.2° | 11.3–19.0 nm | 0.1946/(0.987° or 0.587° in rad) | yes |
| E-01 | 0.15–0.2 C/m² | 0.15–0.22 | 2 × 3.7 × (0.02 to 0.03) | yes |
| E-03 | μ = 3.5×10⁻⁹ C/m | 3.54×10⁻⁹ | 8.85×10⁻¹² × 40 × 10 | yes |
| E-03 | transverse mode gives zero | zero | ∇·u = 0 and ∇² of sin(q·r)e^(−qz) = (−q² + q²) = 0 | yes |
| D-04 | 1.00/0.59 and 1.00/0.71 | read again from Fig. S10.1a,c | colours and legends checked on the page image | yes |
| B-03 | offset about 1–2 nm | about 1.3 nm | Fig. 2a at 500 dpi: red maximum about 60 px from the circulation centre, 5 nm bar 231 px | yes |
| F-01 | Fig. 4a cell 5.7–6.1 nm | about 5.5–5.9 nm | purple cell sides 105–114 px, 5 nm bar 96 px | yes, within reading error |
| C-02 | 7.5 pm peak, half width about 1.2 nm | 7.55 pm, about 1.2 nm | read from Fig. S7.4 | yes |

## 3. Quotations

All 38 claim texts were compared with the paper's text by `build_claims.py`: 36 exact, E-03 matching as words only (a page number falls inside the sentence) and B-01 not matched (a hyphen at a line break, "bi-crystal"). Both were checked by hand and are verbatim. Page locations of the claims behind Major and Critical findings were checked and are right.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table agreed with the blocks before the changes below, and was updated with them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | A 180° rotation changes the projection of a sample-linked tensor response onto the fixed optical frame (S10) | yes | none. For circular light at normal incidence and on-axis collection the two intensities from one spot cannot change, whatever the tensor | — |
| D-07 | Fig. 3h maps a real interfacial signal | yes | none; it survives only as an orientation-dependent dichroism map | — |
| D-08 | The odd term is a tensor projection, only "consistent with" a pseudoscalar | yes | none | — |
| B-05 | Fig. 2c is indicative only; current vorticity follows from bond tilt whatever the model (S8); ptychography shows the helices anyway | yes | none. The headline flag was reconsidered: the other headline claims do not depend on B-05, but the abstract states it as a result, so it stays headline and Critical | — |
| B-06 | Streamlines in the model do follow the tilted bonds (Fig. 2c) | yes: the model output is not the transfer to 200 keV beam electrons that the claim makes | none | — |
| C-01 | Vortical shifts persist to 4–5 nm with the same sense on both sides (S7.2, S7.3) | yes | answered with evidence; verdict and severity kept. Depth-resolution benchmark completed with 2.2 nm (C-004) | — |
| D-01 | A vortex would reverse on flipping; this one does not (Fig. 3c,f) | yes: a fixed scan–detector offset also survives flipping and no calibration is given | none | — |
| B-03 | The maps share period and cells; the helices are shown by ptychography | partly | severity Major → Minor | p.5: the helices "were directly confirmed, using TEM ptychography". The overlay is not their support, each rotation maximum lies inside a vortex cell, and B-04 uses only the amplitude, so every conclusion stands with a caveat on coincidence |
| F-01 | The rendering shows Nb columns, whose net has spacing a/√3, and the screw Burgers vectors are along ⟨10-10⟩ | no | verdict Partially Supported → Supported; severity removed | S2 pp.18–19 (b = a/√3, 4.3 nm), Fig. 4 caption (Nb atoms), S1 p.17 (b ∥ ⟨10-10⟩). 4.3 nm is comparable with 4.9 nm; the Fig. 4a label and the unexplained choice of b are presentation points |
| F-05 | The sentence contrasts the bonded oxide with a direct superposition of undistorted lattices; the paper's twists are not in the small-angle regime of the source | partly | verdict Contradicted → Partially Supported; confidence High → Medium; severity Major kept | p.6–7: the contrast with an undistorted superposition is shown by the dislocation network of Fig. S1.1 (F-04). The overgeneralisation about vdW stacks remains |
| G-01 | Bulk bonding gives screw networks and deep strain unlike vdW stacks | yes | none; a narrower statement stands | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 treated the 7.4 nm moiré of the full translation lattice as the geometric expectation, although the projected Nb net and the paper's own Burgers-vector direction give b = a/√3 | Block rewritten; issue removed from section 3; presentation points moved to section 4 | group_F, 06_synthesis, 05_methods | F-01 | yes: Partially Supported/Major → Supported |
| 2 | F-05 was Contradicted on a source covering only twist below 2°, although part of the sentence holds | Verdict and reasoning narrowed; issue retitled; the larger-angle statement marked as recollection | group_F, ref_A1, 06_synthesis | F-05, G-01 | yes: Contradicted → Partially Supported |
| 3 | B-03 rated Major although no conclusion depends on point-by-point coincidence | Severity lowered; issue moved to section 4; later issues renumbered | group_B, 06_synthesis | B-03 | severity only |
| 4 | Depth-resolution benchmark given as one 3.9 nm value | 2.2 nm (C-004) and the simulated single-dopant value (C-003) added; C-02 wording and basis adjusted | group_C, ref_41, 06_synthesis | C-01, C-02 | no |
| 5 | F-03 did not note that S2 uses different basal vectors at 56° and 21° | Caveat added to the block and section 4 | group_F, 06_synthesis | F-03 | no |

`04_references/ref_A1.md` and `ref_A2.md` keep their names: they cover sources the paper does not cite, so they have no reference number, and each says so in its title.

Final sweep: after corrections, no source is marked as an error, so none is in use as such.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (abstract only): the remark in B-02 and A-07 that [35] concerns 4D STEM field imaging, and that its bearing on the bright-field/dark-field senses could not be judged. C-008 (not opened): A-07's judgement that [33] is an implausible source, which rests on its date and title.
