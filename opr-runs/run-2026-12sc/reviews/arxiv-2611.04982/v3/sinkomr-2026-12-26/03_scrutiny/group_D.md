# Phase 3: Group D (Wafer-scale critical current)

### D-01: Room-temperature to cryogenic resistance ratio 0.4

**Claim (verbatim).** "a residual resistivity ratio for the TaOx barrier of RN(295 K)/RN = 0.4 is observed across growth conditions" (p. 11)

**Internal evidence.** No table or plot gives the ratio, the devices used or its scatter. As a consistency check, Fig. 6 values converted back to RN at low temperature give about 543, 920, 516 and 638 Ω for the four cases of Fig. 5, against digitized V/I at 2 mV of 505, 911, 546 and 712 Ω (different devices). Cryogenic data exist for 18 and 20 s only, while the ratio is applied from 3.4 to 24.7 s.

**Literature.** Jönsson-Åkerman et al. propose the temperature dependence of junction resistance as a test for pinholes [C-008], which makes these data informative in their own right.

**Alternatives.** A change of resistance by a factor 2.5 is large. It could include temperature-activated conduction through a low or defective TaOx barrier, or series resistance of leads in one of the two measurements; its dependence on barrier thickness is not tested.

**Standard practice.** R(T) of junctions at several oxidation times, with numbers of devices (P-3, P-7, P-13).

**Strongest reading.** A ratio near 0.4 is consistent with the four curves shown at 18 and 20 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11; Fig. 5; C-008
- **Would settle it:** Plot RN(low T) against RN(295 K) for devices spanning all oxidation times and both seeds.
- **Summary:** Ratio is unshown and is applied far outside the 18-20 s cryogenic data.

### D-02: Critical current density from room-temperature resistance

**Claim (verbatim).** "We sample our process at the wafer scale by using the sum-gap voltages ascertained above to apply Ambegaokar-Baratoff (A-B)-style estimates of critical current densities from room-temperature resistance measurements" (p. 10)

**Internal evidence.** Every Ic and Jc is π(Δ1+Δ2)·0.4/4eRN(295 K). No measured critical current is compared with it, although Fig. 5 contains supercurrents. Digitized from Fig. 5a,d, the zero-voltage branch reaches 0.33–0.37 and 0.08–0.10 μA (Nb, 18 and 20 s) and 0.11 and 0.10 μA (TaNx). Fig. 6 gives 2.06, 1.21, 1.63 and 1.32 μA for junctions of the same size and times. The ratios are about 17%, 7%, 7% and 8% (design-identical, not the same devices).

**Literature.** Ambegaokar and Baratoff give the tunnel-limit theory [C-004]; strong coupling lowers it by 9% in Sn and 21% in Pb [C-005], far less than this gap.

**Alternatives.** Ordinary causes of a low switching current: electrical noise and finite electron temperature (for 0.1 μA, EJ/kB = Φ0Ic/2πkB ≈ 2.4 K; for 2 μA, 48 K), only 26 Hz filters on the lines, trapped flux, or a barrier that departs from the ideal tunnel model. The paper does not mention the discrepancy, so none is excluded. The data do not show that the estimate is wrong; they show it is not confirmed.

**Standard practice.** Wafer-scale Jc from room-temperature resistance is common practice when the relation has been calibrated against measured Ic or a modulation pattern (P-12).

**Reply considered (Phase 7).** The paper calls these estimates and warns that strong coupling lowers them (p. 10). It also captions Fig. 7 "Measured Jc" and says an Ic was measured (p. 12), and the stated caveat does not cover a shortfall of this size.

**Strongest reading.** The resistance measurements give a normal-state conductance per area and an Ambegaokar-Baratoff estimate of Jc, an upper-type figure not checked against supercurrent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,d; Fig. 6; C-004; C-005
- **Would settle it:** Filtered measurement of Ic, or of its magnetic-field modulation, on junctions whose RN(295 K) is known.
- **Summary:** The only measured supercurrents are 7-17% of the estimate and are not discussed.

### D-03: Conductance proportional to area

**Claim (verbatim).** "Figure 6 shows that 1/RN(295 K) scales proportionally with the nominal design area of the junction, irrespective of the plasma oxidation time and choice of re-seed layer" (p. 11; Fig. 6)

**Internal evidence.** Fig. 6 data digitized from the vector figure give Ic/A (proportional to 1/RN per area) that falls steadily with area in all nine series: 100 to 88 A/cm² for Nb 17 s, 140 to 111 A/cm² for TaNx 16 s. The smallest junction exceeds the largest by 14–28% per area, and straight-line fits have positive intercepts of 0.03–0.15 μA, up to 30% of the smallest junction's value. This is far larger than the marker precision.

**Literature.** No outside source is needed.

**Alternatives.** A junction diameter larger than drawn by about 0.07–0.14 μm would give these ratios (diameters 0.67 and 2.0 μm), as would edge conduction proportional to perimeter. A single series resistance fits less well, because the ratio stays at 1.2–1.3 while junction resistance changes several-fold between oxidation times.

**Standard practice.** Area offset is usually fitted and reported, or junction dimensions measured (P-5, P-10).

**Strongest reading.** 1/RN rises close to linearly with design area, with a non-zero offset.

**Phase 7.** Headline flag changed to no and severity to Minor. The title, abstract and conclusions state no proportionality; the conclusions (p. 13) say only that variable junction areas were probed. The near-linear rise in all nine series (Fig. 6, p. 11, dotted linear fits) still supports the inference of locally similar barriers, so the correction leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 (digitized)
- **Would settle it:** SEM of junction diameters for each design size.
- **Summary:** Conductance per area is 14-28% higher for the smallest junctions.

### D-04: Barrier homogeneity from area scaling

**Check.** The near-linear scaling argues against rare strong shorts dominating the conductance. It does not show homogeneity to better than the 14–28% departure from proportionality (D-03), whose origin (area or edge) is not separated from the barrier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 6
- **Would settle it:** Fit conductance as area plus perimeter terms with measured dimensions.
- **Summary:** Offset leaves edge or area effects unexamined.

### D-05: Fig. 7 values as slopes of Fig. 6

**Claim (verbatim).** "the slopes of which provide the Jc values for the given stack and plasma oxidation time" (Fig. 6 caption, p. 11)

**Internal evidence.** The caption says the slopes of Fig. 6 give Jc. Digitized least-squares slopes are 86.1, 63.6, 48.5, 37.4, 29.3, 23.6 A/cm² (Nb 17–22 s) and 106.5, 49.8, 40.3 (TaNx 16, 18, 20 s). Fig. 7 and the text give 74.1, 54.9, 42.1, 32.6, 25.6, 20.7 and 86.0, 40.7, 33.1. Fig. 7 is 12–14% (Nb) and 18–19% (TaNx) lower. A line through the origin differs even more. Marker reading error is below 2%.

**Literature.** No outside source is needed.

**Alternatives.** A different gap value, resistance ratio, area or fit may have been used for one of the two figures; the paper states none.

**Standard practice.** Figures derived from one data set should agree (P-10, P-11).

**Strongest reading.** Both figures give the same ordering and similar magnitude of Jc, but not the same values.

**Phase 7.** Severity changed to Minor. The range and tuning statements (p. 12) span a factor of ten to several thousand, and the slopes fall by the same factor as Fig. 7 over Nb 17-22 s (3.6). A 12-19% correction leaves them standing; the conclusions (p. 13) quote no Jc value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 caption; Figs. 6, 7 (digitized)
- **Would settle it:** State the Jc computation and correct whichever figure is in error; publish the fitted values.
- **Summary:** Fig. 7 Jc is 12-19% below the slopes of Fig. 6.

### D-06: Range of Jc for Nb-seeded junctions

**Claim (verbatim).** "The Jc of the Nb-seeded junctions ranged from 64,000 A/cm2, at our shortest oxidation time (3.4 s), to 10 A/cm2 when oxidized for 24.7 s." (p. 12; Fig. 7)

**Internal evidence.** Fig. 7 shows 6.7 × 10⁴ A/cm² at 3.4 s and 9.2 A/cm² at 24.7 s, matching the text. All values are estimates from room-temperature resistance. No junction at 3.4–6.9 s or 24.7 s has cryogenic data, so neither the 0.4 ratio (D-01) nor superconducting tunneling is shown there. The values also differ from the Fig. 6 slopes where both exist (D-05).

**Literature.** The relation used is the tunnel-limit theory [C-004].

**Alternatives.** At very thin barriers, pinholes would raise conductance without raising a Josephson current in the same proportion; nothing tests this at 3.4 s.

**Standard practice.** Low-temperature I–V at both ends of the range (P-12, P-13).

**Strongest reading.** Normal-state conductance per area spans nearly four orders of magnitude with oxidation time; the corresponding Ambegaokar-Baratoff Jc is an estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, D-02
- **Basis:** paper: Fig. 7; pp. 11-12; C-004
- **Would settle it:** Cryogenic I–V at 3.4 s and 24.7 s.
- **Summary:** Range is a calculated estimate, unverified at either end.

### D-07: Agreement between the two seeds

**Check.** At 20 s the seeds agree (32.6 and 33.1 A/cm²). At 18 s they differ by 35% (54.9 and 40.7). Near 16 s, Nb 16.2 s is 45 and TaNx 16 s is 86 A/cm², a factor 1.9, and Nb 16.2 s lies below Nb 17 s (74). The Fig. 6a legend lists a 16 s series that is not drawn. Agreement holds to within a factor of two, not closer, and no uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 (digitized); Fig. 6a
- **Would settle it:** Show the Nb 16 s data and replicate wafers at 16 s.
- **Summary:** Seeds differ by up to a factor 1.9 in the stated regime.

### D-08: Well-controlled tuning over an order of magnitude

**Claim (verbatim).** "this provides a well-controlled process where Jc can be tuned over an order of magnitude" (p. 12)

**Internal evidence.** From 16 to 24.7 s the estimated Jc runs from 86 to 9 A/cm², about a factor of 9–10, with a falling trend. The Nb 16.2 s point (45) breaks monotonicity. One wafer per condition appears to be shown; no repeat or run-to-run scatter is reported.

**Literature.** No outside source is needed.

**Alternatives.** A trend from single wafers does not separate a controlled dependence from run-to-run drift.

**Standard practice.** Control is normally shown by repeated wafers at the same setting (P-7).

**Reply considered (Phase 7).** The Nb wafers from 17 to 22 s follow a smooth falling line, which is some evidence of control. But extrapolating that line to 16.2 s gives about 91-94 A/cm² where Fig. 7 shows 45, a factor of about two that the paper does not discuss.

**Strongest reading.** Oxidation time sets the estimated Jc, with a generally monotonic trend spanning about a factor of ten above 16 s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Replicate wafers at two or three oxidation times, in separate runs.
- **Summary:** Trend spans tenfold, but repeatability is not shown.

### D-09: A measured Ic of 40 nA

**Claim (verbatim).** "We have demonstrated this feasibility by measuring an Ic of 40 nA with a junction area of 0.4 µm2 (Jc of 10 A/cm2)." (p. 12; also p. 2)

**Internal evidence.** No measurement of a 40 nA critical current appears anywhere. 40 nA equals 10 A/cm² × 0.4 μm², and 10 A/cm² is the 24.7 s Nb point of Fig. 7, obtained from room-temperature resistance. Fig. 6 stops at 22 s, where the smallest junction is 105 nA; the only cryogenic I–V curves are at 18 and 20 s on 3.1 μm² junctions. The introduction repeats that values "as low as 40 nA" were achieved.

**Literature.** Ambegaokar-Baratoff is a theory for the critical current, not a measurement of it [C-004].

**Alternatives.** The switching current actually measured would likely be lower still, given D-02.

**Standard practice.** A measured Ic is required for the word used (P-12).

**Strongest reading.** A 0.4 μm² junction oxidized for 24.7 s is estimated, from its room-temperature resistance, to have Ic of about 40 nA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 10-12; Figs. 5, 6, 7
- **Would settle it:** Measure Ic on the 24.7 s, 0.4 μm² junctions, or call the value an estimate.
- **Summary:** 40 nA is computed from room-temperature resistance, not measured.

### D-10: Lower Jc with longer oxidation

**Check.** Fig. 7 falls steadily up to the longest time used, and the sentence is worded as an expectation. Extrapolation is untested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged extrapolation of the observed trend.

## Group D summary

- Verdicts: 1 Supported, 8 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-06, D-09
- Phase 7: D-03 changed from headline to not headline and from Major to Minor; D-05 from Major to Minor
- Registry changes made in this phase: D-01 changed from headline to not headline: the abstract and conclusions do not state the ratio; it is an input to D-06
