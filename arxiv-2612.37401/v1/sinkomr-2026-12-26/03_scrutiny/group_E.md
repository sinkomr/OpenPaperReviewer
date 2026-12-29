# Group E: softness scaling

### E-01: range of modulus and speed

**Claim (verbatim).** "Our measurements span three orders of magnitude in substrate shear modulus and more than two in speed." (Abstract)

**Internal evidence.** G = E/3 runs from 0.43 to 485 kPa (factor 1100); approach speeds 0.71 to 150 µm/s (factor 210). The two are not varied independently: PDMS70 is measured only at 0.77-7.74 µm/s stage speed with its own probe, PDMS10 and PDMS20 only at 76.5 and 152 µm/s.

**Literature.** Not needed.

**Alternatives.** None for the arithmetic.

**Standard practice.** An overlap condition between probes would test the combination (P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §2, §4.3
- **Summary:** The ratios follow from the stated values.

### E-02: single master curve

**Claim (verbatim).** "When plotted against the softness parameter, the normalised adhesion forces measured on approach fall approximately on a single master curve." (Abstract)

**Internal evidence.** Fig. 5: values at kappa_n = 0.1 are 0.13-0.25, at 1 are 0.39-0.51, at 9 are 0.66-0.76. PDMS20 sits above PDMS10 (by about 36 % at 0.1, 15 % at 1, 7 % at 8); PDMS70 at 0.01 Hz is high.

**Literature.** For a thick half-space at constant speed, F/F0 can depend only on kappa_n by dimensional analysis. The reviewer's solution of that problem lies within 2 % of PDMS10 for kappa_n of 1-9 and within 12 % of three of the PDMS70 sets over that range.

**Alternatives.** F_EHA/|F0| = 1 − F/F0 tends to 1 for any finite F, which compresses differences at large kappa_n; the collapse is most discriminating near 0.1-1, where it holds to within a factor of 1.3-1.9.

**Standard practice.** Error bars exclude calibration, material and origin uncertainty (A-02, A-03; P-4).

**Strongest reading.** Approximate collapse, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Collapse is visible and matches the full theory.

### E-03: collapse beyond weak deformation

**Check.** The curves stay together to kappa_n = 10, where linear theory gives 22 and the data about 0.72. The full solution gives 0.719 there, so this is expected rather than new.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Shown, and expected from the full theory.

### E-04: nearly linear at small softness

**Claim (verbatim).** "This curve is nearly linear at small softness parameter" (Abstract)

**Internal evidence.** Log-log slopes fitted by the reviewer over kappa_n = 0.008-0.1: 0.86-1.0 for PDMS10 and PDMS20, 0.54-0.96 for PDMS70. Median data over 2.22 kappa_n is 0.7-1.4. Below 0.03 many error bars reach the axis floor.

**Literature.** The full solution is within 6 % of the line at 0.01 and 16 % below it at 0.03 [C-001 for the linear limit].

**Alternatives.** A 5 % force-scale error, if not common to F and F0, would move the ratio by ±0.05 at kappa_n = 0.01, more than its value; drainage calibration on mica removes most of this.

**Standard practice.** A fitted slope with uncertainty would be expected (P-18).

**Strongest reading.** Consistent with linear behaviour within a factor of about 1.5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Summary:** Scattered but consistent with the linear prediction.

### E-05: plateau at large softness

**Claim (verbatim).** "and approaches an apparent plateau at large softness parameter." (Abstract)

**Internal evidence.** The log slope falls to about 0.17 between kappa_n = 4 and 9; the ratio is still rising at 0.66-0.76. The plateau value is not stated. Fig. 5 stops at kappa_n = 10 although Fig. 4a reaches separations corresponding to several hundred.

**Literature.** The full solution gives 0.81 at kappa_n = 30 and 0.88 at 100.

**Alternatives.** The limit is 1 for any repulsive F that stays finite as F0 ∝ 1/d grows, so the plateau carries no information about a saturating mechanism.

**Standard practice.** State the limit (P-12, P-22).

**Strongest reading.** As written, with the limit being F_EHA = |F0|.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** The curve flattens toward a limit that is 1 by construction.

### E-06: kappa_n accounts for speed and stiffness

**Check.** F_EHA/|F0| against kappa_n, recomputed by the reviewer from Fig. 4a and its curves, gives 0.126-0.188 at 0.1, 0.43-0.50 at 1 and 0.70-0.77 at 10, matching Fig. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 5
- **Summary:** Figs. 4a and 5 are consistent and collapse.

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
