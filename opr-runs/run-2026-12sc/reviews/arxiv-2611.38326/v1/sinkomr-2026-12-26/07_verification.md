# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Dhavale et al. 2012 | full_text (arXiv:1201.3857v1) | error | misattributed | preprint title replaced by the published title; status corrected |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

Record lookup: `verify_citations.py` gave 9 matches and 2 year mismatches on its first run (C-001, C-002: arXiv year against journal year). Both journal records were found through Crossref and their DOIs are now the identifiers. The rerun gave 11 matches; one title (the Oriani record, which carries markup for 1.4×10^9) was compared by hand and agrees. Every recorded quotation was found in the saved copy of its source after removing symbols and line breaks. The passages behind C-005, C-006, C-007 and C-004 were reread.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2: Eq. (1) factor | twice the induced-image energy | twice | paper: μ0m²/(16πz³) at θ=0; [C-006] with β=90°: μ0m²/(32πz³) | yes |
| C-02, I-2: total at 0.25 mm, h = 1 mm | 15.9 µJ printed, 4.6 µJ correct | 15.89, 4.62 µJ | m = 6.17e-4 A m²; z' = 0.75 mm, h' = 1.5 mm; 22.53 (or 11.27) − 6.68 + gravity | yes |
| C-02: minimum, printed formula | gap 1.66 mm | 1.70 mm without gravity, 1.66 mm with | numerical minimum | yes; wording clarified |
| C-06: plotted total at 0.27 mm | 15 µJ | 14.4 µJ (printed), 3.9 µJ (corrected) | as above; FEM point read as 8.4 µJ | no; corrected to 14 |
| D-05, I-3: power in magnet | 87 nW | 85–86 nW at nd = 6.9–7.0e12 | 0.76·2π·723 s⁻¹ · nd · ħ·2π·5.37 GHz | yes |
| D-05, I-3: radiative temperature | 26–47 K | 26.3–46.8 K | (P/εσ4πa² + 1.5⁴)^¼, ε = 1, 0.1 | yes |
| A-01, I-1: Q0 error from coupling | 17%, 43% | 17.0%, 42% | (√2/4)(25 − 1/25)·ΔP/P·25/26 | yes |
| A-01: Qext ±1% | 2.6–4.4e9 | 2.64–4.44e9 | 1/(1/QL − 1/Qext − 1/Qext,2) | yes |
| B-03: field against measured range | about 10^5 times | about 10^4 times | 400 mT / 25 µT (250 mG) = 1.6e4 | no; corrected |
| C-04 | 106² + 255² ≠ 53² + 319² | 76 261 ≠ 104 570 | | yes |
| D-06 | 120 W | 117–120 W | 0.59–0.6 µW × 2.0e8 | yes |
| E-03 (p. 4 values) | QL 9.0e6 without flux loss | 9.0e6 | 1/(1/7.4e6 − 1/4.2e7) | yes |

The review's own frozen-image script was rerun: 159.6, 52.0 and 316.9 Hz.

## 3. Quotations

All 40 claim texts were matched against the paper's text: 39 exact, 1 (B-01) as words only, because a page break splits the sentence; checked by hand, verbatim. 0 not found.

## 4. Consistency

`build_claims.py` found no difference between blocks and registry. `claims.json`, the synthesis appendix and the blocks were rebuilt or checked after the repairs.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Qext,1 is constant and can be fixed where β1 is near 1; the ±17% bars include calibration; 3.3e9 lies within them | no | answered with evidence; stays Major (neither the method for Qext at 1.5 K, its precision nor the basis of the bars is stated, and no 1.5 K point is plotted) | — |
| C-01 | p. 5 frequencies use the correct factor, so the equilibrium exists whatever Fig. 3 shows; the abstract says the magnet is modelled | partly | answered with evidence (FEM totals show no minimum, p. 8 attributes the result to FEM too); stays Major; confidence High to Medium | — |
| C-02 | a plotting error only; equilibrium and frequencies are right | partly | answered with evidence: the FEM check is made against the plotted potential and fails for the corrected one; stays Major | — |
| C-06 | disagreement is confined to small gaps, where the paper allows deviations | partly | answered with evidence: the paper's limit is 0.25 mm, and the corrected model differs from FEM at 0.27 and 1 mm; stays Major | — |
| C-07 | parameters were fitted on one test and held for the others; H and H–φ are close variants; no paper number beyond Fig. 3d depends on the benchmark | no | verdict lowered Contradicted to Partially Supported; severity lowered Major to Minor | p. 5: "the oscillation frequencies follow from the eigenvalues of the stiffness matrix" (image model, not FEM). The source (Sect. 3.1) shows later tests predicted with fixed parameters. Conclusions stand once the sentence is qualified |
| D-05 | Qm = 10^4 is stated as an assumption; ground-state cooling is already said to be out of reach | partly | answered; stays Major (no heat balance anywhere in the paper). Removed the statement that magnet moment and resistivity would not hold, and limited the claim about n_th | — |
| E-02 | "ultrahigh-coherence" describes the resonator; the loading is stated in the text | no | verdict lowered Partially Supported to Supported; severity Major to none | p. 7: "the loaded linewidth is κ/2π = 723 Hz, dominated by magnet-induced losses, compared with 43 Hz for the unperturbed cavity"; p. 7–8 (ground-state cooling out of reach); p. 8 proviso. The sentence is a forward statement about the proposal, and the paper does not ignore the loss |
| E-03 | Nb3Sn is one of three alternatives; higher Jc allows higher levitation and so less eddy loss | partly | verdict lowered Contradicted to Partially Supported; severity Major to Minor; confidence High to Medium | p. 5–6: "Increasing the critical current density Jc strengthens the flux-pinning force, enabling the stable levitation of larger or more strongly magnetized objects at greater levitation heights"; p. 8 offers heights and moments as alternatives, so the outlook stands |

C-08 (Minor, not part of the Major pass) was reread with its source check: the p. 5 sentence can mean Jc(B) from [32] used in a 1.5 K model. Verdict Contradicted to Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Plotted total at 0.27 mm given as 15 µJ; corrected-model comparison missing | 14 µJ; added 3.9 µJ and −1.4 µJ | 00, group C, 06 | C-06 | no |
| 2 | Minimum formula quoted without saying gravity was included | both values given | group C | C-02 | no |
| 3 | Field ratio 10^5 | 10^4 | group B | B-03 | no |
| 4 | [40] said to contradict the claim | supports in part | group C, ref_40, 05, 06 | C-07 | yes, severity Major to Minor |
| 5 | E-02 judged on a loss the paper states | Supported | group E, 06 | E-02 | yes |
| 6 | E-03 dismissed the indirect route | Partially Supported, Minor | group E, 06 | E-03 | yes |
| 7 | [32] verdict read one way only | Partially Supported | group C, ref_32, 06 | C-08 | yes |
| 8 | Heating consequences overstated | limited to Qm and internal damping | group D, 06 | D-05 | no |
| 9 | C-01 lacked the reason the equilibrium claim is narrowed | FEM evidence added | group C, 06 | C-01 | no (confidence) |
| 10 | [32] cited by preprint title; C-001, C-002 lacked journal identifiers | published title; DOIs added | citations.json, 06 | C-08, A-07 | no |

Final sweep: no source is marked removed; the one corrected source (C-004) appears under its published title in `citations.json` and the synthesis. The short title in `ref_32.md` is descriptive only.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the cited sources. Published versions of sources read as preprints were not opened (all but C-005). The BCS fit in A-03, the Ni-plating remark in B-01 and the partial-flux-expulsion remark in C-01 are recollections or judgement, not cited sources.
