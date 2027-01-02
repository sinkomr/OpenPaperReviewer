# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded during this run; records were looked up again with verify_citations.py.

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-012 (12 sources). Records: 12 of 12 match (the C-010 title differs in the preprint read, as its note says). Quotations: found in the source text for C-001 to C-011 (C-005 and C-008 by hand or raw extraction, because of the two-column layout); C-012 rests on the abstract record already noted. The descriptions of Jia et al. (α ≈ 0.45 on HOPG, ≈ 0.98 on bilayer graphene/SiC, K raised by screening) and of Tilgner et al. (hole doping, gap shown only after further doping) agree with the sources. The direction of the screening argument agrees with Jia et al. Eq. (1) and with Stühler et al. 2020.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, E-03, I-2 lock-in width | 29 mV FWHM | 29.4 mV | amplitude √2 × 12 = 17.0 mV; semicircle FWHM √3 × 17.0 | yes |
| E-03 rule of C-004 | 30 mV | 30 mV | 2.5 × 12 (C-004 states it for its modulation amplitude) | yes |
| E-03 thermal width | 1.4 meV | 1.36 meV | 3.5 × 0.0862 meV/K × 4.5 K | yes |
| I-2 K from α | 0.42, 0.29 | 0.416, 0.294 | K + 1/K = 2α + 2 | yes |
| C-06 gap markers | 0.57, 0.47, 0.39, 0.52, 0.50 eV | 0.57, 0.47, 0.39, 0.53, 0.50 | pixel positions, Figs. 3c, 3d, 4a, 4c, 4d | yes (±0.02) |
| C-05 splitting | 0.35, 0.26 eV | 0.35, 0.26 | 0.10 + 0.25; 0.07 + 0.19 | yes |
| I-2 Fig. 5f inset | curves coincide below about 15 mV; data on graphene curve beyond ±20 mV; leave α = 0.85 beyond ±50 mV | confirmed on an enlarged crop | curves nearly coincide inside about ±15 mV; data also slightly above α = 0.85 at +15 to +35 mV; the central dip lies below the graphene curve | yes, wording refined |
| Section 4, D-08 gap centres | about −16 mV | −16 to −21 mV | enlarged crop of Fig. 5f | yes |
| I-3 E_F and S1 | S1 maximum above E_F | yes | Sec. II B and Fig. 3a (about +0.1 eV); hole doping in C-006, C-007 | yes; the STS shoulder alone is not relied on |
| D-07 | 9.21 Å | 9.21 Å | √3 × 5.32 | yes |
| B-02 | 2.11 Å | 2.11 Å | 6.33 − 4.22 | yes |
| B-07 | 50 % | 50 % | (1/3)/(2/3) | yes |
| C-09 | about 0.10 eV | 0.097 eV | 0.16 − 0.063 | yes |

## 3. Quotations

All 42 claim texts were matched mechanically against the paper's text: 42 exact, none missing.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks; build_claims.py reports no problems. The synthesis table was updated for the claims changed below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | The V-shaped minimum sits at E_F, as the Dirac point of a neutral edge would | yes | none; added C-008 on the flat density of states of a linear 1D band | — |
| E-04 (Critical) | The central dip goes below the graphene curve, and the paper says detailed analysis is precluded | partly | answered in the block and I-2 | — |
| E-05 (Critical) | Hedged "appears to"; the cap could change velocity or confinement | partly | answered in the block; Contradicted kept at Medium confidence, as the source studies another material | — |
| E-03 (Major) | 0.85 follows the data over a wider window than 0.41 | yes | none | — |
| B-05 (Major) | The recipe reproducibly gives mostly armchair edges on flat terraces | yes | confidence High to Medium, since "controlled" admits a looser reading | — |
| D-09 (Major) | Finite edge signal at E_F against a dead interior, √3 period, independent report | partly | answered; kept, because "unambiguously" must be weakened | — |
| F-02 (Major) | Cited ARPES confirms the band structure and edge states | yes (inferred, not tested) | none | — |
| F-04 (Major) | Protection is shown by cited work | yes | none; tunability and correlations remain unshown | — |
| F-05 (Major) | "Potential applications" is an outlook; E_F can be tuned | yes | none; the paper's sentence presents the present system as providing the conditions | — |
| D-02 (was Major) | The sentence cites Fig. 4d, where the edge is higher almost everywhere | no | severity lowered to Minor, confidence Medium | Fig. 4d and Fig. 5f: edge above interior, finite at E_F; the edge-metallicity reading stands, with Fig. 5b as a caveat |
| D-04 (was Major) | The claim concerns the energies of the edge states, not the position of E_F | no | verdict to Supported, confidence Medium; the E_F point is carried by D-06, E-03, F-05 | Figs. 4c-d, Sec. II C: edge weight across the in-gap window where the interior stays low |
| C-06 (was Major) | The value is "approximately" 0.5 eV, DFT gives 0.54 eV, and the valence maximum is bounded by the doping | no | verdict to Supported (Medium) | Sec. II B and Fig. 3a (E_g, S1 above E_F) with the onsets of Figs. 3c-d, 4c-d: 0.4 to 0.6 eV |
| C-04 (was Major) | The gap does not depend on resolving S1 as a shoulder | no | severity lowered to Minor; verdict kept | Sec. II B, Fig. 3a and Fig. 3c: valence maximum bounded and conduction onset absent on EG/H/SiC, so the gap stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 charged the claim with consequences of E_F that belong to other claims | Supported; former I-3 recast on F-05 | group_D, group_F, synthesis, ref_23 | D-04, F-05 | yes |
| 2 | C-06 narrowed form was equivalent to the claim as written | Supported; former I-4 moved to minor points | group_C, synthesis | C-06, C-04 | yes (C-06) |
| 3 | D-02 did not acknowledge that the cited figure shows what the sentence says | Minor | group_D, synthesis | D-02 | severity only |
| 4 | "6H-SiC or alkali doping" would place E_F in the gap, but C-006 finds 6H-SiC alone insufficient | Alkali doping | group_D (line removed), 05_methods, synthesis | D-04, F-05 | no |
| 5 | Synthesis rested the E_F statement on "the paper's own data", while the review questions the STS S1 shoulder | Attributed to the paper's band assignment and published ARPES | synthesis | D-06 | no |
| 6 | Figure crop cut through the bias axis label | Recropped | figures/fig5f_inset.png | E-03 | no |
| 7 | Citation verification said partial although every source in the table is confirmed | all | run.json, synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. C-012 was read as an abstract only (E-06). References of the paper that the review does not rely on were not opened.
