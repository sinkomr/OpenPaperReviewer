# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001 to C-018 (18 sources). Records: `verify_citations.py` returned 18 matches (the C-013 title differs only in subscript formatting). Quotations of the sources read in full were found in the downloaded texts; abstracts for C-002, C-006, C-010, C-011, C-017 and C-018 were fetched again and contain the recorded quotations. The statement that [6] used continuous-wave light was checked in its Methods.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | F = 4.8×10^14 cm^-2 | 4.83×10^14 | 0.66 pJ / 3.73×10^-19 J = 1.77×10^6 photons; / π(341.5 nm)^2 = 3.66×10^-9 cm^2 | yes |
| C-02, I-1 | n(Cr) = 8.2×10^21 cm^-3 | 8.2×10^21 | 4 Cr / (10.89×7.29×6.13 Å^3, β factor 0.999) | yes |
| C-02, I-1 | δ = 0.03 at α = 5×10^5 cm^-1; 0.13 needs about 2×10^6 | 0.029; 2.2×10^6 | δ = Fα/n | yes |
| B-01, I-5 | rms 11 ps | 11.3 | 11 differences read from Fig. 2d | yes |
| B-02 | mean about −1 ps to 35 K, −15 ps at 40-55 K | −1.2; −15.1 | means of σ+−σ−, 7 and 4 points | yes |
| D-02, I-8 | 42%; 35%; 6 at 25 K; 1.1 at 55 K | 42.1%; 34.7%; 6.2-6.6; 1.10 | 5400/3800; 5050/3750; 4350/660, 4100/660; 1650/1500 | yes |
| B-05 | 60 meV and 600 meV above XA | 59; 606 meV | 1.784 and 2.331 eV minus 1.725 eV | yes |
| D-07 | τr ≈ 9.7 ns at 35 K | 9.74 ns | (315+2650 ps)/(1750/5750) | yes |
| A-03 | 25.1 µW | 25.1 | 0.66 pJ × 38.1 MHz | yes |

## 3. Quotations

All 36 claim texts were matched against `paper.txt` with `build_claims.py`: 33 exact, 2 as words only (A-07, E-01: subscripts and line breaks), 1 not found (D-02, which spans a page break, pp. 10-11; checked by hand in the layout text and correct). The other quotations from the paper used in Critical or Major findings were checked by hand on p. 14.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table and group summaries were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | [3] shows type-II alignment and field-dependent contrast | yes, A-07 | none | — |
| B-01 | The difference shrinks steadily on warming toward TN | partly | none; fast component still unchecked | — |
| B-02 | Below TN the 532 nm differences alternate in sign about zero | no ("null holds at 4.2 K only" overstated it) | text corrected, confidence High to Medium; verdict and severity kept (no uncertainty, fast part unseen) | — |
| B-04 | σ+ and σ− changes are within the scatter the review itself estimates; no conclusion needs σ− fixed | no | Contradicted to Unsupported; Major to Minor | Conclusion, p. 14: the conclusions rest on the helicity difference, not on σ− being unchanged |
| B-05 | The gap closes on warming and is absent at 532 nm; a fixed optical asymmetry cannot do that | partly | answered; asymmetry alternative removed; kept | — |
| B-06 | Temperature dependence rules out an instrumental asymmetry | no | answered; blocked-by B-01; kept | — |
| C-01 | Out-of-plane order is the known equilibrium state and sub-edge light barely dopes it | partly | Unsupported/Critical to Partially Supported/Major | p. 4 and p. 10 ("In the absence of doping, the easy axis is near c axis", refs. 16, 27): the equilibrium state stands; preservation under pulses remains unmeasured |
| C-02 | DFT, [6], and the hedge "suggesting" on p. 3 | yes; abstract and conclusion say "indicating" | none | — |
| D-02 | The claim names σ−/σ− at 4.2 K, and the figure shows it | no | Partially Supported/Major to Supported | Figs. 4a,b and p. 10-11: the sentence is limited to that helicity and temperature; the general 42% statement stays under D-03 |
| D-03 | The attribution is hedged ("potentially") | yes | none: p. 13 and the conclusion go on to assign it to the magnetic substrate | — |
| D-06 | τnr does decrease on approaching TN, which is all the sentence says | no | Contradicted/Major to Partially Supported/Minor | Fig. 4f and p. 13: the sentence is true of the plot; no helicity or excitation conclusion rests on a feature at TN |
| D-09 | p. 13 offers "possible mechanisms" and cites [4] | yes | none: conclusion states it as shown | — |
| E-01 | Temperature dependence plus DFT supports a magnetic reading | yes | none | — |
| E-02 | Both temperature series come from one stack | no | answered in block; kept | — |
| E-04 | Exciton relaxation is controlled by excitation energy | yes, but the verdict ignored it | Unsupported/Critical to Partially Supported/Major | Figs. 4a,b, p. 10-11: the relaxation part of the sentence stands |
| E-05 | The platform is restated without "first" | no | Major to Minor | p. 3 and conclusion p. 14 state the contribution without the priority word |
| E-06 | The sentence follows one about antiferromagnetic interfaces | no | answered (the source's CrI3 is itself described as layered antiferromagnetic; sentence is unqualified); Major to Minor | p. 14: conclusions rest on the WSe2/CrPS4 data, so a citation and a narrower sentence leave them standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 said the null holds only at 4.2 K | Describes alternating signs below TN and offsets above | group_B, synthesis | B-02 | no |
| 2 | B-04 Contradicted relied on error bars that B-01 rejects | Unsupported, Minor | group_B, synthesis, claims.json | B-04 | yes |
| 3 | Fixed optical asymmetry offered against a temperature-dependent difference | Removed or answered | group_B | B-05, B-06 | no |
| 4 | C-01 ignored the established equilibrium state | Partially Supported, Major | group_C, synthesis, ref_6 | C-01 | yes |
| 5 | D-02 judged on statements the sentence does not make | Supported | group_D, synthesis | D-02, D-03 | yes |
| 6 | D-06 judged on the conclusion's wording rather than the claim | Partially Supported, Minor | group_D, synthesis | D-06 | yes |
| 7 | E-04 rated as if no part stood, against its own block | Partially Supported, Major | group_E, synthesis | E-04 | yes |
| 8 | E-05, E-06 rated Major although no conclusion depends on them | Minor | group_E, synthesis, ref_Seyler | E-05, E-06 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Six sources were read as abstracts only (listed in section 1) and several as preprints (Appendix C).
