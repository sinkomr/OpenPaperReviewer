# Group E: low density, anomalous metal and inhomogeneity

### E-01: superconductor to anomalous metal to insulator

**Check.** Figs. 4b, 4d and S17 show Rs → 0, saturation at finite values, and insulating upturns as Vg is lowered (b = 200 nm). Similar regimes are reported in comparable arrays [C-007]. Whether the electrons reach 20 mK is stated by the paper as not established.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly measured.

### E-02: uniform at high density

**Check.** Figs. 5d, 10 and S20–S24 show uniform maps at high density, at the few-µm resolution of a 6 µm field coil; Fig. S25 shows debris features in b = 500 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Uniform within the stated resolution.

### E-03: large-scale inhomogeneity at low density

**Claim (verbatim).** "large scale spatial inhomogeneity in ρs emerges at low carrier density" (p. 3)

**Internal evidence.** Stripes appear in Figs. 5e and S20–S25, survive thermal cycling (Fig. 14) and change of transport current (Figs. 13, 14). Color scales differ between rows, which raises visual contrast at low signal.

**Literature.** Not needed.

**Alternatives.** Noise or drift: excluded by repeatability. Drive nonlinearity: partly tested (A-03). Calibration or standoff variation: would appear at high density too.

**Standard practice.** P-6, P-14: a contrast statistic against Vg would help.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5e, 14, S20–S25
- **Summary:** Reproducible structure seen in every array.

### E-04: stability and independence of measurement settings

**Claim (verbatim).** "The structure of this inhomogeneity is stable over time, repeatable as a function of both gate voltage and temperature, and is independent of the scan direction and the frequency of the AC current in the field coil." (p. 10)

**Internal evidence.** Fig. 14 shows two images 10 days apart. No maps at a second scan direction or frequency are shown. All images use a fast axis top to bottom (p. 13), parallel to the stripes.

**Literature.** Not needed.

**Alternatives.** A scan-direction artefact is unlikely given repeatability but is the reason the unshown comparison matters.

**Standard practice.** P-6.

**Strongest reading.** Stable over 10 days and thermal cycling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, p. 13, Fig. 14
- **Would settle it:** Show one stripe map with the fast axis rotated 90° and one at a second frequency.
- **Summary:** Time stability is shown; scan-direction and frequency independence are asserted.

### E-05: anomalous metal appears with inhomogeneity

**Claim (verbatim).** "at low carrier densities we find that anomalous metal transport emerges together with large-scale inhomogeneity that transport alone cannot directly detect." (Abstract)

**Internal evidence.** For b = 200 nm, finite low-temperature resistance sets in near Vg ≤ −1.40 V and the maps break into stripes over the same range (a faint central minimum is visible slightly earlier). For b = 300 nm, saturating resistance above the 25 Ω floor and stripes (Fig. S23) also occur in the same low-density window. For b = 400 nm the transport dataset is truncated but still shows low-temperature saturation below Vg ≈ −1.0 V (Fig. S19), where the maps are striped (Fig. S24). Three arrays have no transport.

**Literature.** Not needed.

**Alternatives.** Coincidence through common dependence on density: the claim is of co-occurrence, not cause.

**Standard practice.** P-13: three devices carry the correlation.

**Strongest reading.** The claim as written, for the arrays with transport.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, S12, S19, S23, S24
- **Summary:** Co-occurrence is visible in the three arrays with transport.

### E-06: quenched origin

**Check.** Repeatability after thermal cycling above Tc,Al (Fig. 14) supports a static cause in the device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A static pattern points to quenched disorder.

### E-07: charged-impurity puddles

**Claim (verbatim).** "as the carrier density is depleted, it is thought that screening of the disorder potential breaks down, leading to inhomogeneity in the form of puddles of carriers" (p. 11)

**Internal evidence.** Offered as the "simplest interpretation". In the maps of b = 150–400 nm, and less clearly 500 nm, the structures are stripes roughly 10–30 µm apart running across the full width, all transverse to the Hall bar.

**Literature.** InAs quantum wells on InP can show growth cross-hatch with anisotropic transport [C-005].

**Alternatives.** A common directional cause (growth morphology, lithography, strain from leads) instead of random impurities; nothing tests this. Magnification near depletion is expected from the gate dependence alone: from the released ρs0(Vg) of b = 200 nm, |d ln ρs0/dVg| is 29 per volt at −1.48 V, 14 at −1.40 V, about 3 at −1.22 V (maps still uniform) and below 1 between −0.9 and 0 V, so the same small offset in local gate voltage gives about ten times more fractional contrast at −1.48 V than at −1.22 V [C-010].

**Standard practice.** P-19: compare stripe positions with AFM, SEM or lithography layout.

**Strongest reading.** Small quenched variations in local density or coupling, amplified near depletion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5e, S20–S24; C-005; C-010
- **Would settle it:** Post-measurement imaging of the stripe locations, or an array rotated 90° on the wafer.
- **Summary:** Quenched variation is supported; a random impurity origin is not tested.

### E-08: quantum phase slips drive the anomalous metal

**Claim (verbatim).** "…which we attribute to a proliferation of quantum phase slips driven by density inhomogeneity in the 2DEG." (pp. 12–13)

**Internal evidence.** No phase-slip signature, temperature law, or current dependence is reported. The evidence is co-occurrence (E-05).

**Literature.** Heating and nonequilibrium effects are a documented competing source of resistance saturation [C-003, C-004].

**Alternatives.** Elevated electron temperature in the weak stripes; thermally activated vortex motion with a small barrier; classical series and parallel resistance of an inhomogeneous film at finite electron temperature.

**Standard practice.** P-10, P-17.

**Strongest reading.** Finite resistance and inhomogeneity co-occur; phase slips are a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: pp. 11–13
- **Would settle it:** Electron thermometry plus Rs(T, I) showing the quantum phase-slip form.
- **Summary:** No observation is specific to quantum phase slips.

### E-09: quantum fluctuations amplify inhomogeneity and produce the metal

**Claim (verbatim).** "quantum fluctuations that … amplify inhomogeneity near the superconductor-insulator transition, producing anomalous metal behavior." (Abstract)

**Internal evidence.** No measurement varies quantum fluctuations or shows that inhomogeneity exceeds what density disorder gives. The causal direction from inhomogeneity to resistance is a correlation.

**Literature.** As E-08 [C-003, C-004].

**Alternatives.** Classical amplification: the steepening of ρs0(Vg) near depletion (E-07) magnifies quenched variations about tenfold or more. The slope is the measured one, so it could itself contain a fluctuation contribution; it shows that the contrast needs no separate amplification, not that its origin is classical.

**Authors' best reply.** The text words the role of fluctuations as "may … amplify" (p. 13), and its own "simplest interpretation" of the maps is density inhomogeneity (pp. 11–12), with phase slips nucleating in weak regions. That account supports inhomogeneity from disorder (E-07), not amplification by quantum fluctuations, which the abstract states without "may".

**Standard practice.** P-7, P-10, P-11.

**Strongest reading.** Inhomogeneity and anomalous-metal transport appear together near depletion.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract, pp. 11–13; C-010
- **Would settle it:** Show contrast exceeding that predicted from the measured ρs0(Vg) slope and an independent disorder estimate, and a signature specific to quantum fluctuations.
- **Summary:** A classical route to the same contrast is open and the causal link is untested.

### E-10: ρs vanishes near RN ≈ RQ

**Check.** Figs. 4c–d and S12 show ρs0 leaving the noise near the gate value where RN ≈ 6.45 kΩ for b = 200 and 300 nm; "close to" matches the data's precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for the two arrays with complete transport characterization.

### E-11: transport insensitive to source-drain current

**Claim (verbatim).** "the observed anomalous metal transport in our system is largely insensitive to the magnitude of the source-drain current in the range studied here." (p. S10)

**Internal evidence.** The cited figures show maps at different currents (13, 14) and Rs(T) at one current each. No Rs at two currents is shown. The SI (p. S11) says V–I measurements did not change when the SQUID was grounded and moved away; that tests heating by the SQUID, and the curves are not shown. Fig. S12 mentions that some curves were taken below 1 nA, without a comparison.

**Literature.** The contrasting work finds the anomalous metal hotter and more susceptible to heating [C-003].

**Alternatives.** Current heating cannot be assessed from what is shown.

**Standard practice.** P-17: dV/dI or Rs(T) at several currents.

**Strongest reading.** Image structure is insensitive to current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. S10, Figs. 13, 14, S12
- **Would settle it:** Rs versus current in the anomalous-metal regime.
- **Summary:** The transport comparison is not shown.

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05
- Registry changes made in this phase: none
