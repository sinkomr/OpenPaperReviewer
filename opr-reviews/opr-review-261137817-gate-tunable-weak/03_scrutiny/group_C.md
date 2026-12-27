# Group C: Field-angle dependence

Re-read for this group: Sec. III p. 7, Eq. (7), Fig. 4 (rendered page 13 at 100 and 400 dpi).

### C-01: MC at 9 T decreases with tilt

**Check.** Fig. 4(a) shows Delta sigma_xx at the largest field decreasing monotonically from about 1.9 (15 deg) to about 1.15 e^2/(pi h) (75 deg).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Curves collapse at low perpendicular field

**Claim (verbatim).** "All the curves collapse under low B⊥, indicating that the WL response is governed primarily by the perpendicular field." (Sec. III p. 7; Abstract)

**Internal evidence.** In Fig. 4(b) the five curves coincide within the line width up to about 1 T of the projected field, and separate above it. The projection uses abs(B cos(theta - theta0)) on the axis, while the caption says abs(B cos theta). theta0 is not defined or quantified (P-5). If a single small alignment offset was used, this is standard practice. If it was adjusted per curve, part of the collapse is constructed. No curve at 0 deg or 90 deg is shown; an in-plane (90 deg) curve would show directly how small the in-plane response is (P-6, optional).

**Literature.** Scaling with the perpendicular component is the standard test for 2D WL. No outside source is needed for the observation itself.

**Alternatives.** An isotropic (total-field) contribution would spoil the collapse. Its absence at low field is what the claim relies on, and the figure shows it.

**Standard practice.** State theta0 and how it was obtained; ideally include a 90 deg sweep (P-5, P-6).

**Strongest reading.** As written, conditional on theta0 being a single alignment offset.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)

### C-03: Predominantly in-plane (quasi-2D) phase-coherent transport

**Claim (verbatim).** "supporting predominantly in-plane phase-coherent transport." / "pointing to quasi-2D transport in the thin-film limit." (Abstract; Conclusions)

**Internal evidence.** Two independent observations agree: the perpendicular-field collapse (C-02) and Lphi (23-112 nm) exceeding the 15.4 nm thickness at every temperature (B-05). Ref. [12] (abstract [C-011]) reports 2D-to-3D WL crossovers in La:SSO driven by defects, so dimensionality is not automatic in this material, and the paper does test it.

**Alternatives.** 3D WL would scale with total field. Fig. 4(b) excludes that at low field.

**Standard practice.** As for C-02.

**Strongest reading.** As written, for the low-field WL response.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. 3(c); C-011

### C-04: High-field deviations from an in-plane-field-dependent contribution

**Claim (verbatim).** "suggesting that the high-field deviations reflect an additional in-plane-field-dependent contribution. Possible origins include in-plane-field-induced magnetoresistance and finite-thickness orbital effects." (Sec. III p. 7)

**Internal evidence.** At fixed projected field above about 1 T, larger tilt gives lower Delta sigma (Fig. 4b). At fixed B⊥, both the in-plane field and the total field grow with tilt, so the data cannot tell an in-plane-field term from a total-field (isotropic) term. The two proposed origins also predict different signs. Flux enclosed by paths extending across the thickness adds dephasing, which further suppresses WL and should raise the conductance (higher Delta sigma). The observed deviation is the opposite (lower Delta sigma). A negative contribution that depends on total field, such as the EEI Zeeman term or Zeeman suppression of spin-orbit-split interference channels, would give the observed sign. It is not considered.

**Literature.** EEI corrections are reported in La:SSO [C-001].

**Alternatives.** Isotropic Zeeman/EEI magnetoresistance (sign consistent); positive in-plane MR of classical or interface origin (sign consistent); finite-thickness orbital dephasing (sign inconsistent). Nothing in the paper separates them.

**Standard practice.** A 90 deg (in-plane) sweep would isolate the in-plane and isotropic terms (P-6, P-7).

**Strongest reading.** A negative contribution that grows with the in-plane or the total field appears above about 1 T. Of the two origins offered, the finite-thickness orbital effect predicts the wrong sign.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Sec. III p. 7
- **Would settle it:** A sweep with the field in the film plane (theta = 90 deg), parallel and perpendicular to the current.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
