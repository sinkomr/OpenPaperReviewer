# Group C: Magnetic-field dependence of the phase (interferometry)

### C-01: oscillation period of 460 uT equals one flux quantum

**Check.** Fig. 2(b) shows maxima at about -0.60, -0.13, 0.33 and 0.78 mT (read +/-0.03 mT), so the period is 0.46 +/- 0.02 mT, as quoted. The corresponding loop area is Phi0/period = 2.068e-15 Wb / 4.6e-4 T = 4.5 um^2, which is consistent with the loop drawn in Fig. 1(a) (scale bar 1 um; wires about 1.5 um apart, contacts a few um apart). The loop area is not stated, so the statement "one flux quantum" is a consistency inference, an ordinary one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Period read from Fig. 2(b) is 0.46 mT, equal to Phi0 over a 4.5 um^2 loop.

### C-02: asymmetric regime makes modulation sensitive to the target

**Check.** The ratio is not stated. In Fig. 2(a) I_SW oscillates between about 3 and 11 nA (read +/-1 nA), and in 2(b) between about 4 and 13 nA. For a two-junction loop with sinusoidal relations, max = I_R + I_T and min = I_R - I_T, giving I_R about 7 nA and I_T about 4 nA, a ratio of about 1.7-1.9. So I_R > I_T holds, but it is a moderate asymmetry (my reading, not stated in the paper). In this regime the pattern is not purely sinusoidal for non-sinusoidal relations (the cusps in Fig. 2(b)); see C-03. The reference junction critical current alone is not shown (P-26).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2(a,b) amplitude and offset imply I_R about 1.8 times I_T, so the reference is larger though not by a wide margin.

### C-03: phase extracted by a sinusoidal fit to the switching-current pattern

**Claim (verbatim).** "We extract the relative phase offset by fitting the oscillations to ISW (H⊥ ) = A sin(2π H⊥ /δH⊥ + φ0 ) + I0" (p. 2)

**Internal evidence.** Fig. 2(a,b) overlay white dashed sinusoids on the switching boundary. In 2(b) the pattern has sharp cusps at the minima and rounded maxima, which is not sinusoidal; in 2(a) the fit follows the boundary more closely. A sinusoid fitted to a skewed pattern returns a phase that depends on the harmonic content (the paper itself says higher harmonics are present, p. 3 and App. B), so the extracted phi0 is the phase of the fundamental of the pattern, a monotonic function of, but not generally equal to, the phase of the junction's current-phase relation. No goodness-of-fit, fit window or alternative (for example position of maximum) is shown. Only the positive-current switching branch is shown (P-24).

**Literature.** The benchmark interferometer work treats inductive screening by the kinetic inductance of thin Al, which also distorts the pattern and shifts maxima, and measures both current polarities (C-005). The paper does not discuss screening.

**Alternatives.** Distorted patterns from screening or non-sinusoidal current-phase relations would change the numerical value of the excursion (for example the "2 pi") but not the existence of a hysteretic pattern shift, which is visible in the raw maps (Fig. 2a,b; Fig. 3 insets).

**Standard practice.** Fit choice shown immaterial; both polarities; inductance estimated (P-10, P-23, P-24).

**Strongest reading.** The fit reliably tracks the lateral position of the pattern, and the relative shift is qualitatively meaningful; its numerical equality to the junction phase excursion has unquantified systematic error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 2
- **Would settle it:** the excursion extracted by an alternative method (position of the maxima or a fit with second harmonic) for both current polarities.
- **Summary:** A sinusoid is fitted to a visibly skewed pattern; the pattern shift is real, the numerical phase has unquantified systematic error.

### C-04: shifts of the interference pattern with axial field

**Check.** Fig. 2(a) and 2(b) at 40 mT and -25 mT show the maxima displaced along H_perp (for example a maximum near -0.28 mT in (a) against -0.13 mT in (b)); the shift is also visible in the maps in the Fig. 3 insets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2(a,b) and the Fig. 3 insets show the pattern displaced along H_perp.

### C-05: continuous evolution between saturated values

**Claim (verbatim).** "the phase offset evolves continuously between opposite saturated values [Fig. 2(c)]" (p. 2)

**Internal evidence.** Fig. 2(c) shows about 35 points per sweep on smooth curves going from about +1.3 pi (at -40 mT) to about -1.3 pi (red) or -1.5 pi (blue) (at +40 mT), each +/-0.1 pi, with no jumps within the sweep. Point-to-point scatter is a few hundredths of pi, small compared with the excursion. The plateaus near +/-40 mT also show that a linear-in-field artefact (for example residual cross-talk between the axial and perpendicular fields) is small: a mis-correction of 0.1 degree at 40 mT would give about 70 uT, or 0.15 flux quanta (0.95 rad), but would not saturate. Device 2 (Fig. S2a) shows a similar S-shaped, hysteretic curve over about 1.4 pi, with a noticeably steeper part near zero field. The saturated values are "opposite" only approximately (blue +1.3 pi vs -1.5 pi).

**Literature.** The contrasted prior result (abrupt) is in C-001.

**Alternatives.** The continuity might arise from a gradual averaging of many domains (the paper's own interpretation, p. 6) or from a drifting flux; both still give a continuous pattern shift.

**Standard practice.** Raw maps at selected fields are shown (Fig. 2a,b). A repeat sweep would show reproducibility (P-19); two sweep directions are given.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); Fig. S2(a)
- **Summary:** About 35 points per sweep in Fig. 2(c) vary smoothly between plateaus near +/-40 mT.

### C-06: contrast with abrupt 0-pi transitions of [41]

**Claim (verbatim).** "in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]" (p. 2)

**Internal evidence.** Fig. 2(c) is continuous (C-05).

**Literature.** [41] reports an abrupt pi-to-0 switch of the phase attributed to discrete domain flips, in a similar two-facet EuS, three-facet Al wire and interferometer design (C-001). The present data are a measurement of a different regime (a +/-110 mT window with plateaus, versus the narrow window near coercivity in [41]) and a device whose Al overlaps the EuS on one facet.

**Alternatives.** The difference could come from the shell overlap, from gating, or from a different domain structure rather than a qualitatively different physics.

**Standard practice.** A comparison of two experiments needs the same quantity; both measure junction phase with a non-magnetic reference.

**Strongest reading.** In this device the phase changes continuously where [41] reported an abrupt switch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); C-001
- **Summary:** [41] reports abrupt pi-to-0 switching; Fig. 2(c) is smooth.

### C-07: hysteresis and remanent phase bias

**Claim (verbatim).** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias." (p. 2)

**Internal evidence.** At zero field the red (+0.4 pi) and blue (-0.4 pi) branches in Fig. 2(c) are separated by about 0.8 pi (read +/-0.2 pi). Device 2 shows branches separated at zero field (Fig. S2a), by roughly 0.5-0.8 pi (read +/-0.25 pi). The two traces differ by much more than the scatter.

**Literature.** Hysteretic behaviour is characteristic of EuS (coercive field about 30 mT; C-009).

**Alternatives.** Hysteresis of the pattern could also arise from magnetization-dependent stray flux (C-09); the claim is about the observed bias of the interferometer pattern and that is established.

**Standard practice.** Two sweep directions after saturation; shown.

**Strongest reading.** As written, with "phase bias" meaning the relative offset of the pattern (the absolute phase is not determined).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); Fig. S2(a)
- **Summary:** Fig. 2(c) branches differ by about 0.8 pi at zero field.

### C-08: programmable remanent bias and phase battery

**Claim (verbatim).** "Controlled excursions of the axial magnetic field further allow the remanent phase bias to be programmed at zero applied field, enabling operation as a Josephson phase battery" (p. 2; App. A)

**Internal evidence.** Fig. 5(b) shows the difference phi0(-) - phi0(+) between remanent offsets measured after a negative and then a positive excursion, as a function of the excursion size |H_D| (0-60 mT). It rises from about 0 to about 0.4 pi (+/-0.03 pi) and saturates above about 30-40 mT. At H_D = 0 the difference should vanish but reads about 0.1 pi (read), and at 5 mT about 0.02 pi, so the lowest points are not monotonic and show a baseline of order 0.1 pi. The quantity is a difference between two offsets prepared in sequence; it does not give the absolute bias for a single write. One device only; no retention time, repeated write-read cycles, or comparison of the programmed value with a reference (for example the full branch separation of about 0.8 pi at zero field in Fig. 2c) are shown. The 0.4 pi window is a fraction of the 2.5 pi field-driven excursion.

**Literature.** A phase battery in a ferromagnet-polarized InAs nanowire has been reported before (C-014, abstract: "the first experimental realization of a phase battery"). The present paper does not claim a first, but it cites that work only for phi0.

**Alternatives.** Flux from the remanent EuS magnetization (stray field) would give the same programmable pattern shift (C-09).

**Standard practice.** A memory-like claim normally shows repeatability and stability in time (P-19, P-20).

**Strongest reading.** The offset difference between two prepared remanent states in one device varies continuously from about 0 to about 0.4 pi with the excursion size; programmability in this sense is shown, a battery's stability and reproducibility are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), p. 6
- **Would settle it:** repeated write-read cycles with stored phase measured over time, on a second device.
- **Summary:** Fig. 5(b) shows a 0 to 0.4 pi programmable difference in one device; no retention or repeatability data.

### C-09: the shift is a continuously evolving anomalous Josephson phase of the target junction

**Claim (verbatim).** "demonstrating a continuously evolving anomalous Josephson phase in spin–orbit-coupled ferromagnetic hybrid nanowire junctions" (p. 1; abstract; conclusion)

**Internal evidence.** The relative phase is measured against a non-magnetic reference junction in the same loop, in the same field (Figs. 1-2). The paper states that "Taking the difference removes the arbitrary common phase offset ... without determining the absolute Josephson phase" (p. 2); the claim is therefore about relative changes, which suffice for a continuous evolution. Independent support: (i) the saturating, hysteretic field dependence points to the EuS magnetization, and excludes a linear Zeeman effect in the reference junction (a Zeeman term would be linear and non-hysteretic); (ii) the gate dependence (Fig. 3a): delta-phi0 falls from about 2.1 pi to about 0.5 pi at VBG = -7 V, and a stray-field flux from the magnetization through the loop would not depend on the gate, so at least about 1.6 pi of the 2.1 pi excursion is electronic (my inference, assuming additivity); (iii) the nonreciprocal switching of the isolated target junction (Fig. 6, with the caveats in E-02, E-03); (iv) a second device with the same behaviour (Fig. S2a).

**Literature.** The phase-sensitive approach is standard for phi0 (C-005, C-011, C-012, C-013, C-014). Stray fields of these wires are documented (C-009) and the paper itself says "Orbital effects arising from stray magnetic fields may also contribute to the phase shift" (p. 3).

**Alternatives.** (1) Flux from the EuS stray field through the loop: not estimated or measured; limited by the gate-independent residual of about 0.5 pi at most (assuming additivity). (2) Inductive screening and non-sinusoidal patterns (C-03): affect the numerical value, not the existence of the shift. (3) Cross-talk from axial-field misalignment: the plateau at +/-40 mT argues against it. (4) A field-dependent phase in the reference junction: not measured separately, but the saturating hysteresis argues for the EuS.

**Standard practice.** Control interferometer without EuS under the same field protocol, estimated stray flux (P-6, P-25, P-26).

**Strongest reading.** The paper shows a continuous, hysteretic, gate-tunable shift of the interference pattern whose largest part is electronic and attributable to the target junction; a gate-independent flux contribution of up to about 0.5 pi is not excluded, nor is the microscopic origin (spin-orbit and exchange versus orbital) established by this claim itself.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3(a), S2(a)
- **Summary:** Hysteretic, saturating, gate-tunable pattern shift in a reference-referenced interferometer; a flux offset of up to about 0.5 pi is not excluded.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05 (D, H), C-07, C-08 (H-02)
- Registry changes made in this phase: none
