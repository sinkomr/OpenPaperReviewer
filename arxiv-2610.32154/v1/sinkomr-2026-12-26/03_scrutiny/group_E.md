# Phase 3: Group E, Model and interpretation

### E-01: d_eff fixed at 25 nm

**Claim (verbatim).** "For the timing fits, deff is held fixed at 25 nm, motivated by the hotspot-interaction scale reported in Ref.18, with β = deff/W." (Sec. III, p. 4)

**Internal evidence.** 25 nm/3200 nm = 0.0078 and 25/6400 = 0.0039. The legend gives 0.12 and 0.06, both 384 nm. With A's T0=966 ps and γ=0.26, T0 exp[−γn/(1−nβ)] at n=5 is 37 ps for β=0.12 and 250 ps for β=0.0078; Fig. 4b shows about 40 ps. For B (γ=0.13, n=8): 496 ps against 1.25 ns; Fig. 4b shows about 0.49 ns. So the reported T0 and γ belong to the legend's β. A refit of the Fig. 4a points with 25 nm also works (rms 5.5 and 31 ps, with different T0, γ, µc), so the data do not determine β, and the trend in µn survives either way. The mechanism does not: with 25 nm, 1/(1−nβ) differs from 1 by at most 4 % (nβ = 0.039 for A at n=5, 0.031 for B at n=8), so collective redistribution contributes almost nothing and Fig. 4b-c and the listed T0, γ would all change.

**Literature.** [C-002] measured 23 ± 2 nm as a distance along a 150 nm wide wire, and states that across the wire current continuity couples hotspots at long range; it does not give a transverse blocked width.

**Alternatives.** A legend error is excluded by the arithmetic.

**Standard practice.** One stated value used throughout (P-11).

**Strongest reading.** The fits shown used d_eff near 0.38 µm; the text's statement is wrong for them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b legend; Fig. 4c; Sec. III; C-002
- **Would settle it:** State the β used and refit; show µn fits with both values.
- **Summary:** Fig. 4b gives β = 0.12 and 0.06, which is d_eff ≈ 384 nm, not 25 nm (β = 0.0078, 0.0039); the plotted fit values reproduce only with the former.

### E-02: Eq. (6) reproduces τn

**Claim (verbatim).** "Equation (6) reproduces these trends with cnuc = 7.86 and pnuc = 0.65 for Device A, and cnuc = 9.36 and pnuc = 0.54 for Device B." (Sec. IV, Fig. 3a)

**Internal evidence.** Recomputed with τ0 set by τ1: A gives 490, 163, 75, 42, 27 ps (text τ5 ≈ 34 ps); B gives 2120, 690, 306, 164, 101, 68, 49, 37 ps. τ0 comes out near 1.0 ps and should be listed. Against the Fig. 3a points (read from the figure), the large fall is followed, but A at n=2 is about 250 ps where the curve gives about 160 ps, and B at n=6-8 is below about 20 ps where the curve gives 68, 49 and 37 ps.

**Literature.** None.

**Alternatives.** Other two- or three-parameter decreasing forms would fit as well.

**Standard practice.** Report all parameters with uncertainties.

**Strongest reading.** A three-parameter form follows the overall fall of τn, not every point. This says nothing about mechanism (E-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Eq. (6)
- **Would settle it:** Show residuals (or a logarithmic axis) for Fig. 3a and report τ0.
- **Summary:** Eq. (6) follows the overall fall, but misses A at n=2 (about 250 against 160 ps) and lies several times above B at n=6-8; τ0 is not reported.

### E-03: Eq. (10) describes µn

**Claim (verbatim).** "Equation (10) describes the measured µn values with T0 = 966 ps and γ = 0.26 for Device A, and T0 = 3664 ps and γ = 0.14 for Device B." (Sec. IV, Fig. 4a)

**Internal evidence.** Fig. 4a curves track the points (B n=1 is off by about 0.15 ns, inside its bar). Reproducing them needs β = 0.12, 0.06 (E-01). µc is not listed; γ is 0.14 in text and 0.13 in Fig. 4b.

**Literature.** None.

**Alternatives.** A three-parameter monotonic form will fit most smooth decreasing sequences.

**Standard practice.** Complete parameter list (P-7).

**Strongest reading.** An exponential form in n/(1−nβ) describes µn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Refit and list β, µc, T0, γ with uncertainties.
- **Summary:** The curves follow the data, but only with β from the figure legend rather than the text; µc is not listed and γ for B is 0.13 in the legend.

### E-04: activated traversal barrier

**Claim (verbatim).** "We parameterize the effective traversal barrier as Utrav(n) = U0 (1 − α/(1 − nβ)) … Using an activated dependence" (Sec. III, Eqs. (9)-(10); Fig. 4c)

**Internal evidence.** Fig. 4c is negative from n=2 (A) and n=4 (B), down to about −2.6 kBT. With α ≈ 0.8 and β = 0.12, α/(1−nβ) exceeds 1 once nβ > 0.2, and at n=5 it is 2.0: the current in the remaining width is twice the value at which the paper says the barrier vanishes. Eq. (10) then continues exp(U/kBT) below 1. The axis also reads Udep, not Utrav. With β = 25 nm/W the barrier would instead be about 7-9 kBT and positive, with different γ.

**Literature.** The vortex-barrier picture cited [15] is not invoked for negative barriers in the paper.

**Alternatives.** Above jc the delay would be set by flux-flow or domain dynamics, not activation.

**Standard practice.** Check the validity range of the model (the paper states only nβ < 1).

**Strongest reading.** Eq. (10) is an empirical fit function; its barrier interpretation is not valid over the fitted range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (8)-(10); Fig. 4c
- **Would settle it:** A formulation valid for j_gap ≥ jc, or a fit with β such that the barrier stays positive.
- **Summary:** The fitted barrier is negative for most measured n (j_gap above jc), where a thermally activated crossing time has no meaning.

### E-05: model captures the timing trends

**Claim (verbatim).** "A phenomenological model motivated by absorption-site-dependent vortex processes and collective current redistribution captures these timing trends." (Abstract; Secs. III-IV)

**Internal evidence.** Eqs. (6) and (10) each have three or more free parameters per device and fit monotonic data. The paper says the model is not a unique microscopic decomposition. But the β in the fits differs from the text (E-01), the barrier goes negative (E-04), and the uniform-absorption assumption does not match a 0.3 µm spot (E-06).

**Literature.** Vortex-assisted detection is an established picture [C-001] notes the alternative of domain dynamics.

**Alternatives.** Rise-time shortening from multiple resistive domains gives earlier threshold crossing [C-001] and is not considered; pure n^-1/2 scaling does not match these spacings, though.

**Standard practice.** An out-of-sample test (P-6).

**Strongest reading.** The trends can be parameterised by these functions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; Sec. II; Sec. III
- **Would settle it:** Predict a dependence not used in fitting (bias, spot position, wavelength) and measure it.
- **Summary:** Two flexible empirical forms fit the two trends; the stated physical ingredients are not tested and two conflict with the paper’s own numbers.

### E-06: τn and edge absorption

**Claim (verbatim).** "In the phenomenological model, the decrease of τn reflects the increasing likelihood of photon absorption near a strip edge" (Sec. IV, p. 6)

**Internal evidence.** Sec. III assumes positions uniform across W. Sec. II gives w0 ≈ 0.3 µm: a Gaussian intensity of 1/e² radius 0.3 µm has 1D standard deviation 0.15 µm. Centred on the strip, the edges are 1.6 µm (A) and 3.2 µm (B) away, more than 10 standard deviations, so edge absorption is negligible at any n. Spot position is not stated; an off-centre spot would still give a non-uniform distribution. Sec. V discusses longitudinal spread and simulates a beam profile but does not revisit Eq. (6).

**Literature.** Edge-enhanced local detection efficiency was measured in a 150 nm wire under broad illumination [C-005].

**Alternatives.** Energy deposited, hotspot merging, or faster domain growth all shorten tails with n [C-001].

**Standard practice.** Spatial control (P-20).

**Strongest reading.** τn falls with n; its link to edge proximity is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II (w0, widths); Sec. III; C-005
- **Would settle it:** Scan the spot across the strip and across spot size at fixed n.
- **Summary:** A 0.3 µm spot covers a small part of a 3.2 or 6.4 µm strip, so absorption uniform across the width, the basis of this reading, is not the stated experiment.

### E-07: µ shifts from current redistribution

**Claim (verbatim).** "In the phenomenological model, … the continued separation of neighboring µn values is associated with current redistribution caused by multiple photon-induced hotspots." (Sec. IV, p. 6)

**Internal evidence.** The only support is a fit (Eq. 10) whose β disagrees with the text and whose barrier is negative (E-01, E-04). No waveforms, amplitudes or bias dependence are shown. The sentence is framed 'In the phenomenological model', and the paper states that the model does not identify the microscopic origin (Sec. V, last paragraph) and that the processes 'remain to be established' (Sec. VI).

**Literature.** Multiple resistive domains shorten the rise time and advance the threshold crossing [C-001].

**Alternatives.** Rise-time change, amplitude walk left by CFD, and different delays for different spot positions; nothing in the paper excludes them.

**Standard practice.** Bias series and waveforms (P-5).

**Strongest reading.** µn shifts; the cause is not identified, as the paper partly acknowledges in Sec. V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Fig. 4; C-001
- **Would settle it:** Record pulse waveforms per n and repeat at several bias currents and with fast-threshold and CFD timing.
- **Summary:** No measurement separates current redistribution from faster pulse rise, residual timing walk or other n-dependent delays.

### E-08: termination and d_eff estimate

**Claim (verbatim).** "If the highest resolved photon number Nmax marks an effective perturbed fraction of order unity, then deff ∼ W/Nmax." (Sec. V, p. 6)

**Internal evidence.** 0.64 and 0.8 µm follow arithmetically (3.2/5, 6.4/8). The paper states the condition. These values differ from the 0.38 µm used in the Fig. 4 fits and from 25 nm in the text, and with a 0.3 µm spot, 5-8 non-overlapping intervals of 0.6-0.8 µm, which together span the width W, could not all lie under the beam.

**Literature.** None.

**Alternatives.** Peak spacing falls with n and approaches the laser (<170 ps FWHM) and electronics resolution; photon pile-up into the top bin.

**Standard practice.** Width and bias dependence.

**Strongest reading.** A conditional order-of-magnitude figure, not a measured length.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Fig. 2
- **Would settle it:** Vary bias and width and see whether Nmax follows; improve timing resolution and see whether more peaks appear.
- **Summary:** The estimate is conditional on a premise that is not tested; shrinking spacing at finite timing resolution also ends a peak sequence.

### E-09: Monte Carlo beam-width result

**Claim (verbatim).** "the simulated timing structure is strongly smeared for deffMC ≲ w0, where better peak separation emerges for approximately deffMC ≳ 2w0." (Sec. V, Fig. 6)

**Internal evidence.** Fig. 6 shows smooth curves up to 1.5 w0 and clear peaks at 3 w0 and 6 w0; 2 w0 shows weak modulation. Delay law, mean photon number, jitter and overlap rule are not given.

**Literature.** None.

**Alternatives.** Outcome depends on the unstated parameters.

**Standard practice.** Method description (P-7).

**Strongest reading.** The figure illustrates that longer interaction range sharpens peaks in an undisclosed model.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. V
- **Would settle it:** Describe the simulation: delay function, photon statistics, noise, events, overlap rule.
- **Summary:** Fig. 6 shows the trend, but the simulation is not described well enough to check.

### E-10: two estimates agree at several hundred nm

**Claim (verbatim).** "Both place the effective scale relevant to the present timing picture at several hundred nanometers, larger than the hotspot interaction length of order 25 nm" (Sec. V, p. 6)

**Internal evidence.** One figure is W/Nmax, the other the range needed for a simulation to resemble the data; neither is independent of the data's peak count. The paper says they are different treatments of one picture.

**Literature.** The 25 nm value is a longitudinal length in a narrow wire [C-002].

**Alternatives.** See E-08.

**Standard practice.** Independent determination.

**Strongest reading.** Within this model, a range of order 0.5 µm is preferred.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Fig. 4b; C-002
- **Would settle it:** An independent measurement of the length, for example two-spot excitation.
- **Summary:** Both figures are assumption-driven readings of the same peak structure, and the timing fits are said to use 25 nm.

### E-11: hotspot length from literature

**Check.** [C-002] reports 23 ± 2 nm for NbN microbridges, as cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Ref. 18 reports 23 ± 2 nm; its use as a transverse width in the model is treated in E-01.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 5 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
