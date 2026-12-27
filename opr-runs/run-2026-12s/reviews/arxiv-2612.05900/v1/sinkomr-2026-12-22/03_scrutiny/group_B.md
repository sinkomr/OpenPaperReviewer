# Group B: Vertically thinned layers

### B-01: Resistances unchanged by thinning

**Claim (verbatim).** "Despite the twofold reduction in thickness, the longitudinal and Hall resistances remain essentially unchanged (Figs. SI-1a,b)." (Sec. 3.1, p. 7)

**Internal evidence.** Fig. SI-1a,b show Rxx and Rxy of the thinned 14 at.% Hall bar at 2-10 K and nothing from the 50 nm layer. The same section reports that both Γ and L densities are higher than before, so the sheet quantities cannot be assumed unchanged. The thickness is 25 nm in Sec. 2, 'roughly 20 nm' in SI-S3, and 56 nm before thinning in SI Table 1 against '50' in the text.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Before-and-after traces from sibling devices (P-6).

**Strongest reading.** The thinned device remains conducting with a two-carrier Hall shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. SI-1a,b; SI Table 1
- **Would settle it:** Overlay of Rxx and Rxy before and after etching with the geometry stated.
- **Summary:** The cited panels show only the thinned device; no unthinned trace is plotted.

### B-02: SdH persists after thinning

**Claim (verbatim).** "Well-resolved SdH oscillations persist after thinning and exhibit a larger number of oscillation periods than the previously reported 50 nm heterostructure (Fig. 2a)." (Sec. 3.1, p. 7, Fig. 2a)

**Internal evidence.** Fig. 2a shows extrema #1-#6 between 1/B = 0.12 and 0.27 T^-1 at 2-10 K, damped with temperature, and Fig. SI-1d shows the same for a thinned 12 at.% device. The comparison of period count with the 50 nm layer rests on ref 18, not re-plotted here.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** Background-subtraction artefacts are limited: the oscillations persist over several periods and recur in two wafers. The subtraction parameters are not given (P-2).

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows several temperature-damped oscillations periodic in 1/B.

### B-03: Gamma density from the 24.8 T frequency

**Claim (verbatim).** "The oscillation frequency of 24.8 T corresponds to a Γ-electron concentration of approximately 3×1017 cm-3, compared with 8×1016 cm-3" (Sec. 3.1, p. 7; SI Eq. 1)

**Internal evidence.** SI Eq. 1 uses n2D = fe/h and n3D = n2D/t with t = 20 nm: 24.8 T x e/h = 6.0e15 m^-2, /20 nm = 3.0e17 cm^-3, which reproduces the quoted value. The paper concludes (Sec. 3.2) that the Fermi surface is three-dimensional. For a spin-degenerate 3D sphere, k_F = (2eF/hbar)^1/2 = 2.75e8 m^-1 and n = k_F^3/(3 pi^2) = 7.0e17 cm^-3, 2.3 times larger. The 2D expression also omits the spin factor (spin-degenerate 2D is 2eF/h). Thickness does not enter the 3D result, so the ambiguity between 20 and 25 nm then disappears.

**Literature.** The Onsager relation and the free-electron density of a spin-degenerate Fermi sphere are textbook results; no outside source is needed.

**Weight.** The identification of a light Γ carrier rests on the thermal-damping mass (B-04), not on this number, and the density stays about 60 times below the L-valley 4e19 cm^-3.

**Alternatives.** If spin splitting were fully resolved (one spin), the 3D density would be 3.5e17 cm^-3; no splitting is reported, and g-factor or splitting data are not shown.

**Standard practice.** The density formula must match the dimensionality claimed (P-3).

**Strongest reading.** The frequency of 24.8 T is measured; the density is model dependent and about 7e17 cm^-3 for the paper's own 3D picture.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eq. 1; Sec. 3.2; Fig. 2f
- **Would settle it:** Restate densities with the 3D expression, or show quasi-2D subbands and use the 2D expression with its degeneracies.
- **Summary:** The conversion used is the 2D formula without spin degeneracy, divided by thickness; the paper's own 3D Fermi surface gives 7.0e17 cm^-3.

### B-04: Effective mass unchanged and below L

**Claim (verbatim).** "yields an average effective mass of 0.061 m0, identical within experimental uncertainty to that reported for the as-grown heterostructure18 and significantly smaller than the expected L-valley effective mass (~0.08 m0)" (Sec. 3.1, p. 8, Fig. 2b)

**Internal evidence.** Fig. 2b quotes 0.061 ± 0.01 m0. Applying the Lifshitz-Kosevich factor to the 2 K and 10 K points of single peaks (values read from Fig. 2b, ±0.1 in ln) gives about 0.085 m0 (peak 2, 6.9 T) down to 0.05 m0 (peak 5, 4.0 T), where one mass should fit all. The zero-field resistance also falls from about 360 to 280 ohm between 2 and 10 K (Fig. SI-1a); normalising dRxx by it moves the single-peak values to roughly 0.03-0.055 m0. 0.061 is 1.9 stated uncertainties below 0.08. The statement 'identical' to ref 18 could not be checked (A-06).

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** T-dependent background resistance, the parallel L channel, and the smoothed-background subtraction each change the apparent damping.

**Standard practice.** Fit of dR/R0(T), a mass for each field with its spread, and the processing stated (P-4).

**Strongest reading.** The mass is of order 0.05-0.07 m0, consistent with a light Γ carrier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. SI-1a
- **Would settle it:** Refit dRxx/R0(T) at each field and report the spread.
- **Summary:** The mass depends strongly on which peak and on how the amplitude is normalised, so ±0.01 understates it.

### B-05: Quantum scattering time and mobility

**Claim (verbatim).** "gives a quantum scattering time of τq ~ 11 ps (SI-Eq 2), corresponding to a quantum mobility of (3500 ± 600) cm² V⁻¹·s⁻¹" (Sec. 3.1, p. 8, Fig. 2c)

**Internal evidence.** Fig. 2c prints tau_q = 1.1 x 10^-13 s. e tau/m with m = 0.061 m0 gives 3170 cm^2/Vs for 0.11 ps, near the quoted 3500; 11 ps would give 3.2e5 cm^2/Vs. The mobility stands; the time in the text does not.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Correct the text to 0.11 ps.
- **Summary:** Fig. 2c gives 1.1e-13 s (0.11 ps); the text's 11 ps is 100 times larger.

### B-06: Second wafer shows the same

**Check.** Fig. SI-1d shows dRxy oscillations over 2-10 K with m = 0.044 m0 and mu_q = 2400 cm^2/Vs against 0.061 and 3500 for 14 at.%: comparable in order of magnitude. No uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Oscillations are plotted for the 12 at.% device, with m = 0.044 m0 and 2400 cm^2/Vs.

### B-07: Two-channel Hall analysis

**Claim (verbatim).** "yields an L-valley carrier concentration of 4×1019 cm-3 and a mobility of 248 cm2 V-1·s-1, consistent with previous reports of multivalley transport in high-Sn GeSn" (Sec. 3.1, p. 8, Fig. SI-1c)

**Internal evidence.** The Γ parameters are fixed at n = 3e17 cm^-3 (see B-03) and mu = 3500 cm^2/Vs, which is the quantum mobility; the transport mobility of a degenerate carrier generally differs from it. Recomputing Rxy at 9 T with t = 20 nm gives about 78 ohm for 3e17 and 87 ohm for 7e17 cm^-3; with t = 25 nm, 62 and 69 ohm (measured about 72). So the L values move with these inputs. No uncertainties are given.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Fit both carriers to Rxx and Rxy together with uncertainties.

**Strongest reading.** Hall data are two-carrier, with a dense low-mobility population of order 1e19 cm^-3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-1c; SI Eq. 3
- **Would settle it:** Joint Rxx-Rxy fit with free Γ parameters and errors.
- **Summary:** A two-carrier fit describes the Hall curve, but its fixed Γ inputs are a doubtful density and a quantum mobility used as a transport mobility.

### B-08: Longer coherence length after thinning

**Claim (verbatim).** "yields an electronic phase-coherence length of approximately 250 nm at 2 K (Fig. 2d) for both Sn concentrations, compared with ~150 nm reported for the as-grown heterostructure" (Sec. 3.1, p. 8, Fig. 2d)

**Internal evidence.** Fig. 2d shows both samples at about 270-290 nm at 2 K. The 14 at.% values are about 155 nm at 3 K and 215 nm at 4 K, which is non-monotonic, and Fig. SI-1f fits deviate from the data above 0.1 T. SI Eq. 4 converts resistance to conductance as 1/Rxx with no L/W factor and no prefactor; see D-05. The added sentence that the stronger signal makes the determination 'more robust' is not shown.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Sheet conductance, stated prefactor, fit range and uncertainties (P-7).

**Strongest reading.** Coherence lengths of a few hundred nanometres at 2 K in the thinned layers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. SI-1e,f; SI Eq. 4
- **Would settle it:** Refit sheet conductance with a free prefactor and report both parameters with errors.
- **Summary:** Plotted values are near 275 nm, the three 14 at.% points are non-monotonic, and the fit normalisation is not stated.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
