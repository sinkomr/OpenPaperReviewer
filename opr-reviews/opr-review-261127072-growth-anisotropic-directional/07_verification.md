# Verification log

Done in a fresh context: no. This session had no tool for starting sub-agents, so the whole method, including this phase, ran in one agent, as SKILL.md allows. The checks below were made by re-opening the sources and the paper, not from memory, but the checker had seen the reasoning behind the review.
Web access: yes

The run was not resumed: the output folder did not exist at the start.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Crossref record of the paper's ref. [33] (Krause et al. 2015) | metadata | could not open beyond the record | — | kept as unverified; the review uses it only for the record (the missing title), which the record itself shows |
| C-007 | Crossref lookup of the paper's ref. [16] DOI | none | could not open (identifier not registered) | — | kept as unverified; the review states only that the printed DOI does not resolve |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). `scripts/verify_citations.py citations.json` reports 6 matches and 1 not found (C-007, as expected). Supporting quotations were checked again against the downloaded texts: C-001 abstract and Sec. 2 (resistivity "almost coinciding", RRR ≈ 3.7, multicarrier mechanism, goniopolarity defined as the single-carrier case); C-002 MR 27 % at 10 K and 9 T, magnetization decreasing on cooling, "magnitude of M is larger in B || c"; C-003 MR "exceeding 30%", susceptibility larger perpendicular to c, ρyx slope sign change at 10 K; C-004 TN = 712 K, RRR 8.94, MR 52.6 % at 6 K and 7 T, simulation agreement; C-005 abstract on a-axis NTE at 360–600 K. C-001 to C-004 were read as arXiv versions of the published articles (same titles and authors); the records of the published versions match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | a spread < 0.06 % | 0.056 % | (4.1171 − 4.1148)/4.1148 | yes |
| B-02 | c spread ≈ 0.67 % | 0.667 % | (5.4527 − 5.4166)/5.4166 | yes |
| B-03 | CVT − Sb c difference 0.019 Å; Sb − Bi 0.017 Å | 0.0187; 0.0174 | 5.4527 − 5.4340; 5.4340 − 5.4166 | yes |
| B-03 | volume +0.36 % | 0.359 % | (80.043 − 79.757)/79.757 | yes |
| B-05 | SAED deviations 1.3σ, 1.5σ, 2.3σ | 1.32, 1.49, 2.29 | (4.13 − 4.1168)/0.01; (4.1148 − 4.07)/0.03; (4.14 − 4.1171)/0.01 | yes |
| C-06 | Bi-flux 1.8 K moment ~10× others | 9.2 | 0.0023/0.00025 read from Fig. 3(h, g) | yes ("nine to ten times") |
| D (Fig. 4) | RRR from read values | 6.4, 6.7, 4.1, 2.6, 6.3, 6.7 | 70.5/11.0, 58.5/8.7, 136/33, 94/36.5, 66/10.5, 124/18.5 | yes |
| D-07 | Δρzz 50, 58, 106; Δρxx 60, 103, 56 µΩ cm | 49.8, 57.5, 105.5; 59.5, 103, 55.5 | ρ(300 K) − ρ(1.8 K) from the read values | yes |
| D-07 | CVT ρzz/ρxx 1.9 (300 K), 1.8 (1.8 K); Sb ≈ 0.8 | 1.88, 1.76; 0.83 | 124/66, 18.5/10.5; 58.5/70.5 | yes |
| D-13 | two Sb-flux crystals: MR factor ~5, RRR factor 1.6 | 5.6; 1.6 | 90/16; 10.8/6.7 | yes |
| E-04 | n_H Sb ρyx 1.34e22 cm^-3 | 1.34e22 | 9 T / (1.602e-19 C × 0.42e-8 Ω m) = 1.34e28 m^-3 | yes |
| E-04 | n_H CVT ρyx 1.76e22; Sb ρxz 1.40e22; Bi ρxz 1.02e22 | 1.755e22; 1.404e22; 1.021e22 | same, with 0.32, 0.40, 0.55 µΩ cm | yes |
| Topic 5 | FIB current density of order 10^9 A/m² | 6.7e8 A/m² | 2e-3 A / (1e-6 m × 3e-6 m); thickness assumed, width from the Fig. 8 scale bar | yes (order of magnitude; marked as an estimate) |

## 3. Quotations

All 48 claim texts in `claims.json` were compared with a fresh `pdftotext` extraction of the PDF, after removing hyphens at line breaks and normalizing whitespace. Every claim matched verbatim except across column or page breaks (C-01, C-07, D-11, E-02, F-04), which were checked by hand at those breaks and are verbatim. Locations were checked against the page images.

## 4. Consistency

The verdict, severity and confidence of each claim were generated into `claims.json` directly from the scrutiny blocks by script, and the synthesis Appendix A was compared row by row with `claims.json`: no differences. The group summary counts were recomputed (A 3/0/1/0/0, B 3/1/1/1/0, C 7/1/1/0/0, D 11/2/1/1/0, E 6/4/0/0/0, F 0/3/0/0/1) and match the totals of 30, 11, 4, 2 and 1. The group E summary initially read "5 Supported" and was corrected to 6. D-04 initially listed D-03 under Blocked by although D-03 is Supported; the entry was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-07 | Growth-dependent changes in the Fermi surface or scattering anisotropy could change ρxx/ρzz (Sec. III.C). | yes, in D-07: the ratio is nearly constant with T, so it would need a band-velocity anisotropy changing from ≈ 0.8 to ≈ 1.9 for < 0.4 % lattice changes; an outside CVT crystal is nearly isotropic [C-001]; the outliers are the geometrically hardest bars | none (Unsupported kept, Medium confidence) |
| D-13, F-02 | Fig. 7 is an atypical "subset"; most Sb-flux crystals resemble Fig. 4–6. | yes: the number of crystals is not given, so "most" cannot be weighed; outside CVT crystals span RRR 3.7–8.9 [C-001, C-004]; one crystal per route remains | none (Partially Supported kept) |
| E-06, E-08 | The Bi-flux in-plane data come from the FIB device, whose Ga damage the paper acknowledges; the polarity contrast holds at 300 K (Table III). | yes: the review's narrower reading is exactly that the contrast holds at 100–300 K, and that the low-temperature Bi-flux sign cannot be assigned to growth or device; the Conclusion's low-temperature statement still does not hold for that sample | none |
| F-01 | "Anisotropic magnetotransport" refers to MR and Hall anisotropy, not the zero-field resistivity anisotropy. | partly: MR ordering and high-temperature Hall polarity do recur (credited in F-01), but the low-temperature Hall polarity does not, and "establish the reproducibility" needs replicates | none (Partially Supported kept) |
| F-03 | The framework is mainly about morphology and accessible geometries. | yes: that part is credited; the Introduction includes "transport characteristics" in the selection guide | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Group E summary count | 5 → 6 Supported | 03_scrutiny/group_E.md | none | no |
| 2 | D-04 listed D-03 as blocking although D-03 is Supported | Blocked-by removed | 03_scrutiny/group_D.md, claims.json | D-04 | no |
| 3 | ref_31 said E-07 would be Partially Supported; the mechanism sentence was split out as E-10 | ref_31 consequence and table updated; E-10 added to the registry | 04_references/ref_31.md, 02_claims_registry.md | E-07, E-10 | no |
| 4 | F-04 used a citation range "C-001–C-004" | listed individually | 03_scrutiny/group_F.md | F-04 | no |
| 5 | Validator: basis entries without the "paper:" prefix in A-04, B-04, C-07, E-01 | prefix added | 03_scrutiny/group_A.md, group_B.md, group_C.md, group_E.md, claims.json | A-04, B-04, C-07, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error; C-006 and C-007 remain unverified and are used only for statements about bibliographic records.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the paper's reference [33] omits its title; Phase 1 and synthesis Sec. 4) and C-007 (the paper's reference [16] has an unresolvable DOI; Phase 1 and synthesis Sec. 4). No verdict rests on either.

Verdicts were not changed in this phase. `scripts/validate_review.py` passes (0 errors, 0 warnings). With `--posting` it reports one error: 00_extraction.md reproduces the paper's abstract, so that file must not be posted as is. No tier, verdict or severity was changed to satisfy the validator.
