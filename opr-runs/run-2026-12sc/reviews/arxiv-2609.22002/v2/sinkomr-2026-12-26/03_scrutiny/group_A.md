# Phase 3: Group A, Setup, method and derived values

### A-01: Mode orientation

**Check.** Suppl. Fig. 2a shows mostly vertical field inside the cube for TM010, with horizontal components near the upper edges; 2b shows in-plane field for TE011. The same mode assignment was used in the earlier design work [C-002]. Table 3 assigns each mode's whole loss to one component although Eq. (8) has two; the split of p between components is not given, so a note: report it (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Suppl. Fig. 2; C-002
- **Summary:** Field maps show mainly the intended polarization inside the crystal; the cross-component share is not given.

### A-02: Cavity losses

**Claim (verbatim).** "Both cavities were pre-processed with chemical treatments to ensure that their intrinsic quality factors are considerably higher than those of the crystal samples" (Results, p. 3)

**Internal evidence.** Suppl. Note 1 states bare Q0 above 1e8, citing literature on the treatments; no measurement of these two cavities is shown.

**Alternatives.** With the cube on the cavity floor under a spring-loaded rod, contact, seam or holder loss could differ from the bare cavity. Nothing measures this.

**Standard practice.** A background measurement with the sample withdrawn or with a low-loss reference cube (P-4, P-14), as done for sapphire in [C-003].

**Strongest reading.** The treated superconducting walls are very probably negligible against Q0 near 1e5; other non-sample losses are not bounded by measurement. This matters for how Qother is read (E-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Suppl. Note 1
- **Would settle it:** Measure the loaded geometry with a reference cube of known low loss (HEMEX sapphire) in both cavities.
- **Summary:** High bare-cavity Q is plausible for these treatments, but no empty or loaded-background measurement is shown.

### A-03: One part in a million

**Claim (verbatim).** "the resonance quality factor is equal to the crystal quality factor contribution up to one part in a million." (Suppl. Note 1, p. 20)

**Internal evidence.** Recomputed from the stated values with a sample Q of 1e5 (loss 1e-5): sapphire loss p × tan δ = 0.18 × 1e-7 = 1.8e-8, a fraction 2e-3; walls with Q above 1e8 give a loss below 1e-8, a fraction below 1e-3. Both are about a thousand times the stated 1e-6.

**Strongest reading.** Sapphire and bare walls contribute at most a few parts in a thousand. That is still negligible, so no conclusion changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Suppl. Note 1, Suppl. Fig. 3
- **Would settle it:** Restate the bound as about 1e-3.
- **Summary:** The paper's own numbers give corrections near 1e-3, not 1e-6.

### A-04: Loss tangents

**Claim (verbatim).** "The resulting participation ratios and dielectric loss tangents in the single-photon regime are summarized in Table 3." (Methods, p. 12, Table 3)

**Internal evidence.** 1/(pQ0) gives 2.47, 1.53, 2.01 and 2.27 e-5, matching the table. The uncertainties do not follow: for AlN TE011, δQ0/Q0 = 0.4/7.0 = 5.7 % and δp = 0.1 points give ±0.09e-5, against ±0.6e-5 printed; for LiNbO3 TE011, 0.9 % gives ±0.02e-5 against ±0.09e-5; for AlN TM010 the printed ±0.04e-5 exceeds the propagated ±0.008e-5. p is quoted to ±0.1 points from room-temperature permittivities, while measured and simulated Qext for AlN differ tenfold, attributed to sample shape (Suppl. Fig. 4).

**Literature.** The earlier cube measurement in this cavity design [C-002] gave tan δ⊥ = 1.73(24)e-5 and tan δ∥ = 1.28(21)e-5 at 50 mK for LiNbO3, with 4.9 % uncertainty on p∥. Here: 2.27(9) and 2.01(1) e-5. The ∥ values differ by 0.73e-5, about 3.5 times the combined uncertainty; the paper does not compare them.

**Alternatives.** Non-sample losses (A-02) would make each value an upper bound. A different crystal, placement or coupling could explain the difference from [C-002].

**Standard practice.** Uncertainty on p including permittivity, placement and shape (P-12).

**Strongest reading.** Effective single-photon loss tangents of roughly 1.5-2.5e-5 for these two mounted cubes, with uncertainties of at least several per cent that are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3, Suppl. Fig. 4; C-002
- **Would settle it:** An uncertainty budget for p and Q0, the second cool-down's values, and a stated reason for the difference from reference [29].
- **Summary:** Central values recompute, but the uncertainties do not follow from the inputs and the difference from the earlier LiNbO3 values is not addressed.

### A-05: Photon-number formula

**Claim (verbatim).** "The average photon number present in the cavity is obtained through the relation for reflection configuration [51]:" (Methods, Eq. (10), p. 12)

**Internal evidence.** For one port on resonance the stored energy is U = 4 Ql² P/(ω Qext). Hence n = U/(ħω) = 4 Ql² P/(ħω² Qext) = 4 Ql² P/(2π h ν² Qext). Eq. (10) prints 4 Ql² P/(h ν² Qext), larger by 2π.

**Literature.** The earlier paper in this design writes the relation with ħω² [C-002]. The cited source [C-012] does not print the formula in its main text.

**Strongest reading.** Photon numbers are about six times lower than computed from Eq. (10), if it was used. Low-power plateaus are flat, so single-photon loss values do not move.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (10); C-002
- **Would settle it:** The code line that converts power to photon number.
- **Summary:** Eq. (10) has h where ħ is required, so photon numbers are high by 2π.

### A-06: Single-photon range

**Claim (verbatim).** "to a minimum magnitude that would be equivalent to an average cavity photon number of n̄ph = 1 to probe the material’s behavior in the single-photon regime." (Methods, p. 12; Fig. 2 top axes)

**Internal evidence.** The largest possible photon number at fixed Q0 (critical coupling) is n = Q0 P/(ħω²). For AlN TE011 (Q0 = 7.0e4, 15.5 GHz) at -160 dBm (1e-19 W) this is 0.007, yet the axis of Fig. 2c reads 1. The other three panels give 2-5 at -140 dBm, consistent with their axes. So either the AlN TE011 photon axis is off by at least two orders of magnitude or its power axis is. Related: the line attenuation for this mode is 90 dB against 60 dB for the others, the footnote on p. 5 limits power to -65 dBm, and Fig. 2c has a point at -60 dBm.

**Strongest reading.** All modes were measured into a power-independent low-power plateau reaching the single-photon regime; the AlN TE011 photon numbers and possibly its Pc are unreliable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Table 2, Suppl. Table 1
- **Would settle it:** Ql, Qext and the delivered power for each mode, and a corrected Fig. 2c.
- **Summary:** Plateaus do extend to about one photon or below, but the AlN TE011 photon axis cannot be right.

### A-07: Compression correction

**Claim (verbatim).** "In the case of an elliptic compression and a coupling coefficient β > 0.5, the correction method completely accounts for the amplifier compression" (Suppl. Fig. 5 caption, p. 23)

**Internal evidence.** Suppl. Fig. 5b shows a good fit after correction; 5d shows a case where it fails. A good fit to a model with two added semi-axis parameters does not show that Q0 is recovered. The paper does not say which data points were corrected.

**Standard practice.** Compare corrected high-power Q0 with a measurement at lower amplifier input (added cold or output attenuation), or inject a known distortion (P-6). This matters for B-06, which rests on the highest-power points.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Note 2, Suppl. Fig. 5
- **Would settle it:** Repeat the highest-power points with the amplifier out of compression.
- **Summary:** Example fits look good, but no test shows that the corrected Q is unbiased.

### A-08: Two cool-downs

**Check.** Suppl. Table 3 is captioned as covering different cool-down runs but has one row per material. No difference between runs is reported (P-11).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Suppl. Table 3
- **Would settle it:** Table 1-3 values for both cool-downs.
- **Summary:** The second cool-down is never shown or quantified.

### A-09: Measurement range

**Check.** Methods give 10-700 mK for AlN and 10 mK-1.5 K for LiNbO3, so the range above 1 K applies to LiNbO3 only. The temperature data in Fig. 3 and Suppl. Fig. 11a begin near 40 mK, not 10 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 12, Fig. 3
- **Would settle it:** State the range per sample and the thermometer reading of the lowest points.
- **Summary:** Above 1 K was reached for LiNbO3 only.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06, A-07
- Registry changes made in this phase: none
