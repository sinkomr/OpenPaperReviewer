# Group B: magnetization measurements

### B-01: π periodicity

**Check.** A harmonic fit to the extracted trace gives a 2α amplitude of 30.9 µemu and a much smaller α term of 3.5 µemu, with the 2α maximum at 135°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The 2α term dominates the 15 kOe angle sweep.

### B-02: Expectation of π/3 periodicity

**Claim (verbatim).** "We also do not observe π/3 periodicity of magnetization for any sample orientation, despite it could be expected for the hexagonal CrSb structure." (Sec. IV, p. 4; also Introduction)

**Internal evidence.** The measured M(H) branches are linear at high field (Figs. 2b, 3b, 5a).

**Literature.** Published single-crystal data give linear M(H) for CrSb with χ different along and across c [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Derivation: for linear response M_i = χ_ij H_j, with χ a second-rank tensor. Hexagonal symmetry makes it uniaxial, χ = χ⊥ I + (χ∥ − χ⊥) c cᵀ. The component along H for unit vector h(α) is χ⊥ + (χ∥ − χ⊥)(c·h)², which contains only a constant and a 2α term. A sixfold term needs response of order H⁵ in M. π periodicity (or none, for rotation about c) is what is expected (P-13).

**Strongest reading.** No sixfold term is seen, as expected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3b, 5a (linear branches); C-005
- **Would settle it:** Drop the expectation, or state the higher-order term meant and its expected size.
- **Summary:** Linear magnetization of a hexagonal crystal cannot show π/3 periodicity.

### B-03: Oscillation about zero with sign change

**Claim (verbatim).** "M (α) oscillates around zero value, so magnetization is positive for M (α) maxima and it is negative for M (α) minima" (Abstract; Sec. III–V)

**Internal evidence.** Extracted 15 kOe data for the 1.39 mg crystal: mean −20.0 µemu (80 K), −6.5 (100 K), +18.2 (150 K), +29.9 (180 K); minima −55, −40, −15, −5; maxima +14, +28, +54, +67 µemu (Fig. 3a). The 2.75 mg crystal is positive at every angle, +21 to +84 µemu (Fig. 5a inset, 5d). So the signal changes sign for one crystal, and is centred near zero only near 100 K. A common offset of about −3 µemu (B-13) does not remove the sign change at 80–100 K.

**Literature.** Published CrSb susceptibility is positive for both field directions [C-005][C-006].

**Alternatives.** An isotropic negative background from holder and grease added to a positive anisotropic CrSb signal produces exactly this pattern (A-02). Nothing in the paper excludes it.

**Standard practice.** Empty-mount data and a check of absolute susceptibility (P-10, P-12).

**Strongest reading.** The total measured signal of the 1.39 mg mount at 15 kOe changes sign with angle between 80 and 180 K; it oscillates about a temperature-dependent mean, near zero only at about 100 K, and does not change sign for the 2.75 mg crystal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 5a, 5d
- **Would settle it:** Background-subtracted M(α) for both crystals and an empty mount.
- **Summary:** Holds for the 1.39 mg mount's raw signal; not centred on zero above 100 K and absent for the 2.75 mg crystal.

### B-04: Reproduced for the top mount

**Claim (verbatim).** "These results can be reproduced for the top mount position of the sample, see Fig. 2 (d-f)." (Sec. III, p. 3)

**Internal evidence.** Fig. 2d is a distinct trace from Fig. 2a (their point-to-point noise is uncorrelated) with 2α amplitude 28.7 µemu against 30.9, and phase 144° against 135°. Fig. 4a is a third distinct sweep (top mount, 100 K). But the orientation of the crystal relative to the rotation axis is never given for either mount, and see B-05 for the side/top labelling.

**Literature.** None needed.

**Alternatives.** Nearly equal amplitudes for rotation axes 90° apart are possible for a uniaxial crystal only if the c axis makes similar angles with both axes. A lab- or holder-related modulation would also give it; the group's GeTe data show a holder-mounted diamagnet with about 5 µemu modulation [C-002], so a holder origin of the full 30 µemu is not indicated.

**Standard practice.** Laue orientation of the crystal on each holder face (P-13).

**Strongest reading.** A second mounting gives a similar sign-changing angle sweep and loops.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d–f
- **Would settle it:** State the crystal axes relative to the rotation axis for both mounts.
- **Summary:** A similar result is shown for a second mounting, with unknown crystal orientation.

### B-05: Mount of the Fig. 3a curves

**Claim (verbatim).** "The curves are obtained for the top mount position of the sample for 15 kOe magnetic field." (Fig. 3 caption, p. 4)

**Internal evidence.** The 100 K curve of Fig. 3a is the same data as the Fig. 2a curve, which is captioned as side mount. Extracted from the vector paths, they differ by under 0.2 µemu rms (about a tenth of the point noise), and their point-to-point fine structure correlates at 0.99; distinct sweeps at the same nominal conditions (Figs. 2d and 4a) correlate at about 0.1. One of the two captions is therefore wrong for this curve. The 180 K curve of Fig. 3a is likewise the Fig. 4c 15 kOe curve; both are captioned top mount.

**Literature.** None needed.

**Alternatives.** Replotting one sweep in two figures is ordinary; only the mount label cannot be right twice.

**Standard practice.** Label replotted data and give one mount for each sweep (P-7).

**Strongest reading.** One sweep appears under two mount labels.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a and Fig. 3a
- **Would settle it:** The raw data files for Figs. 2a and 3a with their mount records.
- **Summary:** The Fig. 3a 100 K trace is identical to the side-mount trace of Fig. 2a.

### B-06: Temperature shift at nearly constant amplitude

**Check.** Extracted 2α amplitudes are 29.9, 30.9, 32.1 and 33.3 µemu at 80, 100, 150 and 180 K (an 11% rise) while the mean moves by 50 µemu. This is shown as measured. Published CrSb χ changes by only about 5% between 100 and 180 K [C-006], about 3 µemu for this crystal, so the shift is not explained by bulk CrSb; see B-16.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The raw traces show a large shift at nearly constant amplitude.

### B-07: Loop shape

**Check.** All loops show this shape in the extracted data. The claim is about the measured signal; whether the low-field part comes from the sample is B-12 and D-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3b, 5
- **Summary:** The loops have linear high-field branches and a small low-field hysteretic feature.

### B-08: Slope sign follows M(α)

**Claim (verbatim).** "The slope of the linear branches well correlates with M (α) oscillations, so it is positive for M (α) maxima and negative for M (α) minima." (Abstract; Sec. V)

**Internal evidence.** High-field slopes from linear fits (µemu/kOe): 1.39 mg, 100 K: about −1.6 and +2.2 (side), −1.8 and +1.8 (top). 1.39 mg, 180 K: +0.75 at the M(α) minimum and +4.4 at the maximum. 2.75 mg: +1.9 and +6.0 at 100 K, +0.4 and +4.7 at 180 K. The slope is larger at maxima than at minima in every case, but is negative at minima only for the 1.39 mg crystal near 100 K.

**Literature.** None needed.

**Alternatives.** A background of fixed negative slope added to a positive anisotropic one (A-02).

**Standard practice.** Background-subtracted slopes with uncertainties (P-2, P-10).

**Strongest reading.** The high-field slope tracks M(α): larger at maxima than minima; negative at minima for the 1.39 mg mount at 100 K only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 5a, 5c
- **Would settle it:** Slopes of both crystals after subtracting a measured background.
- **Summary:** Slopes follow M(α), but are positive at minima at 180 K and for the larger crystal.

### B-09: Negative slope in the hysteresis region

**Claim (verbatim).** "The hysteresis region is always characterized by negative (diamagnetic-like) M (H) slope, even for the the M (α) maxima (the red curves)" (Sec. III, p. 3; Fig. 2 caption; repeated in Sec. IV)

**Internal evidence.** Least-squares slopes of the extracted data within |H| < 1 kOe, both branches pooled (µemu/kOe): 1.39 mg 100 K red −0.1 (side), −1.6 (top); 1.39 mg 180 K red +1.4 (Fig. 3b); 2.75 mg red +3.3 (100 K, Fig. 5a, also visible in 5b) and +1.9 (180 K, Fig. 5c). The M(α)-maximum curves therefore often rise monotonically through the hysteresis region.

**Literature.** None needed.

**Alternatives.** What is common to all loops is a small negative-sense step left after subtracting the linear high-field term (half-difference of the two high-field intercepts, about −1.5 to −6 µemu).

**Standard practice.** State the linear term subtracted and show the remainder (P-5).

**Strongest reading.** After subtracting the high-field linear term, each loop keeps an inverted (negative-sense) step; the measured slope is negative for the minimum curves and for some 100 K maximum curves only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 5b, 5c
- **Would settle it:** Background-subtracted loops with the linear term removed, for both crystals.
- **Summary:** The paper's own maximum-angle loops have positive low-field slope for the larger crystal and at 180 K.

### B-10: High-field slopes at 180 K

**Check.** Fitted slopes go from −1.8 to +0.75 (50°) and from +1.8 to +4.4 µemu/kOe (140°) between 100 and 180 K; their difference stays 3.6 µemu/kOe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 3b
- **Summary:** Both slopes rise by the same amount for the 1.39 mg mount.

### B-11: Rotating remanence

**Check.** Fits give a 2π-periodic amplitude of 0.69 µemu at 100 K, falling to 0.14–0.18 µemu at 180–190 K, against point noise of 0.28 µemu with 360 points. The periodicity is established; it rides on a constant of about −3.4 µemu (B-13). The negative value at α = 0° relative to the mean, after magnetizing at 0°, indicates a remanence antiparallel to the magnetizing field, which the paper does not remark on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** A sub-µemu component that rotates with the sample is resolved.

### B-12: Ferromagnetic-like ordering in the sample

**Claim (verbatim).** "low-field hysteresis can be attributed to the ferromagnetic-like spin ordering in the sample" (Sec. III, p. 3)

**Internal evidence.** The loop step (about −1.5 to −6 µemu) has an inverted sense, is similar at minima and maxima, and does not grow with mass (2.75 mg: about −1.5 to −4 µemu). The rotating remanence is only 0.7 µemu.

**Literature.** The group's own GeTe data on the same magnetometer model show an inverted, clockwise low-field loop in a diamagnetic compound, from below 1 µemu (0.82 mg) to 4.5 µemu (9.54 mg) [C-002]. Its authors attribute it to GeTe surface states and argue against a holder origin from the mass dependence and because no linear term can invert a loop. That does not cover non-linear instrumental terms; the likeness still calls for an empty-mount loop.

**Alternatives.** Holder, grease or magnet-field artefact (remanent field of the electromagnet, field-reading lag); a minor magnetic phase. None is excluded by measurement.

**Standard practice.** Empty-mount loop with the same sweep protocol; a reference sample (P-3, P-11).

**Strongest reading.** A small part of the remanence (about 0.7 µemu at 100 K) turns with the sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3c, 5; C-002
- **Would settle it:** Loop of the empty mount and of a non-magnetic reference under the same protocol.
- **Summary:** The larger loop step is not shown to come from the sample; similar loops appear for diamagnetic GeTe.

### B-13: Negative magnetization in low fields

**Claim (verbatim).** "We wish to emphasize, that sample magnetization is still negative in low fields even at 180 K temperature, as depicted in Fig. 4 (d)." (Sec. III, p. 3; also Sec. III on Fig. 5d)

**Internal evidence.** All zero-field angle sweeps are centred at the same value: −3.47 (1.39 mg, 100 K), −3.40 (1.39 mg, 180 K) and −3.50 µemu (2.75 mg, 100 K), and Fig. 3c never becomes positive. The full loops are also displaced: (M(+15) + M(−15))/2 is about −2.7 µemu in all loops of both crystals. Derivation: a moment fixed in the sample and rotated about an axis perpendicular to the detection direction gives m⊥ cos(α − α0), whose average over a turn is zero. A constant that does not turn with the sample, and does not change with sample mass or temperature, is not a sample remanence.

**Literature.** None needed.

**Alternatives.** A magnetometer zero offset. This explains the three observations above.

**Standard practice.** Measure and subtract the zero offset; check that major loops are odd, M(H) = −M(−H) (P-11).

**Strongest reading.** The authors can reply that the 0.5–1 kOe curves of Fig. 4d still dip below the zero-field level. They do: after removing the offset, the 1.39 mg minima read about −1.3 µemu at 0.8–1 kOe and 180 K (−3.9 at 100 K, 1 kOe), and zero at H = 0; maxima are positive. For the 2.75 mg crystal the minima at 1 kOe and 100 K are about zero (Fig. 5d). Whether the residual comes from the sample or the mount is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 4b, 4d, 5d
- **Would settle it:** Zero reading of the magnetometer with and without the empty mount.
- **Summary:** Most of the plotted negative level is a constant offset; a residual of about −1 µemu at 180 K remains at 0.8–1 kOe for the 1.39 mg minima only.

### B-14: Minima always negative for the larger crystal

**Check.** For the 2.75 mg crystal the minima at 15 kOe are +21 µemu at 100 K (Fig. 5a inset, 5d), and the 35° loop at 180 K reads about +1 µemu at +15 kOe (Fig. 5c). The minima are negative only at low field, where the offset of B-13 dominates.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, 5c, 5d
- **Summary:** Fig. 5 itself shows positive minima at high field.

### B-15: Second crystal

**Check.** The 2.75 mg crystal shows π periodicity with 2α amplitude 28.7 µemu, angle-dependent slopes and a low-field loop. The 'details' include the loss of the negative slope and of the sign change, treated in B-03 and B-08. With that reading the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** The π-periodic modulation and loops recur; the negative slope does not.

### B-16: Temperature dependence belongs to the sample

**Claim (verbatim).** "Thus, the temperature dependence of the M (H) branches is due to the sample itself and it is not affected, e.g., by the experimental setup." (Sec. III, p. 4; Sec. IV (ii))

**Internal evidence.** Slopes rise from 100 to 180 K for the 1.39 mg mount and fall for the 2.75 mg mount.

**Literature.** Published CrSb χ is nearly flat and slightly rising over this range [C-006].

**Alternatives.** Each mounting has its own grease and holder contribution with its own temperature dependence; a difference between two mountings does not separate sample from mount. An intrinsic CrSb property would not have opposite sign in two crystals of one growth unless an uncontrolled impurity differed.

**Standard practice.** Measure the empty mount against temperature (P-10).

**Strongest reading.** The temperature dependence differs between the two mountings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 5a, 5c; C-006
- **Would settle it:** M(T) of the empty mount and remounting the same crystal.
- **Summary:** Opposite trends in two mountings do not show an intrinsic origin.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-08, B-12
- Registry changes made in this phase: none
