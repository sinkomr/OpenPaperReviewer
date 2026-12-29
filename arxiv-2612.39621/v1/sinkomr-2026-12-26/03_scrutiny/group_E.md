# Group E: Heterojunctions

### E-01: More current at negative bias

**Claim (verbatim).** "Si/PCDm heterojunctions fabricated on PCDms etched for 5 min exhibit higher current magnitudes at negative bias" (Abstract)

**Internal evidence.** Fig. 8a shows several traces per group; at −4 V every etched trace lies above every unetched trace. The two-terminal PCDm curves (Fig. 8b) carry far more current than the unetched junctions, so the PCDm contacts do not by themselves set the low negative-bias current.

**Literature.** [30] is cited for rectification in Si/diamond junctions; not opened [C-017].

**Alternatives.** The cause is open (see E-08); the observation is not.

**Standard practice.** Device and membrane counts and junction area should be stated (P-8).

**Strongest reading.** As written, for the devices shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Summary:** All plotted etched-group traces exceed the unetched ones at −4 V.

### E-02: Three orders of magnitude

**Claim (verbatim).** "At -4 V, the current magnitude was on the order of 10-8 A for the heterojunctions formed on Bottom-PCDm and 10-5 A for those formed on Etched-PCDm, representing an increase of approximately three orders of magnitude." (Sec. 3, p. 17)

**Internal evidence.** Read from Fig. 8a (about ±0.1 decade): the thick traces give about 1×10⁻⁵ and 3×10⁻⁸ A, a factor of order 400. Extreme thin traces give factors from roughly 10 to a few thousand. How the thick trace was chosen is not stated.

**Literature.** Not a literature question.

**Alternatives.** Choice of representative device.

**Standard practice.** Median and spread over a stated number of devices (P-2).

**Strongest reading.** Typically two to three orders of magnitude at −4 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Would settle it:** Table of currents at ±4 V for every device.
- **Summary:** The thick traces differ by a few hundred times; individual devices differ by roughly ten to a few thousand.

### E-03: Two-terminal curves agree with TLM

**Claim (verbatim).** "This observation is qualitatively consistent with the TLM results obtained after 5 min of etching (Figure 7), which revealed a substantial reduction in contact resistance with relatively little change in sheet resistance." (Sec. 3, p. 17)

**Internal evidence.** Fig. 8b, unetched: about −20 µA at −2 V (V/I ≈ 1×10⁵ Ω) and about −3 µA at −1 V (≈ 3×10⁵ Ω, with about ±1.5 µA reading error). Etched: ±200 µA near ±0.85 V (≈ 4×10³ Ω). With TLM Rc = 21 Ω and Rsh = 58 Ω/sq, reaching 10⁵ Ω would need a length-to-width ratio near 10⁵/58 ≈ 1700. The contacts differ: Au electrodes with a 250 °C anneal (Sec. 5) against Ti/Au annealed at 650 °C for TLM.

**Literature.** Not a literature question.

**Alternatives.** Non-ohmic Au contacts on the unetched surface dominate; this is what the numbers indicate.

**Standard practice.** Report contact behaviour of the actual device electrodes (P-10).

**Strongest reading.** Both measurements show lower resistance after etching, so they agree in direction. The paper claims no more than "qualitatively consistent" (p. 17) and says improved injection "may therefore contribute". The TLM values do not describe these contacts and cannot cross-check them, which calls for a caveat rather than a change to any conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8b; Sec. 5
- **Would settle it:** TLM with the device contact stack and 250 °C anneal.
- **Summary:** Agrees in direction only; the unetched two-terminal resistance of order 10⁵ Ω comes from contacts that the TLM values of tens of ohms do not describe.

### E-04: Weaker capacitance dispersion

**Claim (verbatim).** "and weaker frequency dispersion in capacitance than those formed on unetched membranes." (Abstract)

**Internal evidence.** Bar heights in Fig. 8c: etched 1.99 and 1.92 pF, unetched 5.09 and 1.30 pF (±0.02 pF reading). Error bars are undefined and device counts unstated, but the unetched difference far exceeds them.

**Literature.** Not a literature question.

**Alternatives.** Cause is open (E-05); the observation is not.

**Standard practice.** State device count and error-bar meaning (P-8).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8c
- **Summary:** 1.99 to 1.92 pF etched against 5.09 to 1.30 pF unetched.

### E-05: Dispersion indicates fewer interface states

**Claim (verbatim).** "The substantially weaker frequency dispersion observed in the heterojunctions formed on Etched-PCDm is therefore consistent with a reduced contribution from electrically active interface states within the frequency range investigated." (Sec. 3, p. 18)

**Internal evidence.** For a series resistance Rs and junction capacitance C, a parallel-model readout gives Cp = C/[1+(2πfRsC)²]. With C = 5.09 pF, Rs ≈ 53 kΩ alone turns 5.09 pF at 10 kHz into 1.30 pF at 1 MHz. For the etched devices (Rs of order 5 kΩ, C = 2 pF) the same formula gives a change of 0.4%. Fig. 8b gives unetched two-terminal resistances of order 10⁵ Ω or more at low bias, at least as large as needed. (A pure resistor of 10⁵ Ω would give only 0.45 pF at 1 MHz, below the 1.30 pF measured, so the one-resistor model is an order-of-magnitude check, not a fit.) The measured 1 MHz value is also lower for unetched than for etched junctions (1.30 against 1.92 pF), as a series impedance would cause. The paper notes that series resistance "may also contribute" (p. 19), but the conclusion reports a lower trap density without that caveat.

**Literature.** [31] attributes C–f dispersion in p-Si/n-SiC junctions to interface states [C-004]; that does not transfer to junctions whose series resistance differs by orders of magnitude between groups.

**Alternatives.** Series resistance (above); a resistive nucleation layer in series; non-ohmic contact capacitance. None is excluded. Series resistance alone does not explain why the 10 kHz capacitance differs between groups (5.1 against 2.0 pF).

**Standard practice.** Measure conductance and capacitance against frequency, fit an equivalent circuit including Rs, or de-embed with a dual-frequency correction (P-10).

**Strongest reading.** The weaker dispersion is compatible with fewer interface states, as the wording "consistent with" says, but it is equally compatible with lower series impedance; the data do not choose between them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8b, 8c, pp. 18–19; C-004
- **Would settle it:** C–f and G–f from 1 kHz to 1 MHz with Rs extracted and removed.
- **Summary:** Compatible with fewer interface states, but series resistance of the size suggested by Fig. 8b could give the same pattern and is not measured or removed.

### E-06: 15-fold Dit reduction

**Claim (verbatim).** "Capacitance measurements indicate an approximately 15-fold reduction in the estimated effective interface trap density for junctions formed on the etched surface." (Sec. 1, p. 4; also Sec. 3, p. 19, and the Fig. 8 caption)

**Internal evidence.** Headline: no, because the abstract and conclusion do not state the factor (E-07 carries the conclusion). Eq. (1) with equal areas makes Dit proportional to C10kHz − C1MHz. Unetched: 5.09 − 1.30 = 3.79 pF. Etched: 1.99 − 1.92 = 0.07–0.09 pF (±0.03 pF). Ratio 3.79/0.08 ≈ 47 (about 34–76). A ratio of 15 would need an etched difference of 0.25 pF. From 3×10¹¹: A = 3.79×10⁻¹² F/(1.602×10⁻¹⁹ C × 3×10¹¹ cm⁻² eV⁻¹) = 7.9×10⁻⁵ cm², and the etched value would be 6×10⁹, not 2×10¹⁰. Rounding of the two quoted values allows ratios of about 10–23.

**Literature.** Eq. (1) matches the high–low form in [33] [C-002]; the correction to [33] changes only acknowledgements [C-003].

**Alternatives.** The authors could reply that junction areas differ, or that Dit was computed per device and then averaged (p. 19: "the average Dit across all measured devices"). Neither is stated: both groups went through the same two-step lithography (p. 24), Eq. (1) has one area A, and the Methods say capacitance was averaged per group at each frequency (p. 24), which with equal areas gives the ratio of the mean differences. The paper calls the values "comparative estimates" (p. 19), but it is the comparison that does not reproduce. The difference favours the paper's qualitative statement; the number is what fails. The etched difference is also smaller than the plotted error bars, so it is not resolved from zero.

**Standard practice.** State A, the number of devices and the averaging rule (P-11).

**Strongest reading.** The apparent capacitance difference is far smaller in the etched group; the factor 15 and the value 2×10¹⁰ do not follow from the plotted means.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c, Fig. 8d, Eq. (1)
- **Would settle it:** Junction areas and per-device C at both frequencies.
- **Summary:** Eq. (1) applied to the plotted capacitances gives a ratio near 50, not 15, unless junction areas differ or an unstated averaging was used.

### E-07: Substantially lower interface trap density

**Claim (verbatim).** "and a substantially lower estimated interface trap density." (Sec. 4; end of the sentence on the heterojunctions formed on etched PCDms)

**Internal evidence.** The first two parts of the sentence are judged as E-01 and E-04. This part rests on reading the C difference as trap capacitance, which E-05 leaves open. The estimate itself, by Eq. (1), is lower for the etched group.

**Literature.** The high–low method reads the difference as interface-state capacitance [C-002].

**Alternatives.** Series resistance. The authors could reply that the value is worded as an "estimated" density and called comparative on p. 19; the conclusion, however, reports it as a property of the junctions without the series-resistance caveat.

**Standard practice.** As in E-05 (P-10).

**Strongest reading.** The capacitance-difference estimate is lower for etched-surface junctions; that they have fewer interface traps is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8a–8c
- **Would settle it:** Series-resistance-corrected C–f/G–f, or an independent trap measurement (conductance method, DLTS).
- **Summary:** The estimate is lower, but the capacitance difference is not shown to measure trap density.

### E-08: Less trapping explains negative-bias current

**Claim (verbatim).** "If this barrier preferentially suppresses hole injection under negative bias, reduced interfacial charge trapping following nucleation layer removal could partially account for the substantial increase in current observed at negative bias in Figure 8(a)." (Sec. 3, p. 18)

**Internal evidence.** The wording is doubly conditional, the paper says the barrier change "cannot be established from the zero-bias capacitance measurements alone" (p. 18), it names contact injection as another contributor (p. 17), and the conclusion (Sec. 4) does not repeat the mechanism. The hypothesis is still not tested by any measurement shown.

**Literature.** [30] and [32] were not opened [C-017, C-018].

**Alternatives.** O₂/CF₄ plasma termination and damage (the control saw HF only); different contact barrier of Au on the PCDm; different bonded contact area. None is tested. No roughness data for either bonding surface.

**Standard practice.** A control with plasma exposure but negligible removal, and interface imaging (P-3, P-6).

**Strongest reading.** Etching changes junction transport; which property of the etched surface does it is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5, Figs. 8a, 8b
- **Would settle it:** Devices on a briefly plasma-treated surface and on a surface thinned by a non-plasma or different-chemistry route.
- **Summary:** A hedged, untested mechanism: no barrier is measured and plasma-induced surface changes are not separated; no conclusion rests on it.

### E-09: More symmetric I–V

**Check.** Etched traces are nearly symmetric about 0 V; unetched ones are not. Bias polarity (which terminal is positive) is not defined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Summary:** Visible in the plot.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07
- Registry changes made in this phase: splits or merges, or none: none
