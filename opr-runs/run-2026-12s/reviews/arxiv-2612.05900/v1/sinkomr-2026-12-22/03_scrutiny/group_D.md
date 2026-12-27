# Group D: Nanowires

### D-01: Nanowire oscillations are SdH, not UCF

**Claim (verbatim).** "exhibits clear periodicity in inverse magnetic field (Fig. 3c), demonstrating that the observed oscillations originate from Landau quantization and therefore correspond to SdH oscillations rather than universal conductance fluctuations" (Sec. 3.3, p. 11, Fig. 3a-c)

**Internal evidence.** Fig. 3c shows maxima at 1/B = 0.089 and 0.150 T^-1 and one minimum at 0.116; beyond 0.18 the trace is noise. The features are symmetric in B and damp with temperature, which argues against a fixed-pattern artefact. But Fig. SI-2c (same 300 nm wire, 2500 nm spacing) has a minimum at 0.095 and a maximum at 0.12, where Fig. 3c has a maximum and minimum: the phase is inverted, and its next minimum at 0.175 implies about 12.5 T. The raw trace (Fig. 3a) has a broad 500 ohm hump at 8.5 T, where the 70 ohm 'oscillation' has a minimum, so the subtraction matters; its method for nanowires is not stated.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** Residual curvature of the smooth background, commensurability or boundary-scattering features, and large-period fluctuations.

**Standard practice.** At least three periods or a fan plot, the background procedure and its variation (P-2, P-8).

**Strongest reading.** A 300 nm wire segment shows temperature-damped magnetoresistance modulations compatible with SdH.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c; Fig. SI-2c
- **Would settle it:** Four-probe data on several segments to higher field, shown with -d2R/dB2 as well as subtracted traces.
- **Summary:** About one and a half periods after an unstated background subtraction, with a longer segment of the same wire showing opposite phase.

### D-02: SdH persists under lateral confinement

**Claim (verbatim).** "Lateral confinement further demonstrates that Γ-electron Shubnikov–de Haas oscillations persist as device dimensions approach the electronic phase-coherence length." (Abstract; Sec. 3.3; Conclusion)

**Internal evidence.** The 300 nm and 200 nm wires with 500 nm spacing show features with similar positions (maxima near 0.09 and 0.155 T^-1; Fig. 3c, SI-2e). The 200 nm traces at different temperatures disagree with each other above 1/B = 0.18 T^-1, and the 2500 nm segment of the 300 nm wire is in anti-phase (D-07). Zero-field resistance is 3.0 kohm (500 nm) and 2.95 kohm (2500 nm) for the 200 nm wire (Fig. SI-2d), and 3.4 against 4.3 kohm for 300 nm (Fig. 3a, SI-2b): resistance does not scale with length, so most of it is not the wire between the probes. Whether the oscillating carriers are inside the confined section is therefore open.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** Signal from contact regions, wider lead sections or the buffer beneath them; background-subtraction artefacts.

**Standard practice.** Four-terminal geometry, a length series and a stated probe configuration (P-11).

**Strongest reading.** Devices containing 200-300 nm wires show temperature-damped modulations compatible with SdH.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. SI-2b-e
- **Would settle it:** True four-probe measurements with several lengths and widths, to separate wire from contact and lead contributions.
- **Summary:** Oscillation-like features appear in two wire widths, but their reproducibility and their origin within the wire are not established.

### D-03: Nanowire Gamma density

**Claim (verbatim).** "The oscillation frequency of 16.2 T corresponds to a Γ-electron concentration of approximately 8 × 1016 cm-3, consistent with the … Γ-electron transport channel established in the previous sections." (Sec. 3.3, p. 11)

**Internal evidence.** k_F = (2e x 16.2 T/hbar)^1/2 = 2.22e8 m^-1; n = k_F^3/(3 pi^2) = 3.7e17 cm^-3. The quoted 8e16 is close to (fe/h)/t with t of 40-50 nm, the 2D formula without spin degeneracy (B-03). The 'consistency' with 8e16 from earlier work is therefore not established, and SI Eq. 5 inherits the value.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** Spin-resolved 3D counting would give 1.8e17, still 2.3 times the quoted value. The corrected density remains far below the L-valley 4e19 cm^-3, so the low-density character of the channel stands.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eq. 1; Sec. 3.2
- **Would settle it:** Recompute with the expression that matches the dimensionality claimed.
- **Summary:** For the 3D surface the paper argues for, 16.2 T corresponds to 3.7e17 cm^-3, 4.6 times the quoted value.

### D-04: Nanowire scattering time and mobility

**Claim (verbatim).** "yields quantum scattering times of approximately 0.25–0.28 ps at 1.6 K, corresponding to quantum mobilities approaching 3000 cm² V⁻¹ s⁻¹, comparable to those obtained for the vertically scaled heterostructures" (Sec. 3.3, p. 11, Fig. 3d)

**Internal evidence.** e tau/m with tau = 0.265 ps gives 2970 cm^2/Vs only for m = 0.157 m0, the apparent mass of Fig. 3e that Sec. 3.4 attributes to the buffer. With 0.061 m0 the same tau would give 7600 cm^2/Vs, or the same mobility a tau of 0.10 ps. The thermal factor in the Dingle fit also used some mass, which is not stated. Fig. 3d fits three points (500 nm) and four scattered points (2500 nm, from the anti-phase trace). A Dingle slope gives mu_q almost independently of the mass: the plotted amplitudes (500 nm: 73, 70, 56.5 ohm at 0.089, 0.117, 0.151 T^-1), with the thermal factor for either mass, give about 7600-9300 cm^2/Vs, not 3000. The same check on Fig. 2c gives about 2700, near its quoted 3500. SI Eq. 2 is printed with B in the numerator of the exponent, a misprint.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** Field-dependent background removal sets the apparent Dingle slope.

**Standard practice.** State the mass used; fit more periods; give the fit covariance (P-4).

**Strongest reading.** The damping suggests sub-picosecond quantum lifetimes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; SI Eq. 2
- **Would settle it:** The fitted expression, mass and parameters, with a Dingle plot of ln(amplitude/R_T) against 1/B.
- **Summary:** The quoted time and mobility match only the mass the paper calls spurious, and the plotted amplitudes imply a mobility about 2.5 times the quoted one.

### D-05: Nanowire coherence length from HLN

**Claim (verbatim).** "Hikami–Larkin–Nagaoka analysis of the weak-localization correction yields a phase-coherence length of approximately 325 nm at 1.6 K" (Sec. 3.3, p. 11; Fig. SI-3a)

**Internal evidence.** SI Eq. 4 has fixed amplitude e^2/(2 pi^2 hbar). For l_phi = 325 nm at 0.5 T it gives 0.61 in units of 2e^2/h; Fig. SI-3a shows 0.027 (ratio 0.044; for 200 nm, ratio 0.11). Using sheet conductance (L/W about 1.7) does not close the gap. The plotted fit must therefore contain an unreported scale factor of order 0.05-0.1. With such a free factor l_phi follows from the curve shape, but so small a factor shows the measured change is not that of a 2D film with the stated normalisation. Moreover l_phi > W = 300 nm, outside the 2D regime the formula assumes; the SI notes this.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** A large contact or series resistance would rescale the measured conductance change (D-02).

**Standard practice.** Report every fit parameter; use the formula that matches the regime (P-7).

**Strongest reading.** A weak-localization dip is present; the quoted length comes from a formula outside its regime with an unreported factor, and the 1D fit gives 87 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Eq. 4; Fig. SI-3a,c
- **Would settle it:** Refit with the wire's own four-probe resistance and a stated amplitude.
- **Summary:** The 2D formula as printed predicts a correction about 20 times larger than the data for this length, and the 2D condition fails.

### D-06: One-dimensional fit and crossover

**Claim (verbatim).** "the 1D model yields a smaller value of coherence length of 90-130 nm for the two nanowire devices. This observation indicates possible overlap of 2D and 1D phase-coherent transport" (Sec. 3.3, p. 11; SI-S5)

**Internal evidence.** 1D theory needs W << l_phi; the fit returns 87 nm for W = 300 nm and 141 nm for 200 nm (the text says 90-130 nm). SI Eq. 6 is a difference 1/l^2 - e^2B^2W^2/(3 hbar^2) with prefactor 2Ae^2/(hbar L); it has the wrong dimensions.

**Literature.** Ref 31 Eq. 2.20 gives dG = -(e^2/h)(g_s g_v / L) [1/l_phi^2 + e^2B^2W^2/(3 hbar^2)]^-1/2 in this form for W >> l [C-031].

**Alternatives.** None that changes the verdict.

**Standard practice.** Correct formula and a regime that is self-consistent (P-7).

**Strongest reading.** Neither limit describes the wires self-consistently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eq. 6; C-031
- **Would settle it:** Fit the 2D-1D crossover expression and state the equation actually used.
- **Summary:** The 1D result lies outside the 1D regime, the printed formula is dimensionally wrong, and text and SI give different values.

### D-07: Reproducibility across spacings and widths

**Claim (verbatim).** "Similar SdH oscillations are observed for increased contact spacings (Fig. SI-2b,c) and in 200 nm wide nanowires (Fig. SI-2d,e), confirming that this behaviour is reproducible across independently fabricated nanostructures." (Sec. 3.3, p. 11)

**Internal evidence.** Fig. 3c (500 nm): maximum at 0.089, minimum at 0.116 T^-1. Fig. SI-2c (2500 nm): minimum at 0.095, maximum at 0.120 T^-1, then minimum near 0.175. SdH phase and period are set by the carrier density, which should not invert between segments of one wire. The 200 nm segment agrees with the 500 nm data in the first periods only. A reversed sign in processing would align the first two extrema but not the third (0.175 against 0.150 T^-1); SI-S4 attributes the noisier long segment to the buffer, which would not invert a phase that all temperatures share. SI-S4 calls these 'modulations akin to SdH oscillations'.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** Different background removal in the two segments, which would itself undermine D-01.

**Standard practice.** Same frequency and phase in repeated segments (P-6).

**Strongest reading.** Some modulation is present in every segment, without a common period and phase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Fig. SI-2c
- **Would settle it:** Raw and subtracted data for all segments processed identically.
- **Summary:** The longer segment of the 300 nm wire shows extrema of opposite sign at the same fields.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
