# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-013 (13 sources). Record lookup (`verify_citations.py`): the 12 original entries match; C-013 was confirmed from its publisher page. Quotations: C-001, C-002, C-003, C-005, C-007, C-008, C-011, C-012 matched against the downloaded copies; C-004 and C-009 (OpenAlex abstracts) and C-010 (Crossref abstract) re-read; C-006 moved to the published version. The Ref. 15 Author Correction, noted before but not read, was opened and added as C-013; it replaces Fig. 2e only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, HDL (RT hot-cap) | 52 mT | 52.3 mT | 9.7 × 1.5e10 × 3.29e-16 / (763e3 × 1.2e-9) | yes |
| B-02, predicted signal | 6 and 3 mΩ | 6.2 and 3.1 mΩ | 0.5 × 520 Oe × 24 µΩ/Oe, × 1e4/(H+1e4) | yes |
| B-02, cold-cap RT at 10 kOe | 1.5 mΩ | 1.55 mΩ | 0.5 × 221 × 0.24 / 17000 Ω | yes, inputs now stated |
| B-02, measured antisymmetric part at 10 kOe | 0.35 and 0.4 mΩ | 0.33 and 0.33-0.4 mΩ | re-read from Fig. 4 at 900 dpi | yes |
| B-02, J needed for agreement | added | about 2e9 A/m² | 1.5e10 × 0.35/3.1 = 1.7e9 | new |
| C-03, density | 14.5 and about 12 g/cc | 14.5 and 12.4 g/cc; 14.7 and 12.6 with re-read fractions | additive atomic volumes | yes; caveat added (Pt-W alone at 46 % Pt gives 20.3) |
| C-03, r | -0.9, -0.6 | -0.92, -0.60 | 11 points from Fig. 7b | yes |
| D-03, r | -0.90, -0.38 | -0.90, -0.38 | Fig. 10 values, six and four points | yes |
| C-06, r | 0.76 | 0.76 | Fig. 9, seven points | yes |
| D-01, share of angle | 0.25-6 % | 0.25-6 % | 5-8 × 0.005-0.015, over 10 and 2 | yes |

## 3. Quotations

All 31 claim texts were run through `build_claims.py`: 26 exact, 3 matching as words only (C-01, C-03, C-04), 2 not found (B-01, E-06). The last two and B-07 were checked by hand: they differ only through a lost line-break hyphen, a page break or symbol extraction. No claim was misquoted or mislocated.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Effective stack-level value; Nernst or conventions account for the small high-field signal; J differs | partly | answered with evidence (low-field peak, convention factors, J needed) | — |
| B-03 | Negative "under the present sign convention", contrast with earlier work acknowledged | yes | none | — |
| B-04 | Signals exist on disordered films | yes | none | — |
| B-05 | The claim is only that no common trend exists | yes | none | — |
| B-07 | Unsaturated loops themselves show hot-cap Hk above cold-cap; Ms larger at every temperature | no | severity lowered (Major to Minor) | Fig. 4 (hot-cap loops linear to 10 kOe, cold-cap bend at 5-7 kOe) and Fig. 5b: the comparison the claim states stands; only values and uncertainties are missing |
| C-03 | Pt-W is dense; interface layers are fitted separately | no | answered with evidence; density argument softened; Major kept because roughness against angle is not shown and samples cannot be matched | — |
| C-05 | W tail into the Bi region appears in all seven samples | yes (roughness and projection not separated) | none | — |
| D-01 | A positive alloy cannot explain a negative angle whatever its size | yes | none; Major kept for the unsourced size, Co and β-W | — |
| D-03 | Six points, r ≈ -0.90; scatter and lack of proof admitted (Sec. 3.6) | partly | answered; confidence lowered (High to Medium), experts could weigh the correlation differently; omitted-sample observation added | — |
| D-05 | "Inferred" and "plausibly"; not definitive proof | yes: no experiment varies W, and the Conclusion states it as established | none | — |
| E-06 | Sec. 3.7 says manufacturability is not proven | yes: that caveat does not cover the torque | none | — |
| D-04 (Contradicted) | "Monotonic" used loosely beside "some scatter" and "tend to" | no | noted in the block; Minor kept | — |
| A-02, E-01 (Contradicted) | Fig. 2b legend error; "high" excludes 1.3 | A-02 yes; E-01: Ref. 18 itself calls 1.3 large | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 rated Major although its comparison stands | Severity Minor; moved to minor points; issues renumbered | group_B, 06 | B-07 | no |
| 2 | Linearity in current: the RT cold-cap peaks do scale, not mentioned | Stated | group_B, 06 | B-02 | no |
| 3 | C-03 density called unphysical without the Pt-W and fit-model reply; missing roughness comparison not noted | Softened; comparison point added | group_C, 05, 06 | C-03 | no |
| 4 | "Pt fraction tracks the response" (Fig. 9 plots Pt against density, not the angle) | Reworded | group_D, 06 | D-05 | no |
| 5 | Omitted sample's W level not examined; "measured sample" overstated what is known of its torque | Added; "profiled sample" | group_D, 06 | D-03 | no |
| 6 | D-03 confidence High | Medium | group_D, 06 | D-03 | no |
| 7 | Wording of the C-002 crystallinity result was unclear | Reworded | group_B | B-05 | no |
| 8 | Ref. 15 correction unread; preprint used | Published version and correction read | citations.json, ref_15, 06, run.json | E-03, E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-009 and C-010 were read as abstracts only, and C-001, C-002, C-005, C-007, C-011 and C-012 as arXiv versions.
