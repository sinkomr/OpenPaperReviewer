# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, ran in one agent, as SKILL.md allows. To make up for the missing fresh context, every claim quotation was compared with the paper text by a script, every number the review derived was recomputed by a script, and every outside source was re-checked against its record with `scripts/verify_citations.py`.

Resumed run: yes. The run was interrupted by a usage limit after Phase 3 groups A and B and the Phase 4 reference files had been written. On resumption the folder held `00_extraction.md`, `01_checklist_and_references.md`, `02_claims_registry.md`, `03_scrutiny/group_A.md`, `03_scrutiny/group_B.md` and `04_references/ref_14, 24, 30, 31, 34, 43, 44, 55.md`. The last files written (group_B.md and the reference files) were checked and found complete (group_B ends with its summary; one summary count was corrected from "8 Supported" to "9 Supported"). Work continued with groups C–F, then Phases 5–7.

Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Jiao et al., J. Supercond. Nov. Magn. 38, 151 (2025) [43] | metadata | could not open | — | kept as unverified; the review reports only what the paper says about it and no verdict rests on it |
| C-012 | Bonrath et al., Phys. Kondens. Mater. 4, 382 (1966) [56] | metadata | could not open | — | kept as unverified; B-08 rests on C-011 and on the NPD data, not on C-012 |

Valid: C-001 (full text, arXiv version), C-002 (full text, arXiv version), C-003 (full text), C-004 (full text, arXiv version), C-005 (full text, arXiv version), C-006 (abstract), C-007 (full text, arXiv version), C-008 (full text, arXiv version), C-010 (abstract), C-011 (abstract) (10 sources). `verify_citations.py citations.json`: 12 matches, 0 mismatches.

Each valid source was checked against the statement the review attaches to it:
- C-001: sol-gel route and δ ≈ 0.07 (abstract), TDW ≈ 140 K defined from the resistivity minimum (p. 4–5); absence of any low-temperature structure, bond angle or bond length in the arXiv text (searched for "168", "Ni-O", "angle", "neutron", "5 K"). The review states only that the Table 1 values were not found in this version, not that they are wrong.
- C-002: quoted sentence (p. 4); Extended Data Table 2 coordinates used for the recomputations below.
- C-003: quoted sentence on θCW and crystal-field levels (p. 6 of the PDF).
- C-004: identification of the propagation vector as the first step (Sec. 2).
- C-005: frequency dependence of the ac-susceptibility peak (Sec. 2).
- C-006: paramagnetism of all Nd-doped samples and unchanged TDW (abstract).
- C-007: θ = 164.2(5)° for La2SmNi2O7 and 168.5(3)° for La3Ni2O7 (p. 4); no discussion of magnetic order in the text (searched for "magnetic order", "antiferro", "Curie", "spin glass").
- C-008: abstract sentence on the new phase; 500 °C, 77–100 bar, slow vs fast cooling (pp. 4–5).
- C-010: spin-glass state and TDW suppression with Tb (abstract).
- C-011: 2.42 K and 7.85 K (abstract).

Statements in the review that rest on reasoning rather than a source, flagged so they are not read as checked literature: that a powder-averaged metamagnetic transition of anisotropic Tb3+/Dy3+ moments can give a dm/dH maximum near 1 T (B-07, B-12); that broader-than-resolution magnetic peaks indicate a finite correlation length (C-03); that failure to index with the nuclear cell does not imply incommensurability (C-04).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | mol% 4.2, 11.4, 12.9, 27.2 | 4.2, 11.4, 12.9, 27.2 | n_imp/(n_imp + n_327) with M(La2.7Ln0.3Ni2O7), M(Ln2O3), M(LaYbO3) | yes |
| A-04 | 23, 46, 50, 55% (paper's assumption) | 23, 46, 50, 55 | Ln_imp/(Ln_imp + 0.3·n_327) | yes |
| A-04 | ≈29, 79, 90, ~100% (mass balance) | 29, 79, 90, 100 | Ln_imp / (0.1 × all La+Ln sites) | yes |
| A-02, D-01 | volume ratio 0.9845 (Tb), 0.9833 (Dy) | 0.9845, 0.9833 | abc / a0b0c0 from Table 1 | yes |
| D-01 | a −0.66/−0.68%, b −0.24/−0.21%, c −0.65/−0.78% | same | Table 1 ratios | yes |
| B-11 | µ0HE 5.61, 4.22 T; µ0HA 0.109, 0.077 T; µ0HSF–P 11.12, 8.36 T | same | Eq. (3); HA = HE − √(HE² − HSF²); 2HE − HA | yes |
| B-12 | HA/HE 0.0194, 0.0182 | same | ratio | yes |
| B-09 | Dy free-ion 10.65 µB | 10.646 | (4/3)√(7.5 × 8.5) | yes |
| F-01 | dG 15.75, 10.50, 7.08; Gd predicted ≈ 20 K | 15.75, 10.50, 7.08; 19.8 K | (gJ − 1)²J(J + 1); 13.2 × 15.75/10.5 | yes |
| F-02 | 1.23, 1.60, 1.48 | 1.234, 1.600, 1.482 | ratios | yes |
| C-02 | d = 4.67 Å, 2.97 Å; Echidna 2θ 25.3°, 40.3° | 4.666, 2.969; 25.34°, 40.32° | d = λ/(2 sin θ), λ = 2.4153 Å; then λ = 2.0468 Å | yes |
| C-09, synthesis | Tb 7.31 wt%; 1 wt% Tb4O7 ≈ 12% of Tb | 7.31%; 11.6% | 0.3·M(Tb)/M; 0.01·(Tb mass fraction of Tb4O7)/0.0731 | yes |
| D-03, ref_24 | θ(Pr0.3) 166.2°, θ(Pr1) 164.2° | 166.22°, 164.16° | 180° − 2 atan[(y_O1 − y_Ni)b / (z_Ni c)] | yes |
| D-05, ref_24 | Ni–O3 1.917, Ni–O4 1.938, Ni–O1 1.971, Ni–O2 2.194 Å | 1.9173, 1.9385, 1.9708, 2.1938 | distances from Extended Data Table 2 (x = 0.3) | yes |
| D-05 | flat in-plane bond 1.920 Å; offsets 0.58, 0.69 Å | 1.9204; 0.580, 0.694 | √((a/4)² + (b/4)²); √(L² − 1.9204²) | yes |
| D-07 | a/b 0.9878, 0.9837, 0.9832 | 0.98778, 0.98369, 0.98315 | Table 1 | yes |
| D-02 | b −0.05%, a −0.36%, c −0.26% | −0.05, −0.36, −0.26 | Table 1 (5 K) vs values read from Fig. 2(b) | yes (plot reading ±0.001 Å) |

Values read from figures (TDW markers, Fig. 2(b) lattice parameters, Fig. 2(d) fractions, onset of the Fig. 5(c) intensity) were read from 100 dpi renderings and are marked as such in the claim blocks.

## 3. Quotations

All 51 claim texts in `claims.json` were compared with the paper text by script (whitespace and line-break hyphenation normalised): all are verbatim. Locations were checked against the page images for the claims in groups C and D and spot-checked elsewhere. Quotations from sources were copied from the opened texts.

## 4. Consistency

`claims.json` was generated by script from the registry and the scrutiny blocks, and the synthesis Appendix A was compared with it: verdict, severity and confidence agree for all 51 claims. One registry change: C-06 was set to headline: no in Phase 7, because its content (onset temperatures from NPD) is a supporting detail of the headline C-03, and a Minor severity is not allowed for a headline claim that does not fully stand. Its verdict, severity and confidence were not changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-03 | "Long-range" is standard usage when magnetic Bragg peaks appear; χ and NPD agree on the temperatures. | yes, in C-03: the widths (1.21°, 1.42°) are given without the resolution, and the paper's own conclusion says "apparent long-range". The verdict credits the order itself. | none |
| C-09 | No impurity is seen by two diffraction techniques; the field-induced moment sits at 327 positions. | yes, in C-09: no detection limit, no ordered moment; field-induced moment would appear whatever the source of the zero-field order; post-anneal persistence of Amam. | none |
| E-09 | The paper only says "may" and admits the contributions cannot be separated. | yes, in E-09: the verdict is Partially Supported (co-occurrence stands), not Unsupported; Major because it is in the abstract. | none |
| A-07 | The candidate models are all La3Ni2O7 stoichiometry, so "polymorph" is fair. | partly: [34] (C-008) shows single and triple layers, i.e. altered stacking; composition not measured. Verdict kept as Partially Supported. | none |
| F-04 | [31] measured susceptibility and would have reported order. | yes: absence of a report is not a reported absence; verdict Partially Supported, Major under the rubric's headline rule. | none |
| F-05 | "Promising" is a judgement, stated as motivation. | yes: the narrower statement (candidates for pressure work) is credited; "establishing" is the overreach. | none |
| D-05 (Minor) | The La3Ni2O7 values are from the authors' collaborators' data in [14]. | partly: the published [14] could not be read, so the review says the source could not be traced, not that it is wrong; the geometric argument and the Pr0.3 comparison stand independently. | verdict kept as Unsupported (not Contradicted) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Group B summary counted 8 Supported | 9 Supported | 03_scrutiny/group_B.md | none | no |
| 2 | Empty "Blocked by" line in A-07; F-04 listed C-03 as blocking although it fails partly for other reasons | removed | group_A.md, group_F.md | A-07, F-04 | no |
| 3 | C-06 marked headline with severity Minor, against the rubric's headline rule | headline set to no (supporting detail of C-03) | 02_claims_registry.md, claims.json | C-06 | no |
| 4 | Checklist text pointed to P-27 for composition | P-51 | 01_checklist_and_references.md | none | no |
| 5 | Extraction listed the θ "strongest to date" claim (D-04) as headline | removed from the headline list | 00_extraction.md | D-04 | no |

Final sweep: no source has the result "error"; C-009 and C-012 are used only as unverified and appear so in the synthesis.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 ([43]): the paper's report that [43] found annealing preserved the Tb anomalies (E-08, E-09). No verdict rests on it.
- C-012 ([56]): the Dy2O3 ordering temperature of 1.2 K (B-08). The verdict rests on C-011 and the NPD data.
