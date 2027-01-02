# Group A: samples, method and baseline spectrum

### A-01: ambient transition from susceptibility

**Check.** Fig. S1 shows a single dχ/dT peak near 138 K in two samples, matching the stated 139 K. Which sample was used for NQR is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The susceptibility anomaly near 139 K is shown for two samples.

### A-02: pressure and pressure gauge

**Claim (verbatim).** "Hydrostatic pressure up to ∼ 2.3 GPa was applied using a piston-cylinder pressure cell … and the pressure was determined by monitoring the in-situ 63 Cu NQR frequency of Cu2 O" (Sec. II)

**Internal evidence.** No Cu2O frequency, no temperature at which pressure was read and no uncertainty are given. Fig. 4 plots the "this work" 2.3 GPa points at about 2.0 ± 0.2 GPa on its own axis.

**Literature.** Cu2O NQR is an established gauge [C-016].

**Alternatives.** Clamp cells usually lose pressure on cooling (general experience, not checked here); the paper does not say what pressure holds at 116 to 150 K.

**Standard practice.** State the pressure at the temperature of the data with its uncertainty (P-4, P-22).

**Strongest reading.** A pressure of roughly 2 GPa was applied and gauged in situ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 4; C-016
- **Would settle it:** the Cu2O frequency versus temperature, and the pressure at 120 to 150 K with its uncertainty.
- **Summary:** Gauge method is standard, but value lacks uncertainty and temperature and Fig. 4 plots about 2.0 GPa.

### A-03: layer description

**Claim (verbatim).** "La(1) – the one sits within the NiO6 double layers, and La(2) – the one resides in the La-O fluorite-type layers outside the NiO6 bilayers." (Sec. III A)

**Internal evidence.** The paper's introduction and Fig. 1(a) show La4Ni3O10 as a trilayer (n = 3) compound, so "double layers" and "bilayers" are wrong words here.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. I, "the trilayer La4Ni3O10 (n = 3)"; Fig. 1(a)
- **Would settle it:** replace "double layers/bilayers" by "trilayers".
- **Summary:** The compound is trilayer, not bilayer.

### A-04: stretched recovery law

**Check.** Solving the magnetic-relaxation rate equations for I = 7/2 NQR at η = 0 gives weights 3/14, 50/77 and 3/22 on rates 3, 10 and 21 for the ±5/2↔±7/2 line, identical to Eq. (1). η ≈ 0.09 is neglected, which is customary [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (1) weights agree with an independent rate-equation calculation.

### A-05: frequencies at 180 K

**Check.** A least-squares-free consistency test (exact diagonalization with νQ = 5.18 MHz, η = 0.096) reproduces f2 and f3 and predicts f1 = 5.35 MHz against 5.32 measured. νQ agrees with 5.2 MHz [C-015] and 5.27 MHz [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three frequencies are mutually consistent and match prior reports.

### A-06: no other phases

**Claim (verbatim).** "No additional peaks arising from other Lan+1 Nin O3n+1 phases can be identified" (Sec. III A)

**Internal evidence.** Fig. 1(b) covers only about 5.0 to 5.7, 10 to 11 and 15 to 16 MHz. The La3Ni2O7 La(2) site has νQ ≈ 5.6 MHz, η ≈ 0.05 [C-015], which puts its second and third lines near 11.1 and 16.7 MHz, outside the plotted windows.

**Alternatives.** A La3Ni2O7 intergrowth could be present and unseen except near its first line.

**Strongest reading.** No extra peaks appear inside the windows shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-015
- **Would settle it:** a sweep through the La3Ni2O7 and La2NiO4 line positions.
- **Summary:** The plotted frequency windows exclude where the main neighbouring phase's strong lines would be.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
