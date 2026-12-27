# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Wang et al., Phys. Rev. Lett. 106, 077203 | full_text | error | other | The review said it does not support the remanence route; its introduction mentions that route, citing others. Statement patched in F-06, ref_70, synthesis; F-06 verdict unchanged |
| C-002 | Biesinger et al., Appl. Surf. Sci. 257, 2717 | metadata | could not open | — | Kept as unverified; no verdict rests on it |
| C-007 | Nogués and Schuller, J. Magn. Magn. Mater. 192, 203 | metadata | could not open | — | Kept as unverified; no verdict rests on it |
| C-016 | Singh and Kumar (ref. 14) | metadata | could not open | — | Kept as unverified; no verdict rests on it |
| C-019 | Ref. 50 of the paper | metadata | could not open | — | Added in this phase; only the record title was read |

Valid: C-001, C-003, C-004, C-005, C-006, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-017, C-018 (14 sources). C-017 to C-019 were added in this phase for statements in Phase 1 about refs. 24, 44 and 50 that had no table entry.

Records: the lookup gave 15 matches and 1 mismatch (C-004: the reference text had no year; added). Quotations of C-004, C-005, C-006, C-008 and C-014 were matched against the opened texts; those of C-001, C-003, C-009 to C-013 and C-015 against abstracts fetched from OpenAlex (C-009 and C-011 differ only in how accents and symbols are typeset). C-005 was reread because the two Critical findings and several Major ones cite it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 missing thickness, 175 K | 2.43, 3.15, 3.89, 2.38 nm | 2.43, 3.14, 3.89, 2.38 | 2 tCo (1 − MS/1422) | yes; 3.15 corrected to 3.14 |
| C-07, 300 K | 2.59, 3.48, 3.96, 2.66 nm | 2.58, 3.48, 3.96, 2.66 | same, Fig. 7a values | yes (rounding) |
| C-05 | δ = 0.76 nm with no oxide term | 0.76 to 0.77 nm | x-intercept of Fig. 7c line 1.525 to 1.54 nm, halved | yes |
| C-09, synthesis, methods | line misses 2 nm point by "about a third"; methods "about half" | 32 % of the point | 1420 × (2 − 1.525) = 675 against 990 | methods wording corrected |
| B-02 | 15, 11.5, 8 % metal; heights 28 % | 14.9, 11.5, 7.9, 27.7 % | areas 103, 589, 198, 259, 149 from the Fig. 5b vectors; 43/(43+112) | yes |
| B-03 | tox 1.11 nm; 1.6 to 2.1 nm | 1.11; 1.64 to 2.09 | d = 1.2 ln(1.76 (1−f)/f + 1), tox = d/1.76 | yes |
| D-06, I-1 | 12 % reversed at −600 Oe | 13 % | (865 − 636)/(2 × 865) | no; corrected |
| F-01 | +31 Oe, HC 1120 Oe | same | crossings −1089 and +1151 Oe; point spacing about 31 Oe; 250 K loops centre within 2 Oe | yes |
| D-02 | 585 to 620 Oe | 585 to 622 | 2 nm loop traced from Fig. 6a, with and without offset removal | yes |
| F-08 | ratios 1.9, 3.7; 25 and 13 Oe | 1.91, 3.73; 25.1, 12.9 | 4.2/2.2, 8.2/2.2; 48 divided by each | yes |
| A-04 | excess +2.1, +3.1 nm; oxide adds 0.84 nm | same | measured − nominal; 1.1 × 0.76 | yes |
| E-04 (sampled) | 242, 234, 214, 187; 245, 245, 226, 193 K | same | log and linear interpolation to 200 Oe | yes |
| C-04, C-06 (sampled) | slope 1420 to 1440; intercept ±0.3 nm | 1429 ± 88; ±0.31 | least squares on the four points | yes |
| D-05 (sampled) | 4.7 times | 4.7 | 1134/240 | yes |

Figure pages 4, 6, 7 and 9 and Fig. 11 were looked at again; the values the Critical and Major findings rest on are consistent with them.

## 3. Quotations

All 47 claim texts were matched against the paper's text: 44 exactly, F-08 on words only, B-02 and B-04 not found by the matcher (column and page breaks). The last three were checked by hand and are verbatim. The claim strings in the scrutiny blocks agree with the registry, and page locations agree with a page-by-page search.

## 4. Consistency

No claim differed between its scrutiny block and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-09 | "Nearly constant" is an approximate statement without error bars; the 2 and 10 nm stacks lack the same 2.6 nm and every stack lacks Co | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Critical to Major) | Sec. 3.2.1 (2 and 10 nm stacks), Table 1 MS column, Fig. 7c. A narrower statement stands: every stack lacks 2.4 to 3.9 nm at 175 K, so the loss of magnetic Co survives, but not its constancy |
| F-04 | Coercivity and shift vanish together on warming; a positive shift of this size near blocking occurs in CoO/Co; the attribution is called tentative | partly | answered with evidence (C-005 Fig. 8 added: the reply is stronger than the review said, but no sample isolates the oxide) | — |
| G-05 | Oxide on top, two steps and a coercivity collapse together support the picture | yes, I-1 | none | — |
| B-02 | Fig. 5a shows the same 70/30 at 0 s | no | answered in the block: no fit giving it is shown | — |
| B-03 | 2 nm of native CoO agrees with the literature | yes, B-03 | none | — |
| C-05 | tox enters the layer model, not the fit | yes: either way the fit implies 3.05 nm per stack, not 2δ + 1.1 | none | — |
| C-07 | "≈ 2.6 nm" is approximate and MS is uncertain | partly: 6 nm differs by 1.3 nm, and no uncertainties are given | none | — |
| C-10 | The Si interface is stated to be taken as sharp | no | answered: assumption untested, at odds with Sec. 1, dropped in the Abstract | — |
| D-06 | Worded as tentative; roughness also named | partly | answered in the block: Abstract and Sec. 4 drop the hedge | — |
| E-05 | Decoupled, unequal layers must give two steps; the assignment limit is stated | yes, E-05 | none | — |
| F-01 | Table 1 and Fig. 11 both give +48 Oe | yes: the plotted loop crosses at −1089 and +1151 Oe | none | — |
| F-05 | The sentence refers to the 4 nm shift, and the others are qualified | yes, F-05 | none | — |
| F-08 | Measured 6 and 10 nm shifts are small whatever the ratio; grain size is also invoked | no | severity lowered (Major to Minor) | Sec. 3.2.3 (offset of up to 20 Oe; grain-size paragraph). The conclusion that pinning is weak in thick layers stands: measured +7 and −10 Oe; 25 Oe predicted is barely above the offset |
| G-01 | The paper itself says the layers differ in underlayer too | yes, G-01 | none | — |
| A-04 | The sentence is hedged, and deposition rates were calibrated by XRR | no: the review said the paper does not mention rate error | block and I-6 corrected; Major kept, since no calibration data are shown and the stack totals do not confirm nominal Co thickness | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-09 rated Contradicted and Critical although the block states a narrower form that stands | Partially Supported, Major; issue moved to 3.2; issues I-1 and I-2 renumbered | group_C, synthesis | C-09 | yes |
| 2 | F-08 rated Major although no conclusion changes; "well below the prediction" overstated (18 Oe gap, 20 Oe offset) | Minor; moved from I-4 to section 4 | group_F, synthesis | F-08 | severity only |
| 3 | "12 %" of moment reversed | 13 % | group_D, synthesis | D-06 | no |
| 4 | Paper said not to mention deposition-rate calibration | Sec. 2 XRR calibration added | group_A, synthesis | A-04 | no |
| 5 | CoO/Co positive bias given without size | +20 Oe at 175 K, about twice below 1 kOe | group_F, synthesis, citations | F-04, F-05 | no |
| 6 | Ref. 70 described as not supporting the remanence route | It mentions the route, citing others | group_F, ref_70, synthesis, citations | F-06 | no |
| 7 | Ref. 60 (Meiklejohn and Bean) called an exchange-bias review | Fixed | group_D | D-06 | no |
| 8 | Herzer's D⁶ law applied without saying it is for Fe-based ribbons | System stated | group_D | D-05 | no |
| 9 | Strohmeier rated "supports in part" though its abstract covers other oxide/metal systems | Supports | ref_46 | B-03 | no |
| 10 | Records of refs. 8 and 38 reported as matched but not in the lookup | Marked not checked; ref. 43 looked up (doi:10.1103/physrevb.47.15896) | checklist, synthesis limits | — | no |
| 11 | Unopened refs. 9 and 43 called "general" | Word removed; an unopened reference pointer also removed from Methods Topic 2 | group_A, methods | A-04 | no |
| 12 | Missing defences (Fig. 5a, the stated sharp-interface assumption, tentative wording, Sec. 4 on field cooling) | Added | group_B, C, D, F, synthesis, methods | B-02, C-10, D-06, F-04 | no |
| 13 | Small items: 3.15 nm; rounded Table 1 predictions unlabelled; "about half"; two reference texts incomplete; three sources without entries | Fixed | group_C, methods, citations, synthesis | C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (ref. 48; the Co2+ and CoO assignment as cited in B-04 and a checklist benchmark), C-007 (ref. 59; how the paper uses it in D-06 and F-05), C-016 (ref. 14; cited for Eq. (2) in C-05, judged from its title only), C-019 (ref. 50; its topic, from the record title). No verdict or severity rests on any of them.
