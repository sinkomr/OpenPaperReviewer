# Review of "Stabilization of LaH10 with Thorium: Superconductivity in (La,Th)H10 up to 232 K near 1 Mbar"

| | |
|---|---|
| Paper | arXiv:2611.20170, version v1 (15 Nov 2026), main text with Supporting Information in one PDF |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-18: one version, no comments, no journal reference, no ancillary files, no notice) |
| Review | standard; 2026-12-18 to 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6); Phase 7 (verification) by a separate fresh sub-agent, same model, effort: 10 |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports laser-heated diamond-anvil-cell syntheses from La2Th, La3Th and La5Th alloys and ammonia borane. It reports cubic (La,Th)H10 and hexagonal (La,Th)H9 hydrides with resistive onsets up to 232 K at 134 GPa (a single sample), a field-dependent radio-frequency (RF) transition near 200 K at 123 GPa, a superconducting gap Δ(0) = 37 ± 4.5 meV obtained from the temperature dependence of a pulsed critical current at 173 GPa, and a further set of La–Th hydrides, among them an RF anomaly at 83 K at 70–81 GPa. The data establish that LaH10-type and LaH9-type phases form from La–Th alloys and that these samples superconduct with zero resistance, a linear field shift of Tc and onsets of 190–232 K at 102–173 GPa. They do not establish the central premise of the title: that thorium is in the lattice, that it stabilises the clathrate relative to LaH10, or that the Tc loss relative to LaH10 is "minimal" beyond one pressure. The gap value is a model-dependent fit parameter obtained outside the conditions (weak-link-free thin films) for which the cited method was validated and which the paper's own text says its sample does not meet, and the 83 K "Tc" is an unconfirmed RF anomaly. The most important reason is that no measurement of the La:Th content of any hydride, and no pure-LaH10 control, is shown.

**In plain language.** The authors heated alloys of lanthanum and thorium with a hydrogen source at about a million atmospheres and found materials that conduct without resistance below about 190–230 K, close to what pure lanthanum hydride does. What is not shown is that thorium is actually inside the crystals, or that it helps. The headline temperature of 232 K comes from one sample, and the measured critical current was used to estimate an energy gap with a method that works only for uniform samples, which these are not.

## 2. What the paper establishes

- Cubic (Fm-3m-type) and hexagonal (P63/mmc-type) hydrides form from La–Th alloys at 126–173 GPa, indexed with refined cells (A-02); the cubic phase persists to 93–95 GPa and the hexagonal to about 90 GPa on one decompression run (A-04); the cell volumes are near those of LaH10 (A-06).
- The samples show zero resistance within the noise floor (B-07), a resistive onset of 232 K ± 3 K at a nominal 134 GPa in one DAC (B-01), most plausibly in the cubic decahydride (B-02), and a linear shift of the R50% transition with field, 1.65–1.7 K/T to 16 T at 173 GPa (B-08).
- RF transmission in a different DAC at 123 GPa shows a step near 200 K that moves down by about 1 K/T in field (C-01, C-03), in line with the resistive range at that pressure.
- The arithmetic of the coherence length, the Fermi velocity and Eq. 1 reproduces (B-09, D-06, D-07), and the hedged identification of an H16-type cell in DAC SM is a fair statement of what the XRD allows (E-05).
- Methods done well: the paper discloses the sample degradation in Fig. S24d, the intergranular-barrier limitation on Jc, the Ga contamination and the ambiguity of the XH16/XH18 assignment; the XRD refinements are shown with calculated patterns, and the SI gives the equations used for the critical-current analysis.
- Literature statements that hold: the (La,Ce)H9-10 range and Tc (F-05), the DFT number in Fig. S29a (F-07).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: Thorium incorporation and its "stabilizing" effect are not shown (A-01, A-03, B-04)

The paper never measures the La:Th content of a hydride; composition rests on the nominal alloys and a standardless EDX of one Ga-milled film (Fig. S2). Cell volumes cannot show it: the paper puts the effect of 25–50% Th at < 0.5 Å3 per metal atom, the experimental–DFT mismatch at 0.5–0.75 Å3, and the volumes of different DACs at similar nominal pressure differ by up to 3 Å3 (Table S2, p. 9). Pure ThH10 has Tc ≈ 160 K [C-003], and pure LaH10 has 243 K at 138 GPa [C-002], so a sample with onset 232 K and a volume near LaH10's is compatible with a La-rich phase that contains little Th. For "stabilization", LaH10 is itself stable at ~1 Mbar, and the cited work reports distortion at ≈ 135 GPa and, from an earlier study on a scale that reads 15–20 GPa high, decomposition at 92–109 GPa [C-002], so the 93–95 GPa found here shows no lower decomposition pressure; Th-only ThH10 persists to 85 GPa [C-003]. The "+20–40 K" over (La,Ce)H9-10 holds as +10 to +32 K at matched nominal pressure against [9] [C-005], but pressure scales differ by up to 15–20 GPa [C-002, C-005], the Ce and Th contents are not matched, and Th substitution is not isolated.

Would resolve it: composition of the hydride phases by EDX or microprobe, a Tc and volume series against Th fraction across the three alloys, and a LaH10 control in the same cell on one stated pressure scale.

#### I-2: "Only minimally suppressing superconductivity" holds at one pressure (B-03)

Using the cited LaH10 values (244–245 K at 135–145 GPa [C-001], 243 K at 138 GPa [C-002]) the La–Th onsets are lower by about 12 K at 134 GPa, 38 K at 140 GPa and 25 K at 173 GPa (Fig. 5c readings ±3 K), and higher by about 17–25 K at 115–125 GPa, where LaH10 distorts and its Tc falls to 191 K at 120 GPa [C-002]. The paper's own Tc(P) shows a 25 K difference between 132 and 134 GPa. "Minimally" is true only at the single best point. Would resolve it: Tc(P) series for La–Th and LaH10 samples on one scale, with several samples per pressure.

#### I-3: The gap is a fit parameter of a granular multiphase bridge, and its phase is assumed (D-02, D-03, D-04)

The gap comes from fitting Jc(T) with the self-field model of [32]; the method was validated on "weak-link-free thin films" and gives a penetration depth that exceeds the measured one where "weak links" lower Jc [C-008]. The paper states that its Jc is lowered by intergranular barriers (p. 6), that the sample degraded during the series (Fig. S24d), that a two-gap model fits better (p. 7), that the bridge cross-section is 2×7 µm2 or less than 1.5×7 µm2 while the plotted Jc implies about 18 µm2 (calculation), and that the ± on Δ(0) has no stated origin. The ratio 4.9 gives Δ = 37 meV only with Tc = 175 K (4.5 with the 190 K onset of Table S3). The fitted ΔC/C = 0.8 is not consistent with 2Δ/kTc = 4.9 in a thermodynamically consistent strong-coupling picture (D-05). That the current is carried by XH9 and not by XH10, XH6 or the grain boundaries is a drawing (Fig. 3d inset), not a measurement (D-02). What is established is a model parameter of the fit (D-03), and the abstract's "single gap" is not separable from the two-gap fit (D-04). Would resolve it: a spectroscopic gap on the same phase, or the analysis on a weak-link-free, size-measured bridge with fit uncertainties.

#### I-4: Tc ≈ 83 K at 70–80 GPa is an RF anomaly without field dependence or control (E-03)

The evidence is a step of ≈ 10^-4 of the signal at 83 K at four carrier frequencies, on a four-phase mixture, with pressure given as 70, 81 and 70–80 GPa in different places and no point in Fig. 5c (Fig. 4e, S27). No field shift, resistance or control is shown. The abstract's Tc is a hypothesis built on an anomaly. Would resolve it: a field series of the 83 K anomaly, or a resistance or magnetisation measurement of the same sample.

#### I-5: The "Tc ≤ 2P" limit and its extrapolation (F-02)

The conclusion that no superhydride can keep a Tc well above 140 K below 70 GPa is presented by the paper as holding "even by setting b = 0" in Eq. 3, and it follows only for b = 0; the same paragraph gives b = 40 K from MgB2, which would make the bound 180 K at 70 GPa. The paper does not say why b = 0 applies to hydrides. The rule is an envelope of the plotted compounds, the pressure scales of which differ by 15–20 GPa (30–40 K on the line), and few data lie below 70 GPa. Would resolve it: a stated, complete data set and a scale-corrected plot, or a mechanism for a bound.

## 4. Minor and cosmetic points

- A-05: the sentence "stable below 100 GPa and exhibiting superconductivity with Tc up to 232 K" combines results at different pressures (93–95 GPa decomposition, 134 GPa Tc).
- A-07: the explanation of the volume mismatch is named but not computed; A-08: air stability of the films is asserted with no test.
- B-05: the "bell-shaped" Tc(P) is built from different DACs and scatters by as much as the dome height; B-06: cubic structure at the 102 GPa synthesis pressure is inferred from other runs; B-09: Bc2(0) = 100–120 T is a linear extrapolation (≈ 86 T with the WHH factor).
- C-02, C-04: RF 203 K attribution and "consistent picture" compare different DACs and pressures; the 2nd-harmonic dip in Fig. 4g is at noise level; C-05: the 253 K feature has no field series and the resistive anomaly is ≈ 1% of the signal.
- D-01: "record-high" is not compared with anything. D-05: ΔC/C and the ± on λL; D-07: H3S comparison 41 against 30 meV; D-08: "Bc1(0) = 166 G > Bp(0)" while Bp(0) = 0.18–0.25 T on p. 9 (Contradicted); D-09: BG fit over 60 K without uncertainty; D-10: grain-size argument against Meissner effect has no measurement.
- E-01, E-02, E-04: the 5–6 nm size assumes no strain, hydrogen contents of hP13/cF80/A15 are the structure types', and the (La,Ce)4H23 comparator is not in the abstract of [26].
- F-01, F-03, F-04, F-06: pressure-scale uncertainty on the 2P line; the linearisation in Eq. 3 is outside its stated validity range; [14] predicts 210 K at 200 GPa (arXiv version); ThH9 is 146 K in [5], 143 K in the paper (Cosmetic).
- Consistency: pressures 126/128 and 173/176 GPa (text against captions), 70/81 GPa for DAC S5; Tc(onset) at 173 GPa is 225, 228 and ≈ 230 K; cross-references "Supporting Figure S18", "Figure 5a" (for Fig. 4a) and "Figure 29d" are wrong; Table S3 gives Hall-effect values for which no data are shown.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Of the nine references read in Phase 4: [2] and [7] support their use as LaH10 benchmarks (Tc 244–245 K at 135–145 GPa, 243 K at 138 GPa) and bear on the "stabilization" and "minimal suppression" claims [C-001, C-002]; [5] supports the ThH10 value and reports ThH9 at 146 K rather than the paper's 143 K and a ThH10 stability limit of 85 GPa [C-003]; [9] supports the (La,Ce)H9-10 stabilization range and Tc up to 200 K [C-005]; [8] was read at abstract level and reports a lower maximum (178 K) [C-004]; [14] predicts, in the arXiv version read, 210 K at 200 GPa, not the "20–30 K" at 1 Mbar stated [C-006]; [32] supports the method for weak-link-free films, which is not the paper's case [C-008]; [34] supports the H3S gap value of about 30 meV (2Δ ≈ 60 meV) [C-009]; [26] could be read only at abstract level, which does not contain the 68 K at 67 GPa that the paper cites [C-007]. References [36], [33], [48]–[52], [63] and [15] could not be opened or matched.

## 7. Methods

Nine topics were assessed (05_methods.md). Sound: XRD identification of cell types, zero-resistance and field series at 173 GPa, the clear 198–203 K RF step and its field shift. Gaps: no composition measurement and no LaH10 control; pressure scale and thermometer calibration not stated; onset criteria not numerical, one sample for the 232 K onset; the critical-current analysis on a granular bridge of ambiguous size; RF features at 83 K and 253 K with no field series or control; processing and uncertainty reporting; raw data only "on request".

## 8. What would settle the open questions

1. (Smallest set for the Major findings) Composition of the hydride phases and a pure-LaH10 control on the same pressure scale: resolves I-1 and I-2.
2. A field series and a second sample at 130–135 GPa: gives the 232 K onset the same footing as the 173 GPa data.
3. A spectroscopic gap on the phase, or the Jc analysis on a size-measured weak-link-free bridge with fit uncertainties: resolves I-3.
4. A field dependence of the 83 K and 253 K RF anomalies with a non-superconducting control run: resolves I-4 and C-05.
5. A complete, scale-corrected data set for the Tc–P envelope: resolves I-5.
6. Deposited raw data (R(T), V–I, RF, XRD): allows the recomputations of Topic 7.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Th "stabilizes" the clathrate at ~1 Mbar | established in part |
| A-03: mixed (La,Th) metal sublattices | established in part |
| B-01: onset Tc = 232 K at 134 GPa | established |
| B-02: the 232 K belongs to the cubic XH10 phase | established |
| B-03: "only minimally suppressing superconductivity" | established in part |
| B-04: Ce → Th raises Tc by 20–40 K | established in part |
| C-01: two independent methods verify superconductivity | established |
| D-02: the pulsed-current phenomena belong to XH9 | established in part |
| D-03: Δ(0) = 37 ± 4.5 meV, 2Δ(0)/kTc = 4.9 ± 0.6 | established in part |
| E-03: Tc ≈ 83 K at 70–80 GPa | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | substituting La with thorium stabilizes La(Th)H10 clathrate… | 2 | Partially Supported | Major | Medium |
| A-02 | the main synthesis products are cubic fcc decahydride (La,Th)H10… | 1 | Supported | — | High |
| A-03 | (La,Th)H9 with mixed metal sublattices | 2 | Partially Supported | Major | Medium |
| A-04 | The decahydride persists on decompression to at least 93-95 GPa… | 1 | Supported | — | Medium |
| A-05 | we synthesized a set of La-Th superhydrides with a mixed… | 2 | Partially Supported | Minor | High |
| A-06 | The unit cell volumes of the latter phases are very close to those… | 1 | Supported | — | Medium |
| A-07 | This is most important for phases XH9 and XH10 and will likely… | 1 | Unsupported | Minor | Medium |
| A-08 | the initial La2Th thin films are stable in air for several hours,… | 1 | Unsupported | Minor | Medium |
| B-01 | reaches onset Tc = 232 K at 134 GPa, as confirmed by contact… | 2 | Supported | — | Medium |
| B-02 | Tc of cubic XH10 reaches 232 K at 134 GPa | 2 | Supported | — | Medium |
| B-03 | only minimally suppressing superconductivity | 2 | Partially Supported | Major | Medium |
| B-04 | replacing cerium with thorium in the (La,Ce)H9-10 leads to the… | 2 | Partially Supported | Major | Medium |
| B-05 | Increasing the synthesis pressure to 134 GPa allows reaching a… | 2 | Partially Supported | Minor | Medium |
| B-06 | laser heating of La2Th at a pressure of about 100 GPa leads to the… | 2 | Partially Supported | Minor | Medium |
| B-07 | The synthesized (La,Th)H9-10 samples in all cases demonstrate… | 1 | Supported | — | Medium |
| B-08 | Superconducting transitions are linearly shifted in a magnetic… | 1 | Supported | — | High |
| B-09 | gives 1.65 nm for (La,Th)H10, and higher value of 2.73 nm for… | 1 | Partially Supported | Minor | Medium |
| C-01 | Superconductivity was verified by two independent methods:… | 2 | Supported | — | Medium |
| C-02 | The first RF signal at ≈203 K begins to appear already at 214 K… | 2 | Partially Supported | Minor | Medium |
| C-03 | by cooling the sample in a strong constant magnetic field from 0… | 1 | Supported | — | Medium |
| C-04 | both give a consistent picture of the superconducting transition… | 2 | Partially Supported | Minor | Medium |
| C-05 | this weak signal in R(T), can be detected very reliably in the RF… | 2 | Unsupported | Minor | Medium |
| D-01 | Using a record-high pulsed current of 380 mA | 1 | Unsupported | Minor | Low |
| D-02 | in the hexagonal (La,Th)H9 bridges with Tc(offset) = 175 ± 2 K at… | 2 | Partially Supported | Major | Medium |
| D-03 | Δ(0) = 37 ± 4.5 meV and 2Δ(0)/kTc = 4.9 ± 0.6 | 2 | Partially Supported | Major | Medium |
| D-04 | the experimental determination of a single superconducting gap… | 2 | Unsupported | Major | Medium |
| D-05 | the heat capacity jump ΔC/C = 0.8 ± 0.1, and the London… | 2 | Partially Supported | Minor | Medium |
| D-06 | leads to a reasonable value of the Fermi velocity VF = πΔ(0)ξ(0)/ℏ… | 1 | Supported | — | Low |
| D-07 | eq. 1 gives Δ(0) = 36‒41 meV for (La,Th)H9 and 41 meV for H3S in… | 1 | Partially Supported | Minor | Medium |
| D-08 | which gives the lower estimate of Bc1(0) = 166 Gauss > Bp(0) | 1 | Contradicted | Minor | High |
| D-09 | Using the Bloch-Grüneisen formula, we can estimate the Debye… | 2 | Partially Supported | Minor | Medium |
| D-10 | This excludes the possibility of complete displacement of the… | 2 | Unsupported | Minor | Medium |
| E-01 | we also identified nanocrystalline I4/mmm-(La,Th)H4 (5-6 nm grain… | 1 | Partially Supported | Minor | Medium |
| E-02 | as well as hP13, cF80 and A15 phases with compositions of… | 2 | Partially Supported | Minor | Medium |
| E-03 | Tc ≈ 83 K at 70-80 GPa | 2 | Partially Supported | Major | Medium |
| E-04 | Compared to (La,Ce)4H23 [26], where Tc ≈ 68 K is achieved at 67… | 2 | Unsupported | Minor | Low |
| E-05 | and a possible (La,Th)H16 polyhydride | 2 | Supported | — | Medium |
| F-01 | it is still not possible to cross the line max Tc [in K] = 2P [in GPa] | 2 | Partially Supported | Minor | Medium |
| F-02 | from the experimental data it follows that superhydrides cannot be… | 3 | Unsupported | Major | Medium |
| F-03 | The physical sense of the empirical rule max Tc ≈ 2P is simple. | 2 | Unsupported | Minor | Medium |
| F-04 | Preliminary theoretical studies of La-Th-H system suggest that… | 1 | Partially Supported | Minor | Medium |
| F-05 | can stabilize the clathrate cubic superconducting phase XH10 at… | 1 | Supported | — | Medium |
| F-06 | thorium polyhydrides ThH9 and ThH10 demonstrate Tc of 143 K and… | 1 | Partially Supported | Cosmetic | Medium |
| F-07 | indicate a high potential critical temperature of… | 1 | Supported | — | Medium |
| F-08 | Ternary lanthanum-based hydrides are among the best… | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [2] Drozdov et al., Nature 569, 528 (2019), arXiv:1812.01561 | full_text | confirmed |
| C-002 | [7] Sun et al., Nat. Commun. 12, 6863 (2021), arXiv:2010.00160 | full_text | confirmed |
| C-003 | [5] Semenok et al., Mater. Today 33, 36 (2020), arXiv:1902.10206 | full_text | confirmed |
| C-004 | [8] Bi et al., Nat. Commun. 13, 5952 (2022) | abstract | confirmed |
| C-005 | [9] Chen et al., Nat. Commun. 14, 2660 (2023), arXiv:2203.14353 | full_text | confirmed |
| C-006 | [14] Song et al., J. Phys. Chem. C 128, 2656 (2024), arXiv:2210.06371 | full_text | confirmed |
| C-007 | [26] Wang et al., J. Am. Chem. Soc. (2026), doi:10.1021/jacs.6c04117 | abstract | confirmed |
| C-008 | [32] Talantsev and Tallon, Nat. Commun. 6, 7820 (2015), arXiv:1609.06397 | full_text | confirmed |
| C-009 | [34] Du et al., Nature 641, 619 (2025) | abstract | confirmed |
| C-010 | Eremets et al., J. Supercond. Nov. Magn. 35, 965 (2022), arXiv:2201.05137 | abstract | confirmed |
| C-011 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | metadata | unverified |
| C-012 | Allen and Dynes, Phys. Rev. B 12, 905 (1975) (strong-coupling factors f1, f2) | metadata | unverified |
| C-013 | Patterson, Phys. Rev. 56, 978 (1939) (Scherrer formula, K = 0.9) | metadata | unverified |

## Appendix C: Limits of this review

- Full texts were not opened for [8], [26], [34] and the Eremets review (C-010) (abstracts only), and the journal versions of [2], [5], [7], [9], [14] were not opened (arXiv versions only; for [14] the published title mentions 242 K, which the arXiv version does not).
- References [3], [10], [31], [35], [37], [39] (Bc1 of [39] has author corrections and an addendum, reasons not read), [36], [33], [48]–[52], [63], [15] were not read or could not be matched; no review claim rests on them except as stated.
- Calculations used formulas recalled and not opened in a source: Werthamer–Helfand–Hohenberg (0.69 factor, C-011), the Allen–Dynes strong-coupling factors f1, f2 (C-012), the Scherrer constant K = 0.9 (C-013), the scaling of ΔC/γTc with the gap ratio; these appear in B-09, D-07, D-09, E-01 and D-05 as stated assumptions.
- Values read off plots carry the reading uncertainties given; my reading of the garbled Eq. S1 (without a factor 1/3) reproduces the plotted Jc with λ = 204 nm, which supports that reading but was not checked against the cited textbook.
- The literature on critical currents in hydrides was not searched (D-01), and the pressure-scale offsets are taken from [7] and [9], not from the paper.
- SI figures S3–S9 (photographs and Raman spectra) and the individual S10–S19 XRD panels were viewed or checked only where a claim depended on them.
- No raw data were available; all numbers are from figures, text and tables.
