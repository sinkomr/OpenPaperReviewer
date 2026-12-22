# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but had not written the review)
Web access: yes (Crossref, OpenAlex and arXiv; publisher sites not reached)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Yarragolla et al. (2026), paper ref. [32] | full text (v2, relevant sections read, rest searched) | error | other | patched: quotations verbatim and in context, but the review had left out that several parameters are assumed functions of the defect density (Sec. S6) and that the Cu assumption is motivated by heat-treatment experiments; C-01 re-judged |
| C-002 | Lamprecht et al. (2025), paper ref. [30] | full text (preprint; relevant sections read, rest searched) | error | other | patched: layers were evaporated and the oxide was also thinner (11.2 against 11.8 nm); quotation replaced by one from the preprint; year set to 2025 |
| C-010 | Šimurka et al. (2018), paper ref. [38] | metadata | could not open | none | stays unverified |
| C-012 | van Hattum et al. (2006), paper ref. [58] | metadata | could not open | none | stays unverified |
| C-013 | Tomozeiu et al. (2002), paper ref. [59] | none | could not open | none | stays unverified |

Valid: C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-014, C-015 (10 sources, abstracts re-opened in this phase; recorded quotations found in them).

## 2. Numbers

Figure values were read again with separate scripts, by matching pixel colours to the colour bars.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-07 | nCu equal for four types, nVO changes 20-fold | 20 | 6 / 0.3 nm⁻³; ref. [32] Tables 2 and S3 | yes |
| C-06, I-1 | parameters change by three to four decades | 3.1 and 4.5 | log10(4.13e-3 / 3e-6); log10(8.4e-2 / 2.4e-6) | no, corrected |
| C-03, I-4: arithmetic mean, 125 W, 50 s | 0.80 centre, 2.57 edge | 0.83, 2.55 | Σ Yi ni, yields re-read from Fig. 5 | yes |
| C-03: arithmetic mean, 200 W, 50 s | 0.88, 1.78 | 0.88, 1.78 | same | yes |
| C-03: geometric mean, 125 W | 0.12, 1.09 | 0.120, 1.08 | exp(Σ Yi ln ni) | yes |
| C-03: geometric mean, 200 W | 0.11, 0.57 | 0.110, 0.558 | same | yes |
| E-06: Fig. 6b, 55 s, 125 W | 0.11–0.14 and 0.91–1.11 | 0.113–0.139 (5 mm), 0.910–1.117 (49 mm) | colour bands | yes |
| E-06: Fig. 6b, 55 s, 200 W | 0.09–0.11 and 0.49–0.60 | 0.092–0.113, 0.487–0.598 | colour bands | yes |
| E-06: MD nVO, x = 1.7, ratio 1 | 0.60–0.73 | 0.603–0.738 | Fig. 8a | yes |
| E-06: MD nVO, x = 1.27, ratio 1 and 0.075 | 0.73–0.89 and 0.48–0.59 | 0.742–0.907 and 0.490–0.599 | Fig. 8a | yes, within reading error |
| E-06: edge/centre | 0.8, 1.2, 8, 5 | 0.81, 1.23, 8.0, 5.3 | band centres | yes |
| E-06: Ar+ flux ratio at the edge | about 0.075 | about 0.07–0.08 | Fig. 7b, about 0.09 / 1.2 | yes |
| E-05, I-2: centre, MD over reconstruction | 5 to 6 | 5.3 and 6.5 | 0.67 / 0.126; 0.67 / 0.102 | no, now "about 5 to 7" |
| E-01: contour positions | 1.69, 1.56, 1.45, 1.36, 1.28, 1.20, 1.14, 1.09, 1.04 | 1.70, 1.56, 1.46, 1.37, 1.28, 1.20, 1.14, 1.09, 1.04 | grey-level steps, Fig. 8b | yes |
| E-01: bond counting | 0.1 at x = 1.67 | 1.667 | x = 2 / (1 + 2 × 0.1); but 0.28 at x = 1.28, where MD gives 0.5 | yes at 0.1 only; text corrected |
| E-02: density at x = 1.7, 1.25, 1.0 | 2.20–2.22, 2.30–2.32, 2.38–2.40 | 2.20–2.23, 2.30–2.33, 2.35–2.40 | Fig. 8c, low ratio | last value corrected |
| F-04: N and spread | 10⁶, 0.1 %; 30 and 750, 18 % and 4 %; five times | 10⁶, 0.1 %; 18.3 % and 3.7 %; 5 | 100 µm² / (10 nm)²; 0.30 µm⁻² × area; √25 | yes |
| D-02: x if oxygen-limited | 0.17 | 0.17 | 1.7 / 10 | yes (stated as an upper bound on the shift) |
| B-02: memory window | 12-fold | 12.3 | 133.1 / 10.8 | yes |
| Others: A-02 map size | 1118; 1156 | 1118; 1156 | 5√50,000; 34² | yes |
| Others: C-02 | 74 %; 12 %; 1.9 % | 74.3 %; 12.3 %; 1.9 % | Eq. (1) with 0.02 and 0.0245 | yes |
| Others: B-04 capacitive share | 11, 15, 20 %; 21, 26, 27 % | 11, 15, 20 %; 21, 26, 27 % | area-weighted Fig. 5 | yes |
| Others: E-03 | about 4 % | 3.7 % | 456.45 / 440 | yes |
| Others: B-07 | 46 % | 46 % | 1.9 / 1.3 | yes |

## 3. Quotations

All 44 claim texts were matched by script: 40 exact, A-05 by words only, A-02, E-06 and E-08 not found. Those four were checked by eye against pp. 7–8, 22, 18 and 16. They are verbatim; page breaks, a hyphenated line break and subscripts defeat the match. All other quotations in the phase files were compared by script with the paper and with C-001, C-002 and the abstracts. Five were missed by the script (2.53 % in 00; the longer passages from C-001 in group_C and ref_32; the 12-fold sentence in ref_30; the ZnO sentence in ref_33_34). They were checked by eye in the sources and are verbatim apart from superscripts and subscripts. The C-002 quotation in the citations table was in the published abstract, not in the linked preprint; it was replaced. Not matched and not checked by hand: none.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Transition zones and dark ridges are visible in the map (p. 8) | yes, in I-8 | none | — |
| A-05 | Both deviations are given, and a physical model reproduces each class (p. 7) | yes, in its block | none | — |
| B-02 | The body says settings govern statistical occupation, not single states (p. 9) | yes; that is the part granted | none | — |
| C-01 | The densities are called effective (p. 26), and a shared trajectory is still possible | no | verdict changed from Contradicted to Unsupported; severity stays Major | Secs. II B (p. 9) and V B (p. 26): the relation is one between effective model states. An assumed input does not establish it, but nor is it inconsistent with it |
| C-03 | A log average suits a quantity spanning two decades | yes, in its block | none | — |
| C-04 | Refs. [33] and [34] support a role of vacancies (p. 11) | yes | none | — |
| C-06 | Ref. [32] ties conductivity, permittivity and prefactor to the defect density (p. 25); the descriptor is effective (pp. 17, 26) | no, the first part | answered with evidence: those functions are assumed and tuned to the measured current levels | — |
| C-07 | Cu pancakes are a direct sign of redistribution (p. 17) | yes, in its block: ref. [31] ties them to heat treatment | none | — |
| C-08 | Curves of all seven shapes are reproduced (Fig. 4c) | yes; that is the part granted | none | — |
| C-09 | It is worded as a suggestion, and the transport mechanism is left open (p. 17) | yes: the plateau itself is an input | none | — |
| D-02 | x is a balance, so a common error cancels (p. 13) | yes: the error is in the Si flux alone | none | — |
| D-04 | Gradients start near where yields change (Fig. 7) | yes; that is the part granted | wording on the thickness profile softened to "likely" | — |
| D-06 | Yields do differ with power (Fig. 5) | yes; that is the part granted | none | — |
| E-01 | The Si-Si share grows faster below 1.7 than counting predicts, and stress stops growing with ion flux (Fig. 8b; SI pp. S6–S7) | no | answered; a gradual crossover is now granted, confidence lowered to Medium; a transition point is still not shown | — |
| E-02 | Composition does govern density below 1.7 | yes; the direction is the problem | none | — |
| E-05 | Only qualitative consistency is claimed (p. 14) | yes: the total ranges do overlap | none | — |
| E-06 | The descriptor is more than vacancies (p. 17); x falls below 1.7 where the 125 W landscape rises, and the Si-Si ratio grows 5-fold along the path | only the first part | answered with evidence: the paper ties that ratio to no device quantity, and the 200 W onset near 35 mm is unexplained | — |
| F-01 | The parts share one information flow (Fig. 3) | yes | none | — |
| F-02 | Regime occupation is shown to be statistical (Fig. 5) | yes; that is the part granted | none | — |
| F-03 | It is worded as an argument (Abstract) | yes | none | — |
| F-04 | Localized high-defect regions may dominate a device (p. 17) | in the block, not in the synthesis | added to I-3: that is a weak-spot picture, not integration | — |
| F-05 | It is worded as an expectation (p. 18) | no | severity lowered from Major to Minor; verdict unchanged | Sec. III, p. 18 ("is expected to"), and Sec. IV, pp. 18–19, which draws no conclusion from scaling: correcting the sentence leaves every conclusion as written |
| F-07 | The yield maps can guide process choice (p. 18) | yes; that is the part granted | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | An assumed relation was treated as contradicting the claim; the source's motivation was left out | re-judged; motivation added | group_C, 06, ref_32, citations.json | C-01 | yes, to Unsupported |
| 2 | The other model parameters were described as independent of vacancy density | assumed functions stated and answered; decades corrected | group_C, 05, 06, ref_32, citations.json | C-06, C-08 | no |
| 3 | "Table 2 lists the same values" | Tables 2 and S3 differ for abrupt switching | group_C, citations.json | C-01 | no |
| 4 | Evaporated layers and thinner oxide in ref. [30] not mentioned; year; quotation from another version | stated; fixed | group_B, group_D, 06, citations.json | B-02, D-04 | no |
| 5 | Bond counting was said to explain the curve; it fits only at the 0.1 contour | crossover granted | group_E, 06 | E-01 | no; confidence to Medium |
| 6 | Density at x = 1.0; film type of ref. [40]; "only experimental check" too broad | corrected | group_E, 06 | E-02 | no |
| 7 | Centre mismatch "5 to 6" | "about 5 to 7" | group_E, 06 | E-05, E-06 | no |
| 8 | The Si-Si reply was not answered | answered | group_E, 06 | E-06 | no |
| 9 | F-05 over-rated | moved to section 4 | group_F, 06 | F-05 | no; severity to Minor |
| 10 | Weak-spot reply missing from I-3; map grid may be interpolated | added | group_F, 06 | F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the uncorrected statements from C-001 and C-002. No source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the quoted density and stress ranges in E-03), C-012 and C-013 (the 0–1.25 % O2 range in B-06). No Critical or Major finding and no Contradicted verdict rests on them.
