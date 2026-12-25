# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Jiang et al. 2024, ref. 33 | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-004, C-006 to C-013 (12 sources), and C-014 (XrayDB), added in this phase. The record lookup matched 11 entries; C-002 and C-003 differ only in year (arXiv preprint against journal year); C-014 has no identifier to look up. Recorded quotations for C-006 to C-013 were matched against OpenAlex or Crossref abstracts (C-009's was replaced by a longer exact one). The lookup shows a correction notice on ref. 37 (not read), now noted.

The description of ref. 40 [C-003] was wrong in one respect: its film is 100 nm thick, not of similar thickness to the paper's 42.9 nm (corrected, see section 6). The source and its values are otherwise as stated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09 peak widths (200), (111), (220) | 0.85, 0.73, 0.64 nm^-1 | 0.90, 0.89, 0.70 nm^-1 | half height of the Fig. 1a fit curve on the embedded 839 px image; scale 19.3 px per nm^-1 from the three peak positions | within ±0.15; new values used |
| B-09 coherence length | 6.7, 7.7, 8.8 nm | 6.3, 6.4, 8.1 nm | 5.655/Δq | roughly; updated |
| B-09 footprint broadening (added) | - | about 0.5 nm^-1 | footprint 25 μm/sin 0.28° = 5.1 mm; Δ(2θ) ≈ L sin2θ cos2θ/229.4 mm ≈ 0.010 rad; Δq = k cosθ Δ(2θ), k = 46.9 nm^-1; 0.90 less 0.5 in quadrature is 0.75 nm^-1 | own estimate |
| B-04 critical angle | 0.284° (0.277°) | 0.290° (0.283°) | √(2δ), δ = 1.28e-5 at 5.56 g/cm³ [C-014]; the earlier value used the bulk density 5.39 g/cm³ with a = 4.197 Å | no; corrected |
| B-04 intensity depth at 0.28° / 0.30° | 9-12 / 21-45 nm | 8-11 / 25-32 nm | λ/(4π Im√(α² − 2δ + 2iβ)), β = 6.2e-7 [C-014] | roughly; updated |
| B-12, B-13 | H 3.6 at.%, N vacancies 3%, O 8% | same | 0.047 × 5.92 fm divided by 3.74, 9.36, 3.56 fm | yes |
| C-04 | L_K 14.3 pH/sq | 14.3 | ħ×22.7/(π×1.76 k_B×2.2 K) | yes |
| C-09 | 15.0 nm | 15.0 | Hc2(0) = 0.69×2.2×0.96 = 1.46 T; √(Φ0/2πHc2) | yes |
| C-10 | D 1.20 cm²/s | 1.20 | 1/(ρe²N) | yes |
| C-11 | 12.8 nm | 12.8 | √(πħD/8k_BTc) | yes |

C-08 (Contradicted, Minor): the p. 8 equation was checked on the rendered page; Tc is in the denominator as quoted.

## 3. Quotations

All 41 claim texts were matched by `build_claims.py`: 39 exact, C-06 as words only (Roman numeral symbol in "type Ⅱ"), A-03 not matched because the text layer breaks "nm-resolution" at a line end. Both were checked by hand (p. 8 and p. 4) and are as quoted.

## 4. Consistency

Before this phase the blocks and the synthesis table agreed. After the changes, `claims.json` was built from the registry and blocks, and the synthesis appendix was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (was Critical) | The abstract clause states the purpose of the recipe step; p. 4 says H2 plasma was applied "with the purpose of" removing ligands and carbon and cites earlier work; the results claimed are epitaxy, transport and low O and H, none of which depends on showing the step's effect | no | severity lowered to Major; headline flag removed (verdict stays Unsupported) | p. 4 (purpose wording, cited work) and conclusion p. 12, which claims HPA-ALD "as a feasible tool", not that the step was shown to suppress impurities; the epitaxy and transport conclusions therefore survive |
| B-04 | The angle is above the measured αc and Figure S2 shows it | yes, in part | answered with evidence (XrayDB constants; computed αc 0.283-0.290°) | - |
| B-06 | Discrete spots without arcs show long-range order | yes | none; narrower form stands | - |
| B-07 | A bulk-sensitive angle includes the interface | yes | none: the signal averages over the probed depth and the depth is shallow | - |
| B-09 | Widths were corrected for resolution, or taken from other cuts | yes | answered with footprint estimate; no correction or other cut is stated | - |
| B-12 | The text only says "suggesting", and neither abstract nor conclusion claims stoichiometry | no | severity lowered to Minor | p. 7 hedge; abstract and p. 12 claim only low O and H impurities, so every conclusion stands without the phrase |
| B-13 | 3.7% H is the paper's own figure, comparable to other ALD TiN | yes (ref. 28 noted) | none: one degenerate SLD without uncertainty carries a headline claim | - |
| C-14 | The text says "comparable" and hedges any link; widths are instrument-limited | yes | none: the abstract states the comparison without the hedge | - |
| D-05 | The statement says "suggest" and is limited to the TEY probe depth | yes | none: the conclusion extends it to the whole film | - |
| D-06 | Two independent probes agree | yes | none | - |
| E-01 | "Favourable" refers to kinetic inductance, as the sentence goes on to say | yes | none: the lower Tc is not discussed; ref. 40 thickness corrected | - |
| E-03 | TiN is an established material for quantum circuits, and p. 12 says only "promising" | yes | none: the abstract says "demonstrate", and no loss is measured for these films | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Critical and headline | Major, not headline | group_A, registry, extraction, synthesis | A-02 | no (severity) |
| 2 | B-12 rated Major | Minor | group_B, synthesis | B-12 | no (severity) |
| 3 | Critical angle computed with the bulk density, attenuation from recollection; α called "essentially" αc | 0.283-0.290°, α at or slightly below; C-014 added | group_B, 05_methods, synthesis | B-04 | no |
| 4 | Peak widths slightly low | 0.90, 0.89, 0.70 nm^-1; D 6-8 nm; footprint estimate added | group_B, group_C, extraction, synthesis | B-09, C-14 | no |
| 5 | Ref. 40's 100 nm film listed as "at similar thickness" | thickness and method stated | group_E, ref_40, synthesis | E-01, C-03 | no |
| 6 | Ref. 37 record said no notices | correction notice recorded | ref_37, 01_checklist | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. 33): what the paper cites it for (impurity suppression by the H2 step, orientation relationship) was not checked (A-01, A-02, B-08). Refs 37-39 and 43-47 were read as abstracts only.
