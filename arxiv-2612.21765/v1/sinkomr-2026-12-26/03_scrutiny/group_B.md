# Group B: DC resistivity

### B-01: room-temperature resistivity falls

**Check.** Fig. 2 gives about 0.09, 0.011, 0.008 and 0.006 Ω cm at 300 K for x = 0.05 to 0.20.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2 shows the 300 K values ordered with x.

### B-02: charge-order transition

**Claim (verbatim).** "a phase transition at 100 K and 150 K, respectively, visible as a maximum in the derivative d ln ρ/d(1/T ) (top inset), accompanied by a tiny thermal hysteresis. Such behavior is a clear fingerprint of a CO transition" (p. 2, Fig. 2)

**Internal evidence.** The derivative maxima (about 105 K and 143 K, read from the inset) establish a resistive transition. No diffraction, specific-heat or spectroscopic data below room temperature are shown.

**Literature.** Electron-doped Ca-rich manganites near x = 0.15–0.2 with other A-site dopants show a transition to a monoclinic P21/m structure with C-type antiferromagnetism, tied to orbital order (Y: [C-006]; Sm: [C-007]); theory describes a metal-insulator change at the C-type transition [C-008]. None of these is Gd, so they are an alternative, not a disproof.

**Alternatives.** Orbital ordering with C-type AFM, or a first-order structural transition, would give the same derivative peak and hysteresis. The paper does not exclude them.

**Standard practice.** Charge order is normally established by diffraction of the superstructure.

**Strongest reading.** A first-order-like resistive transition occurs near 105 K (x = 0.15) and 145 K (x = 0.20).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-006; C-007; C-008
- **Would settle it:** Low-temperature synchrotron or neutron diffraction for superstructure reflections or a monoclinic distortion.
- **Summary:** A transition near 105 and 145 K is shown; resistivity alone does not identify it as charge order.

### B-03: short-range order from width

**Claim (verbatim).** "The width of the CO transition is rather broad (2δTCO /TCO ≈ 20 %) (see Fig. S5), which implies that the CO phase develops only at short range" (p. 2; SM Fig. S5)

**Internal evidence.** The widths (about 20 and 30 K) are read from Fig. S5. A width in temperature is not a length scale.

**Literature.** Ref. [29] was not opened; it is a review of a different material family.

**Alternatives.** A spread of local Gd content in a ceramic broadens a long-range transition; the SM's own line-broadening analysis reports increasing inhomogeneity with x.

**Standard practice.** A correlation length comes from scattering.

**Strongest reading.** The transition is broad.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** Superstructure peak widths from diffraction.
- **Summary:** A broad transition can come from compositional inhomogeneity; no correlation length is measured.

### B-04: field destroys insulating state at x = 0.15

**Check.** Fig. 2 shows the change directly. The phase label CO is judged under B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ρ at low T falls from about 10^4 to about 0.03 Ω cm with a positive slope at 16 T.

### B-05: 16 T values converge

**Check.** The inset values and the 0 T curves give a ratio near 10^5 at the lowest temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Low-T values are 21–28 mΩ cm at 16 T and about 0.09 and 10^4 Ω cm at 0 T.

### B-06: small field effect at x = 0.20

**Claim (verbatim).** "the applied field has a small influence on ρ(T ) for x = 0.20, which is manifested mainly as a slight shift of the CO transition temperature." (p. 2)

**Internal evidence.** Table S7 gives T_CO = 147 ± 7 K at 0 T and 103 ± 5 K at 16 T, a 30 % reduction. In Fig. 2 the 0 T and 16 T curves near 130 K differ by more than a factor of ten. The effect is small only compared with x = 0.15 and at the lowest temperatures.

**Literature.** No outside source needed.

**Alternatives.** None: this is a reading of the paper's figure and table.

**Standard practice.** Not applicable (P-1).

**Strongest reading.** x = 0.20 stays insulating at 16 T, with a transition shifted by about 44 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; Table S7
- **Would settle it:** Reword; quote the shift and the magnetoresistance.
- **Summary:** The paper's own fits move T_CO from 147 to 103 K, and ρ near 130 K changes more than tenfold.

### B-07: no single mechanism

**Claim (verbatim).** "ρ(T ) data in x = 0.20 cannot be described by any single conventional insulating mechanism; simple activated transport, small-polaron hopping, or single-channel variable-range hopping (VRH) all fail" (p. 4, Fig. 6(a))

**Internal evidence.** No single-mechanism fit, residual or fit window is shown. Fig. 6(a) covers 20–300 K and includes the transition, so no law with constant parameters can follow it. On the curve digitised from Fig. 6(a), 20.5–28 K, ln ρ against T^-α fits with rms 0.016, 0.018, 0.020 and 0.029 for α = 1/4, 1/3, 1/2 and 1 (calculation; reading error of the figure limits the discrimination).

**Literature.** No outside source needed.

**Alternatives.** A single activated or hopping law at low T with a transition above it remains possible; small-polaron forms were not shown.

**Standard practice.** Fits with residuals are expected (P-17, P-19).

**Strongest reading.** No single constant-parameter law describes 20–300 K; which single law fails below the transition is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6(a); SM p. 11
- **Would settle it:** Show the single-mechanism fits with residuals over stated temperature windows.
- **Summary:** One constant-parameter law cannot span the transition, but below 28 K several single laws fit equally well.

### B-08: not Mott alone

**Claim (verbatim).** "This implies that the insulating behavior does not stem solely from the Mott localization" (p. 4)

**Internal evidence.** The argument is that ρ(T) is not Arrhenius. The paper's own analysis then assigns a strongly temperature-dependent gap below T_CO, which alone makes ρ(T) non-Arrhenius down to the temperature where the gap saturates.

**Literature.** Refs. [6], [7], [39], [40] are theory of the ordered state; no statement that dc ρ(T) must be Arrhenius across a transition was located in this review.

**Alternatives.** A temperature-dependent gap, polaronic carriers, several impurity levels or inhomogeneous current paths all give non-Arrhenius ρ(T) without Mott-Anderson physics.

**Standard practice.** An independent gap measurement (P-6).

**Strongest reading.** ρ(T) is not a constant-parameter Arrhenius law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2 inset
- **Would settle it:** A direct gap or density-of-states measurement (optics, tunnelling) below T_CO.
- **Summary:** A non-Arrhenius ρ(T) through a transition with a temperature-dependent gap does not by itself require disorder.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-07
- Registry changes made in this phase: none
