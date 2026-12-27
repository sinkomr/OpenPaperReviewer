# Group C: Magnetic fluctuations (1/T2)

### C-01: 1/T2 at 1.2 T

**Check.** Fig. 4A (blue triangles): 1/T2 at As(1) rises from ~2.3 ms^-1 at 0.8-0.9 K to ~8 ms^-1 near 0.4 K and stays at ~9-10 ms^-1 below T_SC, as stated. Raw decay curves are not shown; the single-exponential form is stated (SM p. S3; P-25).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: 1/T2 captures phase-I order-parameter fluctuations

**Claim (verbatim).** "This temperature dependence closely resembles the evolution of the full width at half maximum (FWHM) of the As(1) site spectrum and the internal field detected by a μSR measurements (12), suggesting that 1/T2 captures fluctuations associated with the order parameter in the phase I." (p. 6)

**Internal evidence.** At 1.2 T, 1/T2 (Fig. 4A) and the As(1) FWHM (Fig. 2D) both rise below ~0.5 K and saturate below T_SC. The resemblance is qualitative and shown at one field.

**Literature.** The muSR comparison (ref. 12, C-014) was not opened; unverified.

**Alternatives.** 1/T2 includes a Redfield contribution from 1/T1, which could not be measured (SM p. S2), and can grow with inhomogeneous broadening through spectral diffusion; either would also track the FWHM. Nothing separates these from slow longitudinal fluctuations.

**Standard practice.** T2 attributed to a fluctuation channel normally comes with the T1 contribution estimated, or with the echo-decay form analysed (Gaussian vs exponential) (P-25).

**Strongest reading.** At 1.2 T, 1/T2 grows below T0 together with the As(1) linewidth, consistent with slow fluctuations tied to phase I; the attribution is not separated from other T2 contributions.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2D, 4A
- **Would settle it:** 1/T1 at a few temperatures (with low-power pulses) to remove the Redfield term from 1/T2.

### C-03: Fluctuations at zero field are faster and slow down in field

**Claim (verbatim).** "These findings imply that the magnetic fluctuations at zero field occur on a time scale that is undetectable by NQR but detectable by the μSR measurement (12,19), and that they slow down under a c-axis field" (p. 6)

**Internal evidence.** No time-scale measurement is shown. The inference combines unpublished NQR (ref. 19: no internal field between T0 and T_SC), muSR (ref. 12) and the NMR broadening at 1.2 T. A field-induced slowing is one reading; a field-induced static component is another.

**Literature.** Ref. 19 (C-010) could not be accessed; ref. 12 (C-014) not opened.

**Alternatives.** A small field-induced static moment (field-induced staggered magnetization) would broaden the NMR line in field without any change of time scale.

**Standard practice.** A time-scale claim needs a probe of the time scale, e.g. 1/T1 or the echo-decay form vs field (P-24).

**Strongest reading.** The NMR broadening between T0 and T_SC at 1.2 T is not seen in zero-field NQR (as reported); why is not determined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-010
- **Would settle it:** field dependence of the As(1) linewidth and 1/T2 between T0 and T_SC from 0 to 1.2 T, with a time-scale probe.

### C-04: Curie-Weiss-like divergence and "critical slowing down below TSC"

**Claim (verbatim).** "At 4.5 T and 8.0 T, 1/T2 exhibits a Curie-Weiss-like divergence already from T > T0, followed by critical slowing down below TSC." (p. 6)

**Internal evidence.** Fig. 4: at 4.5 T, As(1) 1/T2 rises from ~9 to ~55 ms^-1 between 0.9 and 0.25 K, then falls to ~13 below T_SC; at 8 T it rises from ~3 to ~14 ms^-1 and falls to ~4.5. No Curie-Weiss fit is shown. The quantity stays finite (a peak), and the decrease below T_SC is the opposite of what "critical slowing down" normally denotes (growth of relaxation on approaching a transition).

**Literature.** None needed.

**Alternatives.** A peak at T_SC can come from the SC transition itself (changes in the vortex-state field distribution or loss of quasiparticle relaxation) rather than from criticality.

**Standard practice.** A divergence claim needs a fit with stated form and range (P-16, P-25).

**Strongest reading.** At 4.5 and 8 T, 1/T2 rises strongly on cooling above T_SC and peaks near T_SC, then drops.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** a Curie-Weiss fit with range and parameters, and a corrected description of the behaviour below T_SC.

### C-05: Strongest at 4.5 T; proximity to a QCP or critical end point

**Claim (verbatim).** "The divergence of 1/T2 is strongest at 4.5 T, suggesting the proximity of a quantum critical point or the critical end point near this field (23)." (p. 6)

**Internal evidence.** Three fields (1.2, 4.5, 8 T) are compared; the 4.5 T peak is the largest. Different RF powers were used at each field (Fig. S3), and 8 T data come from setup 2. No field scan locates a maximum; no scaling is attempted.

**Literature.** Ref. 23 (C-015) proposes criticality in this field range; not opened here.

**Alternatives.** The peak height at T_SC could reflect field-dependent T_SC (0.36, 0.22, 0.20 K) and the SC transition itself rather than distance to a critical point.

**Standard practice.** A QCP claim normally rests on a field-tuned series with scaling (CL-PHASE-TRANSITIONS 6; P-28).

**Strongest reading.** Among three fields, 1/T2 enhancement is largest at 4.5 T.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** 1/T2 at closely spaced fields between 3 and 7 T in one setup, at fixed T above T_SC.

### C-06: Stronger enhancement at As(2) points to AFM fluctuations

**Claim (verbatim).** "Although the values of the Knight shift and the normal-state 1/T2 are smaller at the As(2) site than those at the As(1) site for all measured fields, the divergence toward TSC is more pronounced, suggesting the involvement of AFM fluctuations." (p. 6)

**Internal evidence.** At 4.5 T, As(2) 1/T2 rises by about a factor 11 (3.5 to 40 ms^-1) against about 6 at As(1) (9 to 55); at 8 T about 10 (1.2 to 12) against about 4.5. A site with smaller uniform coupling but a larger relative enhancement indicates fluctuations filtered differently by the two sites, as expected for Q = 0 A-type correlations that cancel at As(1) (p. 9).

**Literature.** Site-filtering argument is standard; the structure rests on refs 18-19 (ref. 19 unverified, C-010).

**Alternatives.** Larger As(2) inhomogeneity could raise its 1/T2 via spectral diffusion; partly addressed by the comparison being of ratios.

**Standard practice.** Adequate for a "suggesting" statement (P-24, P-25).

**Strongest reading.** As written, as a suggestion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A, 4B

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
