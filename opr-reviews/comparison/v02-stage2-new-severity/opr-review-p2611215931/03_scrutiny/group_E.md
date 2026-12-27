# Group E: Gate dependence of the phase response (Fig. 3, Fig. S2)

### E-01: delta phi_0 falls from about 2 pi at V_BG = 10 V to <~ pi/2 at -7 V

**Claim (verbatim).** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V [Fig. 3(a)]." (p. 2)

**Internal evidence.** Fig. 3a (reading +-0.05 pi, error bars +-0.03-0.05 pi): delta phi_0 = 2.14 pi at 10 V, 2.04 pi at 5 V, 1.57 pi at 0 V, 1.13 pi at -2.5 V, 0.70 pi at -5 V, 0.52 pi at -7.5 V; the sequence is smooth and monotone, and the two ends match the text to within the reading error (2.14 vs "about 2"; 0.52 vs "less than about 0.5"). Insets show maps with a clear change in the stripe slope. The same quantity at the same nominal gate voltages (V_BG = 10 V, V_PG = 5 V) reads 2.46 pi (red sweep) and 2.64 pi (blue sweep) in Fig. 2c (marker positions re-measured in Phase 7), 0.3-0.5 pi above Fig. 3a, an unreported difference larger than the error bars; a cross-talk angle error of about 0.05-0.08 degree would account for it, which shows that the absolute scale is uncertain by about 0.5 pi (C-04). A constant error does not change the difference between gate settings, so the 1.6 pi fall between 10 V and -7 V is robust to it. The I_SW scale of the maps changes from 10-40 nA to 2-6 nA, so the target junction itself changes by a factor 4-7 over this range; the compensation of I_R/I_T by the target-junction gate is stated, but the values used are not. The global back gate also acts on the reference junction, whose response is not measured.

**Literature.** Gate control of phi_0 in InAs/Al junctions was reported by [19] (C-013, abstract and introduction only: phi_0 tuned by gate through the spin-orbit coupling), consistent in kind; [21] (C-004) also reports gate-controlled phi_0 and notes that both the Rashba coefficient and the electron density change phi_0.

**Alternatives.** Change of the target junction's transparency and current-phase relation with gate (supercurrent falls by a factor 4-7); change of the reference junction under the global back gate; change of the exchange proximity (the calculation gives h_ex falling with V_BG, the opposite sign). None is excluded by an independent measurement.

**Standard practice.** Gate dependence of both arms, normal-state conductance at each gate setting, and error bars carried through the field-axis correction (P-4, P-19, P-24).

**Strongest reading.** The extracted excursion between +-40 mT states falls monotonically, by about 1.6 pi (a factor of about 4), when V_BG goes from 10 V to -7 V; its absolute value at 10 V is 2.1-2.6 pi depending on the data set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a; paper: Fig. 2c; C-004; C-013
- **Would settle it:** repeated measurements of delta phi_0 at fixed gate settings in separate sweeps, with the field-axis angle determined and its uncertainty propagated, plus the reference junction's critical current at each gate setting.
- **Summary:** The fall of delta phi_0 with back gate is clear within one data set, but the absolute value differs by 0.3-0.5 pi from Fig. 2c at the same nominal settings.

### E-02: Weaker but systematic enhancement with plunger gate

**Claim (verbatim).** "we observe a weaker but systematic enhancement of the phase excursion [Fig. 3(b)]" (p. 3)

**Internal evidence.** Fig. 3b (axis 2 pi to 2.4 pi): 2.34, 2.30, 2.24, 2.14, 2.13 pi at V_PG = -5, -2.5, 0, 2.5, 5 V, error bars +-0.03-0.05 pi, monotone, a total change of 0.21 +- 0.05 pi over 10 V (about 10%). The point at V_PG = 5 V, V_BG = 10 V is the same setting as Fig. 3a's last point (2.14 pi vs 2.13 pi, consistent) and as Fig. 2c (2.46-2.64 pi, not consistent, see E-01): the difference between data sets at the same gate settings (0.3-0.5 pi) is 1.5 to 2.5 times the total plunger-gate effect. The 2.14 and 2.13 pi values are drawn as one highlighted point shared by Fig. 3a and 3b, so they are not an independent repeat. Device 2 shows the opposite sign (Fig. S2c, two points). Five points, one sweep, no repetition.

**Literature.** None cited.

**Alternatives.** Slow drift, cooldown-to-cooldown differences and compensation of the target-junction gate (settings not given) could each produce a 0.2 pi trend.

**Standard practice.** Repeated gate sweeps, in both directions, to show the trend exceeds the run-to-run variation (P-18, P-19, P-20).

**Strongest reading.** Within one data set, delta phi_0 rises by about 0.2 pi as V_PG falls from 5 to -5 V; whether this exceeds the run-to-run variation is not shown.

**Severity (re-rated in Phase 7).** First rated Major. Re-rated Minor on the rubric tests: the headline E-06 rests on the contrast between a strong back-gate and a weak plunger-gate response, and that contrast survives whether the plunger trend is 0.2 pi or zero (E-06 and E-07 are rated on their own findings); no headline conclusion needs the exact size of the plunger trend. The five-point monotone series with error bars in Fig. 3b (p. 3) answers the objection that the trend is noise within that run; the between-run scatter remains a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3b; paper: Fig. 2c; paper: Fig. S2c
- **Would settle it:** repeat the V_PG sweep in several runs, in both directions, and compare the run-to-run scatter with the 0.2 pi trend.
- **Summary:** A monotone 0.2 pi trend in one run; between-run variation, which the 0.3-0.5 pi gap to Fig. 2c suggests may be comparable, is not shown.

### E-03: Device 2 shows the same back-gate response

**Check.** Fig. S2b has two points only (about 0.91 pi at -7 V, 1.13 pi at 10 V; reading +-0.03 pi), with error bars no larger than the symbols, connected by a dashed guide line. The change of 0.22 pi in device 2 is about one eighth of the 1.6 pi change in device 1, and the absolute excursion (about 1.1 pi at 10 V) is half that of device 1. The sign agrees; no statement of magnitude is made, but "consistent with" a fourfold fall is not what two points differing by 20% show. Alternatives such as drift are not excluded for two points. Device 2's V_PG panel was taken at V_BG = 5 V, not 10 V.

**Severity (re-rated in Phase 7).** First rated Major. Re-rated Minor: the sign agreement in device 2 supports rather than undermines the back-gate claim E-01, whose evidence is the eight-point curve of device 1 with error bars (Fig. 3a, p. 3); the weak two-point replication is a caveat on generality that H-02 already carries in its own finding, and no headline claim lists E-03 as a dependency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2b; paper: Fig. 3a
- **Would settle it:** a full back-gate sweep with error bars for device 2, as for device 1.
- **Summary:** The sign agrees, but the effect is one eighth the size and rests on two points with only small error bars.

### E-04: Both devices show electrostatic control, though plunger responses differ

**Check.** Rests on Fig. S2b,c (two points per panel, error bars at most a few hundredths of pi, a small bar visible at -5 V in S2c) and Fig. 3 (device 1). For device 2 the changes are about 0.22 pi (back gate, 0.91 to 1.13 pi) and 0.26 pi (plunger gate, 0.73 pi at -5 V to 0.99 pi at 5 V), in the stated directions, which is modest; the plunger trend is opposite to device 1. The sentence admits the difference.

**Severity (re-rated in Phase 7).** First rated Major. Re-rated Minor: the sentence is a modest, hedged statement about a supporting device and itself admits the difference in plunger response; the consequence of that difference for the headline model claims (the opposite plunger sign in device 2 is not simulated) is carried by E-05 and G-05, which stay Major, and gating of the main device rests on Fig. 3 (p. 3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. S2b,c; paper: Fig. 3
- **Would settle it:** full gate sweeps with error bars on device 2 and a third device.
- **Summary:** Device 2 shows small two-point changes in the stated directions; reproducibility of gate control is weakly shown.

### E-05: Plunger-gate difference explained by shell orientation

**Claim (verbatim).** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the … facets relative to the gates" (SM p. 10)

**Internal evidence.** The argument is qualitative: for the orientation inferred from micrographs (Fig. S1b, Fig. S2a inset), a decreasing V_PG "is expected to favor the lower-right EuS-covered region over the upper Al-covered facets", so the state distribution changes differently. No calculation for device 2 is shown, although the method of Fig. 4 is available and the paper uses the orientation for device 1. The orientation itself is inferred from a micrograph of the wire tip and shell profile at the 100 nm scale. With two trends of opposite sign and a free choice of orientation, a qualitative argument can accommodate either sign.

**Literature.** [37] (C-007, full text read) shows that gates move the wavefunction across the wire section and tune both proximity effects, which supports the possibility, not this inference.

**Alternatives.** Different junction transparency, different doping or charge disorder (the paper itself says these limit the correspondence of gate voltages), drift.

**Standard practice.** The simulation for the second orientation, with the sign of the predicted alpha trend stated in advance (P-30, P-32).

**Strongest reading.** A shell-orientation dependence of the plunger-gate response is possible in principle; it is not shown to account for the observed opposite sign.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1b; paper: Fig. S2a inset; C-007
- **Would settle it:** run the Fig. 4 calculation for device 2's orientation and compare the sign of the alpha trend with Fig. S2c.
- **Summary:** An orientation argument with no calculation can accommodate both signs of the plunger-gate trend.

### E-06: Gating reveals sensitivity to the transverse electronic structure

**Claim (verbatim).** "revealing its sensitivity to the transverse electronic structure of the nanowire" (Abstract; Conclusion)

**Internal evidence.** The evidence for "transverse electronic structure" is the contrast in the gate response between the back gate (strong) and the plunger gate (weak, and of opposite sign in device 2), the calculated alpha in Fig. 4 and the model of Fig. 7. No measurement distinguishes redistribution of states across the cross section from changes in density, subband occupation, transparency or the location where the gate acts (the plunger gates act mainly on the leads, the back gate on junction and leads: p. 2). Carrier density and transparency are not measured at each point.

**Literature.** [21] (C-004) states that both the Rashba coefficient and the electron density critically affect phi_0, so the gate response alone does not isolate the spatial redistribution. [37] (C-007) supports the premise that gates move states across the wire section.

**Alternatives.** Density and subband-number changes; gate location (junction versus leads); transparency and higher-harmonic content changing with gate ([25], [26] are cited for this very effect in the Introduction).

**Standard practice.** A gate-dependent characterisation that separates density from the spatial distribution (for example conductance quantisation, magnetoconductance or devices of different width) (P-7, P-30).

**Strongest reading.** The extracted excursion depends strongly on the back gate and weakly on the plunger gate in device 1, and differently in device 2; this is compatible with a dependence on the electronic structure of the wire, but does not isolate its transverse part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3; paper: Fig. S2; C-004; C-007
- **Would settle it:** gate-dependent phase measurements accompanied by independent measures of density and transparency, or wires with different shell geometry.
- **Summary:** Strong gate dependence is shown; that it reflects the transverse electronic structure rather than density or gate location is not.

### E-07: Depends on spatial distribution, not only on carrier density

**Check.** The inference is drawn from the contrast between back-gate and plunger-gate tuning (Fig. 3). The two gates also differ in where they act: the plunger gates "predominantly tunes the target-wire leads" (p. 3) while the back gate acts on the junction and the leads, and the target junction gate is adjusted differently in the two sweeps. The contrast therefore does not require a change in the spatial distribution of states. Carrier density is not measured. [21] (C-004) lists both density and alpha as drivers of phi_0. The inference is hedged ("suggest") and the Fig. 4 simulation shows what a redistribution would do, which is a possible, not a demonstrated, mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a,b; paper: p. 3; C-004
- **Would settle it:** the same comparison with a gate that acts on the junction from the side, or independent density measurements at each gate setting.
- **Summary:** The two gates differ in where they act, so the contrast does not by itself point to redistribution across the cross section.

## Group E summary

- Verdicts: 0 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-06 (G, H)
- Registry changes made in this phase: none
