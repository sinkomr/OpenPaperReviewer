# Group E: XPCS dynamics (observations)

Citation ids used: C-003 Shpyrko et al. 2007 [48] (full text read, arXiv cond-mat/0702265); C-009 Dean et al. 2016 [50] (abstract read in Phase 7).

Facts used throughout this group (from the paper PDF and the SM): (1,2,0) and (3,2,-4) have h + k + l odd, so they are magnetic reflections in the body-centred cell; the series length is 1800 s at 1 Hz; the raw speckle contrast g2(1) - 1 is 0.003 to 0.02 at 100 and 200 K (SM Figs. 7, 8); SM Fig. 9 gives g2(1), contrast β and baseline g2(∞) = 1.0847, 1.0728, 1.0039, 1.0021 at 200, 210, 215, 220 K; SM Sec. I describes a background subtraction and a shift by the minimum before the correlation is computed.

### E-01: the baseline g∞ taken as unity

**Claim (verbatim).** "the asymptotic baseline g∞ is taken to be unity for simplicity" (Sec. IV C, p. 6; SM Sec. I)

**Internal evidence.** The sentence applies to curves with no plateau, which is the case for the 100 K slow channels (Fig. 4e, SM Fig. 7). Where a plateau is reached (SM Fig. 9d to 9g) the measured baselines are 1.0847, 1.0728 (200, 210 K) and 1.0039, 1.0021 (215, 220 K), i.e. up to 8 % above 1 and of different size at adjacent temperatures, with contrasts β of 0.0089, 0.0118, 0.0026, 0.0054. The baseline excess is 10 times the contrast at 200 K, so the normalization of g2 is not the standard one; the preprocessing of SM Sec. I (subtracting a smooth background estimated with a Savitzky-Golay filter and shifting by the minimum) can change both. The ISF is |F|² = (g2 - g∞)/β, so an unverified g∞ = 1 changes τF and γ of the slow channel, which decays only to about 0.5 within the window (Fig. 4e).

**Literature.** C-003 used a double exponential with a stretching exponent on the normalized correlation and gave the amplitude as a fit parameter.

**Alternatives.** None; this is a processing step.

**Standard practice.** Show the effect of fixing or freeing g∞ and β on τF and γ (P-9, P-11, P-28).

**Strongest reading.** For the curves that reach a plateau the baseline is measured; for the 100 K slow channels it is assumed, and its effect on the fitted parameters is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; SM Sec. I; SM Fig. 9; Fig. 4e
- **Would settle it:** refit the 100 K ISF with g∞ free, and with other background treatments, and report γ and τF.
- **Summary:** an assumption that fixes the slow-channel parameters, with measured baselines elsewhere up to 8 % above unity.

### E-02: two timescales in the (1 2 0) dynamics at 100 K

**Check.** The ISFs of Fig. 4(e to g) show a first, fast drop (about 0.2, 0.5 and 0.6 of the ISF in Q1, Q2 and Q3, by 20 to 50 s) and a slow decay not finished at 1800 s; the raw g2 curves of SM Fig. 7 show the same shape in the central ROI. The scatter of the ISF points is ± 0.1 to ± 0.15, smaller than the fast step in Q2 and Q3, and comparable with it in Q1. The observation of a two-step ISF is therefore a feature of the processed data. Whether both steps are sample dynamics is not tested (E-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a two-step ISF is visible in the processed data; its attribution is judged in E-08.

### E-03: the fast channel gains weight from Q1 to Q3

**Check.** The fitted fast-component amplitudes rise from about 0.2 (Q1) to 0.5 (Q2) to 0.6 (Q3) (Fig. 4e to 4g, values read ± 0.05). The statement is a description of fit amplitudes and holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the fast fraction rises across the three regions in Fig. 4.

### E-04: the regions Q1, Q2, Q3 correspond to 3D, mixed and 2D

**Claim (verbatim).** "the low-Q region (Q1 ) is primarily sensitive to 3D correlations … captures more 2D-like correlations, and the center (Q2 ) represents a mixed regime" (Sec. IV C 1, p. 8)

**Internal evidence.** The two components are centred about 0.09 deg apart in ω (Fig. 1g), equal to the scale bar of 0.004 Å^-1 in Fig. 4(d), and each is 0.07 to 0.10 deg wide (Fig. 2b), so they overlap strongly. In Fig. 4(c) the 2D (orange) share is small even at the high-Q side. The three ROIs are small blocks of a peak about 15 pixels wide (SM Fig. 7), so every ROI contains both. No fraction of 2D intensity per ROI is computed to compare with the fast-channel amplitudes (0.2, 0.5, 0.6). The static decomposition is cited to "SM Fig. S6" (p. 8), but SM Fig. 6 shows 200 and 205 K profiles; the 100 K decomposition is in Fig. 1(g) (110 K) and SM Fig. 4a. The 3D dominance at low temperature is supported (Pk2 is the larger peak in Fig. 1g).

**Literature.** None needed.

**Alternatives.** The fast and slow channels could be two populations independent of the 2D/3D labels, such as different crystal blocks with different pinning, or a position-dependent drift of the speckle across the detector.

**Standard practice.** Compute the intensity fraction of each component in each ROI and compare with the amplitudes (P-8, P-22).

**Strongest reading.** Q1 is weighted toward Pk2 and Q3 toward Pk1 in the static profile; all ROIs contain both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; Fig. 2b; Fig. 4c, 4d; p. 8; SM Fig. 6; SM Fig. 7
- **Would settle it:** the Pk1 and Pk2 fractions per ROI from the static profile, set against the fitted fast amplitudes.
- **Summary:** the regions overlap; the 2D and 3D weights per region are not computed.

### E-05: timescales of about 10^3 s and 10^1 s

**Claim (verbatim).** "A slow relaxation channel (∼ 103 s) … a faster channel (∼ 101 s)" (Introduction, p. 2)

**Internal evidence.** Fig. 4(i): fast τF about 13 to 16 s (all ROIs); slow τF about 2900 s (Q1), 1500 s (Q2), 950 s (Q3). The window is 1800 s. The Q1 value is 1.6 times the window and the ISF there has fallen only to about 0.5 at the end (Fig. 4e); Q2 and Q3 are inside it. With a decay incomplete in the data, τF and γ are strongly correlated, and the data at the longest lags average the fewest frame pairs (scatter ± 0.2 at τ > 1000 s in Fig. 4f, 4g). The order of magnitude is right; the values are extrapolations at Q1.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** The longest delay used in a fit should be well inside the series (P-28).

**Strongest reading.** The fast channel is near 10 s and the slow channel is of order 10^3 s, with the Q1 value extrapolated beyond the window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e to 4g, 4i; p. 3 (1800 s)
- **Would settle it:** a longer series, or fits restricted to delays below 600 s with the uncertainty of each.
- **Summary:** correct in order of magnitude; the slowest time lies beyond the window.

### E-06: γ > 1 in all cases

**Claim (verbatim).** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function." (Sec. IV C, p. 6; Fig. 4j)

**Internal evidence.** Fig. 4(j): (3 2 4̄) at 200 to 220 K, γ = 1.95, 1.97, 1.72, 2.10 with small errors (SM Fig. 11 gives 1.95, 1.97, 1.72, 2.09 with errors of 0.02 to 0.03 for a single stretched exponential); the flat-then-sharp-drop shape is clear in Fig. 4(h). For (1 2 0) at 100 K: fast channels 2.45 (error bar up to about 3.1), 1.27 and 1.33, slow channels 1.52, 1.66, 2.15. The two fast channels in Q2 and Q3 are at most about 2σ above 1 (error ± 0.13), and the fast Q1 value is nearly unconstrained; so "all the cases" holds for the (3 2 4̄) and for most of the (1 2 0) channels, but not with the same confidence. Fits use two stretched exponentials (five or more free parameters) on ISFs whose scatter is ± 0.1 to ± 0.15, with the baseline assumed (E-01). Compressed shapes are also what steady drift or vibration gives (Gaussian decay, γ = 2); the paper shows no control against it (E-08).

**Literature.** C-003 also finds a compressed exponent, about 1.5 below 100 K in Cr, using a stability control (a lattice Bragg speckle static for 5 h).

**Alternatives.** Instrumental drift, vibration or beam motion; pre-processing artefacts; a baseline error.

**Standard practice.** Fit uncertainties that cover the baseline choice, and a control with no dynamics (P-3, P-9, P-27, P-28).

**Strongest reading.** The ISFs as processed are compressed: γ = 1.7 to 2.1 for (3 2 4̄) at 200 to 220 K, and γ above 1 in the slow channels and at about 2σ in the (1 2 0) fast channels at 100 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4h, 4j; SM Fig. 11; SM Fig. 9; C-003
- **Would settle it:** the (1 2 0) ISFs refitted with γ confidence intervals including the baseline choice; and a static-reflection control (E-08).
- **Summary:** compressed for (3 2 4̄); for the (1 2 0) fast channels, γ > 1 holds at about 2σ or less.

### E-07: the average γ

**Check.** The mean of the ten plotted values (2.45, 1.27, 1.33, 1.52, 1.66, 2.15, 1.95, 1.97, 1.72, 2.10) is 1.81, matching "⟨γ⟩ ≈ 1.8". An unweighted mean includes the poorly constrained fast Q1 value, which does not alter the figure to within the rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the average of the plotted values is 1.81.

### E-08: γ > 1 signifies correlated collective dynamics

**Claim (verbatim).** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics" (Sec. IV C 1, p. 8)

**Internal evidence.** γ > 1 rules out a single simple exponential with a distribution of Brownian-like relaxation. It does not tell collective motion of domain walls from a slow steady drift of the sample, cryostat or beam (which gives a Gaussian ISF, γ ≈ 2): ISFs with γ ≈ 2 are the rule here (Fig. 4j). The paper shows no stability control: no lattice (charge) reflection, no off-resonance measurement and no variation of flux. In SM Fig. 4b the (3 2 4̄) rocking profile shifts by about 0.2 deg between 100 and 210 K, from a change of orientation or of which domains dominate; the paper does not say which, and drift of a fraction of the peak width during a series would change speckle intensities. The wave-vector dependence of the rate, the test for ballistic motion (rate proportional to Q), is not examined: Q1 to Q3 span only a few 10^-3 Å^-1 within one Bragg peak. Beam heating is not tested (no flux dependence).

**Literature.** C-003 (Cr): "drift of the x-ray beam or the cryostat ... would inevitably cause changes in both the CDW and (200) Bragg speckle", and the lattice Bragg speckle was "static over 5 hrs indicating the high level of stability".

**Alternatives.** Drift and vibration; beam heating; non-stationary incident intensity.

**Standard practice.** A comparison speckle with no expected dynamics, and a flux test (P-6, P-27, P-29, P-30).

**Strongest reading.** γ > 1 excludes simple diffusion; a collective origin is a hypothesis that the data do not separate from instrument drift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4j; p. 6 to 8; SM Fig. 4b; C-003
- **Would settle it:** the speckle of a charge reflection (for example a structurally allowed Bragg peak) recorded for 30 min at the same temperatures.
- **Summary:** no control separates collective dynamics from drift.

### E-09: the (3 2 4̄) ISF is static at 170 to 190 K

**Check.** Fig. 4(h) inset: ISF remains between 0.8 and 1.0 at 1800 s for 170, 180 and 190 K (190 K reaches about 0.8). SM Fig. 9(a to c): g2 flat to within 0.002 at 170 to 190 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** nearly no decay within the window at 170 to 190 K.

### E-10: γ ≈ 1.7 to 2.1 for (3 2 4̄)

**Check.** Fig. 4(j) shows 1.95, 1.97, 1.72, 2.10; SM Fig. 11 gives 1.95, 1.97, 1.72, 2.09 with errors of 0.02 to 0.03 (statistical). The statement is a fit result and holds. The interpretation "strongly jammed" is judged in E-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the fitted values agree between Fig. 4j and SM Fig. 11.

### E-11: critical slowing down

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV C 2, p. 9)

**Internal evidence.** Four temperatures: τF = 220, 360, 400, 650 s at 200, 210, 215, 220 K (Fig. 4i; SM Fig. 11: 218, 361, 400, 658 s). They rise monotonically with T. There is no measurement at or above T3D, so no maximum, divergence or fall can be seen; no dynamical exponent z or a divergence temperature is fitted. At 170 to 190 K the decay is complete beyond 1800 s (E-09), then τF is 220 s at 200 K: the relaxation becomes at least eight times faster between 190 and 200 K, so τF is not monotonic over 170 to 220 K, which a thermally activated process would also give. The (3 2 4̄) intensity falls to about 17 to 28 % of its 100 K value at 210 to 220 K (Fig. 2a inset), reducing statistics, and the baselines treated differently at 200 and 210 K against 215 and 220 K (E-01) bear on the comparison. The paper says that above 200 K the reliability of the (1 2 0) fits is reduced (p. 8).

**Literature.** [34] and [35] cited for it were not opened.

**Alternatives.** Thermally activated domain-wall motion with an increasing barrier; a change in the scattering volume with intensity; temperature-dependent normalization.

**Standard practice.** Critical slowing down needs τ(T) on both sides of the transition fitted with a power law (P-12, P-13).

**Strongest reading.** τF increases from 220 s to 650 s between 200 and 220 K as T3D is approached; this is what critical slowing down would give, and not distinguished from other causes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h, 4i; SM Fig. 9; SM Fig. 11; Fig. 2a inset
- **Would settle it:** τF(T) from 215 to 235 K in 1 to 2 K steps, with a power-law fit and its exponent.
- **Summary:** four points below T3D, none above, no scaling fit.

### E-12: relaxation of (3 2 4̄) compared with the 3D channel of (1 2 0)

**Claim (verbatim).** "The characteristic relaxation times (τF ) and compressedexponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection" (Sec. IV C 2, p. 9)

**Check.** τ for (3 2 4̄) is 220 to 650 s at 200 to 220 K; the 3D-like channel of (1 2 0) is 950 to 2900 s at 100 K. These differ by factors of 1.5 to 13 and are from temperatures 100 to 120 K apart, with γ of 1.7 to 2.1 against 1.5 to 2.15. The comparison across temperature and reflection supports the same order of magnitude at most; a common mechanism "owing to the inter-layer coupling" is a conjecture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i, 4j
- **Would settle it:** both reflections at the same temperatures.
- **Summary:** values compared at temperatures 100 K apart.

### E-13: temperature- and wave-vector-dependent, multiscale dynamics

**Check.** Temperature dependence exists for (3 2 4̄) at 170 to 220 K (four with measurable decay) and for (1 2 0) the two-channel decomposition exists only at 100 K, with one other pair of temperatures, 200 and 205 K (SM Fig. 6): at 205 K g2 is at the noise level, and at 200 K the ISFs are noisy (scatter about ± 0.2), fitted with exponents uncertain by 0.7 to 1.9 and plateaus above 1, so the paper itself calls the fits less reliable there (p. 8). Wave-vector dependence is three regions of one peak. The summary is accurate if read as these limited sets; it does not mean a mapped dependence.

- **Headline:** no (a summary of E-03, E-05 and E-11, which carry the weight)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; SM Fig. 6
- **Would settle it:** the (1 2 0) channels at several temperatures with usable contrast.
- **Summary:** few temperatures and three regions of one peak.

### E-14: consistency with time-resolved RIXS [50]

**Claim (verbatim).** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]." (Sec. IV C 1, p. 8)

**Check.** The abstract of [50] was opened in Phase 7 (C-009; ultrafast magnetic resonant inelastic X-ray scattering at a free-electron laser after photo-doping): "These two-dimensional (2D) in-plane Néel correlations recover within a few picoseconds, whereas the three-dimensional (3D) long-range magnetic order restores on a fluence-dependent timescale of a few hundred picoseconds." The result the paper attaches to [50], that 2D in-plane correlations recover faster than 3D order, is what the abstract reports. But it is a non-equilibrium recovery over picoseconds after photo-excitation, against an equilibrium speckle series of 1800 s with channels of about 10 s and 10^3 s, so "consistent" can refer only to the ordering (2D faster than 3D); it is not independent evidence for assigning the XPCS channels (F-01). Only the abstract was read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** the full text of [50] and a measurement of the 2D and 3D recovery in the same regime as the XPCS.
- **Summary:** the cited result is reported correctly, but it supports only the direction (2D faster than 3D), in a different regime.
- **Phase 7 note:** verdict changed from Cannot Evaluate (confidence Low) once the abstract of [50] was opened.

## Group E summary

- Verdicts: 5 Supported, 9 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-08, E-11 (F-01, F-02, F-06, F-07)
- Registry changes made in this phase: none
