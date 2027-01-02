# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded in this run (`/root/opr-work/T0114/src`), with records looked up by script. No new source was added.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Mar et al., JACS 1992 | metadata | could not open | — | stays unverified; A-05 remains Cannot Evaluate |
| C-015 | Harvard Dataverse record | metadata | could not open | — | stays unverified; E-05 remains Cannot Evaluate (the record script reports the DOI as not found, which it does not resolve) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010 (abstract), C-011, C-012, C-014 (11 sources). Records: 12 match; titles containing markup were compared by hand.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-2 | zone 0.825 Å⁻² | 0.825 | (2π/3.78) × (2π/12.66) = 1.662 × 0.496 | yes |
| D-03 | strips 0.013 Å⁻², 1.5 % | 0.0129, 1.56 % | 2 × 0.018 × (0.189 + 0.169), read again from Fig. 4a | yes |
| D-03 | box 0.042 Å⁻², 5 % | 0.0421, 5.1 % | 0.112 × 2 × 0.188 | yes |
| D-03 (added) | ky span about 70 % | 72 % | (0.189 + 0.169) / 0.496 | yes |
| D-01, I-1 | free electron 0.55 meV | 0.55 meV | 3.81 eV Å² × 0.012² | yes |
| D-02 | f: -4.7 meV for 14 of 19; 2 at -5.4/-5.5; 3 none | same | curve coordinates re-extracted | yes |
| D-02 | e: -4.0 to -6.9 meV over 26 curves; -4.0 to -4.7 where strong | same | curve coordinates re-extracted | yes |
| D-05 | edge FWHM 5.4-6.5 meV; expected 1.8 | 5.4-6.5; 1.81 | 3.53 × 0.474 = 1.67; √(1.67² + 0.7²) | yes |
| D-04 | B -2, A -4 to -6 meV | same on the energy axes; not from the panel edges | both reconstruction scripts re-run: edge-referenced B 3.5-4.6, A 3.1-5.8 meV below | incomplete; corrected |
| B-03 | 13 meV about 30 kT | 30 | 13 / 0.431 | yes |
| A-05 | b differs 0.9 % | 0.89 % | 0.112 / 12.548 | yes |

## 3. Quotations

All 27 claim texts were matched mechanically against the paper's text: 27 exact. The D-04 quotation ("the bottom of an electron-like band", p. 8) and the Fig. 4 and Fig. 5 captions were checked against the page images. The Fig. 5d cut range was -0.15 to -0.21 1/Å, not -0.22.

## 4. Consistency

`claims.json` was built from the registry and blocks. No difference in verdict or severity between blocks, synthesis table and `claims.json`. A-02 confidence was changed in block and table together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 / I-1 | Near-E_F weight recurs in cuts at several ky (Figs. 4b-d, 5d) | partly | answered with evidence; Major kept | — |
| D-03 / I-2 | The strips run along most of the zone in ky | no | answered with evidence (very narrow in kx); Contradicted, Major kept: the extent is also stated on p. 6 and p. 8 | — |
| D-04 | B features are an electron-band bottom: only its bottom in cut iii, above E_F in iv (p. 8) | partly | answered: read from maps, no peak positions; Unsupported, Major kept | — |
| B-04 / I-3 | The calculated Fermi-surface map (Fig. 2c) covers these momenta and lacks the feature (p. 5) | partly | answered with evidence (one energy only); Major kept | — |
| C-06 / I-4 | Surface features at arrows 4 and 5 match calculated states that connect Weyl projections (p. 5) | yes | none; resemblance does not show connectivity or surface origin | — |
| E-01 / I-4 | Topology is taken from theory; "as evidenced by" refers to the flat bands | yes | none; p. 9 says Weyl points and flat bands were "demonstrated" | — |
| A-01 / I-4 | The type-II classification is cited from earlier work (p. 2) | no | reply added; Major kept under the headline rule, since only the "predicted" form stands. Its weight is shared with E-01 and should not be counted twice | — |

Contradicted verdicts: A-02 (reply: CoSn bands are about 100 meV below E_F and the shift is inferred, not observed; answered with the source's 20 meV flat-band edge estimate; confidence lowered to Medium) and D-03 (above).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The A/B reconstruction reported only the energy-axis result, which suggests a difference | Added the edge-referenced result; stated that no difference is established | group_D, synthesis | D-04, D-01 | no |
| 2 | Authors' replies on D-01, D-03, D-04, B-04, A-01 missing | Added and answered | group_A, B, D, synthesis | as listed | no |
| 3 | A-02 did not say the CoSn shift is inferred from thermodynamics | Added, with the source's estimate; confidence High to Medium | group_A, synthesis | A-02 | no (confidence only) |
| 4 | D-01 drew surface character from one-termination observation as if settled | Made conditional on the paper's assignment | group_D | D-01 | no |
| 5 | A-01 did not use the theory literature supporting the classification | Added C-005 to the block and its uses | group_A, citations | A-01 | no |
| 6 | Small items: Fig. 5d ky range; edge-width caveat in synthesis; a garbled source name in Appendix B | Fixed | group_B, synthesis | B-04, D-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (whether the lattice constants attributed to Mar et al. are for TaRhTe4; A-05, mentioned in I-3) and C-015 (contents of the data deposit; E-05). No Contradicted verdict and no Major finding depends on either.
