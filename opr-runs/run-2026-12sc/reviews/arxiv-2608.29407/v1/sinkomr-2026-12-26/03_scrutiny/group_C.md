# Group C: Andreev spectroscopy

### C-01: Contacts are ballistic

**Claim (verbatim).** "we demonstrate that our fabricated contacts are well within the Sharvin (i.e., ballistic) regime … and thus offer highly reliable ARS" (p. 10; Fig. 3e,f)

**Internal evidence.** G at high bias is temperature independent and the low-bias features vanish near Tc (Fig. 3e,f). The paper says the sizes estimated from GN are on the nanometre scale (p. 11); the numbers and inputs are in Supplementary Section I, not supplied. Thin-flake spectra have dips to G/GN about 0.7 to 0.8 beside the peak (Fig. 4c,d; ED Fig. 4d lead 2) and zero-bias values up to about 5.5.

**Literature.** Critical-current effects in contacts that are not ballistic produce sharp conductance dips at finite bias that disappear at Tc or Hc2 [C-005]. BTK with sign-changing gaps can also give shallow dips, so dips are not decisive either way.

**Alternatives.** Thermal or critical-current regime: T-independent high-bias conductance argues against heating but does not exclude a critical-current contribution.

**Standard practice.** P-12: the contact-size estimate and its inputs are needed.

**Strongest reading.** The data do not show heating of the normal-state conductance. Ballistic transport cannot be judged without Section I.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; paper: Fig. 4c,d; C-005
- **Would settle it:** Contact-size estimate with mean free path, and spectra of one edge at several contact resistances.
- **Summary:** The size estimate that would establish the ballistic regime is in the missing supplement.

### C-02: Thick flake looks nodeless

**Check.** G/GN stays near 1.3 with symmetric maxima, and ED Fig. 4f fits it with Δ0 much larger than Δ1. The wording is "consistent with"; bulk thermal conductivity agrees [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; paper: ED Fig. 4f; C-011
- **Summary:** Spectra are compatible with a nodeless gap.

### C-03: Multigap features new to point contacts

**Claim (verbatim).** "our ARS spectra clearly capture the multi-gap features in bulk FeSe, not observed in traditional point-contact experiments" (p. 10)

**Internal evidence.** Fig. 3c marks several subgap maxima.

**Literature.** The paper's own ref. [54], soft point-contact spectroscopy of FeSe, shows spectra with a single double-minimum structure and extracts two gaps (1.8 and 1.0 meV, averages over 25 contacts) by two-gap BTK fits [C-003].

**Alternatives.** "Features" can mean separately visible maxima, as two sentences earlier on p. 10. In that sense ref. [54] does not show them; in the sense of a multigap state it had already found one.

**Standard practice.** P-9.

**Strongest reading.** The thick-flake contacts show separate subgap maxima that the cited soft point-contact spectra did not; two-gap behaviour itself had been reported from fits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-003
- **Would settle it:** Rewording to say that separate maxima are resolved here, while ref. [54] inferred two gaps by fitting.
- **Summary:** Separate maxima are new relative to ref. [54]; a two-gap description is not.

### C-04: Peak seen in five flakes

**Check.** Only Supplementary Fig. S3 is cited.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Supplementary Fig. S3 with the number of contacts tried and excluded.
- **Summary:** The five-flake data are not supplied.

### C-05: Peak has intrinsic-like features

**Check.** The peak decreases with temperature, reaches the background near Tc, and the background is flat in T (Fig. 3d,f; ED Fig. 5). The wording is only "consistent with"; the contact regime is judged under C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,f; paper: ED Fig. 5
- **Summary:** The listed features are observed.

### C-06: Doppler shift rather than vortex smearing

**Claim (verbatim).** "the ZBCP suppression is well fit by the Doppler-effect model … with D = 0.124, rather than the vortex-core smearing" (p. 12; Fig. 4e)

**Internal evidence.** Zero-bias values read from Fig. 4e (±0.05) for 0 to 8 T: 4.58, 3.95, 3.65, 3.00, 2.63, 2.28, 1.92, 1.60, 1.43. They are close to linear. A least-squares straight line, the field form of the vortex-smearing comparison, gives G = 4.37 − 0.397 B with rms residual 0.14; the plotted Doppler curve gives rms 0.16. That line corresponds to a vortex radius r = [0.397 Φ0/((4.37 − 1)π)]^(1/2) = 8.8 nm. The plotted vortex curve uses 10.5 nm, for which the vortex fraction reaches 1 at Φ0/(πr^2) = 6.0 T; the drawn line passes below G/GN = 1 near 7 T.

**Literature.** The Doppler and vortex models are in Supplementary Section V, not supplied.

**Alternatives.** The radius for an out-of-plane field may be fixed by the in-plane coherence length, which would be the authors' reason not to fit it; no such value or argument is in the main text. The plotted Doppler curve is also flat near zero field, where the data fall fastest. Vortex-core smearing with a fitted radius, between the in-plane fit value (6.49 nm) and the value used (10.5 nm): not excluded.

**Standard practice.** P-4, P-13: each model needs to be fitted with its free parameter before one is preferred, and a fraction above 1 is unphysical.

**Strongest reading.** The zero-bias peak is suppressed faster by out-of-plane than by in-plane field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Fit both models with free parameters to the full spectra, not only zero bias.
- **Summary:** A straight line fits the out-of-plane data as well as the Doppler curve.

### C-07: Current is mainly in plane

**Claim (verbatim).** "These results confirm that the ARS curves are mainly due to in-plane currents in FeSe flakes." (pp. 12–13; Fig. 4)

**Internal evidence.** The anisotropy is clear: 1.43 versus 2.45 at 8 T (Fig. 4e,f). Edge geometry also favours in-plane injection (Fig. 3a).

**Literature.** Thin FeSe flakes have enhanced upper-critical-field anisotropy [C-009], which by itself makes an out-of-plane field more damaging.

**Alternatives.** Anisotropy from Hc2 or vortex density rather than from Doppler geometry: not excluded.

**Standard practice.** P-13.

**Strongest reading.** Geometry and field anisotropy are compatible with in-plane injection; the field test alone does not confirm it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 3a; paper: Fig. 4; C-009
- **Would settle it:** Field rotation within the plane, relative to the edge normal.
- **Summary:** In-plane injection is plausible from geometry; the field argument is weaker than stated.

### C-08: Spectra evolve with edge orientation

**Claim (verbatim).** "As the junction’s orientation is rotated, the spectra evolve from zero-energy bound states to coherence peaks." (Abstract; Fig. 5c)

**Internal evidence.** Fig. 5c: zero-bias G/GN about 4.5 at 0 degrees (two contacts), then about 2.6, 2.1 and 1.55 at fitted angles 18.6, 25.7 and 31.6 degrees, with side peaks near 2 mV growing. A zero-bias peak remains at the largest angle; the antinodal direction is not measured. ED Fig. 4e lead 4 (fitted angle 22.9 degrees, Γ = 0.65) has a peak of about 1.55, below the trend, and is not in Fig. 5.

**Literature.** Angle-dependent bound states are the accepted test for a sign change [C-001].

**Alternatives.** Contact-to-contact variation in barrier and broadening: the two 0-degree contacts agree and four angles are ordered, which argues for orientation, but the number of contacts is small.

**Standard practice.** P-10: the rule for choosing the contacts in Fig. 5 is not stated.

**Strongest reading.** Across the displayed contacts the zero-bias peak weakens and side peaks strengthen as the edge turns away from [100].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; paper: ED Fig. 4; C-001
- **Summary:** The orientation trend is visible, with one fitted contact off trend and not displayed.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-08
- Registry changes made in this phase: none
