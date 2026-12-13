# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run by the one agent that wrote phases 0–6 (SKILL.md allows a single-agent run). The checks below were done by re-opening sources and re-running scripts, not from memory, but a checker that wrote the review may see what it expects.
Web access: yes
Resumed run: no (the output folder did not exist at the start).
Sub-agents used: none.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Lacorre, J. Solid State Chem. 97, 495 (1992) | metadata | could not open | — | kept as unverified; the only statement resting on it (that [23] may not contain a superconductivity prediction, E-06) is worded as "not checked", and E-06's verdict rests on C-004 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (11 sources). Each was re-opened in this phase (publisher page, arXiv PDF or Crossref abstract) and its quotation compared with the source text. `scripts/verify_citations.py citations.json`: 12 of 12 records match after adding first authors to C-009 and C-010 (see corrections 1–2).

Scope of the citations table: it holds every outside source the review itself relies on. The paper's 40 references were record-checked in Phase 1 with `verify_citations.py` (38 match, [24] mismatches); those not used as evidence for a review statement are reported there and not entered in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | Ni +1.2 | +1.2 | (2·12 − 6·3)/5 = 6/5 | yes |
| A-07 | Ni +1.64, +1.48, +1.28 | same | (2x − 18)/5 for x = 13.1, 12.7, 12.2 | yes |
| A-06 | parent 15.9 → Ni +2.76 | +2.76 | (31.8 − 18)/5 | yes (not stated in review) |
| B-06 | GL check 10.1 T at 14.2 K | 10.1 T | t = 14.2/18.2 = 0.780; t² = 0.608; 41.5 × 0.392/1.608 | yes |
| B-06 | WHH ≈ 29 T | 28.9 T | 0.69 × 18.2 × 2.3 | yes |
| B-06 | Pauli ≈ 33.5 T | 33.5 T | 1.84 × 18.2 | yes |
| B-05 | S5/S3 normal-state ratio ~70× | ~70 | ~300/4.3 mΩ cm at 19 K (read from Fig. 2e, f) | yes (reading error ~10%) |
| B-04 | S2 residual ~9% | ~9% | ~25/280 mΩ cm | yes |
| C-02 | N ≈ 0.61 (H ∥ thin axis), 0.19 (in plane) | 0.612, 0.194 | Aharoni expression for 0.2 × 0.2 × 0.06 prism; cube check 0.3333; 0.612 + 2 × 0.194 = 1.000 | yes |
| C-02 | corrected fraction ~11–22% | 10.7%, 22.2% | 0.275 × (1 − 0.612); 0.275 × (1 − 0.194) | yes |
| C-06 | R ≈ 0.021 cm | 0.0214 cm | V = 0.287 mg / 7.0 g cm⁻³ = 4.10×10⁻⁵ cm³; R = (3V/4π)^(1/3) | yes |
| C-06 | ΔM ≈ 17 emu/cm³ | 16.8 | 2.4 emu/g × 7.0 g/cm³ | yes |
| C-06 | paper formula → ~2,000 A cm⁻² | 1,960 | 2.5 × 16.8 / 0.0214 | yes |
| C-06 | Bean sphere → ~13,000 A cm⁻² | 13,300 | M = 3πJcR/32 (SI) → Jc = 32M/(3πR) = 16ΔM/(3πR); in practical units ×10: 16.98 × 16.8/0.0214 | yes |
| D-03 | θD ≈ 329 K | 328.6 K | (12π⁴ × 23 × 8.314 / (5 × 1.260×10⁻³))^(1/3) = (3.548×10⁷)^(1/3) | yes |
| D-03 | fit window ≈ θD/23 to θD/16 | 23.5, 16.4 | 329/14, 329/20 | yes |
| D-04 | γ0 ≈ 65 mJ mol⁻¹ K⁻² | 64.95 | 0.75 × 86.6 | yes |
| D-04 | lattice term at 2 K ≈ 0.005 J mol⁻¹ K⁻² | 0.00504 | 1.260×10⁻³ × 4 | yes |
| D-04 | γn = 75 or 100 → fraction ~13% or ~35% | 13.4%, 35.0% | 1 − 65/75; 1 − 65/100 | yes |
| D-06 | α = 2.39 | 2.387 | kBTc = 0.08617 × 17.5 = 1.508 meV; 3.6/1.508 | yes |
| D-06 | ΔC/γsTc ≈ 2.4 | 2.4 | 0.6/0.25 (jump read from Fig. 4c fit) | yes |
| D-07 | 2Δ/kBTc = 4.77 | 4.774 | 7.2/1.508 | yes |

## 3. Quotations

All 45 claim texts in `claims.json` were compared with the paper's text layer by a script (six-word chunks after removing punctuation); the only non-matches were chunks containing ℃ and μ₀, which the text layer encodes differently, and these were checked by eye against the PDF. Two claim texts that join two passages (B-06, B-08) use an ellipsis. Short quotations from the paper used in the scrutiny files and synthesis ("its microscopic origin remains elusive", "becomes significantly suppressed at 25 K", "massive cracks", "will require future", "may be subject to a certain degree of uncertainty", "circumvent the issue of large-scale oxygen inhomogeneity", "was performed for both the zero-H and the 14 T data") were checked by search in the paper text: all verbatim and correctly located. Quotations from sources were compared with the opened source text: all verbatim apart from typographic normalization of subscripts.

## 4. Consistency

A script compared verdict, severity, confidence and tier for every claim between the scrutiny blocks, the synthesis Appendix A and `claims.json`: no differences. Group summaries were recounted; two miscounts found and fixed (corrections 3–4). Totals: 15 Supported, 20 Partially Supported, 8 Unsupported, 1 Contradicted, 1 Cannot Evaluate (45).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-04 | Fig. 1g shows the second phase is minor; the fractions are in ED Table 3. | yes, in A-04 (the table was not available, hence Cannot Evaluate, not a negative verdict) | none |
| A-07 | The paper says TGA averages over mixed phases and that local measurements are future work. | yes, in A-07: the size of the offset (Ni +1.48) and the insulating O12.2 sample are not explained by any measurement | none |
| C-02 | The 26% may already include a demagnetization correction. | yes, in C-02: the verdict notes that the paper does not say; orientation, density and the positive background remain unstated | none |
| C-10 | Torque was done on S3, the zero-resistance crystal, so it shows superconductivity in that crystal. | yes, in C-10: credited in the strongest reading; torque still cannot give a volume fraction | none |
| C-12 | Shielding (26%) and Cp (25%) agree, so the crystals are bulk superconductors. | yes, in C-12 and D-05: different specimens, uncorrected shielding | none |
| D-02, E-01 | XRD shows T′ La6Ni5O12 is the main phase, so a 25% superconducting fraction must lie in it. | answered with evidence: if the second phase is small, the T′ phase itself must carry most of the excess oxygen (average O12.7, Ni +1.48), so its stoichiometry is not O12; if the second phase is large, it could host the superconductivity. Either way the assignment to stoichiometric La6Ni5O12 is not shown. Added to the defence record; verdicts unchanged | none |
| D-03, D-04 | The 14 T fit traces the zero-field data and the entropy balance closes at 17.8 K. | yes, in D-03 and D-08: consistency, not uniqueness; γ0 fixed by raw data makes the fraction proportional to the model-dependent γn | none |
| E-02 | arXiv:2609.19686 reports only filamentary, non-percolative signatures, so this paper is the first bulk superconductor. | yes, in E-02: the review grants priority for a substantial fraction; verdict follows from the omission and from E-01 | none |
| E-09 | The HPHT route is new and has been reproduced. | yes, in E-09 (C-010 credited) | none |

No Critical finding was made, so no Critical severity needed a checkable basis. The one Contradicted verdict (C-11) rests on a location in the paper (Fig. 3d, 25 K panel), viewed at 400 dpi.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 reference lacked its first author; verify_citations reported a first-author mismatch | added "Ahn, H.-B. et al." | citations.json | E-02, E-03, C-12, E-01 | no |
| 2 | C-010 reference lacked its first author; also read version not recorded | added "Zhang, R. et al.", noted v2 | citations.json | A-01, C-02, E-01, E-09, B-03 | no |
| 3 | Group C summary counted 5 Supported and 2 Unsupported | corrected to 4 Supported, 3 Unsupported | 03_scrutiny/group_C.md | none | no |
| 4 | Group E summary counted 6 Partially Supported | corrected to 7 | 03_scrutiny/group_E.md | none | no |
| 5 | Ref. [24] record check listed only the year mismatch; Crossref gives first author Junjie Zhang, the paper "Zhang, Y." | added the first-author initial mismatch | 01_checklist_and_references.md, 04_references/ref_24.md, 06_synthesis.md, citations.json (note) | E-06, E-07 | no |
| 6 | Claim texts of B-06 and B-08 joined two quotations with internal quote marks | joined with an ellipsis in claims.json | claims.json | B-06, B-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source carries an error status).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Lacorre 1992, ref. [23]); E-06 says only that whether [23] contains a superconductivity prediction was not checked. No verdict rests on it.
