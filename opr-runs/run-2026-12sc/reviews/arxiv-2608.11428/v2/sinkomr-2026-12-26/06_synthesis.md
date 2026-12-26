# Review of "Yttrium Superhydrides Revisited: Advanced Experimental and Theoretical Studies of YH6, YH9 and YH10"

| | |
|---|---|
| Paper | arXiv:2608.11428v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport measurements on YH6 and YH9, pulsed-field data on YH6, radio-frequency (RF) screening data on YH6, syntheses with Pd and Al, and calculations for YH6, YH9 and YH10. The core observations hold: sharp resistive transitions near 218 K and 235 K, high-field R(B) data with a roughly linear Bc2(T), and a clear RF anomaly at 221 K. Several conclusions drawn around them go further than the evidence. Pd and Al are said to suppress superconductivity, but no sample is shown to have formed a higher hydride. The dirty-limit conclusion is not tested against the pulsed data, whose values also differ between panels of Fig. 1. The statement that anharmonic calculations agree excellently with experiment is contradicted by the paper's own YH6 value (198 K against 218-226 K). No finding is rated Critical; the most important reason for narrowing is that the interpretive claims lack the controls or consistency they need.

**In plain language.** The authors measured materials made of yttrium and hydrogen that lose all electrical resistance at very high pressure and fairly low-but-not-cryogenic temperatures (around -55 to -35 °C). Those measurements look sound. Some of the wider conclusions, about what added metals do and how well the computer predictions work, are not yet shown. The calculations suggest one related compound would still not superconduct at room temperature, but their uncertainty is not small compared with the gap.

## 2. What the paper establishes

- A single, narrow resistive transition in YH6 at 218 K (A-01) and in YH9 at 235 K with small hysteresis (A-04), with zero-level and field-suppression data.
- Broadening of the YH6 transition at high field and no visible normal-state magnetoresistance within about 10 % (B-03, B-04).
- A sharp RF anomaly near 221 K at several frequencies, supporting screening by superconducting YH6 (C-01), and a bcc yttrium lattice of the expected size in the same cell (C-02).
- No high-temperature transition in the Pd- and Al-containing preparations over the plotted ranges (D-01); weak superconductivity below 13-20 K in the Y/Pd sample (D-04).
- Calculations showing SSCHA removes the harmonic instabilities of YH9 and YH10 (E-02, E-03), a harmonic YH6 value close to experiment (E-06), higher SCDFT values with SPG2020 (E-08), and a YH10 estimate of about 260 K at 250 GPa within one stated scheme (E-01, in part).
- Reported methods that are strengths: warming and cooling cycles, multiple contact configurations, disclosure of extra resistive steps, detailed computational settings.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Pd and Al suppression is not tested (D-02)

The Y/Pd cell's own XRD shows only lower hydrides (YH2+x, dhcp-YH2-x) and the SI says higher polyhydrides are absent (p. S17). The Y3Pd and Y-Al products were not examined by XRD; a fitted Debye temperature is the only sign of synthesis (D-08). There is one loading of each, heated repeatedly (p. S11), and no matched Pd/Al-free control. Failure to make a hydride and suppression by the dopant give the same R(T). The cited La-Al-H study, which reports semiconducting samples near 30 % Al, also reports 223 K at lower Al content. What stands: no high-Tc signal was seen in these preparations (D-01). The wider statement about Al "in hydrides" (D-03) is unsupported. Resolution: XRD showing higher hydrides in the doped samples, next to an undoped control.

#### I-2: The dirty-limit conclusion is not tested on the pulsed data (B-07, B-01, B-05)

- "Consistent with dirty-limit behaviour" rests on comparing empirical formulas with literature ranges, not on the pulsed data; neither limit falls in those ranges. The pulsed slope implies an orbital WHH value of about 76-90 T (this review's calculation), which does not separate the clean (77 T) from the dirty (96 T) estimate. The 117 T curve of Fig. 1f follows the other sample.
- The abstract's -0.52 T/K depends on the criterion and has no uncertainty: Fig. 1b's 50 % fields give 0.54 T/K; Fig. 1c (labelled 0.52, said in the text to be the 90 % criterion) repeats those fields at five temperatures and is lower at 151 and 160 K; the pulsed points in Fig. 1f are higher and give 0.61 T/K (readings ±1 T).
- Related, minor: the text says YH9 Bc2(0) does not exceed 100 T; Fig. S4d gives 78, 105 and 143 T from three models.
- Troyan et al. report about -1 T/K for YH6 at 183 GPa; the difference is not discussed.

Bc2(T) is still roughly linear with slope 0.5-0.6 T/K. Resolution: one table of fields at stated criteria with temperature uncertainties and a pulse-heating check.

#### I-3: Agreement of anharmonic theory with experiment is overstated (E-01, E-04, E-05)

SSCHA moves YH9 toward experiment (277 to 238 K) but moves YH6 away (224 to 198 K, against 224-226 K in Table 2 and 218-221 K measured here). "Excellent agreement" is therefore contradicted for YH6. SSCHA is needed to remove imaginary modes in YH9 and YH10 (Figs. 4b, 4c), but that does not show quantitative accuracy. For YH10, the computed values are 283 K harmonic and 260 K anharmonic; most of the drop from the earlier 310-326 K is already present in the harmonic number, as p. 11-12 says, although the harmonic spectrum is unstable and the paper does not say how that was handled. No calculation in the paper gives 270 K, and SCDFT gives 221 K. Resolution: Tc against μ* and pressure, with the error measured on YH6 and YH9.

#### I-4: The room-temperature conclusion is stronger than the calculations carry (F-01, F-02, E-09, E-10)

Both methods put YH10 at 250 GPa below room temperature, and no measured yttrium hydride exceeds 243 K. But the 33-40 K margin of the main value is comparable to the method's demonstrated error (up to 28 K on YH6; 40-50 K for SCDFT), no error bar is given, and only one pressure is computed although p. 12 suggests YH10 may be stable at 200 GPa. "Disfavoured at 250 GPa" is supportable; "ruled out" is not. Two side arguments, each minor because no conclusion rests on it, do not hold: the (Y,Ce)H10 estimate does not follow from its own inputs (180-190 K plus 41-82 K is 221-272 K, not a maximum of 262 K; 201 K at 150 GPa with -0.3 K/GPa gives 171 K at 250 GPa), and the stability argument (ξ ≈ 0.52) relies on a threshold the cited work calls a conjecture, while the paper's stated condition is ξ < 1.

#### I-5: Tc ranges and widths in the abstract (A-02)

The values measured here are 211-221 K (YH6) and 235-237 K (YH9). The upper ends, 226 and 243 K, are literature values, attributed as such in the introduction and Table 1. The arXiv listing's abstract gives 218-221 and 235-237 K, so the two abstracts disagree. Widths of 2-5 K hold for the best data; YH9 at 213 GPa is 8-10 K wide.

## 4. Minor and cosmetic points

- A-06: no YH9 sample is shown decompressed below 200 GPa; the 216 K step appears at 213 GPa.
- D-03: aluminium as a suppressor "in hydrides" generalises from one unidentified preparation.
- A-03: only the 2 K sample approaches the 0.6-1.5 K fluctuation estimate.
- A-05: the 216 K step is assigned to YH6 by Tc alone, among several steps.
- A-07: θD = 1345 K and λ = 2.3 carry no uncertainty.
- A-08: the 3-30 µK figure assumes an unstated resistance step (about 1 Ω); the steps shown would give about 13-460 µK.
- B-02: the slope is not criterion independent as stated; Fig. 1c's criterion needs correcting.
- B-06: dirty/clean values recompute within 3-7 %; the prefactors come from an inaccessible thesis.
- C-03: the circle marked YH6 in Fig. 2e lies on zero intensity.
- C-04: the Y4 repeat is a weak second-harmonic feature.
- C-05: priority claim; no counterexample found, cannot be proven. C-06: signal gain has no data.
- D-05: the Pd runs cannot test the retracted 262 K claim. D-07: the 3.69 bound holds for an Einstein spectrum only, so it does not show instability here. D-08: θD does not identify a hydride.
- E-07: the 16 % and 3 % figures have no stated reference value.
- E-13 (cosmetic): λ for YH10 is 1.8 in the text and 2.17 in Table 2. Also, p. 10 cites Table 1 where Table 2 is meant; two references are blank ([17] in the main list, [11] in the SI); two SI figures are numbered S9.
- E-14: the arXiv version of the cited work does not discuss anharmonicity.

## 6. References

Sources [3], [4], [32], [1], [13], [61] support what they are cited for ([4] reports a Bc2 slope about twice the new one, not discussed). [52] supports the λ limit, but 3.69 applies to an Einstein spectrum only, so it does not show that YPdH12 is unstable. [55] supports loss of superconductivity at about 30 % Al in La-H, not a general rule. [76] was read only as an abstract, which gives 206 K; the 201 K, 33 % Ce and dTc/dP inputs were not checked. [2] was read as arXiv v1 and says nothing on anharmonicity. [16] could not be obtained.

## 7. Methods

Transport practice is sound. Gaps: no XRD on most measured cells; pulsed-field criteria, heating and uncertainties not given; no background control for RF; no controls for the doping runs; no uncertainty or potential-validation errors for the calculations; data on request only.

## 8. What would settle the open questions

The first two would resolve most of the Major findings.

1. XRD of the Pd and Al samples, and a matched undoped control (I-1).
2. Tc against μ* and pressure for YH6, YH9 and YH10, with a benchmarked error bar (I-3, I-4).
3. A table of pulsed-field R(B) fields at fixed criteria with heating test; consistent replot of Figs. 1c, 1f (I-2).
4. Corrected (Y,Ce)H10 extrapolation and corrected abstract ranges (I-4, I-5).
5. Decompression data on one YH9 sample (A-06).
6. Empty-lens RF run and field dependence of the RF step.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: YH6 transition at 218 K | established |
| A-02: Tc ranges and widths | established in part |
| A-04: YH9 transition at 235 K | established |
| B-01: linear Bc2, -0.52 T/K | established in part |
| B-03: broadening at high field | established |
| B-04: negligible magnetoresistance | established |
| B-07: dirty-limit behaviour | established in part |
| C-01: RF evidence for superconductivity | established |
| D-01: no high-temperature transitions with Pd/Al | established |
| D-02: Pd and Al suppress superconductivity | established in part |
| E-01: YH10 Tc 260-270 K | established in part |
| E-05: SSCHA indispensable | established in part |
| F-01: room temperature disfavoured | established in part |
| F-02: room temperature ruled out | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | YH6 transition 218 K, 2 K wide | 1 | Supported | none | High |
| A-02 | Abstract Tc ranges and widths | 1 | Partially Supported | Major | High |
| A-03 | Widths near fluctuation limit | 2 | Partially Supported | Minor | High |
| A-04 | YH9 transition at 205 GPa | 1 | Supported | none | High |
| A-05 | 216 K step is YH6 | 1 | Partially Supported | Minor | High |
| A-06 | YH9 decomposes to YH6 | 1 | Unsupported | Minor | High |
| A-07 | θD and λ from fit | 1 | Partially Supported | Minor | Medium |
| A-08 | 3-30 µK thermometer | 1 | Unsupported | Minor | High |
| B-01 | Linear Bc2, -0.52 T/K | 2 | Partially Supported | Major | Medium |
| B-02 | Slope independent of criterion | 1 | Contradicted | Minor | High |
| B-03 | Broadening at high field | 1 | Supported | none | Medium |
| B-04 | Negligible magnetoresistance | 1 | Supported | none | Medium |
| B-05 | YH9 Bc2(0) ≤ 100 T | 2 | Contradicted | Minor | High |
| B-06 | Clean/dirty estimates | 1 | Partially Supported | Minor | Medium |
| B-07 | Dirty-limit behaviour | 2 | Partially Supported | Major | High |
| C-01 | RF screening evidence | 2 | Supported | none | Medium |
| C-02 | bcc lattice by XRD | 1 | Supported | none | Medium |
| C-03 | Map shows YH6 | 1 | Unsupported | Minor | High |
| C-04 | RF repeat in Y4 | 1 | Partially Supported | Minor | Medium |
| C-05 | No earlier magnetic study | 2 | Cannot Evaluate | Minor | Low |
| C-06 | RF signal gain | 1 | Unsupported | Minor | High |
| D-01 | No high-T transitions with Pd/Al | 1 | Supported | none | High |
| D-02 | Pd/Al suppress superconductivity | 2 | Partially Supported | Major | High |
| D-03 | General suppressor in hydrides | 2 | Unsupported | Minor | High |
| D-04 | Low-T superconductivity in Y/Pd | 1 | Supported | none | Medium |
| D-05 | No positive effect of Pd | 1 | Partially Supported | Minor | High |
| D-06 | 30 % Al in La-H (cited) | 1 | Supported | none | Medium |
| D-07 | λ limit means instability | 2 | Unsupported | Minor | High |
| D-08 | θD implies polyhydride | 2 | Unsupported | Minor | High |
| E-01 | YH10 Tc 260-270 K | 2 | Partially Supported | Major | High |
| E-02 | SSCHA stabilizes YH9 | 1 | Supported | none | High |
| E-03 | SSCHA stabilizes YH10 | 1 | Supported | none | Medium |
| E-04 | Excellent agreement | 2 | Contradicted | Major | High |
| E-05 | SSCHA indispensable | 2 | Partially Supported | Major | High |
| E-06 | Harmonic YH6 near experiment | 1 | Supported | none | High |
| E-07 | YH9 error 16 % to 3 % | 1 | Partially Supported | Minor | High |
| E-08 | SPG2020 vs LM2005 | 1 | Supported | none | Medium |
| E-09 | ξ argument | 3 | Unsupported | Minor | Medium |
| E-10 | (Y,Ce)H10 cross-check | 2 | Contradicted | Minor | High |
| E-11 | (La,Y)H10 Tc | 1 | Supported | none | Medium |
| E-12 | YH10 stable at 200 GPa | 2 | Supported | none | Medium |
| E-13 | λ values in text | 1 | Contradicted | Cosmetic | High |
| E-14 | Earlier weak anharmonicity | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | Room temperature disfavoured | 3 | Partially Supported | Major | Medium |
| F-02 | Room temperature ruled out | 3 | Partially Supported | Major | Medium |
| F-03 | YH10 not synthesized | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kong et al. 2021 | abstract | confirmed |
| C-002 | Troyan et al. 2021 | full_text | confirmed |
| C-003 | Sadakov et al. 2023 | full_text | confirmed |
| C-004 | Semenok et al. 2025 | full_text | confirmed |
| C-005 | Chen et al. 2023 | abstract | confirmed |
| C-006 | Yang et al. 2026 | abstract | confirmed |
| C-007 | Semenok et al. 2021 | abstract | confirmed |
| C-008 | Heil et al. 2019 | full_text | confirmed |
| C-009 | Liu et al. 2017 | abstract | confirmed |
| C-010 | Ding et al. 2025 | abstract | confirmed |

## Appendix C: Limits of this review

- Preprints were read instead of the published versions for C-001 to C-004, C-007, C-008 and C-010.
- All ten sources cited by this review were opened (some only as abstracts). [76] read as abstract only; the paper's 201 K, 33 at% Ce and -0.3 K/GPa are unchecked. [55] read in part. [16] not obtained.
- Checklist-card benchmarks and other background references were not opened; their records only were checked.
- Values read from plots carry about ±1 T and ±1 K.
- No raw data or code were available.
- A search result summary returned, in passing, a sentence from a third-party online commentary on this paper (it noted the YH6 anharmonic shortfall). The page was not opened, and the same point had already been listed as open question Q-8 in the extraction before any search; it is judged here from Table 2.
