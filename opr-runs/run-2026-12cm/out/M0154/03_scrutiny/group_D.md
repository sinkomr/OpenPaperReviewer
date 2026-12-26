# Group D: model and mechanism

## The calculation used in D-03 to D-06

Eq. (2) was fitted to digitised I–V points above VT (Figs. 2b–5b), with two parameters, a and c = ΓC·VT^(2a−1)/GN, minimising the residual in log(I/IN). With a fixed, the slope d ln(term)/d ln I of each term of Eq. (3), with constant fluctuation amplitudes, was evaluated over the window where the paper finds noise below the normal level.

| Device | fitted a | rms (decades) | threshold term | normal term | ΓC term | measured m | IC/I in window |
|---|---|---|---|---|---|---|---|
| NbS3 | 0.91 | 0.010 | −0.92 | −0.65 | +0.67 | −0.94 | 0.37–0.60 |
| o-TaS3 | 0.67 | 0.016 | −1.64 | −0.57 | +0.10 | −1.00 | 0.82–0.88 |
| NbSe3 | 0.60 | 0.004 | −1.78 | −0.08 | +0.42 | −2.39 | 0.15–0.18 |
| K0.3MoO3 | 0.89 | 0.016 | −1.08 | −0.78 | +0.25 | −2.10 | 0.71–0.80 |

Changing VT by ±15 % moves the threshold-term slopes to: NbS3 −0.85 to −0.98; o-TaS3 −1.4 to −1.9 (the fit with the lower VT is poorer); NbSe3 −1.6 to −2.0; K0.3MoO3 −1.04 to −1.13. The local slope of a sum of positive terms is a weighted mean of the slopes of the terms, so it cannot be steeper than the steepest term.

Analytically, for V ≫ VT with I ≈ IC ∝ V^(2a), the threshold term goes as V^(4a−2)/V^(4a) = V^(−2) ∝ I^(−1/a).

### D-01: two-channel sum

**Check.** Eq. (1) is the standard result for two independent parallel conductance channels; it assumes no cross-correlation, which the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct for independent parallel channels.

### D-02: reduction requires quieter collective current

**Claim (verbatim).** "According to Eq. (1), to have the experimentally observed noise reduction, the normalized noise of the collective current should be smaller than the normalized noise of normal electrons." (p. 15)

**Internal evidence.** The sentence speaks of the experimentally observed reduction. With sC = sN = s, Eq. (1) gives s[(IN/I)² + (IC/I)²], which is below s but never below s/2, so it allows a reduction of at most 2. The measured ℱ are 3.3 to 5.3, so within Eq. (1) with constant sN they cannot be reached unless sC < sN. With constant sN, sC/sN ≤ (1/ℱ − ρ²)/(1 − ρ)², ρ = IN/I, which gives about 0.07 (NbS3), 0.24 (o-TaS3) and 0.26 (K0.3MoO3). The largest reduction equal noises could give at these ρ is 1/(ρ² + (1−ρ)²), for instance 1.9 for NbS3. NbSe3 does not fit Eq. (1) with IN = GNV at all (D-08).

**Alternatives.** A change of sN with field or temperature would remove the requirement; this is the premise of Eq. (1) as used, not a flaw of the sentence.

**Standard practice.** P-13.

**Strongest reading.** As written, for the measured sizes and constant sN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reductions of 3.3 to 5.3 exceed what equal channel noises allow, given constant sN.

### D-03: theory predicts 1/I for a ≲ 1

**Claim (verbatim).** "For typical values of 𝑎 ≲ 1, at 𝑉 ≫ 𝑉𝑇 , the theory predicts the noise scaling as 1/𝐼 [30]." (p. 17)

**Internal evidence.** From Eqs. (2)–(3) the threshold term goes as I^(−1/a) when the CDW current dominates: I^(−1) only at a = 1, I^(−1.5) at a = 0.67, I^(−2) at a = 0.5. When the normal current dominates it goes as I^(4a−4). The statement that 1/I is the slowest-decaying term holds in the CDW-dominated limit for a ≤ 1, not the statement that 1/I is predicted.

**Literature.** Ref. 30 uses the same model and states 1/I for the second threshold component [C-001]; its own expressions give V^(−2), which is 1/I only when I ∝ V².

**Alternatives.** Not applicable.

**Standard practice.** Report a and ΓC (P-28). Neither is given.

**Strongest reading.** Eq. (3) gives about 1/I when I ∝ V² at high bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (3); C-001
- **Would settle it:** the fitted a for each device and the implied slope.
- **Summary:** The model's asymptotic slope is −1/a, not −1.

### D-04: 1/I data are threshold noise

**Claim (verbatim).** "in NbS3, o-TaS3, and (TaSe4)2I, the current sensitivity to fluctuations in the effective depinning threshold remains sufficiently large that the absolute threshold-induced noise increases with current. This produces the observed approximately 1/I normalized dependence, consistent with Eq. (3)." (p. 17)

**Internal evidence.** No fit of Eq. (3) is shown. The calculation above: NbS3 is consistent (−0.92 against −0.94). For o-TaS3 the threshold term alone gives −1.6, not −1.0; a mixture with a normal or constant term could average to −1, but then the slope is not produced by the threshold term. (TaSe4)2I was not reanalysed; overlapping authors report its fit [C-001].

**Alternatives.** A mixture of terms; heating.

**Standard practice.** Fit the noise model to the noise data (P-28), as ref. 30 did.

**Strongest reading.** For NbS3 the threshold term of the fitted model has the observed slope.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Eqs. (2), (3), Figs. 2b, 3b
- **Would settle it:** Eq. (3) fitted to each noise curve with a taken from the I–V fit.
- **Summary:** With a from the paper's own I–V curve, o-TaS3 should fall as about I^−1.6.

### D-05: 1/I² data may be collective-current noise

**Claim (verbatim).** "In NbSe3 and K0.3MoO3, we observe the dependence closer to 1/I2, which may be related to the noise of collective current" (p. 17)

**Internal evidence.** Nothing is offered beyond the slope. In NbSe3 the collective fraction is only about 0.17 (I/IN ≤ 1.20), so (IN/I)² ≈ 0.70: with sN constant, no value of the collective noise, even zero, takes the total below 0.70 sN, yet the data reach 0.3 sN before the heating band. The collective noise cannot then be the source of the fall. For K0.3MoO3 an sC that itself falls steeply with current is possible but is not part of Eq. (3) with constant amplitudes, and no evidence for it is given.

**Alternatives.** Field or temperature dependence of sN; heating; contacts. The paper's own reply for NbSe3 is that IN = GNV overstates the normal current (p. 19); if IN/I ≤ 0.55, as its bound requires, the collective channel is large enough to contribute, but then its fraction is not known.

**Standard practice.** P-27, P-28.

**Severity note.** The sentence says "may", p. 17 adds that the measurements do not uniquely identify the mechanisms, and the conclusions claim only experimental constraints, so no conclusion changes.

**Strongest reading.** The two devices fall more steeply than the fitted threshold term (K0.3MoO3) or than its range (NbSe3); the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Eqs. (1), (6)
- **Would settle it:** an independent determination of sC and sN against current.
- **Summary:** A hedged suggestion with no evidence; in NbSe3 it needs a normal current other than IN = GNV.

### D-06: exponents separate the mechanisms

**Claim (verbatim).** "the distinct power-law exponents provide a possible experimental signature for separating their contributions" (p. 17)

**Internal evidence.** The threshold term's slope is −1/a, set by the I–V shape, so a slope of −2 can equally come from threshold noise with a = 0.5, and the fitted a values predict different slopes from device to device for one and the same mechanism. The intrinsic term has no predicted current dependence at all.

**Alternatives.** As above.

**Standard practice.** A signature needs distinct predictions.

**Severity note.** The paper offers this only as a "possible" signature, after saying the mechanisms are not uniquely identified (p. 17); the conclusions claim only constraints for future theory.

**Strongest reading.** Exponents constrain a model once a and the channel fractions are fixed independently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-04, D-05
- **Basis:** paper: Eqs. (2), (3)
- **Would settle it:** separate predicted exponents for the two mechanisms from stated parameters.
- **Summary:** Neither mechanism has a unique exponent in the paper's model.

### D-07: upper bound ℱ ≤ (I/IN)²

**Check.** Eqs. (4)–(6) follow: 1/ℱ is the normal term plus non-negative terms, given constant sN and independent channels. Both assumptions are needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra is correct under the stated assumptions.

### D-08: NbSe3 exceeds the bound because IN is mis-extrapolated

**Claim (verbatim).** "in NbSe3 the noise reduction is larger than the theoretical upper bound. This is likely because the normal electron current extrapolated as IN = GNV deviates from its actual value." (p. 19)

**Internal evidence.** ℱ = 3.3 exceeds (1.20)² = 1.44 by 2.3 times (and by about 3.9 times if the V/VT = 11.3 point is used). To satisfy the bound the true IN/I must be ≤ 0.55 against 0.83 extrapolated, so about a third of the normal current must be missing. No measurement shows this.

**Literature.** The abstracts of refs. 57 and 58 report that CDW motion changes the Hall voltage and transverse conduction in bulk NbSe3 [C-008, C-009]. Ref. 57 covers the low-temperature CDW and was read as an abstract. The preprint of ref. 58 was read in full: it measures transverse conduction in bulk crystals, including at 130 K, and discusses CDW-phase effects. Neither quantifies a loss of longitudinal normal current at 100 K.

**Alternatives.** sN itself falls with field or temperature (which breaks the bound without any change in IN); heating; contact weighting.

**Standard practice.** P-27.

**Strongest reading.** The data show that the model with constant sN and IN = GNV fails for this device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Eq. (6); C-008; C-009
- **Would settle it:** Hall or other independent measurement of the normal current in this device at the same bias.
- **Summary:** One explanation of a model failure is preferred without test against alternatives.

### D-09: dilution explains the inhibition

**Claim (verbatim).** "We interpret the noise inhibition within a two-channel transport model, in which the increasing collective current reduces the relative contribution of normal-carrier fluctuations" (abstract)

**Internal evidence.** For NbS3, o-TaS3 and K0.3MoO3 the ℱ values lie within the bound, so dilution can accommodate them. For NbSe3 it cannot (D-08). No quantitative fit of the model to any noise curve is shown.

**Literature.** Ref. 30 fitted such a model for (TaSe4)2I [C-001].

**Alternatives.** Heating, contacts, field dependence of sN.

**Standard practice.** P-9, P-28.

**Strongest reading.** Dilution is a consistent reading for three devices, under IN = GNV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (6), Table II
- **Would settle it:** a fit of Eq. (3) to each curve with alternatives bounded.
- **Summary:** Consistent in three devices, violated in NbSe3, fitted in none.

### D-10: correlated dynamics suppress intrinsic noise

**Claim (verbatim).** "the spatially correlated dynamics of the sliding electron–phonon condensate suppress intrinsic collective-current noise." (abstract)

**Internal evidence.** Within Eq. (1) with constant sN and no heating or contact effect, the NbS3, o-TaS3 and K0.3MoO3 data imply an effective sC/sN of at most about 0.07–0.26 (D-02). That supports a low effective collective noise, model-dependently. Nothing measured varies the correlation length or coherence, so the attribution to spatial correlation is a qualitative argument. The paper calls it plausible on p. 20 and writes "may" in the conclusions; the abstract gives it as the interpretation without that hedge.

**Literature.** Ref. 32 treats phase elasticity against impurity pinning [C-006]; it does not address noise. Ref. 19 ties broadband-noise amplitude to a dynamic coherence volume [C-007].

**Alternatives.** As in D-09. A quieter current could also reflect averaging over many independent domains without any special stiffness.

**Standard practice.** Vary size, disorder or coherence (narrow-band noise) and see the noise follow (P-11).

**Strongest reading.** Under the two-channel model the collective channel appears quieter than the normal one in three devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Table II; C-006
- **Would settle it:** noise against channel volume or narrow-band-noise coherence at fixed bias.
- **Summary:** A low effective collective noise is inferred from a model; its cause is not tested.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09
- Registry changes made in this phase: none
