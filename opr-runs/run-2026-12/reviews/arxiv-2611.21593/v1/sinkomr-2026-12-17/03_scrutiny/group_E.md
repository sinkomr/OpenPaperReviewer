# Group E: Simulations and mechanism

### E-01: Shell orientation inferred from SEM

**Claim (verbatim).** "Combining the visible morphology with the known facet coverage during growth, we infer the cross-sectional orientation of the target wire relative to the back and plunger gates" (SM p. 2)

**Check.** Fig. S1 shows a top-view SEM of the wire tip and shell profile after etching and a hexagon inset with the inferred orientation. No angular uncertainty is given. The paper says the sign of the plunger-gate trend depends on this orientation (SM pp. 1-2), so the simulations in Fig. 4 depend on an inference from a two-dimensional image of a roughly 100 nm wire. It is a reasonable method; its precision is not stated, and no cross-sectional microscopy of these devices is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S1; SM pp. 1-2
- **Would settle it:** The simulated trends at orientations rotated by +-30 degrees, and a cross-section of a sister device.
- **Summary:** A plausible inference from SEM, without a stated uncertainty, on which the signs of the simulated trends depend.

### E-02: Calculated alpha rises with V_BG and with decreasing V_PG

**Check.** Fig. 4(a) and Fig. S5(c) at the three marked points: alpha = 7.1 (V_BG about -1.5 V, V_PG about -0.2 V), 8.5 (V_BG about -0.4 V, same V_PG) and 10.3 meV nm (V_BG about -0.4 V, V_PG about -0.7 V). Alpha increases to the right and downward on average, so both statements hold; the map has step-like structure, a diagonal dark band near V_BG = -1.2 V and one anomalous horizontal row near V_PG = -0.55 V, which look like numerical artefacts of the self-consistent solver and are not commented on. Alpha varies by a factor of 1.45 over the shown range. No parameter sensitivity is shown (P-32). The statement is a result of the model as specified (Rashba coupling set by the local field in InAs, zero in the shells).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The maps show the stated trends for the assumed geometry; the map has unexplained step artefacts and no sensitivity analysis.

### E-03: Origin of the trends in the LDOS

**Check.** Fig. 4(b-d): from (b) to (c) the LDOS spreads from the corner near the shells into the InAs interior, and from (c) to (d) it moves back toward the InAs/EuS/Al corner; this matches the text. The explanation uses model choices as inputs (Rashba coupling proportional to the local electric field and zero in Al and EuS, Eq. S3 with Kane parameters from [33]), so "reduced hybridisation enhances alpha" and "stronger interfacial fields enhance alpha" are consequences of the construction rather than independent confirmation. Within the model it is internally consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** LDOS maps agree with the explanation, which follows from the model's assumed Rashba construction.

### E-04: Simulated alpha follows the measured response, suggesting its central role

**Claim (verbatim).** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response, suggesting its central role in the electrostatic control of the anomalous Josephson phase." (Abstract)

**Internal evidence.** For device 1 the signs agree: alpha and dphi_0 both rise with V_BG (7.1 to 8.5 meV nm; 0.5 pi to 2.15 pi) and both rise on decreasing V_PG (8.5 to 10.3 meV nm; 2.13 pi to 2.34 pi). Against that: (i) the simulated gate scales (V_BG -1.6 to 0 V, V_PG -1 to 0 V) have no stated mapping to the measured ones (-7 to 10 V; -5 to 5 V), which the paper says are "not intended to match"; (ii) the size of change differs (alpha by 1.45; dphi_0 by 4.1 for V_BG, 1.1 for V_PG, while the simulation gives comparable changes of about 1.2 for each gate step); (iii) in the same simulations h_ex falls with V_BG (97 to 79 ueV, opposite to the measured trend; SM p. 5) and Delta is non-monotonic (190, 140, 170 ueV), so alpha is the one parameter that happens to correlate, chosen because "we focus on alpha"; (iv) device 2's V_PG trend has the opposite sign and no calculation covers it (C-08); (v) the toy model (Fig. 7(c)) gives |phi_0| about 3e-3 pi at alpha = 10 meV nm, W = 100 nm (curve read at 600 dpi: 3.2e-3 pi; 4e-3 read earlier), so a phase excursion of about 2|phi_0| = 0.02 rad against the measured 2.15 pi = 6.8 rad, a factor of about 300 too small; its relative change between alpha = 7.1 and 10.3 (about 3, my reading to +-30%) is of the same order as the measured factor of 4. (vi) The model needs an exchange-field component along the spin-orbit axis (y), whereas the applied axial field is perpendicular to it; [14] (C-002, full text) finds only 0 and pi states for a field perpendicular to the spin-orbit axis; the paper attributes the needed component to local noncollinearity (E-06) without estimating it or its gate dependence.

**Literature.** [19] (C-008, abstract) shows gate-tuned SOC controlling phi_0 in a 2D nonmagnetic hybrid; [14] gives the mechanism and its field-direction condition; neither tests it in EuS wires.

**Alternatives.** Gate-dependent transparency, channel number and density in the junction itself (the simulation is of the Al-covered leads), exchange coupling into the junction, CPR harmonic content and I_SW changes (C-01), and the transverse structure effects of C-05. No independent measure of alpha is given.

**Standard practice.** A causal attribution needs an independent measurement of the candidate parameter, a quantitative calculation with device parameters, and replication in a second device (P-8, P-13, P-31, P-32); here only sign agreement in one device.

**Strongest reading.** In device 1, the simulated trend of the LDOS-weighted effective Rashba coupling has the same sign as the measured gate dependence of dphi_0 for both gates; this is compatible with a role for spin-orbit coupling and does not show it is central, the absolute size is not reproduced, and the second device is not covered.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, 7(c); SM Fig. S5; SM p. 5; End Matter C; C-002; C-008
- **Would settle it:** A device-2 simulation predicting both gate signs, and an independent gate-dependent measurement of spin-orbit strength on the same wire.
- **Summary:** Signs of simulated alpha and measured dphi_0 agree in device 1 only; scales, magnitude and h_ex trend disagree, device 2 is uncovered, and alpha is not measured.

### E-05: Toy model: |phi_0| grows with alpha and width

**Check.** Fig. 7(c): for each W the curve rises monotonically with alpha from 5 to 25 meV nm and the curves are ordered by W (for W = 100 nm about 4e-4 at 5, 3e-3 at 10, 0.12 at 25, in units of pi; for W = 20 nm about 1e-4 to 2e-4). The width trend is conflated with the number of occupied subbands in the leads: the second subband lies below mu_S only for W = 80 and 100 nm (SM p. 5), so the larger widths gain an extra lead mode; the paper itself notes the mismatch effect (E-07). One Zeeman vector (0.1, 0.1, 0) meV and one mu_N are used. Within these parameters the statement is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 7(c) shows monotonic growth with alpha and W for one parameter set; the width effect is mixed with lead-mode count.

### E-06: The model needs a y exchange component, possibly from noncollinearity

**Claim (verbatim).** "In this model, a finite exchange-field component along y, parallel to the effective Rashba field associated with longitudinal motion, is required to generate an anomalous phase shift. Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]." (End Matter C, p. 7)

**Check.** The requirement agrees with [14] (C-002, full text: phi_0 needs a field component along the spin-orbit axis; field perpendicular to it gives no phi_0). That a transverse component could exist is supported in part by [44] (C-004: polarity governed by a fixed off-axis component, which the authors there attribute to a noncollinear texture) and [43] (C-007: reconfigurable, position-dependent texture, in full-shell wires). "Could arise" is not a quantitative claim. Its consequence is important: the interferometric data come from an axial field, so the model's mechanism rests on an unmeasured, unquantified transverse component.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The model requirement matches [14] and the noncollinear possibility has partial support in [43, 44]; the component's size is unknown.

### E-07: Sensitivity to the leads' electronic structure

**Check.** Text values: phi_0 = -0.12 pi at mu_S = 10 meV, mu_N = 2 meV; -0.02 pi at mu_S = mu_N, so the lead mismatch changes phi_0 by a factor of 6 in this model; Fig. 7(b) shows the -0.12 pi minimum. The conclusion "sensitive to the electronic structure of the superconducting leads" is what the calculation shows for this one pair of parameters; the extra transverse mode in the leads is the stated cause.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Setting mu_S = mu_N reduces phi_0 sixfold in the model, as stated, for one parameter set.

### E-08: SOC plus an exchange component along the spin-orbit axis gives phi_0 [14]

**Check.** [14] (C-002, full text) reports that anomalous Josephson current appears "when an applied magnetic field has a parallel component to the spin quantization axis" and, in the multi-channel model, with spin-dependent channel mixing. The paper's wording about mixed subbands and spin-dependent Fermi velocity matches this. Conditions of [14] (short junction, Rashba model) apply approximately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [14], read in full text, gives the stated mechanism and its field-direction condition.

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-04
- Registry changes made in this phase: none
