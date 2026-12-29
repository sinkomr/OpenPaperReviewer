# Scrutiny: group B

### B-01: Attractive side: monotonic decay, linear phase

**Check.** Fig. 3a, -0.20: the contrast decays without a revival and the phase rises steadily, within scatter. The slope between 5 and 21 tauF is 0.27 rad per tauF, consistent with a feature near -0.27 EF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the data.

### B-02: Phase plateaux and jumps of about pi

**Claim (verbatim).** "The phase evolution features extended periods of almost constant phase separated by fast jumps of around π at the minima of |S(t)|." (Sec. I A)

**Internal evidence.** Digitised from Fig. 3a. At +0.21 the phase steps from 0 to about -0.65 pi between 4 and 5 tauF, holds there, and takes a second, noisy step of about 0.5 pi at 11-12 tauF. At +0.39 the phase falls in gradual steps of about 0.5 pi. Contrast minima and the largest phase changes coincide.

**Literature.** A beat between two branches with unequal weights gives a phase step smaller or more gradual than pi [15].

**Alternatives.** Not applicable to the observation itself.

**Standard practice.** P-10.

**Strongest reading.** The phase shows plateaux and steps at the contrast minima, with measured step sizes of about 0.5-0.7 pi.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, third and fourth columns
- **Would settle it:** Quote the measured step heights.
- **Summary:** Steps are 0.5-0.7 pi and partly gradual, not fast jumps of about pi.

### B-03: Repulsive side: negative slope

**Check.** Fig. 3a, +0.39: the phase falls to about -1.4 pi at 20 tauF, matching a dominant feature at positive energy in Fig. 3b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the data.

### B-04: Overall agreement of Ramsey data with FDA

**Claim (verbatim).** "Taking the experimental constraints into account, we find an overall good agreement with FDA theory" (Sec. I A)

**Internal evidence.** The curves reproduce the initial decay, the sign of the phase slope and the revivals at repulsive interaction. Quantitatively (points and curves read from the vector figure): at -0.20 and -0.01 the median data/FDA amplitude ratio for 10-22 tauF is 0.62 and 0.64, and 7 of 43 and 9 of 47 points lie below the shaded band with their whole error bar; no point lies above. Against the central curve chi-square per point is 6-12 in all four columns. At -0.20 the last phase point is 1.15 pi from theory. At +0.21 and +0.39 between 2 and 4 tauF the amplitude is up to about twice the theory value where the theory passes through a deep minimum.

**Literature.** The FDA is the exact static-impurity theory [C-002]. Paper II reports good agreement with FDA for injection spectra, a frequency-domain test at its own settings [C-004].

**Alternatives.** Extra dephasing (EF spread, impurity motion or temperature, impurity-impurity interaction), a shifted 1/(kF a) or EF, or finite pulse and time-origin effects. The band covers EF, T and a; the others are not tested.

**Standard practice.** Residuals or a goodness-of-fit measure would normally accompany an agreement statement (P-15).

**Strongest reading.** The static-impurity theory captures the main shape and interaction dependence of the Ramsey signal; late-time amplitudes are systematically smaller and several stretches lie outside the stated band.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** A residual plot with the EF-correlated band, and a fit with one extra decay rate or a free EF to see whether one parameter removes the deficit.
- **Summary:** Agreement is qualitative; late-time amplitudes are about 35% low in two columns.

### B-05: Largest phase-slope deviation at +0.4

**Check.** Slopes over 5-21 tauF, data minus FDA, in rad per tauF (unweighted; weighted by the error bars in brackets): -0.108 (-0.103) at -0.20, -0.071 (-0.076) at -0.01, +0.115 (+0.141) at +0.21, +0.102 (+0.114) at +0.39. As a fraction of the theory slope +0.39 (33-37%) exceeds -0.20 (28-29%). The +0.21 value depends on the fit range because the theory phase switches branch. The absolute differences between -0.20 and +0.39 are within the spread of the fit choices, so the ranking is not sharp, but Fig. 3a and the fits do not contradict it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** +0.39 shows the largest or near-largest slope deviation, depending on fit choices.

### B-06: 2 pi offset at +0.2

**Check.** The dashed curve FDA minus 2 pi follows the data between about 5 and 9 tauF and stays within about 0.5 pi later. Phases differing by 2 pi describe the same S(t).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Offset by 2 pi is immaterial and removes most of the visual gap.

### B-07: Impurity interactions as cause of deviations

**Claim (verbatim).** "Small deviations from the theory predictions may stem from impurity-impurity interactions at finite impurity concentration [35]." (Sec. I A)

**Internal evidence.** No concentration variation is shown. The deviations are not the same across interactions, and no estimate of their expected size is given. Only an upper bound nCs/nLi <= 0.2 is quoted.

**Literature.** Mediated interactions shift polaron energies in proportion to concentration, with a sign set by impurity statistics [C-008]; Cs-133 is bosonic whereas the K-40 of [9] is fermionic.

**Alternatives.** EF inhomogeneity, finite impurity temperature and mass, imperfect pulses and time origin are equally able to reduce contrast.

**Standard practice.** Vary the Cs number at one interaction (P-14).

**Strongest reading.** Concentration effects cannot be excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I A; C-008
- **Would settle it:** Ramsey traces at two or more Cs densities.
- **Summary:** No data or estimate tie the deviations to concentration.

### B-08: Comparison with K-Li concentration study

**Claim (verbatim).** "It is comparable to the one in Ref. [9], where small deviations from the single-impurity limit were also reported in a K-Li mixture at resonant interactions." (Sec. I A)

**Internal evidence.** The paper quotes nCs/nLi <= 0.2 and says [9] reported small deviations at comparable concentration.

**Literature.** In the arXiv version of [9] the zero-concentration extrapolation "lies close to the data points for" 0.20 and agrees with FDA; decreased contrast and longer revival periods are reported on increasing to 0.33 and 0.53 [C-001].

**Alternatives.** The published version or its supplement may word this differently.

**Standard practice.** P-14.

**Strongest reading.** [9] reports concentration effects at higher concentration and near-single-impurity behaviour at 0.2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The sentence in the published version of [9] that the paper relies on.
- **Summary:** At 0.2 the source reports data close to the single-impurity limit.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
