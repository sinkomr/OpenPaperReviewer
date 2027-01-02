# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by network policy, among them pure.ecnu.edu.cn)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Y. Li et al., Mater. Today 83, 12 (2025) | metadata | could not open | none | The draft marked it confirmed on a search summary, with the title as its quotation. Now unverified; only the material named in the title is used (A-03). |

Valid: C-001 to C-009, C-011 to C-013 (12 sources). Records of all 13 match Crossref. Quotations of C-002 to C-007, C-011 and C-013 were found in the copies read; C-001 and C-009 had their quotations replaced (see section 6). C-012 was upgraded from metadata to the publisher abstract; it confirms only the subject of the review article, not the graphene value the paper cites it for.

The paper's own references that blocks name as not assessed ([15], [38], [64], [66–68], [69–71], [81]) carry no statement of the review and have no entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 heating estimate | ~0.1 K; 0.1–1 µrad | 0.08 K | 82 µW / 2.25×10⁻¹⁰ m² × 300 nm / 1.4 W/mK; × 10⁻⁶–10⁻⁵ rad/K | yes; substrate and dθ/dT are assumptions, as stated |
| E-02 deviation | 41%, 30%, 20% | 41%, 30%, 20% | line from (0.9, 1) to (4.45, 21.4): 26.3, 23.4, 21.1 against 15.5, 16.4, 16.8; line re-read on the figure | yes |
| E-01 fit | slope 5.7, x-intercept 0.7×10⁶ S/m | 5.6, 0.65 | same line | yes |
| E-03 width | 6 meV at 20 K, 60 meV at 200 K | 6.1, 61 meV | 3.53 k_B T | yes; the block Summary said 2 meV, corrected |
| E-04 zero-Hall points | "a third at most" | 23% and 36% | 3.5/15.5, 5.6/15.5 | no; corrected |
| A-08 ratio | 0.28 | 0.28 | 27/95 | yes |
| D-05 CrI3 scale | ~0.5 nrad | 0.45 nrad | 5 mrad / (6 µB / 0.41 nm²) × 1.32×10⁻⁶ | yes |
| D-05 ratio | 100–1000 times | about 80–900 | 390 nrad / 5 and / 0.5 | approximately; statement removed |
| D-05 MoS2 scale (added) | 6–30 µrad | 6–31 µrad | 4×10⁻¹¹ A = 4.3×10⁻⁶ µB/nm²; (20–100 µrad) × 1.32/4.3 | new |
| D-04 | 1.32×10⁻⁶ µB/nm² | 1.32×10⁻⁶ | 4.8×10¹⁶ × 1.1×10⁻¹² × (5×10³)² | yes |
| B-03 | 3e exceeds 3d by about 20% | 22% | 0.385 × (120 mV / 82 Ω / 1 mA)² = 0.82 against 1.0 µrad | yes |
| B-04 | deviations up to about 0.2 µrad | about 0.1 µrad | Fig. 3e scale bar | no; corrected |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 30 exactly. A-04, B-01, B-03, D-03 and F-05 were not matched because they cross a page or column break or contain symbols; each was checked by hand and is verbatim. Source quotations were compared with the downloaded copies.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py --write`. Blocks and synthesis table differed only where this phase changed E-05, now aligned. Appendix B of the synthesis was updated for C-010 and C-012.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Quadratic, absent at ω and in graphene, tracks σaa and the nonlinear Hall signal | partly: the scaling correlation was not addressed in the block | answered with evidence: at fixed field Joule power is also ∝ σaa; severity stays Critical | — |
| A-08 (Major) | The b-axis points are positive above 23 mV, and 0.28 of the a-axis signal is too large for slight misalignment | no | answered in part: signal acknowledged, leakage angle estimated, current path in the unetched flake unknown; verdict and severity stay | — |
| C-01 (Major) | Same current, similar thickness, no signal; laser power has no effect | yes | none | — |
| C-02 (Major) | Graphene has a very large third-order response and shows nothing | yes | none | — |
| D-05 (Major) | A sheet magnetization of this size is within reach of Kerr microscopy | no: the draft said it fell 100–1000 times short on one material's scale | answered with evidence: a second opened source [C-004] gives a scale above the signal, so the draft's "falls short" is withdrawn; claim still unshown; severity stays Major (the model-data link lacks evidence) | — |
| D-06 (Major) | Fig. 4b shows a ratio above 100 | yes | none | — |
| D-07 (Major) | Eq. (3) contains the Christoffel symbol | yes | none | — |
| E-01 (Major) | A linear stretch covers most temperatures; an offset can be another term | yes | answered with evidence (thermal signal would also scale with σaa) | — |
| E-02 (Major) | The paper states the deviation itself | partly | none: the paper calls it slight and goes on to claim broad agreement (p. 5), so the stated-limitation cap does not apply | — |
| E-03 (Major) | A Fermi level near the band edge makes broadening matter | no | answered: broadening still grows with temperature; verdict stays | — |
| E-04 (Major) | The two signals are linearly related in the data, and both effects go as τ | partly | answered with evidence from the paper's own points: E⊥/E² is not ∝ σaa | — |
| E-05 (Major) | The sentence rests on theory as well as scaling, and the theory does show orbital dominance | partly ("Strongest reading" said so, verdict did not) | verdict weakened in the authors' favour: Contradicted → Partially Supported; severity stays Major | Fig. 4b and p. 4–5: orbital exceeds spin in the model, so that part of the sentence holds; the scaling part does not (Eq. 2) |
| F-02 (Major) | Eqs. (2)–(3) give the link | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 judged Contradicted although its theory half holds | Partially Supported | group_E, synthesis, claims.json | E-05 | yes |
| 2 | D-05 rested on a single CrI3 scale; C-004, already opened, gives the opposite answer | Block, summary, I-4 and reference notes rewritten; C-004 added to basis | group_D, synthesis, methods, ref_N2, ref_N3, citations | D-05 | no |
| 3 | E-03 Summary gave 2 meV at 20 K against 6 meV in the text | 6 meV; band-edge argument answered | group_E | E-03 | no |
| 4 | A-07, A-08 described the b-axis signal as comparable to its scatter | Reworded; leakage caveat added | group_A, synthesis, methods | A-07, A-08 | no |
| 5 | C-04, E-01 did not note that thermal signals also scale with σaa at fixed field | Added | group_C, group_E, synthesis | C-04, E-01 | no |
| 6 | E-02 gave "30–40 K" as if firm | "may include 30 K", temperature inference marked uncertain | group_E, synthesis | E-02 | no |
| 7 | E-04 and B-04 figures (section 2) | Corrected | group_E, group_B | E-04, B-04 | no |
| 8 | C-001 quotation garbled by text extraction; C-009 quotation was only a title from a search summary | Replaced with text from the copies; C-009 now quotes the arXiv abstract | citations, ref_K, ref_58 | A-03 | no |
| 9 | C-010 marked confirmed without being opened | metadata, unverified | citations, ref_60, synthesis | A-03 | no |
| 10 | C-012 left unverified | Publisher abstract read; confirmed for the subject only | citations, ref_62, synthesis | C-02 | no |
| 11 | Duplicated "et al." in Appendix B; ref_61 access described as a search summary | Fixed | synthesis, ref_61 | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-010 ([60]); the statement that it reports work on suspended Bi2O2Se, not WTe2 (A-03, synthesis section 6). It rests on the record and title. No Critical or Major finding depends on it.
