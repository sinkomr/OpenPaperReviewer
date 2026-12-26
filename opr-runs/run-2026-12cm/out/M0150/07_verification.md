# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ueda et al. 2021 (ref. 27) | full_text | error | unsupported | redo B-11 and E-03; correct the reference card |
| C-009 | Miron et al. 2010 (ref. 44) | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-012 | Salou et al. 2008 (ref. 51) | metadata | could not open | none | kept as unverified; D-02 stays Low confidence |
| C-017 | Swindells et al. 2019 (ref. 20) | abstract | could not open | none | abstract lacks the value; full text not reached |
| C-018 | Fache et al. 2020 (ref. 21) | abstract | error | other (quotation altered) | quotation replaced from the arXiv abstract |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-013, C-014, C-015, C-016, C-019, C-020 (15 sources).

The sources behind the Major findings (C-001 to C-007) were reopened and the relevant sections read. Quotations marked full text were matched against the downloaded text. Abstract quotations (C-008, C-010, C-011, C-013, C-016, C-019) were matched against the OpenAlex abstracts. Sources marked full text were read in the relevant sections, not necessarily end to end.

Record lookup: 19 matches after adding years to C-006 and C-007; the one flag (C-009, first author) is a name-form difference.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, C-08, C-10 backflow limit | 0.8×10¹⁴; about 40 and 3 times below | 0.84×10¹⁴; 41 and 2.9 | 1/(2 × 1.7 nm × 350 µΩ cm) | yes |
| Same, λ = 0.2 nm | 7×10¹⁴ | 7.1×10¹⁴ | 1/(2 × 0.2 nm × 350 µΩ cm) | yes |
| C-07 unweighted; α0 fixed | 27 ± 4; 23-26 ×10¹⁴ | 27.4 ± 3.9; 23.4-26.0 | least squares on points re-read from Fig. 4b | yes |
| C-07 weighted | 33.7, reduced χ² near 80 | 32.1 (χ² 70) to 35.6 (χ² 139) | two readings of the small error bars | partly; restated as 32-36 |
| C-08 fits | 2.4 ± 0.7; 1.6 ± 1.2 | 2.36 ± 0.66; 1.57 ± 1.18 | same | yes |
| C-08 without t = 4 nm | about −0.2 | −0.21 unweighted, 1.33 weighted | same | only unweighted; both now stated |
| B-08, I-1 second source | 1.09 (BDL/J units), 1.4 × IrO2-B | 0.099 in efficiency, 1.3 × | 0.077 + 0.022, since Ms differs (814 vs 589 kA/m) | no; corrected |
| B-03 | 65 % of current; 54 %; 570 Ω | 65 %; 54 %; 568 Ω | J from slope/RAHE; parallel resistors, 3 squares | yes |
| B-04; D-04 | 0.077; 0.022 | 0.0772; 0.0222 | Eq. (4) | yes |
| A-03; A-05 | 7.0, −9.1 ×10⁴ J/m³; 1.1 nm | 7.04, −9.13; 1.11 | formulas in the blocks | yes |
| C-03 | 0.029, 0.015, 0.0067, 0.0055 | 0.0287, 0.0150, 0.0067, 0.0055 | α from the slopes | yes |
| E-04 | 3.3×10¹⁴ | 3.33×10¹⁴ | 8.6 nm⁻² × e²/h | yes |

## 3. Quotations

All 35 claim texts were matched with `build_claims.py`. Nine registry texts and their copies had lost symbols in text extraction (ξ, φ, ω, Δ, μ, α, θ: B-05, B-06, B-02, B-11, C-01, C-04, C-09, E-02); the symbols were restored. Against the plain extraction, which holds these symbols as private-use glyphs, 24 match exactly and 11 as words only; with the glyphs mapped to Unicode, 32 match exactly and 3 as words only (A-03, C-10, D-03: superscripts and a line break), checked by eye. None is missing.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for B-11 and E-03; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 | The same sign shows bulk IrO2 spin is not dominant; the text only "suggests" suppression and says the IrO2 efficiency cannot be determined (p. 8); FMR agrees. | yes (B-08, B-10, I-1) | none to verdict or severity; the size of the second source restated | — |
| C-07 | The paper states that negative α0 limits the model and that two-magnon scattering may affect the value (p. 10). | partly | answered: abstract and conclusion quote the value without the caveat, so the stated-limitation rule does not lower it; Major kept | — |
| C-08 | The value is small and its sense (much below IrO2-B) is robust. | yes: the narrower statement is kept | none; Major by the headline rule | — |
| C-10 | The raw damping contrast is large and the wording adds "qualitative agreement". | yes (C-10, I-2) | none | — |
| D-01 | The claim says "likely", and Ms, AHE and resistance support oxidation (p. 5-6). | yes (D-01, I-3) | none; the headline attribution is narrowed to a plausible cause | — |
| D-04 | The net torques in the two IrO2-top stacks differ strongly whatever its origin. | yes: that narrower reading is stated | none; oxide, thickness and growth campaign differ as well as the magnet | — |

No severity was changed in this pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 27's IrO2-bottom efficiency was taken as 0.10; the preprint shows about 0.093-0.095 (0.10 is nearer Pt-bottom) | B-11 rewritten; C-002 marked corrected | group_B, ref_27, synthesis, citations | B-11 | yes: Supported to Partially Supported, Minor, Medium |
| 2 | "Weakly order dependent" was accepted although ref. 27 calls the effect significant and reports a field-like sign change | E-03 rewritten | group_E, ref_27, synthesis | E-03 | yes: Supported to Partially Supported, Minor, Medium |
| 3 | Second-source size compared BDL/J across samples with different Ms | Restated as efficiencies (0.10 and 0.02) | group_B, synthesis | B-08 | no |
| 4 | Weighted-fit value and reduced χ² depended on reading the error bars; weighted and unweighted results without t = 4 nm were mixed | Range and both values stated | group_C, methods | C-07, C-08, C-06 | no |
| 5 | Symbols missing from verbatim claim texts | Restored | registry, claims.json | nine claims | no |
| 6 | C-018 quotation altered | Replaced | citations | E-04 | no |
| 7 | C-006, C-007 lacked years; C-017 access understated; limits list wrong for ref. 20; "rusted" for "oxidized" | Fixed | citations, synthesis | none | no |
| 8 | C-07 did not record that the abstract omits the caveat | Added | group_C | C-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a corrected statement in its old form; no source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the named mechanism in B-09; the verdict rests on the lack of any measurement), C-012 (one of three sources for D-02), C-017 (one of six sources for the range in E-04, which is Cannot Evaluate).
