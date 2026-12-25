# Group C: Temperature dependence and efficiency

### C-01: Second-order NLHE up to room temperature

**Claim (verbatim).** "The second-order NLHE ... can be stably observed up to room temperature." (Abstract)

**Internal evidence.** Fig. 3a,b: about −22 µV at 300 K, 5 µA, η2 ≈ −0.10 V⁻¹, smooth with temperature.

**Literature.** Room-temperature second-order responses are reported elsewhere (e.g. C-005, C-008), so this is not implausible.

**Alternatives.** Thermoelectric and self-gating contributions (B-01) are not excluded at any temperature in the main text.

**Standard practice.** Repeat sweeps or cycles for "stably"; artefact controls at 300 K; a second device in the main text (P-7, P-8). D4 is in S10, unavailable.

**Strongest reading.** A transverse 2ω voltage of about 20 µV is measured at 300 K in D1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** artefact controls (as for B-01) at 300 K and data from D4.
- **Summary:** A 300 K transverse second harmonic is shown; its NLHE identity and stability are not tested.

### C-02: Sign change near 50 K and extremum near 100 K

**Check.** Fig. 3b crosses zero near 50–55 K and reaches −0.26 V⁻¹ at 100 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted data.

### C-03: Contrast with BCD-induced behaviour

**Check.** The abstract of Ref. 14 reports a temperature-induced sign inversion in TaIrTe4, attributed to a shift of chemical potential (C-008). Whether it shows that BCD signals "keep increasing" after reversal, and whether this is a general property of BCD responses, cannot be judged from the abstract.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** the full text of Ref. 14 and a model for BCD(E_F, T).
- **Summary:** The premise about BCD behaviour could not be checked beyond the abstract.

### C-04: Verified in D4

**Check.** Only in Fig. S10.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Fig. S10.
- **Summary:** The second-device data are unavailable.

### C-05: V3ω falls to 0.15 µV at 250 K

**Check.** η3 ≈ −0.07 V⁻² with Vxx ≈ 12.7 mV gives 0.14 µV, agreeing with the text. No noise floor is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The value recomputes from Fig. 3e.

### C-06: Decay caused by loss of surface-state transport

**Check.** Asserted. No surface/bulk conductance decomposition against temperature is given, and thermal smearing, shorter scattering time and artefact changes would also reduce the signal (P-3). Fig. 1b is at different gate settings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** a two-channel analysis of G(T) at the same gate point compared with η3(T).
- **Summary:** The cause is stated without a test.

### C-07: Efficiencies of 0.3 V⁻¹ and 5 V⁻²

**Check.** Recomputed: Vxx = √(V2ω/η2) = √(155 µV/0.29 V⁻¹) gives 23 mV (4.6 kΩ, matching Gxx² at 10 K); 60 µV/(23 mV)³ = 4.9 V⁻². No uncertainties (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values agree with the plotted voltages at this gate point.

### C-08: Three orders above Bi2Se3

**Claim (verbatim).** "|η(2)| in BSTS is three orders of magnitude larger than that in Bi2Se3." (p. 10)

**Internal evidence.** Fig. 4 plots Bi2Se3 at about zero; Table S2 is unavailable. No BSTS channel length or width is given.

**Literature.** He et al. report E⊥/E∥² of order 0.7×10⁻³ µm/V in a Bi2Se3 film (C-001, Fig. 4a).

**Alternatives.** η = V⊥/V∥² = (E⊥/E∥²)·W/L², so it depends on device size. Calculation with an assumed flake channel of L²/W = 3–20 µm would put BSTS at 1–6 µm/V, still about 10³ to 10⁴ above He's value; with a different size the factor moves in proportion. The ratio is therefore plausible but not shown.

**Standard practice.** Geometry-normalized comparison (P-10).

**Strongest reading.** BSTS at this gate point is very probably much stronger than the Bi2Se3 film; the factor is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** L and W of D1 and E⊥/E∥² for both.
- **Summary:** The factor compares a size-dependent ratio and no BSTS dimensions are given.

### C-09: Higher efficiency than previous TI systems

**Claim (verbatim).** "The second-order NLHE exhibits a higher generation efficiency than those reported in previous topological insulator systems" (Abstract)

**Internal evidence.** Fig. 4: 0.3 V⁻¹ against ≤ 0.14 V⁻¹. The comparison values and their conditions are in Table S2, unavailable. The BSTS point is the value at a chosen gate and temperature.

**Literature.** He (C-001) and Kang (C-007) compare geometry-normalized E⊥/E∥². Refs. 15, 17, 18, 25, 27, 32 were not opened, so their plotted values are unverified. SnTe (Ref. 15) and MnBi compounds differ in class from a nonmagnetic TI.

**Alternatives.** A short or narrow channel raises V⊥/V∥² without any change of material response. Artefacts (B-01) would raise it too.

**Standard practice.** P-10.

**Strongest reading.** D1's measured V2ω/Vxx² of 0.3 V⁻¹ exceeds the raw values the paper plots for six other systems.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 10; C-001; C-007
- **Would settle it:** a table of E⊥/E∥² with dimensions, temperature and gate for every entry.
- **Summary:** The ranking uses a size-dependent ratio with unavailable comparison data.

### C-10: Third-order efficiency comparable to previous values

**Claim (verbatim).** "the generation efficiency of the third-order NLHE is comparable to previously reported values" (Abstract)

**Internal evidence.** No third-order comparison value, reference or figure appears in the main text; Table S2 is described for the second-order comparison.

**Literature.** None cited for the values.

**Alternatives.** Not applicable.

**Standard practice.** A table of normalized third-order coefficients (P-10).

**Strongest reading.** η3 = 5 V⁻² is measured at one gate point.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, p. 4
- **Would settle it:** the comparison values with device geometry.
- **Summary:** No third-order comparison is given in the available text.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
