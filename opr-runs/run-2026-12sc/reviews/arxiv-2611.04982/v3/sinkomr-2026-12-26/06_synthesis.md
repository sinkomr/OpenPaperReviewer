# Review of "Ta-based S-I-S junctions for integrated superconducting electronics"

| | |
|---|---|
| Paper | arXiv:2611.04982v3 |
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

The paper reports Josephson junctions with sputtered α-Ta electrodes, a plasma-grown TaOx barrier and Nb or TaNx seed layers, fabricated on 150 mm wafers. The materials and tunneling results hold: both seeds give α-Ta, a re-seed layer restores it above the oxide, and the junctions show hysteretic S-I-S curves with a sum-gap voltage that depends on the seed. The wafer-scale numbers hold only in narrower form. Every critical current and current density is an Ambegaokar-Baratoff estimate from room-temperature resistance. It is not compared with the supercurrents the paper itself plots, which are 7–17% of the estimate, and the "measured" 40 nA is such an estimate. The 2.0% spread belongs to a central 5 × 5 mm chip, not to 20 × 20 mm, and the two Jc figures disagree by 12–19%. The most important point is that no critical current has been measured against which the estimates can be trusted.

**In plain language.** The authors built a new kind of superconducting switch from tantalum and showed that it behaves like the intended device. How much current it can carry without resistance was mostly calculated from a room-temperature measurement rather than measured, and the few direct traces show much less. The figure for how alike the devices are applies to a smaller area than the conclusion says.

## 2. What the paper establishes

- Ta grown directly on Si is mainly β-phase, and 5 nm Nb or TaNx seeds give mainly α-Ta base films with Tc of 4.30 and 4.05 K and resistivity ratios of 3.0 and 2.3 (A-01, A-02, A-03, A-05). The out-of-plane strain and linear-fit critical fields follow from the data (A-06, A-07).
- Without a re-seed layer the top electrode shows β peaks; with 3 nm Nb or TaNx, α-Ta returns. This is a direct with-and-without comparison for both seeds (B-01, B-02, F-06).
- STEM shows a continuous oxygen-rich barrier in one device of each type (B-08).
- The junctions are S-I-S tunnel junctions: zero-voltage branch, hysteresis and a sharp rise at the sum gap (C-01, C-04, F-01). The Nb-seeded ones leak less, with sub-gap to normal resistance ratios that the plotted curves reproduce approximately (C-03).
- The sum-gap voltage differs between seeds (1.42 and 1.07 mV) by more than the film Tc difference accounts for (C-06, F-05).
- The process uses 150 mm wafers, DUV lithography and reactive-ion etching, with room-temperature and cryogenic testing (F-03, F-04, F-07). The oxidation extrapolation is worded as an expectation and follows the trend (D-10).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: Critical currents are estimates that the paper's own supercurrents do not confirm (D-02, D-06, D-09, F-02)

All Ic and Jc values are π(Δ1+Δ2)·0.4/4eRN(295 K). Digitized from Fig. 5a,d, the zero-voltage branch of the 3.1 μm² junctions reaches 0.33–0.37 μA (Nb 18 s), 0.08–0.10 μA (Nb 20 s), 0.11 μA (TaNx 18 s) and 0.10 μA (TaNx 20 s). Fig. 6 gives 2.06, 1.21, 1.63 and 1.32 μA for that size and those times (different devices). The paper does not discuss this, and Fig. 7 is captioned "Measured Jc". A low switching current can come from noise or thermal fluctuations, especially near 0.1 μA (Josephson energy over kB about 2.4 K), from trapped flux, or from a barrier that departs from the ideal model; the data do not decide, so they neither refute the estimate nor confirm it. The strong-coupling correction the paper mentions (p. 10) is far too small to close the gap [C-005].

"Measuring an Ic of 40 nA with a junction area of 0.4 µm2" (p. 12) has no measurement behind it. 40 nA is 10 A/cm² × 0.4 μm², and 10 A/cm² is the 24.7 s Nb point of Fig. 7, obtained from resistance. No cryogenic data exist for that wafer or that size. The range up to 6.4 × 10⁴ A/cm² at 3.4 s is likewise untested cold.

*To resolve:* a filtered Ic measurement, or Ic against magnetic field, on junctions of known RN(295 K), including 3.4 s and 24.7 s; until then, call the values estimates.

#### I-2: The room-temperature correction of 0.4 is not shown (D-01)

RN(295 K)/RN = 0.4 is stated "across growth conditions" with no data, device count or scatter, and it multiplies every Jc. Working backwards from Fig. 6 gives low-temperature resistances within 1–12% of the four plotted curves, so it is plausible at 18 and 20 s. Cryogenic data exist for no other time. A change of 2.5 times with temperature is itself worth showing, since the temperature dependence of junction resistance is used as a barrier-quality test [C-008].

*To resolve:* plot low-temperature against room-temperature resistance across oxidation times and both seeds.

#### I-3: The spread and uniformity statements are narrower than written (E-01, E-02, E-04, E-05)

The conclusion and the arXiv listing abstract give "junction spreads as low as 2.0% across the 20 x 20 mm chip". Page 12 says the MAD was taken per 5 × 5 mm chip and that 2.0–3.9% are the values of the most central chips, the least variable ones. What stands is a spread as low as 2.0% on one 5 × 5 mm chip. No histogram, junction count, yield or values for other chips are given. If the stated 28,500 junctions are spread evenly over 416 chips and six sizes, a chip holds about 11 of the 0.4 μm² junctions, and a MAD from 11 values has a relative uncertainty near 37% [C-010]; the allocation is an assumption. Opens and shorts are set aside as test-setup artefacts without a count or a retest. For comparison, a 150 mm aluminium-junction study reports under 3.5% over 49 cm² [C-009].

*To resolve:* a wafer map with median resistance, spread, number of junctions and number of opens and shorts per chip.

#### I-4: Control, reliability and reproducibility are asserted without repeats (D-08, F-08, F-09)

The trend of estimated Jc with oxidation time spans about a factor of ten above 16 s. No condition is repeated and no run-to-run scatter is given. Nb 16.2 s (45 A/cm²) lies below Nb 17 s (74) and about half of TaNx 16 s (86); the Fig. 6a legend lists a 16 s series that is not drawn. The Nb 17–22 s points do follow a smooth line, but extrapolated to 16.2 s it gives about twice the plotted value. "Reliable", "reproducibly and precisely controlled" and "well-controlled" need repeat wafers and yield.

*To resolve:* repeat two or three oxidation settings in separate runs and report yield.

## 4. Minor and cosmetic points

**Figs. 6 and 7 (D-03, D-05).** The Fig. 6 caption says its slopes give Jc, but the Fig. 7 values are 12–14% (Nb) and 18–19% (TaNx) lower than least-squares slopes of the plotted points, for example 74 against 86 A/cm² (Nb 17 s) and 86 against 107 A/cm² (TaNx 16 s). The text also says 1/RN scales proportionally with design area, but in all nine series the smallest junction carries 14–28% more per unit area than the largest, with positive fit intercepts. A diameter about 0.07–0.14 μm larger than drawn, or conduction along the perimeter, would do this; a single series resistance fits less well. The area scaling is close to linear, not proportional. Both call for a correction that leaves the conclusions standing. State how Fig. 7 was computed and measure junction diameters.

![Two panels: Ic per design area falls with area in all nine series; Jc from Fig. 7 lies below the fit slopes of Fig. 6](figures/fig6_fig7_redrawn.png)

*What to look at: in (a) each line should be flat for proportional scaling; in (b) filled and open symbols of one colour and time should coincide. Redrawn by the reviewer from the vector data of Figs. 6 and 7 of Borman et al., arXiv:2611.04982v3; values digitized, fits added.*

- A-04: a broad zero-field-cooled curve in perpendicular field does not identify lower-Tc crystallites; the curves called Meissner expulsion are shielding curves, and the field-cooled traces are flat.
- B-03: the TaNx top electrode adds 40% (Nb: 70%) of the base electrode's α(220) intensity, so "primarily α-Ta throughout" is weaker for TaNx.
- B-04: the oxygen-barrier role and β phase of the 3 nm buffer are not tested.
- B-05 (cosmetic): the table gives 12–28 Å at 3.4–24.7 s, not 10–30 Å at 5–25 s.
- B-06: the comparison of oxidation routes comes with no data.
- B-07: the plasma barriers (≤ 28 Å) do not clearly exceed the quoted 2–3 nm self-limit. Reference [41] is listed as α-Ta (111); its title says (110).
- B-09: only two XRR points lie in the "linear growth regime".
- C-02: the gap value matches bulk Ta for Nb seeding only.
- C-05: the fitted Tc is not reported; the Nb curve ends near 4.66 K, above film and bulk Tc, which gives 2Δ/kBTc = 3.54.
- C-07: the opened bulk value gives 2Δ/kBTc = 3.63 ± 0.13.
- D-04, D-07: homogeneity and seed-to-seed agreement hold only roughly (up to a factor 1.9 near 16 s).
- E-03: no numbers for the seed-to-seed comparison of spread.
- F-10: the qubit-requirement statement rests on an estimated Ic.
- The PDF abstract and the arXiv listing abstract are different texts. Fig. 3(b) shows a "2 µm2" junction, which is not one of the plotted design areas.

## 6. References

Ding et al. [41] supports the 2–3 nm self-limit [C-001], with the title error above. Potluri et al. [19] supports Nb re-seeding on tantalum oxide; it made no junction [C-003]. Townsend and Sutton [42] supports the 1.40 mV value; "single crystals" was not confirmed from the abstract [C-002]. Ambegaokar and Baratoff [52] supplies the theory, not a measurement [C-004]. Fulton and McCumber [53] supports the sign of the strong-coupling correction [C-005]. Most other references were checked only as records or not at all.

## 7. Methods

Seeding controls and the tunneling identification are sound, and the XRR fits follow the data with a stated failed alternative. The gaps are in the wafer-scale analysis: an uncalibrated resistance-to-current conversion, fits whose values and intercepts are not tabulated, robust statistics on unstated sample sizes, no yield, no repeats, and no data statement. The XRR calibration uses a thinner Ru-clad stack than the devices and gives no uncertainties.

## 8. What would settle the open questions

No finding is Critical. The first two items address the largest Major findings.

1. Filtered Ic (or Ic against field) with RN(295 K) and RN(0.25 K) on the same junctions, across oxidation times (I-1, I-2).
2. Per-chip statistics and yield for the whole wafer (I-3).
3. Repeat wafers at fixed oxidation times (I-4).
4. Per-wafer fit slopes and intercepts, a corrected Fig. 6 or 7, and SEM diameters (D-03, D-05).
5. Electron diffraction of the top electrode; a junction R(T) curve; fitted Tc values.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Re-seed layers restore alpha-Ta on the oxide | established |
| C-01: Junctions show S-I-S tunneling | established |
| C-03: Sub-gap to normal resistance ratios | established |
| C-06: Gap difference exceeds Tc difference | established |
| D-02: Critical current density from room-temperature resistance | established in part |
| D-06: Range of Jc for Nb-seeded junctions | established in part |
| D-08: Well-controlled tuning over an order of magnitude | established in part |
| D-09: A measured Ic of 40 nA | established in part |
| E-02: Spread of 2.0 to 3.9 percent on central chips | established in part |
| E-04: 2.0 percent across 20 x 20 mm | established in part |
| E-05: Uniformity over foundry length scales | established in part |
| F-01: Growth of the Ta/TaOx/Ta junctions by seeding | established |
| F-02: Wide range of Jc | established in part |
| F-03: Industry-compatible wafer-scale route | established |
| F-04: Standard foundry processing | established |
| F-05: Seed choice affects tunneling | established |
| F-06: Re-seed needed at room temperature | established |
| F-07: A candidate worth further study | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ta on bare Si is beta phase | 1 | Supported | none | High |
| A-02 | Seeded films show alpha(HH0) peaks | 1 | Supported | none | High |
| A-03 | Resistive Tc values | 1 | Supported | none | High |
| A-04 | Broad magnetic transition read as lower-Tc crystallites | 2 | Unsupported | Minor | Medium |
| A-05 | Both seeds give mainly alpha films | 1 | Supported | none | Medium |
| A-06 | Out-of-plane strain of about 1 percent | 1 | Supported | none | High |
| A-07 | Linear extrapolation of Hc2 | 1 | Supported | none | Medium |
| B-01 | Top electrode without re-seed is largely not alpha | 1 | Supported | none | Medium |
| B-02 | Re-seed layers restore alpha-Ta on the oxide | 2 | Supported | none | High |
| B-03 | Whole stack primarily alpha | 2 | Partially Supported | Minor | Medium |
| B-04 | Buffer layer as oxygen barrier | 2 | Unsupported | Minor | Medium |
| B-05 | Range of oxide thickness and times | 1 | Partially Supported | Cosmetic | High |
| B-06 | Plasma oxidation best of four routes | 2 | Unsupported | Minor | High |
| B-07 | Plasma oxidation beyond the self-limit | 2 | Partially Supported | Minor | Medium |
| B-08 | Consistent barriers in STEM | 1 | Supported | none | Medium |
| B-09 | Linear growth regime above 16 s | 2 | Unsupported | Minor | High |
| C-01 | Junctions show S-I-S tunneling | 2 | Supported | none | High |
| C-02 | Alpha-Ta carries the gap | 2 | Partially Supported | Minor | Medium |
| C-03 | Sub-gap to normal resistance ratios | 2 | Supported | none | Medium |
| C-04 | Gap-edge widths | 1 | Supported | none | Medium |
| C-05 | BCS-like fits to the gap | 2 | Partially Supported | Minor | High |
| C-06 | Gap difference exceeds Tc difference | 2 | Supported | none | High |
| C-07 | Alpha-Ta gap above weak coupling | 1 | Partially Supported | Minor | Medium |
| D-01 | Room-temperature to cryogenic resistance ratio 0.4 | 2 | Partially Supported | Major | Medium |
| D-02 | Critical current density from room-temperature resistance | 2 | Partially Supported | Major | Medium |
| D-03 | Conductance proportional to area | 2 | Partially Supported | Minor | High |
| D-04 | Barrier homogeneity from area scaling | 2 | Partially Supported | Minor | Medium |
| D-05 | Fig. 7 values as slopes of Fig. 6 | 1 | Contradicted | Minor | High |
| D-06 | Range of Jc for Nb-seeded junctions | 2 | Partially Supported | Major | Medium |
| D-07 | Agreement between the two seeds | 2 | Partially Supported | Minor | High |
| D-08 | Well-controlled tuning over an order of magnitude | 2 | Partially Supported | Major | Medium |
| D-09 | A measured Ic of 40 nA | 2 | Partially Supported | Major | High |
| D-10 | Lower Jc with longer oxidation | 1 | Supported | none | Medium |
| E-01 | Outliers attributed to the test setup | 2 | Unsupported | Major | High |
| E-02 | Spread of 2.0 to 3.9 percent on central chips | 2 | Partially Supported | Major | Medium |
| E-03 | No difference in spread between seeds | 1 | Unsupported | Minor | High |
| E-04 | 2.0 percent across 20 x 20 mm | 2 | Partially Supported | Major | High |
| E-05 | Uniformity over foundry length scales | 2 | Partially Supported | Major | Medium |
| F-01 | Growth of the Ta/TaOx/Ta junctions by seeding | 2 | Supported | none | High |
| F-02 | Wide range of Jc | 2 | Partially Supported | Major | Medium |
| F-03 | Industry-compatible wafer-scale route | 1 | Supported | none | Medium |
| F-04 | Standard foundry processing | 1 | Supported | none | Medium |
| F-05 | Seed choice affects tunneling | 2 | Supported | none | Medium |
| F-06 | Re-seed needed at room temperature | 2 | Supported | none | Medium |
| F-07 | A candidate worth further study | 1 | Supported | none | High |
| F-08 | Reliable creation at wafer scale | 2 | Partially Supported | Major | High |
| F-09 | Reproducible and precise oxide control | 2 | Unsupported | Major | High |
| F-10 | Meets qubit integration requirements | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ding et al. (2024), [41] | full_text | confirmed |
| C-002 | Townsend and Sutton (1962), [42] | abstract | confirmed |
| C-003 | Potluri et al. (2025), [19] | abstract | confirmed |
| C-004 | Ambegaokar and Baratoff (1963), [52] | abstract | confirmed |
| C-005 | Fulton and McCumber (1968), [53] | abstract | confirmed |
| C-006 | Face and Prober (1987), Nb underlayer, [27] | abstract | confirmed |
| C-007 | Face and Prober (1987), junctions, [21] | abstract | confirmed |
| C-008 | Jönsson-Åkerman et al. (2000) | abstract | confirmed |
| C-009 | Kreikebaum et al. (2020) | full_text | confirmed |
| C-010 | Rousseeuw and Croux (1993) | abstract | confirmed |
| C-011 | Face et al. (1986), [25] | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data: values from Figs. 5–7 were digitized from the PDF vector drawing. Fig. 5 supercurrents are read from plotted points, and those devices are not the ones averaged in Fig. 6.
- Only C-001 and C-009 (as arXiv:1909.09165v2, in the passages used) were opened as full text. The other sources were judged from abstracts, so "all" citations verified means records and abstract-level support; C-003 also from its introduction and trilayer sections, as arXiv:2510.20114v2. C-001 was read as arXiv:2305.11395v2.
- Record not checked or content not read: most of references [9]–[50]; the thin-film gap sources [23] and [50]; the prior-junction papers [16]–[18].
- Benchmarks marked "reviewer judgement" (phase fraction, XRR practice, calibration of resistance-based Jc, linear Hc2 extrapolation) rest on no opened source.
- The reviewer did not search beyond the sources listed for prior Ta-based junction results, so novelty was not assessed.
