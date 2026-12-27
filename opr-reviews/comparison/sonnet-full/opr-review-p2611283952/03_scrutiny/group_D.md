# Group D: X-ray photon correlation spectroscopy

### D-01: Two timescales in the (1 2 0) ISF at 100 K

**Claim (verbatim).** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes." (Sec. IV.C)

**Internal evidence.** Fig. 4(e-g) show a fast drop near 10 s and a slow decay near 10^3 s, fitted with a double stretched exponential (five to six parameters) to data scattering by about 0.05-0.1 (more in Q3). The acquisition is 1800 s at 1 Hz, so a slow time of about 10^3 s is 56 % of the run and the slow decay in Fig. 4(e) is not completed in the window. The slow time and exponent are therefore poorly constrained; Fig. 4(i) has no error bars and Fig. 4(j) has them for one point. A single stretched exponential is not tested against the two-step form (P-38, P-42, P-63). An ROI containing both overlapping peaks (B-09) may also mix two kinds of intensity change.

**Literature.** The double form follows [48], where the fast amplitude is small and the times lie within the window [C-003].

**Alternatives.** Slow drift on a faster process; contributions of two blocks (B-09); intensity variation of beam or detector.

**Standard practice.** Lags up to a fraction of the acquisition time, error bars, a model comparison (P-63, P-44, P-42).

**Strongest reading.** The 100 K ISFs show a fast partial decay (about 10 s) and a slower one of order 10^3 s, comparable with the measurement time.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e-g), 4(i); Sec. II (1 Hz, 30 min)
- **Would settle it:** longer, repeated acquisitions with an independent baseline and error bars from resampled subsets.
### D-02: The fast component grows from Q1 to Q3

**Check.** Reading the fitted curves in Fig. 4(e-g), the fast (orange) amplitude is about 0.2 for Q1 and about 0.5 for Q2 and Q3, so a trend from Q1 toward the higher-Q regions is visible; the amplitudes are not tabulated, no uncertainties are given (P-21), and the data of Q3 scatter strongly. The three ROIs are adjacent regions of one Bragg peak, a few times the 0.004 inverse Angstrom scale bar of Fig. 4(d) at most, i.e. positions across the rocking-curve profile, not independent wave vectors.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### D-03: Slow channel tied to 3D correlations and fast channel to quasi-2D ones

**Claim (verbatim).** "slow domain-wall dynamics (∼ 103 s) has a higher contribution at the reciprocal space (Q-region) dominated by 3D magnetic correlations (green shaded profile). However, the distinct and significantly faster dynamical channel (∼ 101 s) carries greater weight in the Q-region where quasi-2D in-plane correlations dominate (orange shaded profile)." (Sec. IV.C.1)

**Internal evidence.** The assignment is made by the position of the ROI relative to the Pk1/Pk2 decomposition of the (1 2 0) profile (Fig. 4c,d) and by the trend of D-02. The decomposition of the profile (B-09) is itself a hypothesis, the weights of Pk1 and Pk2 in each ROI are not given, and the profile in Fig. 4(c) is a one-dimensional cut at 100 K. The authors state that "assigning these dual dynamical channels strictly to the intrinsic magnetic correlation dimensionalities remains highly suggestive rather than definitive", citing a convolution with magnetostructural coupling; this admission removes a quantitative basis for the sentence as written. The statement "(~10^1 s)" for the fast and "(~10^3 s)" for the slow channel rests on D-01.

**Literature.** [50] (time-resolved RIXS after photoexcitation) is cited as consistent; it reports the same ordering of recovery times of 2D and 3D correlations but at picoseconds, not seconds (C-006, ref_50): it is a very different regime and does not test this assignment.

**Alternatives.** (i) Pk1 and Pk2 are different mosaic blocks, each with its own pinning, so the ROI position selects blocks, not dimensionality; (ii) the ROI at high Q is closer to a block with a smaller intensity and so noisier; (iii) the partial spatial overlap of speckles from the two blocks in a pixel. Nothing in the paper excludes these: it has no L-resolved speckle, no scan across the specimen and no second crystal.

**Standard practice.** To tie a dynamic channel to a type of correlation one needs the correlation measured with a probe that separates them (L-dependence), and the dynamics measured as a function of the relevant variable (P-9, P-30, P-31).

**Strongest reading.** The fraction of a fast decay in the 100 K ISF changes across the (1 2 0) rocking profile; attributing the fast and slow decays to 2D and 3D correlations remains a hypothesis, as the authors say.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 4(c-g), Sec. IV.C.1 (the authors' own qualification); C-006
- **Would settle it:** XPCS along L at (1 2 L) (the 2D component is L-independent, the 3D component is not), or a position scan showing whether Pk1 and Pk2 come from different regions of the crystal.

### D-04: gamma greater than 1 in all cases

**Claim (verbatim).** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function." (Sec. IV.C)

**Internal evidence.** The fitted central values are above 1 in Fig. 4(j) (range about 1.2-3.2 with large bars on the (1 2 0) points; the paper gives the range 1.3-2.4 for 100 K). Three points limit the claim: (a) in SM Fig. 11(b) the (3 2 4̄) exponent at 210 K is 1.067 +/- 0.019, i.e. almost a simple exponential, against 1.95, 1.72 and 2.09 at the other three temperatures; (b) the ISF is (g2 - g_inf)/beta and the baselines in SM Fig. 9 are 1.0847 (200 K) and 1.0728 (210 K) with speckle contrasts of only 0.0089 and 0.0118, so the offset is 6-10 times the contrast and the ISF depends on how the baseline was set (D-08); (c) for the (1 2 0) fits the exponent is one of five or six parameters fitted to noisy curves, and the quoted bars are shown for one point only. The significance of gamma > 1 in each fit, against gamma = 1 with the same baseline treatment, is not tested (P-42, P-44).

**Literature.** Compressed exponentials in AFM-domain XPCS are reported in [48] (about 1.5) and [47] (not opened) [C-003]; in soft matter [51] [C-004].

**Alternatives.** Baseline and normalisation choices; correlated drift; the sum of two components with similar rates mimicking a compressed shape.

**Standard practice.** Free baseline or independent determination of it, confidence intervals on gamma, and the test of gamma = 1 (P-43, P-44).

**Strongest reading.** Fits of the ISFs give exponents above 1 in nearly all fits; their values are loosely constrained, and the value at 210 K for (3 2 4̄) in the SM is close to 1.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(j); SM Fig. 9 and Fig. 11
- **Would settle it:** gamma with confidence intervals from fits with a free baseline, with a stated g2 normalisation procedure and error bars from resampling.

### D-05: gamma > 1 signifies correlated collective dynamics

**Claim (verbatim).** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics [47, 49]." (Sec. IV.C.1)

**Internal evidence.** The interpretation is conventional: a compressed exponential is a non-diffusive form. Within the paper there is a partial control: the same (3 2 4̄) reflection shows static ISFs at 170-190 K for lags beyond 10^3 s (SM Fig. 9a-c: flat g2), which argues against a large slow drift of the beam or sample at those temperatures; but the decays are at 200-220 K and for (1 2 0) at 100 K, measured under different conditions, and no structural Bragg peak is recorded under the same conditions as a control. The q-dependence of tau, the diagnostic that links a compressed exponent to stress-driven ballistic motion, is not examined: the three ROIs are adjacent regions of one Bragg peak, and no tau(q) is given. The rocking curve of (3 2 4̄) moves by about 0.2 degrees between 100 and 220 K (SM Fig. 4b) and no information is given on thermal drift during a 30-minute acquisition at each temperature. The coherent focused beam at an absorption edge delivers a high dose, and beam heating or beam-induced dynamics are not discussed (P-64, an unverified judgement).

**Literature.** [48] shows a static structural Bragg speckle over 5 h as the control that attributes the superlattice speckle changes to magnetic domains [C-003]; [51] reports gamma of 1.5 together with tau varying inversely with q as the signature of stress-driven relaxation [C-004]. The papers [47, 49] could be checked only at record level (no abstract for [47]; the abstract of [49] concerns magnetite) and are unverified.

**Alternatives.** Sample and cryostat drift, thermal drift, beam heating, fit-baseline effects on gamma (D-08). The partial control at 170-190 K and the sharp onset of dynamics at 200 K argue for a physical origin for the (3 2 4̄) decays but do not establish its collective character.

**Standard practice.** A structural-peak control; tau(q); dose dependence (P-61, P-62, P-64).

**Strongest reading.** The decays are non-diffusive in shape (gamma above 1) and the static behaviour at 170-190 K makes drift in the same set-up less likely; "correlated collective dynamics" is the standard reading of such shapes, but the tests that identify the origin were not made.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: SM Fig. 9, SM Fig. 4(b), Fig. 4(e-h); C-003; C-004
- **Would settle it:** a structural Bragg speckle recorded under identical conditions, and tau as a function of q for the (3 2 4̄) reflection over a wide q range.

### D-06: gamma of about 1.7-2.1 for (3 2 4̄)

**Check.** The SM lists gamma = 1.946 +/- 0.027 (200 K), 1.067 +/- 0.019 (210 K), 1.716 +/- 0.018 (215 K) and 2.089 +/- 0.020 (220 K) (SM Fig. 11); three of four fall in 1.7-2.1, but the 210 K value does not, and no (3 2 4̄) point below about 1.5 is visible in Fig. 4(j) (the vertical axis begins near 1.15), so the two figures disagree (P-3, P-5). The fit errors of 0.02 from the least-squares covariance for single-ROI curves are too small to represent the baseline and normalisation uncertainty (D-08). The values are of the same size as in similar studies (about 1.5 in [48, 51], above 2 means sharper than a Gaussian-like decay).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### D-07: tau_F increases toward T3D, "consistent with critical slowing down"

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2)

**Internal evidence.** Four values only, at 200, 210, 215 and 220 K: tau = 217.5, 361.3, 399.7 and 658.5 s (SM Fig. 11). They rise monotonically. Recomputed with T3D = 225 K, the local log-log slopes of tau against (T3D - T) are 0.99 (200-210 K), 0.25 (210-215 K) and 0.72 (215-220 K); over the whole range the slope is 0.69 (ln 3.03 / ln 5), or 0.82 with T3D = 227 K. A single power law is not obeyed, and the exponent is not given by the paper. Below 190 K the ISF is static (tau above the 1800 s window), so tau is not monotonic over the full range: the dynamics switch on between 190 and 200 K, which indicates a thermally activated process opening up as well as any critical effect. The last point, 659 s, is 37 % of the acquisition time, and the largest taus approach the edge of the usable lags (D-01). No data above 220 K, where the divergence would be strongest, can be taken since the intensity vanishes at T3D. Critical dynamics also needs a description of how tau depends on q at the transition and an exponent z nu to compare with.

**Literature.** None opened for critical-slowing exponents; the standard expectation is a power law in (T - Tc) (reasoning; confidence Medium).

**Alternatives.** Temperature-dependent relaxation of a fixed domain pattern; fit baseline effects (D-08); changes in the number of speckles contributing as intensity falls toward T3D (the peak pixel intensity falls from about 10^4 to about 10^3 counts between 170 and 220 K, SM Fig. 10).

**Standard practice.** A power-law fit with TN scanned and an exponent with an uncertainty, on at least a decade of reduced temperature (P-28, P-63).

**Strongest reading.** For (3 2 4̄) the relaxation time rises from 220 s to 660 s between 200 and 220 K, approaching T3D, while it is static (above the window) at 170-190 K; this is the qualitative behaviour expected near a critical point but is not a power-law divergence and no exponent is extracted.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 4(i), Sec. IV.C.2; SM Fig. 9, SM Fig. 11
- **Would settle it:** tau(T) on a dense grid from 200 K to T3D with an independent baseline, and fit with a power law.

### D-08: g_inf = 1 "for simplicity"

**Claim (verbatim).** "the asymptotic baseline g∞ is taken to be unity for simplicity, in accordance to the expected normalization of the intensity autocorrelation function in the limit of complete decorrelation." (Sec. IV.C)

**Internal evidence.** SM Fig. 9 reports g2(inf) of 1.0847 (200 K), 1.0728 (210 K), 1.0039 (215 K) and 1.0021 (220 K), with contrasts beta of 0.0089, 0.0118, 0.0026 and 0.0054. At 200-210 K the offset (0.073-0.085) is 6 to 10 times the contrast, so g2 as computed is not normalised to 1 at long times, and the ISF depends on whether g_inf is 1, a plateau or a fit parameter; SM Fig. 11 states "baseline = 0.000000 (fixed)". The pre-processing in SM Sec. I (subtracting a Savitzky-Golay-filtered time-averaged image and shifting by the minimum) changes the mean used for normalisation and can move a baseline by this much (P-14, P-49). Text, SM Fig. 9 and SM Fig. 11 treat the baseline in three ways. With contrasts of 0.3-1.2 %, small normalisation errors are as large as the decays.

**Literature.** g2 = 1 + beta |F|^2 with a baseline of 1 is the standard form [C-003]; it holds only if the normalisation is right.

**Alternatives.** Normalising by a mean taken after background subtraction; slowly varying beam or sample intensity.

**Standard practice.** Normalise by the mean of the raw intensity per pixel, show g2 beyond the decay, and fit the baseline (P-14, P-43).

**Strongest reading.** g_inf = 1 is a convention that the SM data show not to hold for the processed 200 and 210 K curves; the ISF values and exponents there depend on it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 9, SM Fig. 11, SM Sec. I
- **Would settle it:** ISFs recomputed from the raw frames with standard normalisation and a free baseline, with tau and gamma and their uncertainties.
### D-09: (3 2 4̄) tau and gamma comparable to the 3D-like (1 2 0) channel

**Check.** The (3 2 4̄) values at 200-220 K are tau = 218-659 s, gamma = 1.07-2.09 (SM Fig. 11); the (1 2 0) slow channel at 100 K has tau of order 10^3 s and gamma of about 1.3 (Fig. 4i,j). They are of the same order, but are at 100 K and 200-220 K; (3 2 4̄) is static (tau above 1800 s) at 170-190 K, so at 100 K its tau is far above the window. The numbers are therefore coincident in size at different temperatures, which does not support a "common mechanism".

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### D-10: Abstract summary of the XPCS results

**Claim (verbatim).** "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics characterized by compressed-exponential relaxation and signatures of critical slowing down near the magnetic transition." (Abstract)

**Internal evidence.** Temperature dependence: shown for (3 2 4̄) between 170 and 220 K (D-07). "Wave-vector-dependent": three ROIs within one Bragg peak at one temperature (D-02, D-03), not a Q-dependence of tau. "Multiscale": two decay times at 100 K (D-01). "Compressed-exponential": D-04. "Signatures of critical slowing down": D-07, with four points. Each element has qualified support; the weakest are the interpretation of the Q dependence (D-03) and the identification of critical slowing (D-07).

**Literature.** See D-03 to D-07.

**Alternatives.** See D-05, D-08.

**Standard practice.** See D-05, D-07 (P-12).

**Strongest reading.** XPCS on a single crystal shows non-exponential, slow (10-10^3 s) speckle decays whose shape is compressed; for (3 2 4̄) the decay time rises from 200 to 220 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; SM Figs. 9 and 11
- **Would settle it:** as D-05, D-07, D-08.

### D-11: Consistency with time-resolved RIXS [50]

**Check.** In its abstract [50] reports that photoexcited 2D in-plane Neel correlations recover within a few picoseconds whereas 3D long-range order restores in a few hundred picoseconds [C-006]. The ordering (2D faster than 3D) agrees with the paper's assignment; the regime does not: non-equilibrium recovery after photo-doping, 12-13 orders of magnitude shorter than the 10-10^3 s seen here, which are equilibrium domain-wall fluctuations. Only the abstract was read. The sentence uses "consistent with", which is true in the narrow sense of ordering.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006

## Group D summary

- Verdicts: 0 Supported, 9 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-05, D-07
- Registry changes made in this phase: none
