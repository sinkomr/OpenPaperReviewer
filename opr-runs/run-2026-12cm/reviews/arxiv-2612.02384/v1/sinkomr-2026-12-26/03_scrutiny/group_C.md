# Group C: Capacitance and interface states

### C-01: Small dispersion means low Dit

**Claim (verbatim).** "The small frequency dispersion observed indicates a low interface state density (D𝑖𝑖𝑖𝑖 ) achieved by employing the Al2O3/SiNx bilayer as the passivation layer." (p. 11)

**Internal evidence.** Device H: about 3.0e-13 F (10 kHz), 2.33e-13 (100 kHz), 0.93e-13 (1 MHz), 0.63e-13 (2 MHz). Calculation: 3.0/0.63 = 4.8. F and G behave alike. All curves are flat from -4 to +1 V. The 180 nm n- layer alone gives eps A/d = 8.9 x 8.854e-14 x 6.16e-6/1.8e-5 = 2.7e-13 F, and depleting it needs q N d^2/(2 eps) = 2.6 V of built-in plus reverse bias, so the low-frequency value is essentially a geometric capacitance and the flatness is expected. The fall with frequency is not.

**Literature.** The method paper the authors cite notes that series resistance makes measured capacitance fall with frequency and corrects for it using conductance [C-002].

**Alternatives.** Hypothesis: series resistance, leakage or stray capacitance causes the dispersion. V/J at 5 V is 16 ohm cm2, about 3 Mohm for this anode, which puts omega R C near 1 in the MHz range. A single series resistor does not fit all four frequencies, so the cause is open. A conductance measurement showing a negligible correction would rule it out.

**Standard practice.** No series-resistance correction, conductance or equivalent-circuit model is given (P-9).

**Strongest reading.** Capacitance is strongly frequency dependent; neither that nor its expected flatness shows a low Dit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9; C-002
- **Would settle it:** Measure conductance with capacitance, correct for series resistance, and use conductance-method Dit.
- **Summary:** Fig. S9 shows capacitance falling about five-fold from 10 kHz to 2 MHz, not a small dispersion.

### C-02: Dit = 1.74e11 from 10 kHz and 2 MHz

**Claim (verbatim).** "A low D𝑖𝑖𝑖𝑖 of 1.74 x 10¹¹ cm−2 · eV −1 was extracted at 0 V using low and high frequencies of 10 kHz and 2 MHz, respectively, as shown in Fig. 2(e)." (p. 11; Conclusion, p. 15)

**Internal evidence.** Calculation with A = 6.16e-6 cm2, td = 5 nm: Dit = [f(C_LF) - f(C_HF)]/(qA), f(C) = 1/(1/C - 1/Cd), Cd = 6.2e-12 F. 10 kHz (3.0e-13) and 2 MHz (0.63e-13): 2.6e11. 100 kHz (2.33e-13): 1.84e11. Point by point from the digitised curves, the 100 kHz result has mean 1.80e11, scatter 2.7%, correlation 0.88 with Fig. 2e; Fig. 2e has mean 1.81e11, scatter 2.5%; the 10 kHz result has 2.6e11, 13%, correlation -0.11 (figures/dit_rebuilt.png). td from 0.5 to 8 nm moves the values by under 10%. The Fig. 2 caption names 5 MHz; the 2 and 5 MHz curves of device H nearly coincide, so the match is with 100 kHz under either.

**Literature.** The cited method is for MOS capacitors with an oxide capacitance, and needs series-resistance effects handled [C-002].

**Alternatives.** C_LF - C_HF may be a series-resistance or parasitic effect with no interface-state content (C-01).

**Standard practice.** Flat capacitance is expected for a fully depleted n- layer, but then nothing shows that interface states respond to bias, and no series-resistance check is given (P-9).

**Strongest reading.** The authors' formula applied to their stated frequencies gives about 2.6e11, and that number is not shown to measure interface states. A low Dit is not established.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S9, Fig. 2e; C-002
- **Would settle it:** Release the C-V and G-V data, state which were used, and replace with series-resistance-corrected conductance analysis.
- **Summary:** The paper's 10 kHz data give about 2.6e11; Fig. 2e matches the 100 kHz curve instead. High-low analysis is not validated here.

### C-03: Method references

**Claim (verbatim).** "The D𝑖𝑖𝑖𝑖 of device H was calculated using the high-low frequency C-V method,39-41" (p. 11)

**Literature.** Ref 39 was read in full text and searched: no capacitance or Dit analysis [C-004]. Ref 40 states the formula [C-002]. Ref 41 was not opened.

**Strongest reading.** The method is documented by ref 40.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-004; C-002
- **Would settle it:** Drop or move ref 39.
- **Summary:** Ref 40 gives the method; ref 39 is an ion-cut membrane paper with no capacitance or Dit analysis.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
