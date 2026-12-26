# Phase 3: Group B, Dark measurements

### B-01: Frequency shift agrees with single pixel

**Check.** Fig. 2 (left) shows the J23 best-fit curve on the population medians. J23 itself could not be opened, so the curve is taken as plotted [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 left
- **Summary:** The J23 curve shown in Fig. 2 overlays the medians.

### B-02: Fit at fixed kinetic inductance

**Check.** The dotted curve follows all eight medians in Fig. 2. The fitted gap value and a residual are not printed; the expected value is about 205 micro-eV. Degeneracy of alpha and gap is stated, and HD25 reports the same degeneracy [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 left
- **Summary:** The fitted curve follows the medians; the fitted gap is not printed.

### B-03: Thermal and optical response follow Mattis-Bardeen

**Claim (verbatim).** "The thermal and optical response of the detector population is consistent with previous single-pixel measurements and can be described by Mattis-Bardeen theory under the influence of a change in Cooper pair or quasi-particle density." (Abstract; Sec. VI)

**Internal evidence.** Frequency shift: the medians follow Eq. 1 (Fig. 2 left), and the two-parameter optical model follows df/f and dx/dP (Fig. 3). Dissipation: in Fig. 2 (right) the median dQ is 0.48e-5 at 250 mK against 1.05e-5 for Eq. 2, and 1.77e-5 at 280 mK against 3.08e-5, so 54% and 43% low. The text calls this a 'significant dampening', yet the abstract and conclusion state consistency with no exception. The ratio dQ/df from Eqs. 1 and 2 is 2S1/S2, independent of alpha and gap scaling, so the fit parameters cannot absorb the gap: with f = 0.7 GHz and T = 250 mK, S1 = 0.30, S2 = 3.30, 2S1/S2 = 0.18, against about 0.08-0.10 in the data.

**Literature.** Eqs. 1-2 and S2 are the standard forms used in [C-001]. Microwave readout power changes both fres and Qi near these temperatures through a non-thermal quasiparticle distribution [C-003], so a readout-power explanation is possible.

**Alternatives.** Readout-power non-equilibrium (the paper's suggestion); a baseline loss that changes with temperature; fit systematics in Qr near bifurcation, where the tone was held. None is tested.

**Standard practice.** A power sweep at two stage temperatures would separate them (P-3, P-5).

**Strongest reading.** The frequency shift with temperature and with optical load is consistent with the single-pixel curve and with quasiparticle-density models. The quality-factor change is not described by the Mattis-Bardeen curve with these parameters.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Fig. 3; paper: Sec. III
- **Would settle it:** dQ(T) at low fixed readout power.
- **Summary:** Frequency response follows the model; the dissipation response is 40-55% below the Mattis-Bardeen prediction.

### B-04: Cause of the weak dQ evolution

**Claim (verbatim).** "We tentatively attribute this to a difference in microwave readout power, which has known non-equilibrium interactions with the quasi-particles at high densities [12]." (Sec. III, p. 3)

**Internal evidence.** No tone powers or power sweep are shown. Sec. V adds two more candidates (packaging, population averaging), so the paper itself does not settle it.

**Literature.** [C-003] shows that readout power alters the response of an Al resonator at these temperatures, which makes the mechanism plausible; it studies a different resonator at 5.3 GHz.

**Alternatives.** Packaging loss; Qr fit bias near bifurcation.

**Standard practice.** Sweep tone power (P-3).

**Strongest reading.** Readout power is a plausible, untested cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-003
- **Would settle it:** A tone-power sweep on a subset of KIDs.
- **Summary:** No readout-power data are shown; the statement is hedged.

### B-05: Stated dark loading power

**Claim (verbatim).** "At 3.5 K loading (∼ 6 × 10−13 W)" (Sec. III, p. 3)

**Internal evidence.** The lowest load in Figs. 3 and 5 is 6.44e-15 W. A value of 6e-13 W corresponds to the 6.06e-13 W point, which Fig. 5's top axis puts near 6.5 K. The exponent is evidently 10^-15: with 6.4e-15 W the quoted 9.5% photon contribution is recovered (B-06).

**Literature.** Not applicable.

**Alternatives.** None; the figures and the 9.5% figure agree with each other.

**Standard practice.** Numbers should agree across text and figures (P-6).

**Strongest reading.** The dark loading is about 6e-15 W.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. 5
- **Would settle it:** Correct the exponent.
- **Summary:** Figs. 3 and 5 put the lowest loading at 6.44e-15 W; 6.06e-13 W is the seventh load.

### B-06: Dark noise is dominated by generation-recombination

**Check.** With h*nu = 5.4e-22 J (0.81 THz), recombination factor 1.17 and efficiency 0.67, the photon NEP at 6.44e-15 W is 3.6e-18 W/sqrt(Hz), about 10% of (1.1e-17)^2 in power. The roll-off of the dark spectrum (Fig. 4) is consistent with quasiparticle-number noise, though the attribution to generation-recombination is not separately tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 4
- **Summary:** Recomputed photon fraction at 6.4 fW is about 10% in power.

### B-07: Amplifier noise contribution

**Claim (verbatim).** "There is an additional ∼ 1% contribution from amplifier-injected noise which we determine via the ratio between amplitude and phase noise." (Sec. III, p. 3)

**Internal evidence.** Only the method is named; no amplitude spectrum or ratio is shown. It is also not said whether 1% is in power or amplitude.

**Literature.** HD25 shows the orthogonal-quadrature spectra used for this purpose [C-001].

**Alternatives.** A larger amplifier share would lower the intrinsic GR floor.

**Standard practice.** Show the two quadratures for the representative KID (P-3).

**Strongest reading.** The amplifier share may well be small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Plot amplitude and phase spectra, and give the population distribution of the ratio.
- **Summary:** No amplitude-quadrature data are shown.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
