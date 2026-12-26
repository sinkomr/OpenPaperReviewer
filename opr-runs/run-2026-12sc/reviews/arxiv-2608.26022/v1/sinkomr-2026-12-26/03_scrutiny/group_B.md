# Group B: Pristine baseline

### B-01: Superconducting transition of Device 1

**Check.** Fig. 1d shows the transition with the two arrows at the quoted temperatures. The zero-resistance criterion is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Read directly from the R(T) curve.

### B-02: Device 1 is reciprocal

**Check.** In Fig. 1f at 300 dpi the two traces differ by no more than about 1 uA near half height (backward slightly lower current), about 1% or less in eta. No resolution is stated; the zero-field-stabilised values elsewhere in the paper are also about 1% (Fig. 4), so the null limits eta only to that level (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, f
- **Summary:** Traces overlap at roughly the 1% level.

### B-03: Ten pristine devices reciprocal

**Check.** Figs. S1 and S2 show overlapping forward and backward dV/dI for Devices 2-10 at 1.8 K, and Device 1 is in Fig. 1. Table S1 gives eta bounds of 0 to 0.48%; a bound of exactly 0 (four devices) is not meaningful without a stated current step or noise level. The figures show one trace per polarity and no repeat count (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S1, S2, Table S1
- **Summary:** Ten devices overlap in single sweeps at 1.8 K.

### B-04: No intrinsic SDE in pristine CsV3Sb5

**Claim (verbatim).** "without externally broken inversion symmetry, it does not exhibit an intrinsic field-free superconducting diode effect." (Results, p.5; Abstract)

**Internal evidence.** Fig. 1 and Figs. S1, S2 show overlap in ten hBN-encapsulated devices at 1.8 K. The pristine devices are wide flakes with Ic of 81 to 497 uA, shown as one sweep per polarity. The activated devices are tested with repeated sweeps and down to 0.25 K. The paper's own argument is that single-shot sweeps are not enough (p.4), yet no repeated sweeps are reported for the pristine set.

**Literature.** Le et al. report a field-free diode effect in CsV3Sb5 flakes without intentional asymmetry, with an asymmetry of about 3 uA at 0.1 K (C-001). Zhang et al. report a zero-field diode effect in hBN-encapsulated flakes 30 and 65 nm thick, and none at 155 nm (C-003, a preprint). Ge et al. report it in flake devices (C-002). The paper's thicknesses are 21 to 76 nm.

**Alternatives.** The earlier signals could come from extrinsic asymmetry in those devices, as the paper argues. The present null could also come from the higher measurement temperature (1.8 K against 0.1 K in ref. [17]), from the lock-in averaging over its excitation, or from device-to-device differences. None of these is tested.

**Standard practice.** A statement about the material needs low-temperature, repeated, pulsed or counter-ordered sweeps on the pristine devices with a stated resolution (P-3, P-8, P-11, P-12).

**Strongest reading.** Ten encapsulated devices show no forward/backward difference above roughly 0.5-1% in single sweeps at 1.8 K. This does not show that pristine CsV3Sb5 has no intrinsic effect at lower temperature or under repeated sweeping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4-5, Figs. S1, S2; C-001; C-003
- **Would settle it:** Repeat the Fig. 3 protocol (many sweeps, 0.25 K) on the pristine devices and quote a bound on the mean of Ic+ - Ic-.
- **Summary:** A single-sweep 1.8 K null in ten devices does not carry the general statement.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
