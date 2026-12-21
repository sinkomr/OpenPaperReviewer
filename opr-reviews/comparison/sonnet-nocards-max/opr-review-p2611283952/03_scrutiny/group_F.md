# Phase 3, Group F: XPCS observations

Passages re-read before judging: Sec. II (Methods), Sec. IV.C, IV.C.1, IV.C.2 (pp. 6-8), Fig. 4 (panels c-j re-viewed as images), SM Sec. I and SM Figs. 6-11. Sources opened for this group: [48] (C-005), [53] (C-006). Numbers marked "my recomputation" use the values printed in the paper or its SM figures and the stated assumptions (1800 frames at 1 Hz; 75 micrometre pixels at 1.5 m; 1.105 Angstrom).

### F-01: thermal fluctuations drive the temporal evolution of domain walls

**Claim (verbatim).** "In thermodynamic equilibrium, thermal fluctuations drive the temporal evolution of these domain wall boundaries." (Sec. IV.C, p. 6; SM Sec. I)

**Internal evidence.** Asserted. SM Sec. I justifies a time-averaged background because "the sample remains at equilibrium, such that the overall scattering intensity remains stationary"; a stationary mean intensity does not show a stationary speckle pattern. The Methods give a closed-cycle cryostat, one hour of equilibration and a 50 micrometre focused beam at the Ir L3 resonance. No attenuated-beam series, repeat run, static reference or two-time map is reported.

**Literature.** Shpyrko et al. [48] (C-005) showed from a static lattice Bragg speckle pattern that their instrument and sample were stable over 5 h, noting that drift "would inevitably cause changes" in both speckle patterns. Chen et al. [53] (C-006) used a specular reflection as a static reference and found the domains static for 2.75 h.

**Alternatives.** Beam heating or damage at resonance; temperature drift or cooler oscillation (near T3D the (3 2 -4) intensity changes strongly with temperature, so a millikelvin drift would modulate the speckle); mechanical drift; ageing after the one hour equilibration. The near-static curves at 170-190 K (Fig. 4(h) inset) show that the setup was stable there, which argues against a global instrument drift but not against thermal drift near 200-220 K.

**Standard practice.** A static reference under identical conditions, an attenuation series and repeated runs (P-6, P-7, P-29, P-30).

**Strongest reading.** The paper records speckle time series at nominally constant conditions; that their decay is equilibrium thermal evolution of domain walls is assumed.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, p. 6; SM Sec. I; Fig. 4(e-j); C-005; C-006
- **Would settle it:** A beam-attenuation series, repeat runs, and a static reference (structural Bragg peak or specular reflection) measured under the same conditions, showing the decay is not drift or beam driven.

### F-02: two timescales for (1 2 0) at 100 K

**Claim (verbatim).** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes." (Sec. IV.C, p. 6; Fig. 4(e-g); SM Fig. 7)

**Internal evidence.** Fig. 4(e-g) shows two-step decays in all three regions: a fast step of about 12-15 s with amplitude 0.2, 0.5, 0.6 (Q1-Q3) and a slow step with fitted times of about 3000, 1500 and 950 s. The slow times are about 1.7, 0.8 and 0.5 times the 1800 s record (Q1 to Q3), and the slow amplitudes are the plateaus left after normalising with the assumed baseline (B-05). Point scatter in the long-delay decade, where the slow step lies, is about 0.1 (Q3). The decay is complete only in the last decade of the window.

**Literature.** Shpyrko et al. [48] (C-005) also fit two exponentials with a common compressed exponent, the fast one carrying only 0.03-0.10 of the weight.

**Alternatives.** A single heterogeneous process with a broad distribution of times, or a fast step caused by instrument or beam fluctuations; no static reference excludes the latter (P-29).

**Standard practice.** A record several times the slowest time, the baseline fitted freely, and a static control (P-3, P-9, P-10, P-33).

**Strongest reading.** Two steps are visible in the ISF at 100 K, with fast time near 13 s and a slow time of the order of the whole record.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, p. 6; Fig. 4(e-g); SM Fig. 7; C-005
- **Would settle it:** A longer record (several times the slow time) with a static-reference control, fitted with the baseline free.

### F-03: fast and slow weights shift between Q1 and Q3

**Claim (verbatim).** "Modeling the corresponding |F (q, τ )|2 curves using a double-stretched-exponential function reveals a systematic redistribution of the relative contributions of the two relaxation channels, with the fast component becoming increasingly dominant over the slow component as the wave vector shifts from Q1 to Q3" (Sec. IV.C.1, p. 8; Fig. 4(e-g))

**Internal evidence.** The ISF plateaus after the fast step are read from Fig. 4(e-g) as 0.8, 0.48 and 0.37 for Q1, Q2 and Q3, with the fast weights 0.2, 0.5 and 0.6: the change is much larger than the scatter (about 0.1). It rests on three regions of one profile at one temperature.

**Literature.** [48] (C-005) is the cited source for the two-exponential form.

**Alternatives.** Regions differ in count rate and in the mixture of domain populations, which also changes the apparent amplitudes; this is the point of G-01 and does not alter the description.

**Standard practice.** Repeats and a wider set of Q regions (P-3, P-10, P-20, P-33); a trend over three regions is a modest basis but suffices for a description.

**Strongest reading.** In the plotted ISFs the fast-decay weight rises and the slow plateau falls from Q1 to Q3.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.1, p. 8; Fig. 4(e-g)

### F-04: exponent gamma greater than 1 in all cases

**Claim (verbatim).** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function." (Sec. IV.C, p. 7; Fig. 4(j); Sec. V, p. 9 (average gamma about 1.8))

**Internal evidence.** Fig. 4(j): (1 2 0) fast 2.45 (large error bar), 1.27 and 1.35 (error bars near 0.15), slow 1.52, 1.67 and 2.15; (3 2 -4) 1.95, 1.97, 1.72 and 2.09 (about +/-0.03; SM Fig. 11 prints +/-0.027, 0.019, 0.018 and 0.020); the mean is the quoted 1.8. As fit outputs all exceed 1, the lowest two only marginally. The supplementary 200-205 K fits (SM Fig. 6) give 1.88 +/- 1.88, 3.5 +/- 1.45, 2.25 +/- 0.15, 1.30 +/- 0.67, 2.19 +/- 0.92, 1.10 +/- 0.99 and 3.0 +/- 14.5, with times at round values (35.000, 2000.000 s): parameters pinned at their limits, errors as large as the values. The inputs are intensities from which a background image was subtracted and which were shifted by their minimum (SM Sec. I), with contrast of 0.3-1.2 percent (SM Fig. 9) and g2 - 1 at 205 K flat within +/-0.004.

**Literature.** Chen et al. [53] (C-006) compute g2 from the full intensity "because unreliable results can occur with background-subtracted intensities". Shpyrko et al. [48] (C-005) report compressed exponents of about 1.5 and secure them with a static Bragg-speckle reference.

**Alternatives.** Steady sample or beam drift gives a Gaussian decay (gamma = 2), which is where most of the (3 2 -4) values lie (1.7-2.1); thermal drift near a transition; correlation of gamma with baseline and time when the decay sits in the last decade of the record.

**Standard practice.** Correlate full (not background-subtracted) intensities; run the same pipeline on a static signal; report gamma with bounds and systematics (P-6, P-10, P-29, P-30, P-31, P-33).

**Strongest reading.** Fits of the displayed curves return gamma between 1.27 and 2.45; the compressed shape is a fit result under this processing, not yet shown to belong to the sample.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, p. 7; Fig. 4(j); SM Sec. I; SM Figs. 6, 9; C-005; C-006
- **Would settle it:** Repeat the correlation without background subtraction and offset shifting, with a static reference, and show gamma on drift-controlled data.

### F-05: (3 2 -4) nearly static at 170-190 K, then decorrelation on warming

**Claim (verbatim).** "The temperature-dependent dynamics associated with 3D magnetic order, probed within the high-intensity ROI (85th–98th percentile), exhibit nearly static |F (q, τ )|2 at 170–190 K, with relaxation times exceeding the experimental window (∼ 103 s), followed by pronounced decorrelation upon warming toward T2D−3D (Fig. 4(h))." (Sec. IV.C.2, p. 8; Fig. 4(h); SM Figs. 9-11)

**Internal evidence.** The Fig. 4(h) inset shows the ISF at 170 and 180 K near 0.95-1.0 over the whole record and at 190 K about 0.85 at 1500 s; at 200-220 K the ISFs fall to zero within the window. The statement of "relaxation times exceeding the experimental window" is an extrapolation from these. The static curves also show that the setup is stable at those temperatures, which bears on F-01.

**Check.** Consistent between Fig. 4(h), its inset and SM Figs. 9-11.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-06: gamma of 1.7-2.1 for (3 2 -4)

**Check.** Fig. 4(j) and SM Fig. 11 give 1.95, 1.97, 1.72 and 2.09 with uncertainties of 0.02-0.03, matching the stated range; these are single-component fits (a = 1), called a stretching exponent alpha in the SM caption. The numbers are fit values with the processing caveats of F-04 (including that gamma near 2 is also the signature of steady drift).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-07: tau increases toward T3D, critical slowing down

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2, p. 8; Fig. 4(i))

**Internal evidence.** SM Fig. 11 gives tau = 217.5, 361.3, 399.7 and 658.5 s at 200, 210, 215 and 220 K, that is 12-37 percent of the 1800 s record; the curves at 170-190 K are static (tau above the window). So tau is non-monotonic: static at 170-190 K, fastest near 200 K, then rising. By my recomputation a power law tau proportional to |T3D - T|^s through the four points gives s = -0.43 (T3D = 222 K), -0.66 (225 K), -0.79 (227 K), -0.97 (230 K) and -1.52 (240 K), with log residuals 0.065-0.089, and an Arrhenius form fits as well (residual 0.094): four points cannot select either. Close to T3D the intensity is small, and the paper itself warns that fitted parameters become less reliable at 200 K and above.

**Literature.** [48] (C-005) finds tau increasing on cooling, thermally driven; no source is cited for critical slowing here.

**Alternatives.** Thermally activated slowing on cooling plus a separate effect near 220 K; fit parameters (baseline, amplitude, tau) correlated at low count rates; thermal drift near the transition. A critical divergence would give a peak at T3D with a fall on both sides, not a rise from a minimum at 200 K to static behaviour below 190 K.

**Standard practice.** Many temperatures on both sides of T3D with repeats, a fit of tau against |T - T3D| with T3D measured independently, and the exponent compared with dynamic scaling (P-3, P-29, P-32, P-33).

**Strongest reading.** tau extracted from single-component compressed fits rises from 217 to 658 s between 200 and 220 K; the four-point trend does not establish critical slowing down.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.2, p. 8; Fig. 4(i); SM Fig. 11; C-005
- **Would settle it:** tau on a fine temperature grid on both sides of T3D with repeats, showing a peak at T3D and scaling with |T - T3D|.

### F-08: (3 2 -4) timescales and exponents comparable to the 3D-like (1 2 0) channel

**Claim (verbatim).** "The characteristic relaxation times (τF ) and compressed-exponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection, despite their different scattering geometries and sensitivities to magnetic correlations." (Sec. IV.C.2, p. 8)

**Internal evidence.** (3 2 -4): tau 217-658 s and gamma 1.7-2.1 at 200-220 K. (1 2 0) slow, 3D-like channel at 100 K: tau about 950-3000 s and gamma 1.5-2.15. The exponents agree; the times differ by a factor of 1.4-14, at temperatures 100 K apart, and the 100 K times are 0.5 to 1.7 times the record. No XPCS of (3 2 -4) at 100 K or of (1 2 0) at 200-220 K with reliable fits is shown for a like-for-like comparison (the SM 200-205 K fits of (1 2 0) are not constrained, see F-04).

**Standard practice.** Compare at common temperatures (P-3, P-9, P-33).

**Strongest reading.** The exponents are similar and the times are of the same broad range of 10^2-10^3 s.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.2, p. 8; Fig. 4(e-j)
- **Would settle it:** (3 2 -4) and (1 2 0) measured at the same temperatures and conditions.

### F-09: XPCS reveals multiscale, temperature- and wave-vector-dependent dynamics

**Claim (verbatim).** "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics" (Abstract, p. 1; Sec. IV.C, pp. 6-8; Fig. 4)

**Internal evidence.** The ISFs differ among three regions of one profile at 100 K (F-03) and among four temperatures for (3 2 -4) (F-07), and static behaviour is seen at 170-190 K, so the data do differ with T and Q. "Multiscale" rests on two fit times (about 13 s and 10^3 s), the second of the order of the record length. No q-scaling of tau (a test the cited soft-matter models require, G-07), static reference, repeat run or attenuation test is shown; three regions inside one Bragg peak are not independent wave vectors of one process.

**Literature.** [48] (C-005) established compressed dynamics for a magnetic domain pattern with such controls.

**Alternatives.** The differences may reflect changing mixtures of populations, count rates and baselines rather than q- and T-dependent relaxation (F-01, F-04, B-05).

**Standard practice.** Controls for drift and beam effects, repeat measurements, a set of wave vectors for each reflection, and a common temperature set (P-6, P-11, P-18, P-29, P-30).

**Strongest reading.** The ISFs differ between Q regions at 100 K and between temperatures for (3 2 -4); that these are equilibrium dynamics of the sample over multiple scales is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 1; Sec. IV.C, pp. 6-8; Fig. 4
- **Would settle it:** Static-reference and repeat controls with q-scaling of tau over several wave vectors and temperatures for the same reflection.

## Group F summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-03, F-04, F-06, F-08
- Registry changes made in this phase: none

