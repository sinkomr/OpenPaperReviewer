# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Ogawa et al. (2026) | full_text | error | other | a hedged introductory statement citing other work had been presented as an NMR finding; reworded in B-03, C-02, G-01, ref_37 and the synthesis |
| C-016 | Dynes et al. (1978) | abstract | error | unsupported | the abstract does not give the broadened density-of-states formula; D-05 now writes the formula and cites the source for the broadening only |

Valid: C-001 to C-005, C-007 to C-015 (14 sources). The record lookup gives 16 matches. A DOI first entered for C-009 in this phase resolved to another paper; it was replaced by doi:10.1016/j.scib.2017.01.011 before the final lookup. Years were added to the reference text of C-004 and C-007, where the arXiv year had not matched.

Source texts were read from the copies downloaded during this run (searched for the passages at issue, not reread in full). The published abstracts of C-002, C-010 and C-016 were read through OpenAlex; the publisher pages refused the request. C-009 is now also the source for the lattice constant in B-01, which had been marked as recalled.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-2 | peak maximum 0.83, 0.95, 1.05 meV | 0.831, 0.948, 1.045 meV; zero-bias 0.06, 0.24, 0.35 | broadened BCS form, Δ = 0.8 meV, Γ = 0.05, 0.2, 0.3 meV; unchanged by 90 mK thermal smearing | yes |
| E-08, I-1 | medians 1.5 and 2.3 nS | 1.43 and 2.41 nS | pixels of both Fig. 3i panels, rendered at 600 dpi, matched to the colour bar | close; text updated |
| E-08 | about 17 % more on low-intensity pixels | 1.48 and 1.98 nS (34 %) | mean of the lowest 75 % of pixels in each panel | no; replaced by the two values |
| E-09 | 16 to 19 % | 15 to 18 % | bars: 9.90 and 8.41 nS, 1.49/9.90 and 1.49/8.41; also 1.5/10.0 = 15 %, not 16 % | no; corrected |
| E-04, I-6 | quasi-1D scale of hundreds of meV | 0.15 to 0.52 eV | vF kF/2 with the ranges of C-011 | yes |
| E-04 | 3.76 meV | 3.76 meV | 0.867²/0.2 | yes |
| E-07 | 17 nm; few µeV | 17.3 nm; about 3 µeV | √(2Φ0/(√3·8 T)); 0.87 meV × e^(−17/3) | yes |
| E-01 | about 34 T | 33.6 T | Φ0/(2π·35 Å·28 Å) | yes |

Fig. 3i was looked at again: the stripe background at −1 T is visibly stronger.

## 3. Quotations

The 41 claim texts were matched against paper.txt: 40 exact. D-02 is not matched only because the extraction dropped the hyphen of "quasi-hexagonal" at a line break; it is not a Critical or Major claim.

## 4. Consistency

claims.json was built from the registry and blocks. The synthesis appendix agrees with the blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | The spectrum has the quasi-1D suppression and a full gap, so those states are gapped | no | answered with evidence: a gap there does not show origin, and the 3D sheet carries most calculated states [C-005] | — |
| D-05 (Critical) | In-gap filling is vortex-core leakage, not lifetime broadening | partly | answered in the block: peaks fall and widen, and nothing separates gap from broadening | — |
| E-08 (Critical) | The nonmagnetic-tip control removes field-reversal artefacts | partly | answered: it does not test the magnetic tip's height or state; a common scale factor could explain the core difference | — |
| E-11 (Critical) | Four observations together | yes | none | — |
| G-01, G-02 (Critical) | Data are only said to be consistent, and are one set of electronic evidence | yes; "evidence" for a tier-3 state needs a discriminating test | none | — |
| G-03 (Critical) | A p_z state in chains is a Kitaev chain by construction | yes | none: no chain-end measurement, model not supplied | — |
| A-01 | The Knight shift [16] is later than [9] and shows a triplet state; nodes do not exclude triplet | no | severity lowered to Minor | p. 6, Knight-shift sentence citing [16]: the premise survives, the citation list needs a caveat |
| A-03 | The sentence says "can be"; triplet character rests on experiment | no | severity lowered to Minor | p. 3 ("can be rather weak") and p. 6 ([16]): later conclusions do not rest on the 1D argument |
| C-07 | The paper states its ±2.5 ms⁻¹ bound | partly | severity lowered to Minor | p. 4, zero-field µSR paragraph: the limit is stated and no headline conclusion needs a smaller one |
| B-03 | The calculation is in the supplement | yes | none | — |
| C-04 | σ(T) flattens and STM shows a full gap | yes: C-01 stands; µSR still has no model fit | none | — |
| E-03 | Marked positions repeat along each line cut, with error bars | no | answered in the block; verdict and severity kept | — |
| E-04 | Band edge, bump and 44 K anomaly agree | yes | none | — |
| E-07 | The paper says the trend alone is not sufficient | no | answered: it is still counted as evidence (p. 6, abstract) | — |
| E-10 | Controlled tips, and a proposed field-induced component | yes | none | — |
| F-03 | The claim is restricted to the quasi-1D sheets | yes; the µSR comparison is bulk and covers all sheets | none | — |
| F-04 | Protection argument and model in the supplement | yes | none | — |
| F-07 | Several levels at the core, as the 1D calculation shows | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Introductory statement of C-006 presented as an NMR result | reworded; C-005 density-of-states figure added | group_B, group_C, group_G, ref_37, 06 | B-03, C-02, G-01 | no |
| 2 | Formula attributed to C-016 | formula written out | group_D, 06 | D-05 | no |
| 3 | Severity of A-01, A-03, C-07 | Major to Minor (section 5); synthesis issues I-5, I-6 and I-8 of the draft moved to section 4 or rewritten, rest renumbered | group_A, group_C, 06 | A-01, A-03, C-07 | no |
| 4 | Percentages in E-09; pixel figures in E-08; N-tip bar values | recomputed values | group_E, 00, 06 | E-08, E-09 | no |
| 5 | E-03 omitted the repeated markers and error bars in Fig. 3f | added | group_E, 06 | E-03 | no |
| 6 | Lattice constant marked as recalled | sourced to C-009 | group_B | B-01 | no |
| 7 | Defences not addressed for C-02, A-01, A-03, C-07, D-05, E-07, E-08 | added to the blocks | group_A, C, D, E | as listed | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the two erroneous attributions.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts, and the author correction to C-015 was not read.
