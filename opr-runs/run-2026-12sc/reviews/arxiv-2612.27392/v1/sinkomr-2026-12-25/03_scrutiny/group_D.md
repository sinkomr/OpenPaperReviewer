# Group D

### D-01: Small avoided crossings at γ = 15°

**Check.** Fig. 4a shows breaks in the resonator line where the computed spin frequency crosses it; the gap is small compared with that of Fig. 4b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Crossings appear at the predicted positions after one offset.

### D-02: Predicted couplings 7 and 9 MHz

**Check.** From Eq. 8, ηφzpf ESO sin γ = 0.13 × 232 × 0.26 = 7.8 MHz, the mean of the two values. The ESO = 232 MHz zero-field fit and second-harmonic coefficients for this configuration are not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Eq. 8
- **Would settle it:** The Supplementary Information with the zero-field fit for this configuration.
- **Summary:** Order of magnitude follows from Eq. 8; inputs and model are in missing material.

### D-03: Measured vacuum Rabi splitting

**Claim (verbatim).** "A linecut at resonance (Fig.4c) shows a splitting 2g/2π = 76 MHz" (p. 5, Fig. 4c)

**Internal evidence.** The linecut of Fig. 4c was recovered from the vector graphics (360 points). A four-Lorentzian fit made for this review puts the outer dips at 4.629 and 4.706 GHz (separation 78 MHz) and the inner ones at 4.650 and 4.679 GHz (29 MHz). The 2D map shows two branches bending away from the resonator near −316.85 mT, which corresponds to the anticrossing near −317 mT seen in Fig. 4b.

**Literature.** Not needed.

**Alternatives.** A two-level system or another pair transition could anticross the resonator. The position and size of the crossings follow the field angle and spin model (Fig. 4a,b), which a charge defect would not.

**Standard practice.** P-3, P-9: no uncertainty on 2g; the raw linecut is shown and the dips are visible without the fit (P-20).

**Strongest reading.** 2g/2π ≈ 76-78 MHz at this anticrossing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** An independent fit of the plotted points gives the quoted splitting.

### D-04: Agreement with a parameter-independent prediction

**Claim (verbatim).** "consistent with the 78 MHz predicted by our model, in which all parameters except the flux offset are determined independently" (p. 6, Discussion)

**Internal evidence.** The dashed curve in Fig. 4b follows the data and 78 MHz is close to 76 MHz. The inputs (ED, ESO = 308 MHz, second harmonics, scaled EZ, bare frequency, period) are not listed; no zero-field fit at this configuration is shown, and EZ is scaled from 100 mT to 320 mT. Eq. 8 with the quoted numbers gives at most about 0.13 × 308 × 0.85 ≈ 34 MHz for g/2π, below the 39 MHz quoted for this crossing, so a second-harmonic correction of at least 15 % is needed.

**Literature.** Not needed.

**Alternatives.** An adjusted or configuration-specific parameter would also give agreement; the main text does not allow this to be checked.

**Standard practice.** P-4, P-19.

**Strongest reading.** The model curve tracks the measured resonator line.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b and caption; Eq. 8
- **Would settle it:** A table of the model inputs for Fig. 4 with uncertainties and the zero-field fit they come from.
- **Summary:** Agreement is shown, but the independence and size of the prediction cannot be checked.

### D-05: Strong, tunable coupling

**Claim (verbatim).** "we demonstrate strong, tunable coupling between a hole Andreev spin in a single quantum dot and a microwave photon, with g/2π = 38 MHz exceeding both the resonator and spin linewidths" (Abstract; Fig. 4)

**Internal evidence.** 2g = 76 MHz exceeds κ/2π = 4.2 ± 0.2 MHz and γs/2π = 16.7-19.0 MHz; with these, 4g²/(κγs) = 4 × 38² / (4.2 × 19) ≈ 72. The drawn fits in Fig. 4d,e have the quoted widths (4.0 and 19 MHz). Coupling is changed between about 7 and 38 MHz by field direction and gate configuration (Fig. 4a-c).

**Literature.** The criterion used for spin-photon strong coupling in silicon devices is the same comparison [C-015].

**Alternatives.** The linewidths were measured away from resonance and, for γs, at other field magnitudes (250, 369 mT); the margin is large enough that this does not change the conclusion. A non-spin transition is addressed under D-03.

**Standard practice.** P-23 met. Not shown: two-tone data approaching the crossing, and a charge-stability map that fixes the single dot (both optional).

**Strongest reading.** Strong coupling between the spin transition of this hybrid dot state and a resonator photon.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-015
- **Summary:** Splitting exceeds both linewidths by a wide margin.

### D-06: Spin linewidth

**Check.** A Lorentzian refit of the plotted points in Fig. 4e gives 18 MHz, and the drawn curve has 19 MHz. It was taken at about −98 dBm, so it is an upper bound on the low-power width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Refit agrees with the quoted width.

### D-07: Inner doublet as Jaynes-Cummings ladder transitions

**Claim (verbatim).** "The inner pair, split by 29 MHz, is close to the 2(√2 − 1)g/2π ≈ 31 MHz expected for transitions between the first and second excitation manifolds" (p. 5, Fig. 4c caption)

**Internal evidence.** The inner dips are present (29 MHz apart). In the 2D map the deeper inner feature, near 4.679 GHz, is a continuous line running through the whole field range with about the slope of the uncoupled resonator.

**Literature.** Reference 15 reports the observation of the √n ladder in circuit QED (abstract read in Phase 7) [C-018].

**Alternatives.** An uncoupled resonator line (periods spent in a state without the resonant transition, for example another parity or charge state) would give a central line. Transitions from the first manifold need it to be populated, which needs probe photons or heating; neither power nor temperature is given. The explanation is referred to the Supplementary Information.

**Standard practice.** P-7, P-22: a probe-power series is the usual test.

**Strongest reading.** An inner structure exists with a splitting near the ladder value.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c and caption
- **Would settle it:** Linecuts at resonance versus probe power, and the model of the Supplementary Information.
- **Summary:** The ladder assignment rests on missing material; a central line has other explanations.

### D-08: Second harmonic explains unequal couplings

**Check.** The two predicted couplings differ by ±13 % (7, 9 MHz) and ±20 % (26, 39 MHz), while the only second harmonic quoted in the main text is 4 %. The coefficients used are in missing material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 2 caption
- **Would settle it:** The second-harmonic coefficients of both energy terms for each configuration.
- **Summary:** The stated cause cannot be checked from the main text.

## Group D summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
