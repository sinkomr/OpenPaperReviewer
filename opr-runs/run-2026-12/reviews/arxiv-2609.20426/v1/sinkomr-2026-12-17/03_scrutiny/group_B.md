# Group B: Room-temperature transport of the main device

### B-01: Ohmic contacts

**Claim (verbatim).** "The Ohmic nature of the source and drain contact is evident from the linear behaviour of the traces." (p. 5)

**Internal evidence.** Fig. 2a-b show linear I-V traces at 300 K for |VSD| up to 0.5 V. The same contacts give strongly non-linear I-V below about 60 K (Fig. 3a), which the paper attributes to Schottky behaviour (D-02). Linear two-terminal I-V at room temperature does not distinguish a small Schottky barrier, thermally activated at 300 K, from an Ohmic contact.

**Alternatives.** A small barrier, or contact resistance in series with the channel, gives the same linear trace; no transfer-length or four-probe data are given (P-25).

**Strongest reading.** At 300 K and |VSD| up to 0.5 V the device I-V is linear; contact resistance is not separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a-b, Fig. 3a
- **Would settle it:** transfer-length or four-probe data, and the temperature dependence of the contact resistance.
- **Summary:** Linear at 300 K, but the same contacts are Schottky-like when cold, so "Ohmic" is not established.

### B-02: n-type behaviour

**Check.** Fig. 2a and its inset show the current rising with VBG from -30 V to +30 V, and Fig. 2c shows turn-on at positive lateral-gate voltage; n-type conduction in exfoliated MoS2 is the usual finding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Current increases with positive gate voltage in Figs. 2a and 2c.

### B-03: Back-gate modulation compared with SiO2

**Claim (verbatim).** "Even though the back-gate is located ~500 μm below the sample, we find a significant modulation of the source-drain current, compared to that we observe on a conventional 300 nm SiO2 on highly doped silicon backgated samples" (p. 5)

**Internal evidence.** The STO back gate (Fig. 2a) changes the current at VSD = 0.5 V from about 0.55 µA (-30 V) to 1.4 µA (+30 V), a factor of 2.5 (reading ±0.05 µA). The SiO2 device (SI-2c) goes from about zero (-30 V) to 3.7 µA (+30 V) at 0.5 V, and SI-2d shows 0.1 to about 45 nA at VSD = 10 mV over -20 to +20 V, a range of more than two decades. The SiO2 back gate therefore modulates the current more than the STO back gate. A capacitance estimate agrees: 8.85e-12 x 306 / 500e-6 m = 5.4e-6 F/m2 (0.54 nF/cm2) for 500 µm of STO at 300 K, against 8.85e-12 x 3.9 / 300e-9 m = 1.15e-4 F/m2 (11.5 nF/cm2) for 300 nm of SiO2, a factor of 21 in favour of SiO2.

**Alternatives.** The two devices are different flakes of unstated thickness, so the comparison is not like for like; the capacitance estimate does not depend on that.

**Strongest reading.** The 500 µm STO back gate modulates the current by a factor of about 2.5 over ±30 V; it does not match a 300 nm SiO2 back gate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, SI-2c, SI-2d
- **Would settle it:** back-gate transfer curves of two flakes of the same thickness, one on STO and one on SiO2.
- **Summary:** The paper's own SI-2 shows the SiO2 back gate modulating the current more than the STO back gate, as the capacitances predict.

### B-04: Lateral gate against back gate

**Check.** Fig. 2b: lateral gates from -1.5 V to +1.5 V raise the current at 0.5 V from about 0.3 to 1.8 µA, a change of about 1.5 µA (reading ±0.1 µA), near the stated "~2 µA". Fig. 2a: the back gate gives a change of about 0.85 µA over the whole 60 V swing (0.7 µA at 0 V, 1.45 µA at +30 V, convex, slope about 0.04 µA/V near +30 V), so a further 1.5 µA from the 0 V value needs about 45 V, an extrapolation of about 15 V past the measured range and consistent with "in excess of 40 V". Consistent with the capacitance ratio (lateral gate 26-77 nF/cm2, STO back gate 0.54 nF/cm2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 2a-b agree with the statement within the reading uncertainty, with a 10 V extrapolation for the back gate.

### B-05: Side gates dominate

**Check.** In the Fig. 2b inset the contact-gate voltages from 1.5 to 3.5 V (at side-gate voltage 2.5 V) leave the I-V traces nearly unchanged, while the side gates change the current by a factor of several. This supports the statement at room temperature; at low temperatures, when the contacts are Schottky-like, no contact-gate data are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The contact-gate insensitivity in the Fig. 2b inset supports the side-gate dominance at 300 K.

### B-06: Subthreshold swing of 641 mV/dec at room temperature

**Check.** The slope in Fig. 2c (blue) over about 1.2 decades of current (about 0.15 to 3 nA) between about -4.3 and -3.5 V gives 600-650 mV/dec in my reading, in line with 641. No uncertainty or fit window is stated and the usable current range is only about 2.7 decades above the floor, but the value is an ordinary extraction. By the paper's own definition, SS/(ln10 kT/q) = 641/59.5 = 10.8 at 300 K; the quantity is large, so its comparison with other devices is the matter of B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 640 mV/dec is what Fig. 2c shows in its steepest part.

### B-07: "Superior to MoS2 FETs [44-46]"

**Claim (verbatim).** "is superior to MoS2 FETs44–46 reported in the literature" (p. 7)

**Internal evidence.** Asserted: no SS values of the cited devices are given. The paper's own SiO2 device has 4.255 V/dec (SI-2d), so 641 mV/dec is better than that.

**Literature.** The abstracts of [44] and [45] (C-002, C-010) give no SS; [46] is a photodetector paper whose record only was reached (C-012). Opened sources show that back-gated MoS2 on SiO2 typically has SS above 1 V/dec (C-001), while MoS2 FETs with high-k or ferroelectric gates reach 66 and 11.7 mV/dec (C-004, C-003); the paper cites the latter two itself.

**Alternatives.** SS depends on the gate capacitance. The paper's Cg (about 26-77 nF/cm2, p. 7 formula and Fig. 3c) corresponds to a 45-135 nm SiO2 gate oxide, so a lower SS than for 300 nm is expected from capacitance alone.

**Strongest reading.** 641 mV/dec is lower than typical SiO2 back-gated MoS2 devices, which is consistent with a larger gate capacitance; it is not better than the best MoS2 FETs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI-2d, p. 7; C-001, C-003, C-004
- **Would settle it:** SS values of the three cited works compared at equal gate capacitance.
- **Summary:** Lower than SiO2 back-gated devices, as a larger capacitance predicts, but not superior to MoS2 FETs in general.

### B-08: Threshold voltage of -3.39 V

**Claim (verbatim).** "We also extract a threshold voltage Vth ~ −3.39 V using the extrapolation in the linear regime (ELR) method" (p. 7)

**Internal evidence.** The linear trace of Fig. 2c is not straight: a line through its upper part (about -2.3 V to +2 V, slope about 7.7 nA/V) meets zero current near -4.2 V (±0.3 V), 0.8 V from the stated value. The fit window is not stated, and ELR values depend on it. Fig. 3d shows the same point at -3.4 V (300 K), consistent with the text.

**Strongest reading.** Vth is between about -3.4 and -4.2 V depending on the fit window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3d
- **Would settle it:** the fit window and the fit shown on the curve.
- **Summary:** The ELR value depends on the unstated fit window; the plotted trace extrapolates nearer -4.2 V.

### B-09: Room-temperature mobility of about 50 cm2/Vs

**Claim (verbatim).** "From the data shown in Fig. 2 (c) we obtain a room temperature mobility ~ 50 cm2/Vs for the device" (p. 7)

**Internal evidence.** I reproduced the number: the maximum slope of Fig. 2c is about 7.7 nA/V at VSD = 10 mV; with L = 25.5 µm, W = 15.36 µm, mu = (L/W) (dI/dVG) / (Cg_areal VSD) gives 50 cm2/Vs for Cg = 0.1 pF (the calculated 300 K value in Fig. 3c, divided by L x W = 3.9e-10 m2), and 17 cm2/Vs for the 0.3 pF of the paper's own simulation at 300 K. The conversion from capacitance per unit length to Cg is not described (B-11), no uncertainty is quoted, and the measurement is two-terminal.

**Literature.** Mobility from two-terminal data with gate-dependent contact resistance can be wrong by a factor above 2 (C-009); mobility from an assumed gate capacitance can be overestimated (C-008).

**Alternatives.** Contact resistance and an uncertain Cg both change the value.

**Strongest reading.** Between about 15 and 50 cm2/Vs, depending on which of the paper's capacitance values is used, before contact effects.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3c, p. 7; C-008, C-009
- **Would settle it:** the Cg used, its uncertainty, and four-probe or transfer-length data.
- **Summary:** The 50 cm2/Vs follows from the calculated Cg, but the paper's simulated Cg gives about 17.

### B-10: Mobility "by far enhanced" compared with SiO2

**Claim (verbatim).** "which is by far enhanced compared to previous reports on SiO253–55" (p. 7)

**Internal evidence.** No values from refs 53-55 are given. The flake is a 42 nm multilayer.

**Literature.** For multilayer MoS2 (15-90 nm) on SiO2, "the mobility is 30-60 cm2/Vs" (C-001, full text), and the introduction of that work and of C-008 states that early back-gated devices on SiO2 gave 1-50 cm2/Vs; [44], cited in the paper, reports "tens of cm2/Vs" (C-002). Ref 54 (abstract, C-016) concerns bilayer devices and states no mobility; ref 55 is titled as a single-layer study (C-018) and ref 53 is the 2005 two-dimensional-crystals paper (C-019), both reached by record only, so the mobilities the paper compares with were not read.

**Alternatives.** The authors may reply that refs 53-55 report much lower mobility on SiO2. If so, they compare a 42 nm multilayer flake with thinner flakes; the value falls inside the range reported for multilayer MoS2 on SiO2 (C-001), and by the paper's own simulated capacitance it would be lower (B-09). Whether refs 53-55 report lower values was not checked, which is why confidence is Medium.

**Strongest reading.** 50 cm2/Vs is typical of multilayer MoS2 on SiO2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 7, Fig. 1c; C-001, C-002
- **Would settle it:** mobility on SiO2 for flakes of the same thickness measured in the same way.
- **Summary:** The opened literature gives 30-60 cm2/Vs for multilayer MoS2 on SiO2, so 50 is not "by far enhanced".

### B-11: Capacitance model

**Claim (verbatim).** "The Cg is modelled and calculated using coplanar parallel strips for which the capacitance per unit length" (p. 7)

**Internal evidence.** The formula printed is C' = eps0 eps_r K(k')/K(k). The argument k is not defined, the permittivity is that of the substrate alone, and the step from a capacitance per unit length (F/m) to the capacitance used in the mobility formula and plotted in pF (Fig. 3c) is not given. The calculated and simulated curves in Fig. 3c differ by a factor of 2-3 at 300 K (about 0.1 and 0.3 pF) and 1.3 at 10 K (8.4 and 11 pF). Both scale with the Barrett permittivity of SI-3.

**Strongest reading.** The gate-channel capacitance scales with the substrate permittivity and is known within a factor of 2-3 at room temperature; the geometric parameters are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3c
- **Would settle it:** the definition of k and the geometry, and a measured capacitance.
- **Summary:** The model gives the right scaling with permittivity, but its geometry is not defined and it differs from the simulation by 2-3 times at 300 K.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-09, B-11
- Registry changes made in this phase: none
