# Group A: technique and Pb benchmark

### A-01: SJTM with stable Pb tips

**Claim (verbatim).** "Here, we establish atomic-scale scanning Josephson tunneling microscopy (SJTM) using stable Pb-functionalized superconducting tips to investigate Cooper-pair tunneling" (Abstract)

**Internal evidence.** Atomically resolved topographs and Josephson signals are shown on four materials (Figs. 1–4). "Stable" is not quantified (no number of tips, sessions or drift).

**Literature.** Atomic-resolution Josephson STM predates this paper: Cho et al. mapped FeTe0.55Se0.45 and describe earlier atomic-resolution maps on Pb(111) [C-004]. Josephson STM imaging of Bi2212 was reported in 2016 at about 1 nm resolution [C-005]. Neither is cited.

**Alternatives.** Not applicable to a statement of method.

**Standard practice.** A tip-stability and reproducibility statement would be normal (P-8).

**Strongest reading.** The authors set up SJTM with Pb tips that resolves Josephson contrast within a unit cell. "Establish" reads as setting it up for this study, not as a priority claim; the data support that.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1–4; C-004
- **Summary:** The technique works as shown; earlier atomic-resolution Josephson STM should be cited so it is not read as first.

### A-02: two coherence-peak pairs on Pb

**Check.** Fig. 1(c) shows two resolved peaks near ±2.7 mV on each side, as expected for two-band Pb and a Pb-coated tip. Cited sources not opened; the two-gap structure is visible in the data itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The split peaks are visible in Fig. 1(c).

### A-03: IZ fit

**Claim (verbatim).** "the IZ model reproduces the experimental" I–V characteristics (Sec. III.A)

**Internal evidence.** The red curve follows the data in Fig. 1(d). Fit parameters are not given. Size check: R_N = 5 mV / 25 nA = 200 kΩ; the Ambegaokar–Baratoff estimate for equal gaps Δ ≈ 1.35 meV is I_c ≈ πΔ/(2eR_N) ≈ 3.14 × 1.35 mV / (2 × 2×10^5 Ω) ≈ 11 nA. With Z_env ≈ 377 Ω (assumed) and V_p ≈ 70 µV (assumed from the extremum position), I_max = I_c² Z_env / 4V_p ≈ (1.1×10^-8 A)² × 377 Ω / (2.8×10^-4 V) ≈ 1.6×10^-10 A, the same order as the measured 65 pA.

**Literature.** Fluctuation-dominated Josephson tunnelling in STM junctions between a superconducting tip and Pb is established [C-010].

**Alternatives.** Multiple Andreev reflection is negligible at this junction resistance.

**Standard practice.** Quoting fitted I_c and V_p would be normal (P-11).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); C-010
- **Summary:** The fit matches and the current is of the expected order.

### A-04: I_max and G0 as relative measures

**Claim (verbatim).** "thus serve as convenient measures of the relative Josephson response" (Sec. III.A)

**Internal evidence.** Eq. 2 follows from Eq. 1 (I_max = I_c² Z_env / 4V_p; G0 = dI/dV at 0 = I_c² Z_env / 2V_p²). Both scale with I_c², and only if V_p and Z_env do not change from site to site. That constancy is asserted, not shown (no V_p map or fits on the three compounds).

**Literature.** [C-010] supports the functional form. Imaging work normalizes by the junction resistance, taking I_c R_N, so that tunnelling-matrix-element variations cancel [C-005], [C-004].

**Alternatives.** A site-dependent tip height under constant-current regulation changes I_c through R_N without any change of pairing.

**Standard practice.** R_N(r) or a setpoint shown to fix it (P-9); V_p(r) (P-11).

**Strongest reading.** I_max and G0 measure the local I_c² at the chosen setpoint if V_p is constant. Zeros of I_c are robust to this; relative amplitudes are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2; C-005
- **Would settle it:** Maps of fitted V_p and of R_N over the same field of view.
- **Summary:** Valid for zeros; relative amplitudes also depend on unshown constancy of V_p and on junction resistance.

### A-05: Pb map without lattice modulation

**Check.** Fig. 1(f) has a colour range of 1.94–2.16 µS (about ±5 %) with no visible lattice period. It is a useful null for lattice-periodic instrumental contrast on an s-wave metal; Pb(111) has weak corrugation, so it does not test the setpoint effects of the other samples (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No lattice period is visible in the Pb map.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
