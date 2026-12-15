# Group D: X-ray photon correlation spectroscopy

### D-01: Baseline and contrast of g2

**Claim (verbatim).** "For intensity autocorrelation functions g2 (τ ) that do not reach a well-defined long-time plateau within the experimental time frame, the asymptotic baseline g∞ is taken to be unity for simplicity" (Sec. IV.C)

**Internal evidence.** The main text fixes the baseline at 1 where no plateau is reached, and does not mention any other treatment. SM Fig. 9 prints, for the (3 2 4̄) at 200, 210, 215 and 220 K, g2(1) = 1.0936, 1.0846, 1.0065, 1.0075, fitted contrast beta = 0.0090, 0.0118, 0.0026, 0.0054, and "g2(infinity)" = 1.0847, 1.0728, 1.0039, 1.0021; SM Fig. 11 then fits ISFs with "baseline = 0 (fixed)". So at 200 and 210 K the baseline used is not unity but about 1.085 and 1.073, and 86-90 % of the excess of g2 over 1 at short lag (0.094 and 0.085) is a baseline offset, not speckle decorrelation (the decays span only 0.009 and 0.012; recomputed). The origin of an offset of this size is not explained (SM Sec. I describes high-pass filtering of the time-averaged image, subtraction of a background and "shifted by the minimum residual intensity", all of which change the normalisation). For (1 2 0) at 100 K (SM Fig. 7) the raw g2 - 1 is about 0.005 at 1 s, the middle panel falls below 1 at long lag (baseline 1 would be too high), and the full step of the fast channel is about 0.002, comparable to the point-to-point scatter. For the (3 2 4̄) the decays in Fig. 4h do reach a plateau within the 1800 s window, so a measured baseline is available there; for the (1 2 0) at 100 K they do not, and the baseline is fixed at 1.

**Literature.** [C-004] (opened) writes g2 = 1 + A|F|^2 with A the beam coherence and states that for large delays, when the speckle patterns decorrelate, g2 = 1; it says nothing about the baseline when the decay is incomplete.

**Alternatives.** The shape parameter gamma of an ISF that has not decayed to its plateau depends on the baseline chosen; slow intensity non-stationarity raises g2 above 1.

**Standard practice.** Baseline and contrast are determined from the data (or from an independent measurement) and their effect on the fit is shown (P-9, P-11, P-28). The paper shows no sensitivity test.

**Strongest reading.** The baseline was read from the long-lag plateau for the (3 2 4̄) (a value not stated in the main text) and fixed at 1 for the (1 2 0) at 100 K, as the text says for non-plateauing curves. The unexplained offset of up to 0.09 in g2 and the absence of any sensitivity test leave the extracted shapes of the (1 2 0) ISFs, where the decay is incomplete, dependent on that choice.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, SM Fig. 7, SM Fig. 9 (listed g2(1), beta, g2(infinity)), SM Fig. 11 (baseline = 0 fixed)
- **Would settle it:** gamma and tau_F re-extracted for baselines spanning 1.000 to the plateau values, with the origin of the offset shown.

### D-02: Two timescales at 100 K

**Claim (verbatim).** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes." (Sec. IV.C)

**Internal evidence.** Fig. 4e-g show the ISF falling by about 0.2, 0.5 and 0.6 (read from the dashed fast components) in about 10-30 s and then by a further 0.3-0.4 by 2000 s. The five-parameter fit (two amplitudes, two times, two exponents with a common structure) is compared with no simpler model. The slow component has fitted times of about 900-3000 s (Fig. 4i), at or beyond the 1800 s window, so it is extrapolated. The raw g2 (SM Fig. 7) has contrast of about 0.005 and a fast step of about 0.002. Fast-channel exponents are 1.3-2.45 with error bars reaching 3.1 (Fig. 4j), so they are barely constrained.

**Literature.** [C-004] (opened) fits the same two-exponential form to CDW/AFM-domain speckle in Cr with the fast amplitude 3-10 % ("a=0.03-0.10").

**Alternatives.** One compressed exponential plus noise or drift; a detector or normalisation artefact at short lag.

**Standard practice.** Justify a second component by residuals or a model-comparison statistic and show stability of the fit (P-29, P-31).

**Strongest reading.** The normalised ISF at 100 K shows an initial faster decay of 20-60 % amplitude over about 15 s and a slower, incompletely sampled decay on about 10^3 s.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4e-g,i,j, SM Fig. 7
- **Would settle it:** a comparison of one- and two-channel fits with residuals, from a longer record covering several times the slow time.

### D-03: Slow channel is 3D, fast channel is 2D XY-like critical

**Claim (verbatim).** "A slow relaxation channel (∼ 10^3 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 10^1 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Introduction)

**Internal evidence.** Three ROIs (Q1, Q2, Q3) across the (1 2 0) rocking profile at 100 K, chosen from the pseudo-Voigt decomposition of the time-averaged intensity into Pk2 (3D-like, low Q) and Pk1 (2D-like, high Q), show a fast component whose amplitude rises from about 0.2 to 0.6 from Q1 to Q3 (Fig. 4e-g). The decomposition peaks are 0.0036 A^-1 apart (recomputed above, A-03) with widths of about 0.005 A^-1, so every ROI contains both components, and the Pk1 share of each ROI is not quantified. The text states that assigning the channels "remains highly suggestive rather than definitive". The statement also applies "critical behavior" to a temperature (100 K) far below TN (reduced temperature 0.58). Only one temperature is analysed for the (1 2 0) (SM Figs. 6 and 8 show no usable dynamics at 200-205 K). The assignment of dynamical content to Pk1 relies on A-03, which is itself a hypothesis.

**Literature.** [C-003] (opened) is a pump-probe study with picosecond recovery of 2D correlations and hundreds of picoseconds for 3D order (see D-09): the ordering agrees, the regime and times (11-12 orders of magnitude) do not. [C-005] (opened) predicts a q-dependent relaxation rate within one mechanism, so a changing weight with q does not by itself imply separate populations.

**Alternatives.** (i) A single process with q-dependent rate (wave-vector dependence of one mechanism); (ii) two domain populations (angular blocks) that differ in defect density, not in interlayer dimensionality; (iii) an instrumental or beam-induced contribution to the fast decay (no static-peak control, P-30); (iv) ROI overlap with a mix of components. None is excluded.

**Standard practice.** An assignment of two dynamical channels to two sources is normally tested by a second observable (for example a temperature series of each channel through its own transition, or XPCS on a reflection that isolates one component) (P-8, P-12).

**Strongest reading.** At 100 K the ISF across the rocking profile has a fast and a slow decay whose weights change with position in the profile, with more fast weight on the side of the narrower, persistent component. Assigning the fast decay to 2D XY-like critical correlations is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03, D-02
- **Basis:** paper: Fig. 4c-g, Sec. IV.C.1 ("highly suggestive rather than definitive"), SM Figs. 6-8; C-003; C-005
- **Would settle it:** XPCS of the persistent component alone, above T3D (where only Pk1 remains), against T, compared with the 100 K fast channel; and a static-peak control.

### D-04: Range of gamma at 100 K

**Check.** Fig. 4j gives fast-channel exponents of about 2.45 (Q1, error bar roughly 1.8-3.1), 1.3 (Q2) and 1.3 (Q3), and slow-channel exponents of about 1.5, 1.65 and 2.15; "between ~1.3 and ~2.4" reproduces these. Whether they are physical depends on D-01 and D-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: gamma > 1 signifies correlated collective dynamics

**Claim (verbatim).** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics [47, 49]." (Sec. IV.C.1)

**Internal evidence.** For the (3 2 4̄) the statistical evidence is strong: SM Fig. 11 fits give gamma = 1.95 +/- 0.03, 1.97 +/- 0.02, 1.72 +/- 0.02 and 2.09 +/- 0.02 at 200-220 K, and Fig. 4h shows a clear plateau followed by a steep fall. For the (1 2 0) the exponents are poorly constrained (D-02, Fig. 4j). The shape depends on the baseline (D-01). No control shows that instrument, drift or beam effects do not produce the compressed shape: for example, a uniform ballistic drift of the speckle pattern gives gamma = 2 (the reviewer's reasoning; no source opened), and the reported (3 2 4̄) exponents (1.7-2.1) cluster near 2. The authors themselves say the timescales may be "convoluted by the magnetostructural coupling" (E-01).

**Literature.** [C-004] (opened) found gamma about 1.5 for domain fluctuations in Cr and interpreted compressed shapes as elastic, jammed dynamics; [C-005] (opened) predicts (q tau)^(3/2) at early times, (q tau)^(5/4) at intermediate and exponential at long times for random force dipoles in an elastic medium. Values near 2 are therefore not the model signature the paper cites (E-05).

**Alternatives.** Slow drift or vibration of the sample or beam, beam-induced heating or damage, intensity non-stationarity, baseline mis-estimation, heterogeneous ballistic motion of domain walls.

**Standard practice.** XPCS is normally accompanied by a test of stability on a static (charge) Bragg peak under the same illumination and by checks of dose effects (P-30).

**Strongest reading.** The (3 2 4̄) ISFs at 200-220 K decay faster than exponentially (gamma about 1.7-2.1) given the baselines used; their origin as correlated collective motion of magnetic domains is a plausible interpretation that is not distinguished from drift or other non-diffusive contributions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4h,j, SM Fig. 9, SM Fig. 11; C-004; C-005
- **Would settle it:** XPCS under identical conditions on a charge Bragg peak and at a second dose, with the baseline varied.

### D-06: (3 2 4̄) and (1 2 0) 3D-like dynamics "comparable"

**Check.** From Fig. 4i,j: tau_F of the (3 2 4̄) is 217-658 s at 200-220 K; the slow (3D-like) channel of the (1 2 0) is about 900-3000 s at 100 K (ratio 1.4 to 14, recomputed). gamma is 1.7-2.1 and 1.5-2.15, overlapping. The two datasets are at different temperatures, so "comparable in magnitude" holds for gamma and, loosely, for tau at one order of magnitude. The sentence goes on to suggest a common mechanism, which is a conjecture.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4i,j

### D-07: Static below 190 K, decorrelated by 200 K

**Check.** Fig. 4h inset and SM Fig. 9a-c: the ISF at 170 and 180 K is flat to 1800 s, at 190 K it begins to fall only in the last decade; at 200 K (tau = 217 s, Fig. 4i) it decays completely. The text says "complete decorrelation ... between 190 and 200 K" and, a paragraph earlier, nearly static at 170-190 K; read as "by 200 K", this is consistent with the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Critical slowing down

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2)

**Internal evidence.** tau_F = 217, 361, 400, 658 s at 200, 210, 215, 220 K (SM Fig. 11), rising by a factor of 3 over 20 K, below T3D of 225-227 K. Below 200 K the ISF is static (> 1800 s), so tau is non-monotonic over 170-220 K. No fit of a divergence (tau proportional to (T3D - T)^(-z nu)) or of the ordered-phase side against a reference is given; a quick fit of the four points (recomputed, illustrative) gives an exponent of 0.66-0.79 for T3D of 225-227 K, i.e. the result depends on T3D and spans four points. The measurement stops 5 K below T3D because intensity falls (Fig. 10: the peak shrinks toward 220 K). The wave-vector of the measurement is the Bragg position of a 3D reflection, where the decay of speckle reflects domain-configuration changes; critical slowing down of order-parameter fluctuations is a related but different time.

**Literature.** None cited for this claim. [C-004] (opened) in Cr, far below the Neel temperature, reports fluctuation times growing on cooling (a different regime).

**Alternatives.** The slower decay near T3D arises from the loss of speckle contrast and of 3D coherence (smaller domains of different dynamics); a lengthening from changing baseline (D-01).

**Standard practice.** Critical slowing down is shown by a power-law divergence over a range of reduced temperature with TN or T3D determined independently (P-3, P-12, P-29).

**Strongest reading.** Between 200 and 220 K the (3 2 4̄) decorrelation time increases monotonically from 217 to 658 s toward the 3D transition; a divergence has not been shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i, SM Fig. 11, SM Fig. 10; C-004
- **Would settle it:** points between 220 K and T3D, and a fit with T3D determined independently.

### D-09: Consistent with time-resolved RIXS

**Claim (verbatim).** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2IrO4, which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]." (Sec. IV.C.1)

**Check.** [C-003] (opened) reports that 2D in-plane Neel correlations recover "on a timescale of a few ps, while the three-dimensional (3D) long-range magnetic order restores over a far longer, fluence-dependent timescale of a few hundred ps" after photoexcitation. The ordering (2D faster than 3D) agrees; the regime (non-equilibrium, strongly photodoped, ps-ps) and the scale (10^-12 to 10^-10 s against 10^1 to 10^3 s here) are different by 11-12 orders of magnitude, so the statement supports an expectation of order, not a quantitative or mechanistic consistency. Quote: "The dramatic difference in these two timescales" (abstract of C-003).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.C.1; C-003

### D-10: Multiscale, temperature- and wave-vector-dependent dynamics

**Claim (verbatim).** "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics characterized by compressed-exponential relaxation and signatures of critical slowing down near the magnetic transition." (Abstract)

**Internal evidence.** Wave-vector dependence is analysed for the (1 2 0) at one temperature (100 K, three ROIs). Temperature dependence is analysed for the (3 2 4̄) at four temperatures (200-220 K) with static behaviour at 170-190 K; no single reflection has both. The (1 2 0) at 200 and 205 K has contrast and signal too low for analysis (SM Figs. 6, 8; the paper says the fitting parameters at 200 K and above are unreliable). "Multiscale" rests on D-02, "compressed" on D-05, "signatures of critical slowing down" on D-08. The 2 timescales, gamma > 1 and a lengthening tau toward T3D are each reported, subject to the caveats above.

**Literature.** See D-03, D-05, D-08.

**Alternatives.** See D-03, D-05.

**Standard practice.** A claim of temperature and wave-vector dependence is normally supported by a grid of both (P-13, P-14).

**Strongest reading.** The XPCS shows a two-step decay with position-dependent weights at 100 K in the (1 2 0), and compressed decays with a time lengthening from 200 to 220 K in the (3 2 4̄).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, D-05, D-08
- **Basis:** paper: Fig. 4, SM Figs. 6-9
- **Would settle it:** a temperature series for the (1 2 0) with usable contrast, and Q-resolved analysis of the (3 2 4̄).

## Group D summary

- Verdicts: 2 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-05, D-08
- Registry changes made in this phase: none
