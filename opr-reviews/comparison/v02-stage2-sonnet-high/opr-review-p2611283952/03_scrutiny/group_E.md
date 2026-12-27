# Phase 3: Group E, X-ray photon correlation spectroscopy

### E-01: The asymptotic baseline is taken as unity

**Claim (verbatim).** "the asymptotic baseline g∞ is taken to be unity for simplicity, in accordance to the expected normalization of the intensity autocorrelation function in the limit of complete decorrelation." (Sec. IV.C)

**Internal evidence.** The paper states this applies to curves that reach no plateau within the window; in practice that is the (1 2 0) set at 100 K, whose slow component lies at or beyond the 1800 s window. For those curves SM Fig. 7 shows g2 still at about 1.001-1.003 at the longest lags, against a total decay of only about 0.003-0.01, so a baseline set exactly at 1 fixes the amplitude and the time of the slow component by assumption. The same experiment gives a measured plateau where one is reached: SM Fig. 9 prints g2(inf) = 1.0847, 1.0728, 1.0039 and 1.0021 at 200, 210, 215 and 220 K, i.e. 0.2-8.5% above 1, against speckle contrasts of only 0.003-0.012. Those plateau values (not unity) were used to build the (3 2 -4) ISFs of SM Fig. 11, which is why that figure is fitted with a baseline of 0 (the curves are already baseline-subtracted); so the 200-220 K results do not rest on the unity assumption. The measured plateaus do show that normalisation to exactly 1 does not hold in this data set, which makes the assumption unsafe where no plateau can be seen. SM Sec. I describes a background subtraction and a shift by the minimum residual intensity, so unity is partly imposed by processing. The paper gives no test of how tau and gamma at 100 K change with the baseline.

**Literature.** A baseline of unity holds only for fully normalised, stationary intensities, and deviations of this size in the plateaus of the same experiment point to drift or imperfect normalisation. [C-004] demonstrated speckle stability over 5 h (on a lattice Bragg speckle pattern) before fitting.

**Alternatives.** Slow intensity drift, incomplete normalisation, and detector effects all raise the baseline.

**Standard practice.** The baseline is normally left free, or a drift test is shown (P-8, P-10, P-28). Neither is.

**Strongest reading.** The unity baseline used for the 100 K (1 2 0) curves is an assumption that the measured plateaus of the same experiment (up to 8.5% above 1) do not support, and the slow-component parameters at 100 K depend on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, SM Sec. I, SM Figs. 7, 9, 11; C-004
- **Would settle it:** The 100 K fits repeated with the baseline free, with the values of τ and γ compared with those reported.
- **Summary:** The measured plateaus in the same experiment are up to 8.5% above one, so a unity baseline for the 100 K curves without a plateau is an untested assumption.

### E-02: Two distinct timescales at 100 K

**Check.** Fig. 4(e-g) and SM Figs. 6-8 show decays fitted with two components, a fast one with τ of about 12-17 s and a slow one of about 1000-3000 s. The slow value lies at or beyond the 1800 s window, so it is a lower-confidence number, but a decay on 10 s and a residual that decays only over the window are both visible in the plotted curves. The contrast is low (E-01 caveats) and the baseline is assumed. The existence of two components is the weakest-qualified part of the XPCS result; their physical origin is treated in E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two decay components are visible in the plotted curves at 100 K; the slow time lies at the window edge.

### E-03: The three Q-regions sample 3D, mixed and 2D correlations

**Claim (verbatim).** "the low-Q region (Q1 ) is primarily sensitive to 3D correlations, the high-Q region (Q3 ) captures more 2D-like correlations, and the center (Q2 ) represents a mixed regime" (Sec. IV.C.1)

**Internal evidence.** The regions come from a line cut through the detector image decomposed into pseudo-Voigt components (Fig. 4c,d; SM Fig. 6). The assignment rests on the two rocking-curve peaks being the 3D and 2D components (B-03), then mapping a detector direction to omega. The mapping from pixel to Q is not given, so how much of the Pk1 and Pk2 profiles fall inside each region is not quantified. The separation of Pk1 and Pk2 in omega (about 0.09 deg) is large compared with a pixel (about 0.003 deg), so the regions can be distinct, but the overlap between the two components in each region is not stated. The paper itself says (p. 8) that assigning the channels to correlation dimensionality "remains highly suggestive rather than definitive". The data are for 100 K, while the Pk1/Pk2 decomposition is shown in the rocking curves at other temperatures.

**Literature.** Nothing cited tests the mapping.

**Alternatives.** The two regions differ also in total intensity and thus in signal to noise; a contribution from mosaic grains rather than correlation dimensionality is not excluded (B-03).

**Standard practice.** A region mapping needs a stated pixel to Q conversion and the fraction of each component per region (P-6, P-7, P-21). It is not given.

**Strongest reading.** The three detector regions sample different mixtures of the two rocking-curve peaks, with the mixture not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 4(c,d), Sec. IV.C.1, SM Fig. 6
- **Would settle it:** The pixel to Q mapping and the component fractions per region, with the regions shifted to test the dependence.
- **Summary:** The region assignment depends on an unquantified detector mapping and on the unverified two-peak interpretation.

### E-04: Slow channel with 3D correlations, fast channel with 2D XY-like critical behaviour

**Claim (verbatim).** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Sec. I; Sec. IV.C.1; Sec. V)

**Internal evidence.** The channels are two components of a double stretched-exponential fit with six parameters at 100 K, and their relative weights vary with Q (Fig. 4e-g, 4i). Four things limit the assignment. (1) It rests on E-03 and B-03. (2) The slow time is 1000-3000 s, at or beyond the 1800 s window, so it is not determined. (3) The paper concedes that the timescales are "inherently convoluted by the magnetostructural coupling" and that the assignment "remains highly suggestive rather than definitive". (4) At 100 K, about 0.4 TN, the in-plane correlations are not critical, so the description "2D XY-like critical behavior" does not apply to the channel at the temperature of the measurement.

**Literature.** The only support cited is time-resolved RIXS [C-003], which reports recovery of in-plane (2D) correlations within a few ps and 3D order within a few hundred ps after photoexcitation. It supports only the ordering that 2D correlations recover faster than 3D order, in a non-equilibrium regime and over timescales about thirteen orders of magnitude shorter than those here.

**Alternatives.** Two populations of domains or grains (B-03), two relaxation modes of the same stress network, or a fast mode from beam-induced heating, each of which would also give two components.

**Standard practice.** A component assignment is normally tested by the Q-dependence of each time, or by temperature (P-7, P-12). Neither is shown for each channel.

**Strongest reading.** The XPCS curves at 100 K contain a fast and a slow component whose weights shift with Q in the sense of the proposed assignment, which the authors state is not definitive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03, B-03
- **Basis:** paper: Fig. 4(e-g,i), Sec. IV.C.1; C-003
- **Would settle it:** Component weights and times from fits with the slow time bounded, against Q and at several temperatures, with a second crystal.
- **Summary:** The component weights shift with Q, but the slow time is unbounded and the paper calls the assignment suggestive.

### E-05: Multiscale, temperature- and wave-vector-dependent dynamics with compressed-exponential relaxation

**Claim (verbatim).** "XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics characterized by compressed-exponential relaxation" (Abstract)

**Internal evidence.** What is seen: decays with γ above 1 at 100 K (Q1-Q3) and at 170-220 K (3 2 4̄) (Fig. 4e-j). The dependence on temperature rests on four temperatures with fits (200-220 K, SM Fig. 11) plus static curves below, and the dependence on wave vector on three regions at one temperature. The signal is weak: speckle contrast of 0.003-0.012 (SM Fig. 9), and the 100 K curves rest on an assumed unit baseline (E-01). The fast-component γ at Q1 is 2.45 with an error bar to 3.1. No repeat run or drift test beyond the static curves addresses beam-induced or mechanical origins. The paper's remark that fits become less reliable above 200 K applies to the same four points.

**Literature.** Compressed exponentials in XPCS have been shown for a Cr spin-density wave, with a stability test [C-004], and in gels [C-005], with theory in [C-006]. Here the only stability evidence is the static curves at 170-190 K.

**Alternatives.** A baseline error at 100 K (E-01), sample or beam drift, and radiation heating each produce a decay with γ above 1 on a low-contrast signal.

**Standard practice.** Counting statistics, repeat runs and a drift test are expected for slow XPCS dynamics (P-12, P-13, P-21, P-27, P-28). Only partly shown.

**Strongest reading.** Decays with fitted γ between about 1.3 and 2.4 are found, with a weak signal and, at 100 K, an assumed baseline.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4(e-j), SM Figs. 6-11; C-004; C-005; C-006
- **Would settle it:** Free-baseline fits with error bars, repeated runs and a drift control at one temperature.
- **Summary:** Compressed decays are fitted, but on contrast of about 1% with an assumed baseline at 100 K and few temperatures.

### E-06: gamma between 1.3 and 2.4 at 100 K

**Check.** Fig. 4(j) shows the fitted γ at 100 K in that range, with the fast component at Q1 at 2.45 and an error bar reaching 3.1. The statement matches the figure within the reading precision. The wide error bars mean the individual γ are not well determined. The baseline caveat of E-01 applies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated range matches Fig. 4(j); individual values carry wide error bars.

### E-07: gamma > 1 signals correlated collective dynamics

**Claim (verbatim).** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics [47, 49]." (Sec. IV.C.1)

**Internal evidence.** The step from "γ > 1" to "correlated collective dynamics" is made from the fit exponent alone. The exponent has errors that reach 0.6 (Fig. 4j) and, at 100 K, depends on the assumed baseline (E-01). The paper does not test the signature that distinguishes ballistic-like from other compressed decays, that τ falls as the inverse of Q [C-005]. The slow τ falls from about 3000 s (Q1) to 1500 s (Q2) and 1000 s (Q3), but the regions mix components, and no τ against Q test is made. The fits use a shared form with free γ for each of two components, so a compressed exponent can also come from a poorly bounded slow component.

**Literature.** Compressed exponentials are widely read as stress-driven or collective relaxation [C-004], [C-005], [C-006]. For [47] only the bibliographic record was reached. For the cited aging gel, β of about 1.5 follows from ballistic motion with τ proportional to 1/q, a relation not tested here [C-005].

**Alternatives.** Baseline or normalisation error; a distribution of relaxation times that is not exponential (a sum of exponentials can look compressed when part of it is hidden by the window); drift.

**Standard practice.** Collective dynamics are normally supported by the Q-dependence of τ and γ, and by controls for drift (P-6, P-7, P-27, P-30). None is given.

**Strongest reading.** Fits with γ above 1 are common to all curves; the meaning "collective" is the usual reading but is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Sec. IV.C.1, Fig. 4(j); C-004; C-005
- **Would settle it:** The Q-dependence of τ across more than three Q values, with fits made at a free baseline.
- **Summary:** An exponent above one is the usual sign of collective relaxation, but no Q-dependence or drift test supports it here.

### E-08: Jamming read as ballistic-like motion of domain boundaries under elastic stress

**Check.** The cited sources [47], [48] are of different kinds. [C-004] describes the chromium spin-density-wave decay as elastic coupling among blocks of spins, with a shared exponent of about 1.5 below 100 K. That matches the phrase "under the influence of elastic relaxation" for a magnet but not "ballistic-like motion of magnetic domain boundaries". For [47] only the bibliographic record was reached. The ballistic reading originates in gels [C-005]. The sentence says "often interpreted", which is accurate for the field, but the cited sources apply to systems other than a canted antiferromagnet and not to magnetic domain boundaries as such.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Sec. IV.C.1; C-004; C-005
- **Would settle it:** Reading of [47] in full for a magnetic domain-boundary motion.
- **Summary:** The interpretation exists in the cited spin-density-wave work, but "ballistic-like motion of magnetic domain boundaries" comes from gels.

### E-09: Static curves at 170-190 K, then decorrelation on warming

**Check.** Fig. 4(h) and its inset and SM Fig. 9(a-c) show |F|² flat at 170-190 K, with relaxation beyond the 1800 s window, and a decay appearing at 200 K. A flat curve over the full window also shows that the set-up is stable over that time at these temperatures, which is a useful control. The statement is an observation as drawn.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Flat curves at 170-190 K and decorrelation above 200 K are visible in Fig. 4(h) and SM Fig. 9.

### E-10: gamma about 1.7-2.1 signals strongly jammed correlated dynamics

**Check.** SM Fig. 11 gives γ = 1.946, 1.967, 1.716 and 2.090 at 200-220 K, with the fit baseline at 0 (the ISFs were already baseline-subtracted using the SM Fig. 9 plateaus) and τ = 217.5 ± 1.1, 361.3 ± 1.3, 399.7 ± 1.8 and 658.5 ± 2.3 s. The range matches. The interpretation is the same as E-07, with the added point that γ above 1.5 lies beyond the ballistic-gel value the paper quotes in Sec. V (F-04) and that these curves carry only the fit error of one run, with no repeat or drift control. The quoted errors of 1-2 s in τ are a fit error only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Sec. IV.C.2, Fig. 4(h,j), SM Fig. 11; C-004
- **Would settle it:** Repeat runs and a drift control at one of these temperatures.
- **Summary:** The γ range matches SM Fig. 11, but it is interpreted as in E-07 and rests on a single run per temperature.

### E-11: Critical slowing down near the three-dimensional transition

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2)

**Internal evidence.** The result rests on four temperatures, 200, 210, 215 and 220 K, with τ = 217.5, 361.3, 399.7 and 658.5 s (SM Fig. 11). There is no point between 220 and 227 K, no fit of a divergence τ proportional to (T - Tc)^(-zν), and no test of the critical window. The rise of 3 times over 20 K is as expected for a thermally activated or ordinary slowing close to a transition as for a critical one. More important, τ is longer than the 1800 s window at 190 K and shorter at 200 K, so τ falls on warming from 190 to 200 K and then rises, giving a minimum near 200 K. That is not critical slowing from below, and it points to a frozen low-temperature state that melts. The paper itself says that fits above 200 K are less reliable because the intensity drops, and the four curves have contrast of only 0.3-1.2% (SM Fig. 9).

**Literature.** Critical slowing down means τ diverging with the correlation length (τ proportional to ξ^z). None of the opened sources reports it for this material, and the paper cites none for it.

**Alternatives.** Thermally activated freezing, a drift in the slow baseline, and a decreasing signal-to-noise as the Bragg peak vanishes at the same temperatures.

**Standard practice.** A critical slowing claim needs τ over a decade of reduced temperature and a fitted exponent (P-11, P-12, P-31). Not shown.

**Strongest reading.** τ in the 3D-sensitive reflection grows from about 220 to 660 s between 200 and 220 K. A critical origin is possible and is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-09, E-10
- **Basis:** paper: Fig. 4(h,i), SM Figs. 9, 11, Sec. IV.C.2
- **Would settle it:** The relaxation time at 5-6 temperatures from 215 to 227 K, fitted to a power-law divergence with a free baseline.
- **Summary:** Four points rising from 200 to 220 K with no divergence fit, and a slower state at 190 K, do not show critical slowing down.

### E-12: Relaxation times and exponents for (3 2 -4) comparable to the (1 2 0) 3D-like ones

**Check.** Fig. 4(i,j) shows the (3 2 4̄) values at 200-220 K beside the (1 2 0) values at 100 K, so the comparison crosses 100 K of temperature, and the (1 2 0) slow times (1000-3000 s) are 3-10 times the (3 2 4̄) times (217-659 s). The paper describes (1 2 0) as "predominantly 3D-like" here and as one that "primarily probes in-plane magnetic order" in the next sentence, an internal contradiction. "Comparable in magnitude" is given without a measure. The mechanism inferred ("common underlying mechanism owing to the interlayer coupling") is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. IV.C.2, Fig. 4(i,j)
- **Would settle it:** The two reflections measured at the same temperatures.
- **Summary:** The comparison is between different temperatures, and (1 2 0) is called both 3D-like and in-plane.

### E-13: Consistent with time-resolved RIXS, in-plane correlations recover faster

**Check.** The cited work [C-003] reports that, after photoexcitation, 2D in-plane correlations recover in a few ps and 3D order in a few hundred ps. The ordering matches the sentence, and the citation is accurate. The conditions differ completely: a non-equilibrium pump-probe recovery over picoseconds, against an equilibrium XPCS at 10-3000 s, a difference of about thirteen orders of magnitude. The statement says only "consistent", which holds for the ordering and carries no further weight.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Sec. IV.C.1; C-003
- **Would settle it:** A sentence that limits the agreement to the order of the two timescales.
- **Summary:** The ordering (2D faster) agrees, but the regime and the timescales differ by about thirteen orders of magnitude.

## Group E summary

- Verdicts: 3 Supported, 9 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-05, E-07), E-03 (E-04), E-07 (E-08, E-10, G-03), E-05 (G-01)
- Registry changes made in this phase: none
