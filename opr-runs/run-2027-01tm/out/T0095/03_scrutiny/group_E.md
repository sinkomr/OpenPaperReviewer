# Group E

### E-01: Recovery time against fluence

**Check.** Fig. 4c at zero field: 1/tau about 27.5 ns^-1 (36 ps) at 14 uJ/cm2 and about 4 ns^-1 (250 ps) at 93. Agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Values agree with Fig. 4c.

### E-02: Field effect at high and low fluence

**Check.** Fig. 4c: at 93 uJ/cm2, 1/tau rises from about 4 to 12.5 ns^-1 (80 ps) at 34 mV/um; at 14 uJ/cm2 it stays within 27 to 34 ns^-1 with no trend. The absolute slopes allowed at low fluence are comparable to those at high fluence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Shown in Fig. 4c.

### E-03: Slopes consistent with zero

**Check.** True at 14 uJ/cm2. At 23.2 uJ/cm2, Fig. 4f plots D/mu = 24 with a bar of about 17 to 30, which means mu, and so the slope, is determined to about 30% and is not consistent with zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4f
- **Would settle it:** Quote each slope with its uncertainty.
- **Summary:** Holds for 14, not for 23.2 uJ/cm2 by the paper's own error bar.

### E-04: Einstein relation violated by more than tenfold

**Claim (verbatim).** "the photocarrier diffusivity exceeds the value implied by the Einstein relation and the measured drift mobility by more than an order of magnitude, a bound that holds even at the lower end of the fitting uncertainty" (Abstract; p. 16; p. 17-18)

**Internal evidence.** Recomputed from Fig. 4c with r = 0.95 um and Eq. (5): D about 65 cm2/s and mu about 1400 cm2/Vs at 14 uJ/cm2, ratio about 45 (paper 48: agrees); about 22 at 23.2. Lower edge 48 - 35 = 13. The paper states a factor-2 geometric uncertainty (p. 16); applied to 13 it gives about 6, below ten. With a slope consistent with zero the ratio has no upper bound, so a symmetric ± 35 is not the right interval. One device, one low-fluence point at 12 K; the same fluence at 20 K gives about 10 (bar 6 to 13).

**Literature.** Ref. [14] preprint describes the same method [C-002].

**Alternatives.** Ambipolar transport gives D/mu above kT/q (factor (n+p)/|n-p|) [C-003]; hot carriers raise D/mu to kTe/q; recovery can include density-dependent recombination, which Eq. (5) omits although ref. [14] models the recovery with both recombination and escape [C-002]. None is excluded by a measurement.

**Standard practice.** A propagated interval including the prefactor, and a second device (P-3, P-4, P-17).

**Strongest reading.** At 12 K and 14 to 23 uJ/cm2 the fitted D/mu exceeds kB T/q several-fold: about 45 and 22, with lower limits of roughly 6 to 9 after the stated factor of 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 16, Fig. 4c,f; C-002
- **Would settle it:** Smaller slope uncertainty at low fluence and an independent calibration of the drift length.
- **Summary:** The tenfold lower bound does not survive the paper's own factor-of-2 uncertainty.

### E-05: Near unity at 80 to 150 K

**Check.** Fig. 4f: ratios 0.9 to 2.8 for 80, 120 and 150 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Summary:** Within a factor of 3 of one.

### E-06: Common prefactor explains 150 K

**Check.** In Fig. 4f the 150 K ratios are 1.65 to 2.8 while the 120 K ratios are 0.94 to 1.17 at the same fluences. One multiplicative factor common to all points that brought 150 K to 1 would move 120 K to about 0.4 to 0.7.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f, p. 16
- **Would settle it:** State what differs at 150 K.
- **Summary:** A common factor cannot fix 150 K while 120 K sits at one.

### E-07: Degeneracy cannot account for the violation

**Claim (verbatim).** "Carrier degeneracy, which enhances D/µ above kB T /q, cannot account for this deviation" (p. 16)

**Internal evidence.** The argument: degeneracy grows with density, so the violation would be largest at high fluence; the reverse is seen.

**Literature.** Ref. [14] reports dark electron densities of 2.5e18 to 2.6e19 cm^-3 in similar ribbons [C-002]. For m* = 0.15 m0 (reviewer assumption) (2/3)EF/kT at 12 K is about 29 to 140 there, falling toward 3 to 14 at 120 K.

**Alternatives.** A dark degenerate population is present at zero fluence, so the fluence argument does not address it. Whether it sets D/mu depends on which population the recovery follows; in a strongly doped channel a minority-carrier packet would obey Einstein's relation.

**Standard practice.** The dark density of D2 is needed (P-20).

**Strongest reading.** Degeneracy of the photoexcited carriers alone does not explain the fluence trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 16; C-002
- **Would settle it:** Dark density and Fermi level of D2 at 12 K.
- **Summary:** Excludes degeneracy of injected carriers, not of a pre-existing population.

### E-08: Relaxes toward unity

**Check.** Broadly true at low temperature against fluence and from 12 K to 120 K, but not monotonic: 150 K lies above 120 and 80 K, and 20 K lies above 12 K at 46.5 and 93 uJ/cm2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** State the exceptions.
- **Summary:** A broad trend with exceptions the text does not state.

### E-09: Violation disappears at high temperature or fluence

**Claim (verbatim).** "this violation disappears at elevated temperature or fluence" (p. 18)

**Internal evidence.** Fig. 4f at 93 uJ/cm2: ratio about 3.6 at 12 K and 5.5 at 20 K; at 46.5 uJ/cm2, 4.3 and 6.3. Only the 80 and 120 K points approach one (E-05). So it disappears with temperature, not with fluence at 12 or 20 K. The authors could read 'this violation' as the more-than-tenfold one, which is gone at high fluence; but the same sentence attributes this to dissociation into free carriers, for which the ratio should be one.

**Literature.** No outside source needed.

**Alternatives.** A fluence-independent factor of 4 to 6 at low temperature points to something other than pair dissociation by screening, for example the calibration of Eq. (5) or carrier heating.

**Standard practice.** Conclusions should match Fig. 4f (P-12).

**Strongest reading.** The ratio falls with fluence at 12 K but stays well above one; it approaches one at 80 to 120 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f, p. 18
- **Would settle it:** Restate, or show higher-fluence data reaching one at 12 K.
- **Summary:** At 93 uJ/cm2 and 12 to 20 K the ratio is still about 4 to 6.

### E-10: TPVM drift mobility

**Claim (verbatim).** "the photovoltage-suppression peak drifts under bias in the direction that a positive charge would follow; reversing direction with field polarity, at a rate corresponding to a mobility of ∼460 cm2 /(Vs), as expected for free carriers" (p. 17)

**Internal evidence.** Fig. S15 is not supplied; the fluence is not stated. Eq. (5) fits to Fig. 4c give about 2000 cm2/Vs at 93 uJ/cm2 and 3400 at 46.5, four to seven times the TPVM value. If 460 cm2/Vs were used at 93 uJ/cm2, D/mu would be about 14 instead of about 3.4, reversing the fluence trend.

**Literature.** Ref. [14] reports the TPVM method [C-002].

**Alternatives.** The difference may be a fluence difference, the drift-length convention in Eq. (5), or a non-drift contribution to the field dependence of 1/tau.

**Standard practice.** Two methods giving one quantity should be reconciled (P-11, P-15).

**Strongest reading.** A drift in the positive-carrier direction was seen at high fluence.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 17, Fig. 4c
- **Would settle it:** Fig. S15 with fluence, and mu from both methods at the same fluence and temperature.
- **Summary:** Evidence is missing, and the value disagrees with the Eq. (5) mobility.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04, E-09
- Registry changes made in this phase: none
