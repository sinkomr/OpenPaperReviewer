# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| (none) | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Record lookup: 7 of 7 match. C-001 to C-006 were checked against the arXiv texts Phase 4 read; published versions were not opened. C-007, the correction notice on ref [62] recorded in Phase 1, had no entry; it was opened in this phase and added. The paper's ref [23] is mentioned in the review only as not opened, and nothing rests on it. One statement attributed to C-004 (the field range of its quantum-oscillation onset) gave the wrong conditions and was patched (section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2 | σxy ≈ 0.81, σxx ≈ 0.40 e²/h | 0.81, 0.40 | ρxx = 0.9×1.2/2.2 = 0.491; 1/(0.491²+1) = 0.806; 0.491/1.241 = 0.396 | yes |
| C-03 | σxx ≈ 0.2 e²/h | 0.19 | ρxx = 0.36×1.2/2.2 = 0.196; 0.196/1.039 = 0.189 | yes |
| I-2 | 21-27 kΩ | 21.2-27.1 | 0.82 and 1.05 × 25.81 kΩ | yes |
| C-02, Fig. 3g | Rxx 0.82-1.05 h/e² | same | read again from the panel | yes |
| C-02, Fig. 3d | Rxx min 4.7 kΩ, Rxy 1.06 there, 0.91 at 0.535, barrier 0.7 h/e² | 4.6, 1.06, 0.91, 0.70 | read again at 600 dpi | yes |
| C-02, Fig. 3d | Rxy above 1.4 near ν = 0.48 | not readable | the trace leaves the panel at about 1.35 h/e² near 0.49 | no, corrected |
| C-03, Fig. 3c | Rxx min ≈ 9 kΩ, Rxy touches h/e² | 9.1 kΩ, yes | read again | yes |
| D-03, E-02 | change of about 0.4%; 8% at 20 meV | 0.41%, 8.1% | slope (3.712−3.447)/19 = 0.01395; T(0) = 3.433; 0.014/3.433; 0.279/3.433 | yes (linear extrapolation) |
| A-04 | 0.29 e·nm; 0.17 needs ε_M ≈ 15 or t ≈ 0.41 nm | 0.288; 15.2; 0.41 | (3.7/9)×0.7 | yes |
| C-08 | 0.0062 T⁻¹ expected, drawn lines 11% shallower | 0.0062; 0.0055; 11% | 2.418×10¹⁰/3.90×10¹²; 0.055/10 T; 1−0.0055/0.0062 | yes |
| B-06 | thresholds 50, 38, 19 mV/nm | same | 8, 6, 3 meV / 0.16 e·nm | yes |
| C-06 | symmetrized Rxx to about −1.5 kΩ | −1.5 kΩ | −0.057 h/e² read from Fig. 3g | yes |

## 3. Quotations

All 35 claim texts were run through the mechanical match: 14 exact, 6 as words only, 15 not found. The misses come from symbols and subscripts. Those of all Critical and Major claims, and the others, were compared by eye with the layout text and are verbatim apart from omitted lead-in words ("Intriguingly", "While"). The quotations from the Discussion used under E-03 are verbatim.

## 4. Consistency

Verdict, severity and confidence agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (built from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | Same flake, B layer neutral, and the Discussion words the mechanism as a proposal | partly | answered with evidence; severity kept | — |
| C-02 (Major) | Rxy stays at ±h/e² across the sweep with hysteresis; early fractional states had Rxx near 20 kΩ [C-002] | partly | answered with evidence; kept | — |
| C-03 (Major) | The feature follows C = 1 to about 6 T (Fig. 4a); large Rxx does not rule out a developing gap | partly | answered with evidence; kept | — |
| E-01 (Major) | Both regions are on one flake and the optical contrast is on the same chip | yes | none | — |
| D-02 (Major) | The claim says "consistent with a TEC", and C = 1 at Γ and three M points is the crystal manifold of [C-003] | no: the block conceded the consistency and asked for more than the claim asserts | verdict lowered to Supported (confidence Medium); missing S(q), second cluster and V_B scan kept as notes | abstract and p.7 wording; Fig. 3h and caption; ED Fig. 8a-e. The claim asserts consistency, which these show |
| D-03 (Major) | The trace deficit does rise with V_B, as stated | yes: direction granted, size and dispersion are the objection | none | — |
| D-05 (Major) | The potential is offered as a consideration, and an asymmetry is plausible | partly | answered in the block; kept | — |
| E-03 (Major) | The abstract uses QAHC as a synonym of TEC and the Discussion names QAHC as a candidate for 0.53; the Discussion gives the nuanced classification | no | severity lowered to Minor; verdict Contradicted kept | Discussion, p.7: 0.53 is distinct from TEC states, which occur only at commensurate fillings, and its nature is open. The competition argument rests on 1/2 and 2/3, and C-05 is unaffected, so a relabelling in the abstract is the whole correction |
| E-06 (Major) | The abstract speaks of experimental evidence and no earlier TMD crystal state was found | yes | none | — |
| E-08 (Major) | A remote layer visibly changes the states | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Rxy above 1.4 near 0.48" exceeds the plotted range | "leaves the panel above about 1.35 h/e² below 0.49" | group_C | C-02 | no |
| 2 | P-23 said the reference demonstrations show Rxx → 0 for each gapped state; [C-002] has Rxx ≈ 20 kΩ at −2/3 | item restricted to the ν = −1 benchmark; the −2/3 value now used in the authors' reply | 01, group_C, synthesis, citations | C-02, C-03 | no |
| 3 | B-08 put the 2/3 cut (+9.7 mV/nm) inside a window given as 0 to −25 mV/nm | window stated per filling; 2/3 rests on the schematic Fig. 2c | group_B | B-08 | no |
| 4 | A-03 gave the conditions of [C-004]'s oscillation onset as D = 0, ν between 2/3 and 1 | D = −5 mV/nm, fan from ν = 1, 300 mK | group_A | A-03 | no |
| 5 | D-02 asked for evidence beyond what the claim asserts | Supported, no severity, Medium; I-3 removed from main problems and noted in section 4 | group_D, synthesis, 05 | D-02 | yes |
| 6 | E-03 severity did not follow the rubric's test | Minor; I-4 moved to section 4 | group_E, synthesis | E-03 | severity only |
| 7 | E-02 did not answer the proposal wording; "what survives" read as a narrower form of the claim | reply added; geometry stated as a hypothesis | group_E, synthesis | E-02 | no |
| 8 | Replies not recorded for C-02, C-03, D-05; Fig. 3e field E missing in the synthesis | added | group_C, group_D, synthesis | C-02, C-03, D-05 | no |
| 9 | Correction notice on ref [62] had no citations entry | C-007 added; noted in Appendices B and C | citations, synthesis | A-04 | no |

Final sweep: no source was marked as an error, so none remains in use. No reference to the removed items I-3 or I-4 remains outside this log.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. Published versions of C-001, C-002 and C-003 were not opened.
