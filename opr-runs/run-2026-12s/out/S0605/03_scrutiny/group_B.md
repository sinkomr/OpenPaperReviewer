# Scrutiny, group B: Field-driven transition and scaling

### B-01: Field drives superconductor to insulating state

**Check.** Extracted Fig. 2a: at 0.4 T and above, resistance rises on cooling below about 3 K (4.7 kOhm at 0.1 K for 0.4 T, 6.9 kOhm for 1 T). "Insulating" here is by the sign of dR/dT; the values stay of order h/4e^2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Fig. 2a shows dR/dT < 0 at low temperature for 0.4 T and above.

### B-02: Single temperature-independent crossing point

**Claim (verbatim).** "intersect at one single point, corresponding to a critical magnetic field Bc = 0.345 T and a critical resistance Rc = 3980 Ω that is insensitive to temperature changes" (Sec. II B, p5; Fig. 2b)

**Internal evidence.** Extracted from the vector drawing of Fig. 2b (positive field; negative field is its mirror): 0.3 K crosses 0.54, 0.8, 0.95 K at (0.364 T, 3.99 kOhm), (0.359, 3.94), (0.359, 3.94); 0.95-1.2 K cross near 0.38-0.40 T, 1.2-1.5 and 1.5-1.9 K near 0.39-0.41 T, 4.07-4.12 kOhm. At the quoted 0.345 T the 0.54, 0.8 and 0.95 K isotherms do coincide, but at 3.87 kOhm, not 3980 Ohm; the 0.3 K curve reads 3.81 and the seven isotherms span 3.81-4.03 kOhm. The four curves up to 0.95 K come closest together at 0.36 T, 3.95 kOhm. The figure's arrows sit near +/-0.37 T.

**Literature.** Temperature-dependent or multiple crossings are a known complication [C-006], and were reported in twisted trilayer graphene at one filling [C-002].

**Alternatives.** Parallel conduction, inhomogeneity or a second transition can move the crossing with temperature.

**Standard practice.** P-24: show the crossing on an expanded scale and state how Bc and Rc were obtained.

**Strongest reading.** Over 0.3-0.95 K the isotherms nearly cross at one point, about 0.36 T and 3.94 kOhm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-004
- **Would settle it:** An expanded view of the crossing region with fitted Bc(T), Rc(T) and uncertainties.
- **Summary:** No single plotted crossing is at both 0.345 T and 3980 Ohm; isotherms up to 0.95 K cross near 0.36 T and higher ones near 0.40 T.

### B-03: Universal critical resistivity 0.62 R_Q

**Claim (verbatim).** "with a universal critical resistivity of 𝑅𝑐 ≈ 0.62𝑅𝑄" (Abstract, p1; p9)

**Internal evidence.** 3980/6453 = 0.617. Crossing values extracted from Fig. 2b run about 3.87-4.12 kOhm (0.60-0.64 R_Q). Page 5: "its precise value is not expected to be strictly universal in the presence of parallel conduction channels and dissipation [40]", which contradicts "universal" in the abstract. Rc also equals the zero-field normal-state resistance at this filling (3.85-3.96 kOhm at 3-6 K, Fig. 1b) and the large-bias dV/dI (3.9 kOhm, Fig. 3).

**Literature.** Critical resistances in real materials vary widely [C-006]; twisted trilayer graphene elsewhere gave Rc far below h/4e^2 [C-002].

**Alternatives.** Rc set by the normal-state sheet resistance of this device.

**Standard practice.** Universality needs several devices, fillings and field orientations with uncertainties (P-20). The in-plane, doping-driven and second-device values are only in missing supplements.

**Strongest reading.** In one device at nu = 2.5 and D = -0.6 V/nm the approximate crossing lies at about 0.62 h/4e^2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; p4; C-006
- **Would settle it:** Rc with uncertainties in several devices and at fillings where the normal-state resistance differs.
- **Summary:** A crossing resistance near 0.62 h/4e^2 is shown for this device; universality is not, and page 5 itself says it need not be universal.

### B-04: Scaling exponent znu = 2.3

**Claim (verbatim).** "finite-temperature scaling of 𝑧𝜈𝐵 ≈ 2.3" (Abstract, p1; p5, Fig. 2c)

**Internal evidence.** Reviewer's collapse of the Fig. 2b isotherms (0.3, 0.54, 0.8, 0.95 K, Bc = 0.345 T, Rc = 3.98 kOhm; rms spread between interpolated curves in R/Rc): 0.036 at 4/3, 0.031 at 1.5, 0.0155 at 2.3, minimum 0.0126 at 2.9; within 1.5 times the minimum for 2.05-4.5. The 0.95-1.9 K isotherms alone prefer a value below 1 (Bc 0.39-0.40 T); they lie mostly outside the paper's stated 0.3-1.1 K window, where a low-temperature critical regime need not hold. From 0.3 to 1.1 K, T^(1/2.3) changes only by a factor 1.76. Fig. 2c cannot be reproduced exactly from Fig. 2b: at the smallest |B-Bc| on the lower branch Fig. 2c (0.30 K) reads y = 0.96-1.00 where Fig. 2b divided by 3.98 kOhm gives 0.94-0.95, and no single Bc and Rc removes a 1-2% rms offset across branches. Fig. 2c also uses temperatures (0.65, 0.75, 0.85, 0.90, 1.10 K) absent from Fig. 2b.

**Literature.** Strongly disordered films gave znu = 2.3 +/- 0.2 [C-003]; twisted trilayer graphene at another filling gave about 1.5 [C-002].

**Alternatives.** Temperature-dependent crossing, inhomogeneity or a narrow window can produce an effective exponent.

**Standard practice.** Fit procedure, fit window, uncertainty and a second method (slope at Bc against T) are normally given (P-24).

**Strongest reading.** The 0.3-1 K data collapse tolerably with an exponent of about 2 or more; classical percolation (4/3) fits clearly worse.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** dR/dB at Bc against T on a log-log plot over the full window, with fit uncertainty, and the isotherms that enter Fig. 2c.
- **Summary:** Data up to 0.95 K allow roughly 2 to 4.5; no uncertainty is given, the result depends on the window, and Fig. 2c differs from Fig. 2b by a few percent.

### B-05: Collapse as key evidence of a quantum phase transition

**Claim (verbatim).** "All the data are collapsed into two distinct branches, one for B > Bc and the other B < Bc, thereby capturing the key evidence of QPT" (Sec. II B, p5)

**Internal evidence.** Two branches are visible in Fig. 2c. The window is 0.3-1.1 K, a factor 3.7.

**Literature.** Scaling over a limited window is a necessary, not a sufficient, sign [C-004].

**Alternatives.** Classical or finite-temperature crossover with a near-crossing.

**Standard practice.** P-24.

**Strongest reading.** The data are compatible with a field-tuned critical point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-004
- **Would settle it:** Extension of the collapse to lower temperature, with the thermometry checked.
- **Summary:** The collapse is visible, but over less than a factor four in temperature it cannot by itself prove a quantum critical point.

### B-06: Exponent in line with 2D quantum percolation

**Claim (verbatim).** "finite-temperature scaling (FTS) gives a critical exponent 𝑧𝜈𝐵 = 2.3, in line with the 2D quantum percolation model" (Introduction, p3)

**Internal evidence.** 7/3 = 2.33. The reviewer's collapse also disfavours 4/3 (see B-04).

**Literature.** Steiner et al. quote znu = 7/3 for quantum percolation and 4/3 for classical [C-003]; [68] is that work.

**Alternatives.** Agreement of a number does not select a mechanism (B-07).

**Standard practice.** P-28.

**Strongest reading.** Numerical agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-003
- **Summary:** 2.3 agrees with the 7/3 quoted for quantum percolation, within the weak constraint of the data.

### B-07: Quantum-percolative collapse of pair transport

**Claim (verbatim).** "𝑧𝜈𝐵 ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network" (Sec. II B, p6; repeated p8, p9)

**Internal evidence.** No measurement sees links, puddles or their connectivity.

**Literature.** Other exponents and descriptions have been applied to twisted trilayer graphene [C-002].

**Alternatives.** Activated or Griffiths-type scaling, or a fermionic transition with a similar effective exponent.

**Standard practice.** P-8.

**Strongest reading.** The exponent is compatible with percolation-type criticality.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; p9; C-002
- **Would settle it:** Local imaging of the superconducting network, or observables whose scaling distinguishes percolation from other fixed points.
- **Summary:** An exponent with a wide, unstated uncertainty cannot establish a percolating pair network.

### B-08: Same exponents across contacts and a second device

**Claim (verbatim).** "We reproduce the SIT scaling behavior with the same critical exponents across different contact pairs in the same sample, as well as in a separate sample" (Sec. II B, p6)

**Internal evidence.** The main figures show one device.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** P-20.

**Strongest reading.** Unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p6
- **Would settle it:** Supplementary Note 3.
- **Summary:** All replication evidence is in unavailable Supplementary Note 3.

### B-09: Doping-driven SIT: znu = 1.5, same Rc

**Claim (verbatim).** "FTS of doping-driven SIT yields a critical exponent product 𝑧𝜈𝐵 = 1.5 and a critical resistivity of Rc ≈ 0.62 RQ" (Sec. II B, p6)

**Internal evidence.** Not shown in the main text.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** P-1.

**Strongest reading.** Unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p6
- **Would settle it:** Supplementary Note 4.
- **Summary:** Evidence is only in Supplementary Note 4.

### B-11: Compelling evidence of a bosonic SIT in both field directions

**Claim (verbatim).** "We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields" (Abstract, p1; p5, p9)

**Internal evidence.** Offered for bosons: Rc near h/4e^2 (B-03), near-zero Hall resistance (C-04), ln T (C-05), zero-bias peak (C-03), exponent (B-04). Each has a fermionic reading. At 3-6 K the 0-1 T curves merge (Fig. 2a), and the high-field resistance (6.9 kOhm) is only 1.8 times the normal-state value. No observable measures a pair gap on the insulating side. Markers usual for Bose insulators, such as a magnetoresistance peak followed by a fall at higher field, are not seen up to 4 T (Fig. 1f).

**Literature.** Sacépé et al. review why the critical resistance does not by itself decide [C-006]. Mahapatra et al. read the perpendicular-field high-field state in a twisted trilayer device as an Anderson insulator, not a Bose insulator [C-002].

**Alternatives.** Field breaks pairs and leaves a disordered 2D metal or weak insulator with localization and interaction corrections; heating shapes the dc-bias curves. Neither is excluded by measurement.

**Standard practice.** A bosonic identification normally rests on a signature of pairing in the insulator: spectroscopy, flux periodicity of 2e, activated behaviour with a pair scale, or a giant magnetoresistance peak (P-27).

**Strongest reading.** A magnetic field drives this device from superconducting to weakly insulating, with an approximate crossing near h/(6.4e^2).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a-c, 3a-b; C-002; C-006
- **Would settle it:** Spectroscopy (or noise giving charge 2e) on the insulating side showing a surviving pair gap above Bc.
- **Summary:** A field-driven loss of superconductivity into a weakly insulating state with approximate scaling is shown; that pairs survive on the insulating side is not.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-04, B-11
- Registry changes made in this phase: none
