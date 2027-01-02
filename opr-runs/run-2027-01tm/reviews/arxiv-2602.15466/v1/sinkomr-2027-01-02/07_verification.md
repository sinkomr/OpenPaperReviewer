# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` matched all 13 entries with a DOI or arXiv id (titles of C-001 to C-003 added to the reference text). The published record of the paper (Phys. Rev. Lett. 136, 096503; Crossref and OpenAlex) lists no update. C-001 to C-004 were read in full as arXiv versions in this phase. Quotations from arXiv sources were matched mechanically; those of C-007, C-011, C-014 and C-015 were compared with the abstracts on OpenAlex. No citation entry is an error. Statements attached to sources that went beyond them were corrected (section 6, items 11 and 12).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-014, C-015 (13 sources). C-005 to C-011, C-014 and C-015 remain abstract-level.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1: Rxx isotherm crossing | ±3.0 ± 0.3 T, ≈11 kΩ | 3.0-3.3 T, ≈11 kΩ | embedded Fig. 3(b), 67 px/T, 192 px/decade | yes |
| D-05, I-1: 0.3 and 1.7 K Rxx at the dashed lines | above 10^5 Ω | ≈4×10^5 and ≈9×10^4 Ω | same image at ±1.3 T | no; corrected |
| D-04: Rxy quantization onset | above about 5 T | ≈5 T at 0.3 K | Fig. 3(a) | yes |
| B-02: 1.6 K minimum and plateau | 1.1 kΩ; 11-12 kΩ | same | Fig. 1(f) | yes |
| B-08: crossing field | 0.7045 V/nm | same | Fig. 1(f) | yes |
| E-03: gap points and closure | 13 points; 0.674, 0.700, 0.704 V/nm | same | Fig. 4 against Fig. 3c of [C-001], both axes; 0.704 − 0.674 = 0.030, 0.704 − 0.700 = 0.004 | yes |
| C-03, C-08, C-13: θ from plotted fits | −3.4, −1.3, −5.4 to −5.7 K | −3.40 to −3.46, −1.24 to −1.45, −5.36 to −5.70 K | digitized fit curves refitted to C/(T−θ), with and without a constant | yes |
| A-01 | 5.0 nm; 4.6×10^12 cm^-2; 7 % | 5.04 nm; 4.55×10^12 cm^-2; 7.0 % | a1·a2/(a1−a2); 2/(√3·L^2) | yes |
| F-08 | 0.49-0.69 meV; 0.43 meV | 0.486-0.695; 0.431 meV | g × 0.05788 meV/T × 1.2 T; 0.08617 meV/K × 5 K | yes |

## 3. Quotations

All 60 claim texts were matched with the paper's extracted text: 47 exactly, 11 as words only (B-03, B-04, B-05, B-08, B-09, C-13, D-05, D-07, E-03, E-04, G-05; symbols and superscripts) and 2 not found (E-01, G-02). The last two differ only by line-break hyphenation and were checked by hand. F-01 had been cut before the qualifier "of anti-aligned spins with non-zero out-of-plane component", which changes what is ruled out; it was completed. A-01 and C-10 were completed at a lost unit and asterisk.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after all corrections (60 claims, no rule problems). The synthesis table was updated for A-04, C-02, D-04, D-08, F-06, F-07, G-04 and G-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Spontaneous MCD and θ > 0 extend to 0.704 V/nm; limits are approximate | no | answered with evidence | — |
| B-09 | Data reach 0.3 K; scaling is left to future work | no | answered with evidence | — |
| C-02 | MoTe2 carries the Mott-state signal | partly | severity lowered to Minor | Sec. III and Fig. 2(a): MoTe2 is always heavily hole-doped and its Mott spectra are shown, so the conclusions survive once the layer is stated |
| C-14 | Rxx rises at the χ maximum; TN tracks θ; BKT and disorder are discussed | partly | answered with evidence | — |
| D-04 | "Near B*" and "above B*"; saturation is stated to be at large field | no | severity lowered to Minor | Fig. 3(a) caption ("saturates to h/e² at large magnetic field") and abstract ("above which"): the high-field Chern response stands |
| D-05 | A crossing near 10 kΩ exists; "B*" is loose wording | yes, in part | answered with evidence | — |
| D-06 | Continuity could be argued at the 3 T crossing | yes | none | — |
| D-08 | The wording is "consistent with", and BKT gives no sharp χ anomaly | no | verdict lowered in strength from Unsupported to Partially Supported; severity stays Major | Sec. III wording and Sec. V (BKT and disorder): the data are consistent with onset of AF correlations, not with a demonstrated ordered state |
| E-03 | The caption names the other device; axes were aligned at boundaries as in [26] | partly | answered with evidence | — |
| F-01 | Out-of-plane Néel order would show opposite MCD in the two layers | partly | answered with evidence | — |
| F-02 | The order is offered as a proposal ("We propose") | yes: the claim says "can only be" and the abstract asserts valley coherence | none | — |
| F-07 | One consistency argument for a proposal; high-field polarization agrees with canting | no | severity lowered to Minor | Sec. V ("consistent with", "We propose"): the proposal's status is judged under F-02 and the observed polarization stands |
| G-03 | Insulator and negative θ are shown | yes | none | — |
| G-04 | The abstract says "above which" and "metamagnetic-like" | no | verdict changed to Supported | Abstract sentence; Fig. 2(b), Fig. 3: feature near B* and quantized response above it are both shown |
| G-05 | Theory cited in Sec. I motivates the model | no | answered with evidence | — |
| G-06 | The preceding sentence already grants FM to AFM-exchange switching; the novelty is AFM order | no | verdict changed from Contradicted to Unsupported (blocked by C-14); severity stays Major | Sec. III, sentence before the claim: [43] shows exchange, not order, so it is not a counterexample |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Values at the dashed lines said "above 10^5 Ω" for both cold curves | ≈4×10^5 and ≈9×10^4 Ω | group_D, synthesis | D-05 | no |
| 2 | G-06 treated [43] as a counterexample, ignoring the paper's own distinction | Unsupported, blocked by C-14 | registry, group_G, ref_43, synthesis, citations | G-06 | yes |
| 3 | G-04 judged the abstract by a stronger statement than it makes | Supported; I-7 removed | group_G, synthesis | G-04 | yes |
| 4 | D-08 did not weigh the hedge and BKT passage | Partially Supported | group_D, synthesis | D-08 | yes |
| 5 | A-04 judged a transport and optics sentence on a capacitance label | Supported; label noted as cosmetic | group_A, ref_26, synthesis | A-04 | yes |
| 6 | Severity too high for findings that need a caveat | Minor | group_C, group_D, group_F, synthesis | C-02, D-04, F-07 | severity only |
| 7 | F-01, A-01, C-10 claim texts cut short | completed | registry, group_C, group_F | F-01, A-01, C-10 | no |
| 8 | F-06 confidence High on an abstract-only source | Medium | group_F, synthesis | F-06 | no |
| 9 | Generic template text ("Adequate for the claim", "As written") on findings where it did not hold | replaced with specific text | group_B to group_G | B-10, C-04, C-07, C-09, C-11, D-02, D-07, D-09, E-04, E-06, F-06, F-08, G-07 | no |
| 10 | [34] listed as full text after a partial read | read in full now; note updated | ref_34, citations | — | no |
| 11 | [C-014] abstract cited for "a crossing is not sufficient alone" | attributed to the reviewer's judgement | group_D | D-06 | no |
| 12 | [C-002] cited for fit ranges and uncertainties as standard practice; [C-001] for disclosing reuse; [C-004] called ab initio work and "independent" | wording narrowed to what each says | 05_methods, group_A, group_E | A-02, E-03 | no |
| 13 | Unopened "published abstract agrees" note for [43] | removed | ref_43 | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources cited with a citation id. References of the paper that the review names as not assessed ([24], [36], [40], [45], [46], [48]-[54]; [48] at abstract level) support no verdict.
