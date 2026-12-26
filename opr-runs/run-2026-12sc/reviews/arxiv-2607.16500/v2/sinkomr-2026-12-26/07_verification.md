# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the drafting reasoning)
Web access: yes (several publisher and repository hosts blocked by the network proxy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Farzaneh et al., Phys. Rev. Research 6, 013039 | full_text (preprint) | error | misattributed | published title put in place of the preprint title; statement kept |
| C-012 | Lankhorst et al., Condens. Matter 3, 19 | metadata | could not open | | added to the table; nothing rests on it |
| C-013 | Rzchowski et al., Phys. Rev. B 42, 2041 | metadata | could not open | | added to the table; nothing rests on it |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Their quotations were matched mechanically in the downloaded preprint texts; records were matched by identifier for all entries. C-001, C-006 and C-010, behind Major findings, were re-read in the relevant passages. C-002 was also re-read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 d/ξ | 0.70; 0.35, 0.82; 1.00, 1.94 | same | 470, 235, 550, 670, 1300 over 671 | yes |
| A-02 exp(−d/ξ) | 0.50; 0.70, 0.44; 0.37, 0.14 | same | exponentials of the ratios | yes |
| D-06 bare node | 2.1 T | 2.15 T | 2.068e-15 / (80e-9 × 12e-9) | yes |
| D-06 with islands | 0.27–0.55 T | same | L = 315 and 630 nm, same thickness | yes |
| E-02 gauge argument | uniform φ0 removable | same | φ0 ∝ L sin θ is linear in the bond vector for equal L | yes (bulk) |
| A-01 | 657 nm; 840 nm | same | 671 × (160/167)^1/2; (ħ vF l / 2Δ)^1/2 | yes |
| B-02 periods | 2.80, 0.471, 7.41 mT | same | Φ0/A | yes |
| B-04 ratios | 0.37, 0.30 | 0.38, 0.31 | 0.25/0.66; 0.14/0.45 | corrected |
| Methods Topic 2 | 0.30 mT; 0.1, 0.04 period | same | 170 mT × sin 0.1° | yes |
| C-05 | "may be convention" | 64 nm and 127 nm | ħ²/2m*α and ħ²/m*α, m* = 0.04 me, α = 150 meV·Å | no; corrected |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 30 exactly, F-04 ignoring symbols (checked by hand, verbatim, p. 6–7), D-07 not matched because it is split around a figure caption (checked by hand, verbatim, p. 4).

## 4. Consistency

No disagreement between blocks, synthesis table and claims.json before the changes below; claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The paper only claims ξ ≲ d for the control and proposes the isolated limit as future work (p. 7) | yes | none: the conclusions still use the control as outside the regime | — |
| B-08 | The abstract says "as predicted"; p. 2 and the conclusion word it as a prediction | partly | none: headline claim standing only in narrower form is Major; wording noted in I-4 | — |
| C-03 | The cited model gives perpendicular maxima for Rashba-dominated coupling | partly | answered with evidence; confidence lowered to Medium | — |
| D-06 | Any single-junction node is independent of filling, and f = 0 shows none at 100 mT (p. 4; Fig. 3c) | only partly | verdict raised to Supported, severity removed (was Partially Supported, Major) | p. 4 second Fraunhofer argument with Fig. 3c against 3e: interference at any effective junction length would show at f = 0 in the same device. The cited 160 nm-lead data (node near 1 T) point the same way |
| E-02 | The paper states the model does not explain the minimum (p. 2, p. 5) | yes | none: no calculated Ic is shown for the decay either | — |
| E-03 | It is a remark on simulated snapshots; the paper says the model is insufficient for the minimum | no | severity Major to Minor | p. 5 ("insufficient to explain the minimum") and the conclusion (p. 6), which claims only that the calculations capture field-induced vortex disorder, not an f = 1 versus f = 0 ordering |
| F-01 | The text says "may" and "presumably" (p. 5) | yes | alternative narrowed to network orbital effects; severity kept, since the abstract says "indicate" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 did not give weight to the f = 0 null or to the 160 nm-lead data in the same source | block rewritten; finding I-2 removed, remainder folded into I-1; later findings renumbered | group_D, synthesis, methods, group_F, ref_53 | D-06, F-01 | yes: D-06 Supported, none |
| 2 | E-03 rated Major | Minor | group_E, synthesis | E-03 | severity only |
| 3 | [46] described as not reproducing the perpendicular maximum; its model does for Rashba above Dresselhaus | reworded | group_C, ref_46, synthesis | C-03 | confidence only |
| 4 | 150 nm versus 300 nm put down to convention | computed values given | group_C, synthesis | C-05 | no |
| 5 | C-002 title was the preprint's | published title | citations, synthesis, ref_36 | C-05 | no |
| 6 | B-04 ratios rounded wrongly | 0.38, 0.31 | group_B | B-04 | no |
| 7 | [42], [43] named without table entries | added as unverified | citations, synthesis | none | no |
| 8 | Fig. 4(e) panel label and caption disagree; not noted | added as cosmetic point | synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 and C-013 (the paper's simulation algorithm and vortex-preference references); no review statement rests on them. Preprints were read for the published works; published versions were not opened.
