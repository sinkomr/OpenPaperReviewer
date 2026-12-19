# Group D: Gate dependence

### D-01: compensation to keep the switching-current ratio constant

**Claim (verbatim).** "compensating with the target junction gate to maintain an approximately … and minimize changes in the interference response arising from junction asymmetry" (p. 2)

**Internal evidence.** The statement is made in words. The insets of Fig. 3(a) show the interferometer switching current changing from about 2-6 nA at VBG = -7 V to about 10-40 nA at VBG = 10 V (colour scales as printed), a factor of several in the interferometer switching current, so some compensation of the junction currents was presumably applied; but the ratio at each gate point, the target-gate voltages used and the reference-gate voltages are not given. The text says that at VBG below about -7 V compensation fails, so the series ends there. The Fig. 3(b) series (plunger gate) uses the same method.

**Literature.** In the benchmark interferometer, the reference is much larger and screening effects depend on the supercurrent magnitude (C-005); changes of asymmetry change the shape of the pattern and therefore the sinusoidal-fit phase (C-03).

**Alternatives.** Without the ratio and VTG values, the gate dependence of delta-phi0 cannot be separated from a dependence on the target-gate voltage or on the asymmetry itself. For ideal sinusoidal relations the position of the maxima does not depend on the ratio: Ic(Phi) = sqrt(I_R^2 + I_T^2 + 2 I_R I_T cos(2 pi Phi/Phi0 + phi0_T - phi0_R)), so the compensation mainly guards the pattern shape and screening, which limits what a failure of it would do to the headline.

**Standard practice.** Tabulate or plot I_SW of both junctions and the compensating gate voltage against the series variable (P-21, P-26).

**Strongest reading.** Some compensation was applied; its success is plausible from the visible interference patterns but not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2-3; Fig. 3(a) insets
- **Would settle it:** the I_SW of both junctions and the junction-gate voltage for every point of Fig. 3.
- **Summary:** Compensation is described and visible in the insets, but ratios and gate voltages are not given.

### D-02: suppression to at most pi/2 at VBG = -7 V

**Check.** Fig. 3(a): the lowest point is at about 0.5 pi (read +/-0.05 pi), consistent with the printed "≲ π/2". The point is at the edge of the series, where the target junction has I_SW of a few nA (inset colour scale 2-6 nA) and the text says compensation could no longer be maintained beyond it; no error bar is visible on the points of Fig. 3(a) although the caption describes error bars (Q-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Lowest point in Fig. 3(a) is about 0.5 pi at -7 V, with no visible uncertainty.

### D-03: excursion of about 2 pi at VBG = 10 V

**Claim (verbatim).** "δφ0 ≈ 2π at VBG = 10 V" (p. 2)

**Internal evidence.** Fig. 3(a) and 3(b) give 2.13 pi (read +/-0.05 pi) at VBG = 10 V, VPG = 5 V. Fig. 2(c), stated to be taken at the same gate values, reads phi0(-40 mT) - phi0(+40 mT) = 2.5 pi (red branch) to 2.75 pi (blue branch), +/-0.2 pi (read from the plot; phi0 about +1.3 pi at -40 mT, about -1.2 pi to -1.5 pi at +40 mT). The difference between the two figures is about 0.4-0.6 pi, larger than the reading uncertainty and the error bars of Fig. 3(b) (about 0.05 pi).

**Literature.** None needed.

**Alternatives.** The figures could come from different cooldowns, sweeps or fit procedures; the text does not say.

**Standard practice.** One value per quantity, or an explanation of the difference (P-15).

**Strongest reading.** The excursion at this setting is between about 2.1 pi (Fig. 3) and about 2.5-2.7 pi (Fig. 2c); "about 2 pi" matches the first.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); Fig. 3(a); Fig. 3(b)
- **Would settle it:** the delta-phi0 of the Fig. 2(c) data computed with the Fig. 3 procedure, and whether they were measured in the same run.
- **Summary:** Fig. 3 reads 2.13 pi; Fig. 2(c) at the same stated settings reads 2.5-2.75 pi.

### D-04: weaker, systematic enhancement with decreasing plunger-gate voltage

**Check.** Fig. 3(b), five points at VPG = -5, -2.5, 0, 2.5, 5 V: about 2.34 pi, 2.31 pi, 2.24 pi, 2.14 pi, 2.13 pi (read +/-0.05 pi), error bars about +/-0.05 pi. The trend is monotonic, with a change of about 0.2 pi (about 10%) over 10 V, compared with the factor of about 4 of the back-gate series. The enhancement is "weaker" and monotonic; the points at -5, -2.5 and 0 V differ from the point at 5 V by about 2 to 4 error bars. It is a single device and sweep; the second device shows the opposite trend (G-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3(b) shows a monotonic rise of about 0.2 pi over 10 V with error bars about 0.05 pi.

### D-05: strong gate control revealing sensitivity to transverse electronic structure

**Claim (verbatim).** "Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire." (abstract)

**Internal evidence.** Back gate: delta-phi0 changes from about 0.5 pi to 2.1 pi, a factor of about 4 (Fig. 3a). Plunger gate: about 10% (Fig. 3b). Device 2 (Fig. S2): 0.9 pi to 1.1 pi (about 20%) for the back gate and 0.8 pi to 1.0 pi for the plunger gate, two points per series, no error bars, with the plunger trend opposite. So "strongly" describes one gate, in one device; the second device shows a modest effect. "Transverse electronic structure" is not measured: the paper has no measurement of carrier density, subband occupation or the spatial distribution of states at any gate point. It rests on the contrast between two gates (D-06) and on the simulations (F-04).

**Literature.** Gate-tunable phi0 in InAs/Al without a magnet is known (C-013, C-005); here the novelty is the combination with the EuS.

**Alternatives.** (1) The reduction at negative VBG can come from nearing depletion and loss of occupied subbands in the junction; the model of App. C needs at least two transverse modes, so a loss of the second mode alone would suppress phi0 without any redistribution across the cross section. (2) A change of the junction transparency or the Fermi-velocity mismatch between lead and junction (the paper's own model, App. C: mu_S = mu_N reduces phi0 about sixfold). (3) A dependence on the compensating junction-gate voltage (D-01).

**Standard practice.** Density or subband characterization at each gate point (for example from normal-state conductance or quantum-dot spectroscopy), and a second device with error bars (P-3, P-19).

**Strongest reading.** Back-gate tuning changes the measured phase excursion by about a factor of 4 in one device, with a weaker change (about 20%) in a second; a sensitivity to the transverse electronic structure specifically is an interpretation resting on simulations, not a measured result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); Fig. S2(b,c)
- **Would settle it:** the density or subband occupation at each gate point and a gate series on device 2 with error bars.
- **Summary:** Back gate changes delta-phi0 about 4-fold in one device (about 20% in another); the transverse-structure reading is not measured.

### D-06: dependence on the spatial distribution of states, not only carrier density

**Claim (verbatim).** "suggest that the anomalous phase depends not only on carrier density, but also on the spatial distribution of electronic states within the nanowire" (p. 3)

**Internal evidence.** The two gates give opposite trends (Fig. 3a vs 3b) although both depletion directions lower carrier density somewhere; so delta-phi0 is not a single-valued function of one density-like variable. But the back gate acts on the junction and the leads, whereas the plunger gate "predominantly tunes the target-wire leads from the side" (p. 3); so the pair also differs in junction density versus lead density, which the paper's own model identifies as relevant (App. C, mu_S versus mu_N). The paper has no density measurement for either gate.

**Literature.** None needed.

**Alternatives.** Lead-versus-junction density mismatch; subband occupation; transparency.

**Standard practice.** Separate the gates' effects on junction and lead density (for example with the junction gate alone, which is available: VTG).

**Strongest reading.** More than one electronic variable is involved; whether one of them is the spatial distribution of states across the cross section is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); App. C
- **Would settle it:** delta-phi0 against the junction gate alone at fixed lead gates, with density characterization.
- **Summary:** The opposite gate trends exclude one density variable; they do not separate cross-section distribution from lead-versus-junction density.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (D-02..D-05), D-06 (D-05)
- Registry changes made in this phase: none
