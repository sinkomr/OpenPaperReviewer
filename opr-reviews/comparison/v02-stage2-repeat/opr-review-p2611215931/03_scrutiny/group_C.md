# Group C: Electrostatic control of the phase

### C-01: Gate compensation keeps the asymmetry constant

**Check.** Asserted on p. 2; the compensating gate voltages and the ratio I_SW^R/I_SW^T are not given for any point of Fig. 3. The insets of Fig. 3(a) give a coarse check: the relative modulation depth is similar at V_BG = -7 V (about 2-6 nA) and 10 V (about 10-40 nA), consistent with a roughly constant ratio, but the total current changes by about a factor 7 across the range, so the junctions are not in the same regime. For V_BG below about -7 V the paper states that compensation fails. The phase fit would shift with ratio and with harmonic content (P-24); a table of the ratios would close this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 3(a) insets
- **Would settle it:** The ratio I_SW^R/I_SW^T and the compensation voltage at each point of Fig. 3.
- **Summary:** Insets suggest similar modulation depth; ratios and voltages are not reported.

### C-02: delta-phi_0 from about 2 pi at 10 V to at most about pi/2 at -7 V

**Internal evidence.** Fig. 3(a), read +-0.05 pi: 0.52 pi at about -7.5 V, 0.70 pi at -5 V, 1.13 pi at -2.5 V, 1.58 pi at 0 V, 1.82 pi at 2.5 V, about 2.05 pi at 5 V, 2.08 pi at 7.5 V, about 2.1 pi at 10 V; the lowest point is at about -7.5 V (the text says -7 V) and 0.52 pi is at the limit of "<~ pi/2" within the reading. Error bars about +-0.05 pi (phase-fit and threshold only). At the same setting Fig. 2(c) gives about 2.4 pi (red branch) to 2.6 pi (blue), 0.3-0.5 pi above Fig. 3(a), more than the reading uncertainty; the sweep direction is said to be the same, so the systematic difference (cross-talk correction, threshold, fit) is larger than the error bars shown (P-14). The size of the change, a factor 4, is far beyond that difference. **Alternatives.** Changes of I_SW and CPR shape across the range (C-01) and a gate-independent offset of up to about 0.5 pi (B-06). **Strongest reading.** delta-phi_0 falls from about 2.1 pi at 10 V to about 0.5 pi at -7.5 V; the quoted values agree with Fig. 3(a) within the reading uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. 2(c)
- **Summary:** Fig. 3(a) matches the quoted values; Fig. 2(c) gives a larger delta-phi_0 at the same setting.

### C-03: Weaker but systematic enhancement with decreasing V_PG

**Internal evidence.** Fig. 3(b), axis 2 pi to 2.4 pi: about 2.1 pi (V_PG = 5 V), 2.15 pi (2.5 V), 2.24 pi (0 V), 2.31 pi (-2.5 V), 2.34 pi (-5 V), error bars about +-0.03 to 0.06 pi. The five points rise monotonically; the total rise, about 0.2 pi (about 10 percent), is several times the error bars, so "weaker" and "systematic" are both fair. In device 2 the V_PG trend is opposite (C-06). **Strongest reading.** In device 1, delta-phi_0 rises by about 0.2 pi as V_PG falls from 5 to -5 V at V_BG = 10 V; this is as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** Monotone rise of about 0.2 pi over five points, several times the error bars.

### C-04: Gating strongly modifies the magnitude of the phase response

**Internal evidence.** The back-gate effect is a factor of about 4 (0.5 pi to 2.1 pi) in device 1 (Fig. 3a); the plunger-gate effect is about 10 percent. In device 2 (SM Fig. S2) the corresponding changes are about 0.2 pi on about 1 pi (about 20 percent) with two points per gate. The gate dependence is the strongest evidence in the paper for a junction origin of the shift (B-06), since the magnet and any stray flux do not change with the gate. **Alternatives.** Gate-dependent transparency or harmonic content (C-01); the reference junction is also gated by the back gate (p. 1). **Standard practice.** One main device with a dense curve, a second with two points per gate (P-19). **Strongest reading.** In device 1 the back gate changes delta-phi_0 by about a factor of four and the plunger gate by about 10 percent; device 2 shows smaller changes of the same sign for the back gate. "Strongly" applies to the back gate in the main device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); SM Fig. S2(b,c)
- **Summary:** A factor-4 back-gate change in device 1 is shown; the second device and the plunger gate show far smaller effects.

### C-05: The gate dependence reveals sensitivity to the transverse electronic structure

**Internal evidence.** What is observed is a dependence on two gate voltages with different strength (Fig. 3). That this "reveals" a dependence on the transverse electronic structure rests on (a) the contrast between back and plunger gates in device 1, (b) the simulations (Fig. 4), and (c) the toy model (Fig. 7c: phi_0 increasing with width and alpha). No measurement probes the transverse structure. The plunger-gate trend reverses in device 2, so the contrast (a) is not a general property, and the account of the reversal (C-07) is untested. **Alternatives.** Carrier density and number of occupied modes, junction transparency and harmonic content [C-004], the reference junction's gating, hybridization with Al, and the exchange field at the junction (the simulated h_ex changes opposite to the data, SM Fig. S5). The paper's own wording ("not only on carrier density but also on the spatial distribution", p. 3) states the inference but no test separating it from those. **Strongest reading.** The phase excursion depends strongly on the back gate and weakly on the plunger gate in device 1, and differently in device 2, consistent with a dependence on how the gates reshape the electronic states; what property is responsible is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; SM Fig. S2, S5; C-004
- **Would settle it:** The target junction measured with the back gate varied at fixed junction transparency and CPR (for example by phase-sensitive harmonics), or a calculation for the actual device orientation that reproduces both devices' signs.
- **Summary:** Gate dependence is shown; that it reflects the transverse structure is inferred and untested.

### C-06: Both devices show electrostatic control

**Check.** SM Fig. S2(b,c) each show two data points (V_BG = -7 and 10 V at V_PG = 5 V; V_PG = -5 and 5 V at V_BG = 5 V) joined by a dashed guide, without error bars: delta-phi_0 about 0.90 pi to 1.13 pi and about 0.74 pi to 0.98 pi (read +-0.03 pi). Two points show a difference between two settings, not a dependence; the V_BG excursion (about 0.23 pi) is about a seventh of that in device 1 (1.6 pi). Fig. S2(c) is at V_BG = 5 V, not 10 V. The V_PG trend is opposite to device 1, which the text states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S2(b,c)
- **Would settle it:** A V_BG and V_PG sweep of device 2 with error bars at the same settings as device 1.
- **Summary:** Two points per gate without error bars show small changes of the stated sign.

### C-07: Opposite plunger-gate response explained by shell orientation

**Check.** The explanation is verbal: "decreasing V_BG is expected to redistribute electronic states toward the upper-left Al-covered region ... decreasing V_PG ... is expected to favor the lower-right EuS-covered region". The orientation is inferred from micrographs (Fig. S1). The authors' own simulation of Fig. 4 for the independently determined orientation of device 2 is not shown, although the same code produced Fig. 4 for device 1. As stated, the account can accommodate either sign of the response, so it is untestable as written; and it is offered after the observation. What would make it testable: the Fig. 4/S5 calculation for device 2's orientation with the same parameters, compared with Fig. S2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 10, Fig. S2(a) inset
- **Would settle it:** The electrostatic calculation for the shell orientation of device 2, for both gates.
- **Summary:** A verbal account of the opposite trend; no calculation for device 2.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04 (E, F)
- Registry changes made in this phase: none
