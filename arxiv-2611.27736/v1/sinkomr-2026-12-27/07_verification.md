# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Liu et al. 1995 | metadata | could not open | n/a | The D-07 block described what it treats. Statement removed; C-007 stays only as a reference that could not be read |
| C-011 | Krishnamoorthy et al. | full_text | error (record) | other | Record lookup flagged the year: the reference gave Science 2012, the identifier the 2011 arXiv record. Identifier changed to doi:10.1126/science.1219171; note says arXiv v2 was read; quotation replaced by the one on the matched-loss control |

Valid: C-001, C-002, C-004, C-005, C-006, C-008, C-009, C-010, C-012 (9 sources). C-003 and C-007 remain unverified. C-006 is valid for what it is cited for, but did not support the D-07 finding and was taken out of that basis. C-012, C-006, C-009 and C-010 abstracts were reread in this phase; C-011 was reread in full; the C-001, C-004 and C-008 quotations were matched against the stored texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 | 51 ± 13 % | 51 ± 13 % | 1 - 11.7/24.1 = 0.515; 0.485 x sqrt((4.7/24.1)² + (2.0/11.7)²) = 0.126 | yes |
| D-06, per LED | 28-69 % | about 27-69 % | 1 - 13.4/18.3 = 0.27 (288°); 1 - 10.2/32.5 = 0.69 (96°), read off Fig. 5G | yes, within reading error |
| D-07 | (0.79/0.93)^4 = 0.52 | 0.52 | (0.849)^4 | yes |
| D-07, loss per reflection | Ag 0.04-0.07 (s), 0.15-0.23 (p); HMM 0.12-0.21, 0.35-0.47 | HMM p is 0.30-0.43 with the fitted thicknesses (23.7, 11.17 nm) | script rerun at both thicknesses | range widened to 0.30-0.47 |
| I-1, C-06 | absorption 0.15 vs 0.02 (632 nm), about 0.5 vs 0.05 (500 nm) | 0.15-0.18 vs 0.02; 0.46-0.55 vs 0.05 | script rerun | yes |
| C-06 | 7 % of dye volume within 50 nm under the cap | 7.5 % | 3 x 0.05/1.0 / 2, uniform dye | yes; assumption now stated |
| D-05 | 18 %, 43 % | 18 %, 43 % | 1 - 8.65/10.6; 1 - 16.7/29.4 | yes |
| A-06 | 99 nm apparent | 101 nm | 128 x sin 52° | yes, within reading error |
| I-4 | half the hemisphere beyond 60° | 0.50 | 1 - (1 - cos 60°) | yes |

The transfer-matrix script uses optical constants from memory. With nominal thicknesses it gives HMM transmission above Ag at 632 nm, opposite to Fig. 3D; with the fitted thicknesses the order matches. Its absolute transmission does not reproduce the measured value. This is now stated in B-02 and Appendix C.

## 3. Quotations

All 36 claim texts were matched mechanically against the extracted text: 35 exact, 1 not found (D-09). D-09 was checked by hand: the sentence is verbatim and runs across pp. 7-8 around the Fig. 5 caption. The short quotations in the D-07, E-05 and E-06 blocks were compared by hand and agree.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01, E-03, C-06 | A lower PL intensity has been taken as coupling into high-k states, including in the lifetime study cited by the review itself | no | answered with evidence: there it came with lifetimes, a control of similar absorption loss and emitters on the stack [C-011]; the paper's Fig. 3D, H also show more loss in the HMM film | — |
| E-03 | Dye near the cap, or edge scattering (p. 7), can reach high-k modes | partly; the synthesis said the paper names no mechanism | wording corrected | — |
| E-02 | RIM is sensitive to the optical environment at the particle surface (pp. 3-4) | yes: sensitivity to the surface is not sensitivity to dispersion | none | — |
| E-05 | Release by sonication is routine, and single-particle work is stated as future work (p. 9) | yes: the conclusion and title assert dispersibility anyway | none | — |
| D-07 | Both samples are imaged at the same settings to compare the materials (p. 4), and light scatters at the cap-air interface (p. 9) | yes: the guide coating differs too | none; verdict now rests explicitly on the design, not on the estimates | — |
| D-08 | Fluorescence excitation does not travel along the coated guide | yes: RIM, the fluorescence-independent evidence claimed, does | none | — |
| A-08, E-04 | Line-of-sight deposition keeps the layer order as the cap thins (p. 4) | yes (A-04, A-07) | none | — |
| D-06 | Three environments agree within instrument variability | yes: one particle per environment is not a sample uncertainty | none | — |
| C-05, C-07 | Chain geometry changes the contrast, as restricted outcoupling would | yes: single examples, other causes untested | none | — |
| E-06, E-07 | Forward-looking remarks in the conclusions | yes | none | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Content attributed to the unread source C-007 | removed | group_D | D-07 | no |
| 2 | C-006 listed as basis for the waveguide confound | basis now paper locations only | group_D, claims.json | D-07 | no |
| 3 | The PL-intensity reply from C-011 was not addressed | added | group_C, group_E, synthesis | C-06, E-01, E-03 | no |
| 4 | "The paper names no mechanism" for high-k coupling overlooked the p. 7 edge scattering; near-field dye not separated from RIM | reworded | group_E, synthesis | E-03 | no |
| 5 | Estimate presented without its mismatch with Fig. 3D; waveguide range depended on thickness | disclosed; range widened; "of the size of the effect" softened | group_B, group_D, synthesis, 05_methods | B-02, D-07 | no |
| 6 | "All 61 references with a DOI" (64 have one; [15], [17], [27] had been left out); correction notice on [15] missed | the three checked; count and notice recorded | synthesis, 01_checklist | none | no |
| 7 | C-011 record mismatch and weak quotation | see section 1 | citations.json | none | no |
| 8 | "Optical and structural samples use different sizes" although resonance imaging used 2.4 um | reworded | synthesis | none | no |
| 9 | Dye assumed uniform without saying so | stated | group_C | C-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Tumkur et al.), B-04, which is Cannot Evaluate; C-007 (Liu et al.), no finding rests on it.
