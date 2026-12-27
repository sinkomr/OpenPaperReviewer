# Group C: Electrostatic control of the phase excursion

### C-01: Compensation of the target junction gate

**Claim (verbatim).** "We repeat the interferometer measurements at different gate voltages, compensating with the target junction gate to maintain an approximately … constant switching-current ratio" (p. 2)

**Internal evidence.** The junction-gate voltages are never given, and the ratio I_SW^R/I_SW^T is not plotted. The I_SW colour scales of the Fig. 3(a) insets are 2 to 6 nA at V_BG = -7 V and 10 to 40 nA at V_BG = 10 V, so the interferometer's switching current changes by a factor of about 7 across the series, and the Fig. 3(a) inset at 10 V (10 to 40 nA) differs from Fig. 2(a,b) at nominally the same V_BG and V_PG (3 to 12.5 nA; Q-6). Therefore either the junction-gate settings differ or the "approximately constant" ratio is not what the I_SW scale suggests.

**Literature.** None needed.

**Alternatives.** Gate-dependent changes of the SQUID asymmetry would change the fitted offset when the CPR is nonsinusoidal (B-01).

**Standard practice.** Report the ratio and the gate settings for each point (P-9, P-16, P-22).

**Strongest reading.** Gate compensation was applied at each point, with undisclosed settings and an unquantified ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a) inset colour scales against Fig. 2(a,b)
- **Would settle it:** A table of V_TG, V_RG, I_SW^R, I_SW^T for each point of Fig. 3.
- **Summary:** Compensation is stated but its settings and resulting ratio are not shown, and the I_SW scales at V_BG = 10 V differ between Figs. 2 and 3.

### C-02: Strong suppression of dphi_0 with decreasing V_BG

**Claim (verbatim).** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V [Fig. 3(a)]." (p. 2)

**Internal evidence.** Fig. 3(a), read at 300 dpi: dphi_0 = 2.15 pi at 10 V, 2.05 pi at 5 V, 1.59 pi at 0 V, 1.14 pi at -2.5 V, 0.71 pi at -5 V and 0.52 pi +- 0.05 pi at -7 V; error bars about 0.02 to 0.08 pi; monotonic in eight points. A drop of about 1.6 pi against error bars of about 0.05 pi is clear. "<~ pi/2" against 0.52 pi +- 0.05 is within the error. A tilt-induced constant offset would shift all points equally, so the change is robust to it. The magnitude at 10 V is C-03.

**Literature.** Gate-tunable phi_0 in a nonmagnetic hybrid [19] (C-008, abstract).

**Alternatives.** Gate-dependent junction transparency and CPR harmonics change the fit; the interferometer's I_SW fell by a factor of about 5 to 7 over the series (C-01); loss of supercurrent at low V_BG raises the relative fit uncertainty, partly in the error bars.

**Standard practice.** Single sweep per gate point; no repeat (P-20); the trend is large against the stated errors.

**Strongest reading.** In device 1, dphi_0 falls from about 2.15 pi to about 0.5 pi as V_BG goes from 10 to -7 V at V_PG = 5 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** Eight monotonic points fall from 2.15 pi to 0.52 pi, large against the 0.05 pi error bars; one device, single sweeps.

### C-03: dphi_0 of about 2 pi at V_BG = 10 V

**Claim (verbatim).** "δφ0 ≈ 2π at VBG = 10 V" (p. 2)

**Check.** Fig. 3(a) gives about 2.15 pi and Fig. 3(b) (same condition, V_BG = 10 V, V_PG = 5 V) about 2.13 pi; both are close to "about 2 pi". Fig. 2(c), taken at the same stated V_BG = 10 V and V_PG = 5 V, gives phi_0(-40 mT) - phi_0(40 mT) of about 2.6 pi (blue) and about 2.5 pi (red), reading uncertainty about 0.1 pi, a difference from Fig. 3 of 0.4 to 0.5 pi, larger than the reading uncertainty (Q-2). Possible reasons (junction-gate compensation, re-tuning between datasets, tilt correction) are not given. The qualitative statement (a phase excursion of order 2 pi) holds at 2.1 to 2.6 pi.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. 2(c)
- **Would settle it:** State which dataset defines the headline value and why Fig. 2(c) and Fig. 3 differ.
- **Summary:** The excursion is 2.1 pi in Fig. 3 but about 2.5 to 2.6 pi in Fig. 2(c) at the same stated gates.

### C-04: Weaker enhancement with decreasing V_PG

**Check.** Fig. 3(b): about 2.13 pi at V_PG = 5 V, 2.15 pi at 2.5 V, 2.24 pi at 0 V, 2.30 pi at -2.5 V, 2.34 pi at -5 V (+-0.02 pi reading), error bars about 0.03 to 0.07 pi. The total change of about 0.2 pi is about 3 to 4 times the error bars; five points, monotonic. The target junction gate was also adjusted, so the series is confounded with it. "Weaker but systematic" is accurate for device 1; device 2 shows the opposite sign (C-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A monotonic rise of about 0.2 pi over 10 V of V_PG, against about 0.05 pi error bars, in device 1.

### C-05: Gating reveals sensitivity to the transverse electronic structure

**Claim (verbatim).** "Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire." (Abstract)

**Internal evidence.** "Strongly modifies" is shown by C-02. "Revealing sensitivity to the transverse electronic structure" is an inference from the contrasting effects of V_BG and V_PG (Fig. 3(a,b)) and from the simulation (Fig. 4). In device 1 the two gates act differently (large, falling; small, rising on decreasing voltage), which is not the pattern of a single scalar variable such as carrier density. In device 2 the V_PG trend has the opposite sign (SM Fig. S2(c)) and only the post hoc explanation C-08 is offered. No measurement directly probes the cross-sectional distribution of states.

**Literature.** [27]-[30] (gate-induced redistribution in InAs/Al wires) are background for plausibility; none concerns phi_0.

**Alternatives.** Gate dependence of junction transparency, channel number and carrier density in the 100 nm junction (where there is no Al and the exchange coupling is set by the EuS) is not separated from the transverse redistribution; the I_SW of the interferometer changes by a factor of about 5 to 7 with V_BG (C-01). The toy model also shows dependence on the lead/junction chemical-potential mismatch (E-07). A simple correlation of trends cannot isolate the transverse structure.

**Standard practice.** To attribute to transverse structure one would vary independent gate geometries at fixed junction conductance and show agreement of a calculation with the observed signs in each device (P-8, P-13).

**Strongest reading.** Gating changes dphi_0 strongly in device 1, with back-gate and plunger-gate effects of different size and opposite sign of dependence on voltage direction, which is more than a single-density effect; the attribution to cross-sectional redistribution is a hypothesis supported by simulation only for device 1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); SM Fig. S2(c); SM p. 2; Fig. 4
- **Would settle it:** Fig. 4 style simulation for device 2's orientation predicting both gate signs, plus a measurement of dphi_0 at fixed junction conductance with independent gates.
- **Summary:** Strong gate dependence is shown; its attribution to transverse structure rests on device 1 and a simulation, with the other device's plunger trend opposite and unexplained by calculation.

### C-06: Device 2 shows continuous, hysteretic phi_0

**Check.** SM Fig. S2(a): phi_0 versus H_par runs from about +pi to about -pi in a smooth hysteretic loop, branches separated at H = 0 by roughly 0.5 to 0.8 pi (read at 130 dpi only); the blue branch shows a non-monotonic recovery at positive field. The axis ends at +-pi, so wrapping is possible at the left edge. Qualitatively replicates device 1 (excursion about pi against about 2.6 pi in device 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A second device shows a continuous hysteretic phi_0 loop with branches separated at H = 0.

### C-07: Both devices exhibit electrostatic control

**Check.** SM Fig. S2(b): dphi_0 about 0.9 pi at V_BG = -7 V and 1.1 pi at 10 V (two points, no error bars); S2(c): about 0.8 pi at V_PG = -5 V and 1.0 pi at 5 V at V_BG = 5 V (the caption gives 5 V, while panel (a) is at 10 V; Q-18). Each change is about 0.2 pi, about 20 per cent, against a factor of about 4 in device 1; a two-point line cannot show a trend or uncertainty. "Consistent with the back-gate response of device 1" holds in sign only. The V_PG sign is opposite, as the paper says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S2(b,c)
- **Would settle it:** The full gate series with error bars for device 2.
- **Summary:** Device 2 shows a change of about 0.2 pi between two gate values per panel, without error bars; control is indicated, not established.

### C-08: Orientation explains the contrasting plunger-gate responses

**Check.** The explanation (SM p. 2) is qualitative: for the orientation of the inset of Fig. S2(a) the states "are expected" to move toward the Al-covered or EuS-covered side; no simulation is run for device 2, and the sign of the V_PG trend is the single observable that the orientation argument has to explain. As stated, the paper calls it "a qualitative explanation". Nothing excludes other causes of the opposite sign (different junction transparency, different domain state).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 2; SM Fig. S2(a) inset
- **Would settle it:** Run the Fig. 4 simulation for device 2's inferred orientation and compare the predicted V_BG and V_PG signs.
- **Summary:** A plausible but untested explanation; no calculation for device 2; stated by the paper as qualitative.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-07
- Registry changes made in this phase: none
