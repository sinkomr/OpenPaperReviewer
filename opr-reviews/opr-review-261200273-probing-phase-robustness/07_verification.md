# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run in one agent, as SKILL.md allows. The checks below were done by re-reading the paper's pages and the phase files, not from memory, but the checker is the same agent that wrote the review.
Web access: yes (through a proxy; link.springer.com, linkinghub.elsevier.com and osti.gov were not reachable).

The run was not resumed: the output folder did not exist at the start.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Ishii et al., J. Solid State Chem. 105, 504 (1993) [paper's ref 43] | metadata | could not open | — | Kept as unverified; D-01 confidence Medium; no verdict rests on its content |
| C-002 | Sarapajevaite and Baltakys, J. Therm. Anal. Calorim. 147, 10951 (2022) [paper's ref 45] | metadata | could not open | — | Kept as unverified; F-05 is Cannot Evaluate for this reason; D-04 and F-01 do not rest on it |

Valid: C-003, C-004, C-005, C-006, C-007, C-008, C-009 (7 sources, all at abstract level; each record re-checked with `verify_citations.py` on `citations.json`: 9 of 9 match, no notices). For each, the statement the review attaches to it was re-compared with the abstract text: C-003 (measured Cu1.8S and CuS cells vs temperature), C-004 (size-reduced low→high chalcocite transition), C-005 (theoretical approach), C-006 (forbidden 1/3{422} explained by twins), C-007 (lithiation of sulfide nanocrystals), C-008 (CBD djurleite→covellite films), C-009 (fcc S sublattice; Cu moves between sites with temperature) — all match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 3.4%; ac = 5.64 Å | 3.41%; 5.638 Å | 5.188/5.017 = 1.0341; 2√2/(0.5017 Å⁻¹) | yes |
| B-01 | a = 3.855 Å from 5.188 nm⁻¹ | 3.855 Å | 2/0.5188 Å⁻¹ | yes |
| B-01 | CuS TEM a 1.7–2.3% above covellite | 1.74%, 2.27% | 3.86/3.7938, 3.88/3.7938 | yes |
| B-05 | CuSe jump ≈2.1% | 2.14% | (5.72/2√2)/(3.96/2) | yes |
| B-06 | TEM NPL product ≈3.3 × 10⁻⁴ K⁻¹ | 3.32 × 10⁻⁴ | (5.80−5.65)/5.65/80 K (values read from Fig. 2a) | yes |
| B-06, F-10 | XRD NPL product ≈8 × 10⁻⁵ K⁻¹, ≈2.4× parent, TEM ≈4× XRD | 8.1 × 10⁻⁵; 2.39; 4.4 | 0.013/160 K; /3.4 × 10⁻⁵; 3.6 × 10⁻⁴/8.1 × 10⁻⁵ | yes |
| F-10 | CuSe (111) 31.1°→30.5°: d 3.34→3.40 Å, 1.8%, ≈1.5 × 10⁻⁴ K⁻¹ | 3.337→3.401 Å; 1.8%; 1.5 × 10⁻⁴ | Bragg, λ(Co Kα1) = 1.78897 Å; over 120 K | yes |
| C-02 | a = 5.58 Å | 5.577 Å | 3.22 × √3 | yes |
| C-07 | a = 5.785 Å | 5.785 Å | 3.34 × √3 | yes |
| C-05 | CuS XRD 1.1% below TEM; CuSe XRD 1% above | −1.06%; +1.05% | 5.58/5.64; 5.78/5.72 | yes |
| F-01 | 33.9, 43.2, 38.6, 47.3 Å³ per chalcogen | 33.95, 43.20, 38.61, 47.26 | (√3/2)a²c/6; a³/4 | yes |
| F-09 | mismatches 3.8%, 3.0% | 3.80%, 3.05% | 1.969/1.897; 2.029/1.969 | yes |
| D-06 | Cu:S 0.833 → 1.563; S/Si 0.203 → 0.190; Cu/Si 0.169 → 0.297 (+75%) | same | at.% from Fig. S6 | yes |
| F-11 | ~44% (Cu1.8S) and ~47% (EDS) S loss relative to Cu | 44.4%, 46.7% | 1 − 1/1.8; 1 − 0.833/1.5625 | yes |
| F-07, C-01, C-06 | Fig. S4 intensity readings | re-read at 250 dpi | visual reading, ±0.03 | yes, within reading precision |

## 3. Quotations

All 50 claim texts in `claims.json` were compared programmatically with the extracted paper text (whitespace and line breaks normalised) and by eye for the five that did not match literally (A-01, A-02, F-03, F-05, F-10). In each of those five the only difference is that superscript reference numerals (e.g. "~50 nm.4", "(Table S1)" preceded by "Å)14") and page-break page numbers were left out; the words are otherwise verbatim. Two registry texts were narrowed during Phase 3 with an ellipsis (E-03, G-07). Quotations in the reference files and `citations.json` were compared with the OpenAlex abstract text; all verbatim.

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the Phase 3 blocks, Appendix A of the synthesis and `claims.json` (claims.json is generated from the Phase 3 blocks and registry by a script, then compared with Appendix A by hand). No differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-04 / F-04 / G-02 / G-04 (size not isolated) | The NSs are grown from the NPLs, so chemistry and ligand shell are shared; earlier work [4] characterised the sheets. | yes: ref [4] was not opened, and this paper reports no thickness; the review keeps the observed ordering (Supported in D-03, E-04) separate from its cause | none |
| A-05 / G-05 (anion not isolated) | Both are isostructural sheets of the same lateral size. | yes: syntheses differ in temperature, solvent and route (p. 14); thickness unknown | none |
| B-06 (expansion) | Single-particle TEM avoids ensemble averaging, which may blur the expansion in XRD. | partly; the review now also notes that the comparison benchmark (parent vs product) is the main issue, which ensemble averaging does not affect | none |
| D-06 (EDS) | The authors state that EDS ratios are approximate; the rise is clear. | yes: the Si-normalised signals show where the change lies; the region and method are unstated | none |
| E-05 (CuSe carriers) | Se–Se is absent by 320 °C, so the 310 °C aliquot is essentially transformed. | yes: Raman at 280 °C still shows Se–Se, and no structural data exist at 310 °C for the optical aliquot | none |
| F-02 (ex situ XRD) | Fig. S5 is meant only to confirm that the transformation also occurs in air. | yes: the claim is that the sequence is the same, including for klockmannite; the figure shows one CuS sample with extra reflections | none |
| F-07 (CuSe 40 °C later) | The CuSe (006) is noisy (dip at 80 °C), so its decline at 200–240 °C is within noise and the true onset is 240 °C. | yes: the CuS NS (006) decline over 180–240 °C (−0.16) is of the same size as the CuSe one (−0.14), so the same noise argument would move the CuS NS onset to ~240 °C too; the first cubic signal is at 240 °C in both, TEM gives CuSe earlier, Raman gives no difference. Confidence kept at Medium because the readings are from a plot | none |
| F-08 | Bond energy and volatility are textbook facts. | yes: the facts are not disputed; the inference depends on F-07 | none |
| F-10 / G-01 (second step) | The product expands ten times faster than the parent and stops expanding at 300 °C in CuSe while temperature keeps rising, which thermal expansion cannot do. | yes: the stop is noted as consistent with chalcogen depletion but also with strain relaxation; composition is not measured | none |
| F-11 | The cubic product is digenite, whose composition fixes the loss. | yes: the cubic cell is consistent with a range of x; the EDS evidence is weak; no CuSe data | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 bundled two sentences, one not checkable (normalisation unstated) | Narrowed E-03 to "Their resonance persists until about 250 °C and disappears by 310 °C."; the "70%" sentence treated as evidence in E-04 | 02_claims_registry.md, group_E.md | E-03, E-04 | no |
| 2 | G-07 bundled a restatement of G-01 with a separate claim | Narrowed G-07 to its second half | 02_claims_registry.md, group_G.md | G-07 | no |
| 3 | Blocked-by listed A-05 for F-07 and F-09, which fail on their own evidence | Removed those blocked-by entries | group_F.md | F-07, F-09 | no |
| 4 | Headline marking in the registry followed the Phase 0 list (which includes Conclusions statements) rather than Phase 2's rule (claims the title and abstract depend on) | Headline set to D-04 and G-01 to G-05. B-08, E-05, F-07, F-08, F-10, F-11, F-12 are Conclusions elaborations supporting G-01 and are not themselves what the abstract states; G-06 is the abstract's closing outlook, on which no abstract finding rests. This was decided on the claims' role in the paper; severities were not changed by it (each was already set by its consequence for the headline G-claims) | 02_claims_registry.md | those eight claims | no |

Final sweep: no source has the result "error"; the two unverified sources (C-001, C-002) are cited in the phase files only with that status stated, and no Contradicted verdict or Critical severity rests on them (there is no Critical severity; the two Contradicted verdicts, E-03 and F-07, rest on paper locations only).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-001 (paper's ref 43): the Raman assignments of the S–S (476 cm⁻¹) and Se–Se (267 cm⁻¹) stretches used in D-01, D-04. The review relies on the paper's spectra for presence/absence, not on the source.
- C-002 (paper's ref 45): the bulk covellite decomposition at ~300 °C and bulk irreversibility (F-05, D-04 literature note, F-01 literature note). F-05 is Cannot Evaluate.
