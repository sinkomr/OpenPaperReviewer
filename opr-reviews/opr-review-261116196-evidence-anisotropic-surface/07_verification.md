# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run in one agent, as SKILL.md allows. The checks below were run as scripts against the files and sources where possible, to limit reliance on memory of the reasoning.
Web access: yes

Run notes: this was a fresh run, not a resumed one (the output folder did not exist at start). No sub-agents were used.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Hirschfeld, Putikka, Scalapino, PRL 71, 3705 (1993) [paper's Ref. 48] | metadata | could not open | - | kept as unverified; no verdict rests on it; the prefactor check uses C-003 (same authors, full text) |
| C-006 | Klemm et al., Z. Phys. B 72, 139 (1988) [Ref. 47] | metadata | could not open | - | kept as unverified; D-01 rests on C-007 |
| C-008 | Hirschfeld and Goldenfeld, PRB 48, 4219 (1993) | metadata | could not open | - | kept as unverified; used only as the AH-2 benchmark and as uncited relevant work; the content used (unitary-limit T^2 below T*) is taken from C-007 |

Valid: C-001, C-002, C-003, C-005, C-007, C-009, C-010 (7 sources). For each, the record was confirmed against Crossref (DOI) and the full text (or, for C-009, the arXiv abstract) was opened in this run; every quotation in `citations.json` and in the Phase 3 files was found in the opened text. C-009 supports E-06 at abstract level only.

The paper's own reference records were checked with `scripts/verify_citations.py` in Phase 1 (55 with identifiers; all match; the one flagged mismatch, Ref. [25], is a transliteration artefact). Record issues found by hand: Ref. [29] volume (7 cited, 15 in the record), Ref. [14] and Ref. [2] missing article numbers, Ref. [24] title differs from the current arXiv record. `verify_citations.py` was also run on `citations.json` (see Section 7).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | 8.4 mOhm at 10 GHz | 8.44 mOhm | mu0 omega = 1.2566e-6 x 6.2832e10 = 7.896e4; x 1.5e-6 = 0.1184 Ohm; hbar omega = 6.582e-16 x 6.2832e10 = 4.136e-5 eV; /(2 x 2.9e-4) = 0.0713; product 8.44e-3 Ohm | yes |
| C-04 | 2.1 Ohm ps^2 | 2.14 | 8.44e-3 / (6.2832e10)^2 = 8.44e-3 / 3.948e21 = 2.14e-24 Ohm s^2 | yes |
| C-04, D-04 | corrected benchmark 0.68 Ohm ps^2, 2.7 mOhm | 0.681; 2.69 | 2.14/pi; 8.44/pi | yes |
| C-04 | sigma00 0.80 -> 0.26 µOhm^-1 m^-1 | 0.80; 0.255 | hbar/(mu0 lambda^2 Delta) = 1.0546e-34/(1.2566e-6 x 2.25e-12 x 4.646e-23) = 8.03e5 S/m; /pi = 2.56e5 S/m | yes |
| B-05, 3.2(b) | 28a holds about 89% (alpha) / 85% (alpha_R) of sample-28 modes | 0.889; 0.852 | (2.08 - 1.44)/(2.08 - 1.36); (2.015 - 1.90)/(2.015 - 1.88), with 2.08 and 2.015 the means of 28b, 28c | yes |
| B-05 | pooled SD about 0.50 and 0.12 | 0.50; 0.12 | sqrt(0.89 x 0.47^2 + 0.11 x 0.18^2 + 0.89 x 0.11 x 0.72^2) = 0.501; sqrt(0.85 x 0.11^2 + 0.15 x 0.125^2 + 0.85 x 0.15 x 0.13^2) = 0.122 | yes |
| B-01 | SE of 28a mean about 0.07 for 50 modes | 0.066 | 0.47/sqrt(50) | yes |
| D-02 | T^2 term 0.087, T^4 term 0.071 at t = 0.21, w = 0.2 | 0.0871; 0.0707 | 0.2 x pi^2 x 0.21^2; 0.8 x (7 pi^4/15 = 45.46) x 0.21^4 | yes |
| D-02 | t up to about 0.21 | 0.211 | (2.13 K/3) / (0.29 meV / 0.08617 meV/K = 3.365 K) | yes |
| D-05 | T* about 0.10 meV, about 1.2 K | 0.104 meV; 1.21 K | 0.83 x sqrt(0.054 x 0.29) = 0.83 x 0.1251 | yes |
| E-01, ref_54 | hbar omega/Delta0 about 0.06-0.17 at 4-12 GHz; Delta0/h = 70 GHz | 0.057-0.171; 70.1 GHz | h f = 4.136 µeV/GHz x f; / 290 µeV | yes |
| A-05 | A(a) = 8.02e-2 < A(b) = 8.89e-2 µOhm m | as in Table II | read from Table II | yes |

## 3. Quotations

All 40 claim texts in `claims.json` were compared with the paper by script (normalised four-word windows against the pdftotext reading-order text). All matched except four windows that fail only because of typesetting in the PDF text layer: superscripts in "A(i) + B(i)T²" (A-04), the line-break hyphen in "perpendicular-to-nodes" (D-02), the column break in "as-suming" (C-04), and the line break in "zero-temperature" (E-04). These were checked by eye against the page images and are verbatim. B-05 is a set of Table I cells joined by ellipses, as labelled. Quotations from sources were checked against the opened texts: all found.

## 4. Consistency

A script compared verdict, severity and confidence for every claim across the Phase 3 files, Appendix A of the synthesis and `claims.json`: no mismatches after the E-01 correction below. Verdict totals agree (17 Supported, 19 Partially Supported, 3 Unsupported, 1 Contradicted).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 (Critical) | The title says "Evidence of", and the text presents surface states as one interpretation. | yes, in E-01: the title asserts surface-state loss; the body only proposes it, and no measurement separates it from extrinsic surface loss | none |
| D-02, D-03 | The CVT edge modes (w_b about 0) and the many b-corner modes show alpha near 2, so some modes do test the pure-direction predictions. | yes, D-03 credits the w_b = 0 modes as evidence against nodes along b, and states that nodes along a or c are not tested by the edge modes the paper analyses | D-03 kept Partially Supported, not Unsupported |
| D-02 | Ref. [31] assumes linear decomposition only for lambda0, not for Delta lambda(T). | partly: [C-001] states "λ would decompose linearly" in the T << Tc limit, which is where Delta lambda is fitted; the paper also fits a single composite lambda(T) per mode | none |
| B-01 | The +/- values are the spread of modes, and alpha is a fitted quantity with large per-mode error, so the run means are not significantly different. | yes: the per-mode error bars in Fig. 2 are smaller than the run-to-run difference, and standard errors of means scale down with mode count | none |
| B-03 | "In aggregate" means across all samples, where alpha is near 2. | yes: across all rows of Table I alpha ranges 1.36-2.34, and the most-measured crystal averages 1.44 | none |
| C-01 | High-loss modes come from two crystals of different growth, so the arc cannot be a property of one sample. | yes, credited in C-01 as the strongest evidence; run offsets and the absence of R0 uncertainties remain | none |
| C-04, D-04 | The factor 1/pi may depend on the normalisation of the gap. | yes: [C-003] defines Delta0 as the gap maximum, as the paper does; confidence kept Medium because [48] itself was not read | none |
| D-05 | MSF crystals are known to be very clean (Refs. [4], [5]). | yes: the measured crystals' RRR is not given, and the bars used have RRR 145, 53, 14 | none |
| A-03 | Ref. [31] validated the weights by the decomposition of lambda0. | yes, cited in A-03; validation for MSF crystals and robustness to the borrowed rho_c are still absent | none |
| E-02, E-03, E-04 | The paper hedges ("possibly", "conceivable", "would require TRS breaking"). | yes: the conclusions sentence says "more consistent with", a comparative claim not tested | none |
| F-01 | "Comprehensive" refers to coverage of weight space, which is shown. | partly: coverage is credited in A-02; "picture of the directional dependence of the excitations" is of composite quantities | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 was given severity Major, reasoning that the other headlines survive if it fails. The rubric's rule is that a headline claim that does not stand is itself Critical unless a narrower form of it stands. The title's distinctive content (surface-state origin) has no narrower form that the evidence establishes; the anisotropy part is a separate claim (C-01). The validator flagged the inconsistency; the change was made because the rule applies on the merits, as explained here. | Severity Major -> Critical; strongest reading reworded; synthesis 3.1 now holds this finding, former 3.2(d) merged into it; Section 8 marks the smallest set | 03_scrutiny/group_E.md, 06_synthesis.md, claims.json | E-01 | severity only |
| 2 | C-09 was marked headline in Phase 2 but is in neither title, abstract nor conclusions | Headline -> no (Phase 3) | 02_claims_registry.md, 00_extraction.md | C-09 | no |
| 3 | E-01 listed C-01 under blocked-by, but E-01 fails on its own grounds | Blocked-by removed | 03_scrutiny/group_E.md | E-01 | no |
| 4 | Ref. [14] deep-dive initially said all Table I values matched the source; only lambda0 and the two c-axis exponents were checked | Statement narrowed | 04_references/ref_14.md | none | no |
| 5 | B-03 literature line initially paraphrased C-007 | Replaced with a direct quotation | 03_scrutiny/group_B.md | B-03 | no |

Final sweep: no source was marked as an error, so none needed removing. The three unverified sources (C-004, C-006, C-008) are named as unverified wherever they appear, and no Contradicted verdict or Critical severity rests on them.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 (paper's Ref. [48]): mentioned in B-02, B-06, C-04, D-04 as the paper's citation; the prefactor finding rests on C-003, which was read.
- C-006 (paper's Ref. [47]): mentioned in D-01; D-01 rests on C-007.
- C-008 (Hirschfeld and Goldenfeld 1993): benchmark for checklist item AH-2 and uncited relevant work; D-05 rests on C-007 for the same content.

`verify_citations.py` on `citations.json`: 10 of 10 records match (authors, year, title); no correction or retraction notices reported. C-003's title is typeset with markup in the record and was compared by hand.
