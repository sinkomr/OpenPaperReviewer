# Group C: Charge-insensitive working point and model

### C-01: Minimum of f02 versus EJ exists

**Check.** Diagonalizing Eq. (2) with EC/h 0.883 and EL/h 0.999 GHz gives a minimum f02 = 3.555 GHz at EJ/h = 3.22 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Reproduced numerically.

### C-02: First-order dephasing protection at that point

**Check.** Chain rule, valid to first order and when the gate acts only through EJ. Second-order shifts remain: the model gives d2f02/dEJ2 about 0.40 /GHz. It does not by itself imply a long measured T2 (see E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (4)
- **Summary:** Where df02/dEJ is zero the linear gate-noise sensitivity vanishes.

### C-03: Possible in fluxonium, not in gatemon

**Check.** For a transmon-like junction f01 is about sqrt(8 EJ EC)/h - EC/h, with no stationary point in EJ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Holds for the gatemon qubit transition, which rises monotonically with EJ.

### C-04: Gate sensitivity of 76 GHz/V

**Claim (verbatim).** "around the red dashed line, where ∂EJ /∂VG ≈ 76 GHz/V"

**Internal evidence.** Fig. 3b at 600 dpi gives df01/dVG of 47 to 50 GHz/V near VG*, where f01 is about 4.60 GHz. The transmon-like relation f01 = sqrt(8 EJ EC)/h - EC/h with EC/h 0.883 GHz gives dEJ/dVG = slope x (f01 + EC/h) / (4 EC/h), or 73 to 78 GHz/V, which reproduces the value. Dropping the -EC term gives about 65, and inverting the full fluxonium Hamiltonian at zero flux about 85.

**Standard practice.** The inversion and an uncertainty are not stated (P-2). The text's scaling f01 proportional to sqrt(EJ) is marked approximate.

**Strongest reading.** As written, as an approximate value with a model dependence of roughly 15%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The value is reproduced from Fig. 3b and EC; the method and uncertainty are not stated and other inversions give 65 to 85 GHz/V.

### C-05: f02 minimum where f01 is gate sensitive

**Claim (verbatim).** "we observe a local minimum in f02 (Φext = Φ0 /2) at a voltage bias VG∗"

**Internal evidence.** Fig. 3e has a minimum at 3.615 GHz near -0.423 V, resolved by points on both sides; Fig. 3b shows f01 still rising steeply there (about 50 GHz/V).

**Alternatives.** Gate hysteresis or drift between the two sweeps would shift the voltages, not remove a minimum. Fig. 6 (right) replots the same data.

**Standard practice.** One sweep, one device (P-1, P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,e
- **Summary:** Both sweeps show it directly.

### C-06: Minimum is due to insensitivity to EJ

**Claim (verbatim).** "the local minimum arises not because the junction energy is insensitive to the gate voltage (∂EJ /∂VG ̸= 0), but because the transition is insensitive to the junction energy"

**Internal evidence.** Fig. 3b,e. The argument is independent of the fitted model apart from the assumption that gate voltage changes only the junction amplitude.

**Alternatives.** The gate also changes channel transparencies and so the harmonic content of the current-phase relation; the minimum could then involve cancellation between harmonics. The model mismatch in C-09 leaves room for this. It would not change that df02/dVG = 0 while df01/dVG is large.

**Standard practice.** A fit that reproduces f02(VG) would confirm the mechanism (P-8); the present one does not (C-09).

**Strongest reading.** As written, for an effective single EJ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,e
- **Summary:** f02 is stationary where f01(0) is not, which follows by the chain rule if the gate acts only through EJ.

### C-07: Second charge-insensitive maximum of f02

**Claim (verbatim).** "there is also a charge-insensitive maximum in the f02 (Φext = Φ0 /2) spectrum at a gate voltage corresponding to a maximum in the f01 (Φext = 0) transition"

**Internal evidence.** In Fig. 3e no line is visible from about -0.412 to -0.398 V. The text a few lines later says the signal disappears there, which is what a coupling proportional to dEJ/dVG predicts.

**Alternatives.** The two branches could meet elsewhere or saturate; symmetry about the f01 maximum makes a maximum the natural expectation.

**Strongest reading.** Both branches of f02 rise toward the f01 maximum, consistent with a maximum that is dark in gate-line spectroscopy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Drive-line spectroscopy slightly off half flux across -0.41 to -0.40 V.
- **Summary:** The maximum itself is not observed: the line disappears around that voltage and the maximum is inferred from the two branches.

### C-08: Gate-only signal at half flux at the ChIVE point

**Check.** The two panels share the same axes and differ only in the line used; 3f shows the gap at 0.500.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,f
- **Summary:** Fig. 3c is continuous through 0.5; Fig. 3f has a gap.

### C-09: Model deviation is slight

**Claim (verbatim).** "The slight deviation between theory and experiment may arise from higher harmonic contributions of the nanowires, nonlinearities in the Josephson junction array, or small gate voltage drifts."

**Internal evidence.** Recomputed with the paper's EC/h 0.883 and EL/h 0.999 GHz: the lowest f02 any EJ can give is 3.555 GHz, while the measured minimum is 3.615 GHz. Drift cannot explain this, because it is a minimum value. Pairing Fig. 3e with Fig. 3b at the same voltage (reading uncertainty about 0.03 GHz), f01(0) near 5.1 GHz goes with f02 near 3.86 GHz, while the model gives about 3.65 GHz; this pairing would be affected by drift. Fig. 6 (right) itself shows the misfit in both panels: near -0.411 V the red curve lies about 0.15 GHz above the f01 data and, near -0.413 V, about 0.15 GHz below the f02 data. The data span about 3.62 to 3.91 GHz; the model over the same f01(0) range spans 3.555 to 3.70 GHz. The red curve of Fig. 6 shows the same offset.

**Alternatives.** The causes the caption lists are untested. A flux offset would have to be about 0.02 flux quanta to raise the model minimum from 3.555 to the measured value (the model gives 3.616 GHz at 0.48 flux), but Fig. 3c,f show the measured f02 at VG* having its minimum, 3.615 GHz, at the symmetry point, which excludes that.

**Strongest reading.** The single-harmonic, one-parameter model reproduces the shape of f02(VG) qualitatively, not its values. The observed minimum does not depend on it. The paper states that there is a deviation, so this is Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 (right); paper: Fig. 3b,e
- **Would settle it:** Fit of f02(VG) and f01(VG) jointly with a transmission-dependent current-phase relation.
- **Summary:** The misfit is 60 MHz at the f02 minimum and about 0.2 GHz near the EJ maximum, not slight compared with the measured tuning.

### C-10: Fitted coupling agrees with finite-element model

**Claim (verbatim).** "βR = 0.096, in agreement with the finite-element models."

**Internal evidence.** The sentence compares the measured EC/h 0.883 GHz and beta_R 0.096 with finite-element values of 0.87 GHz and 0.11: 1.5% and 13% apart. It makes no statement about the control-line couplings beta_D and beta_G, which are not measured; their relation to the Rabi fit is taken up in D-03.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supplementary p. 11
- **Summary:** EC and beta_R agree with finite-element values to 1.5% and 13%; the claim does not extend to the control-line couplings.

## Group C summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05
- Registry changes made in this phase: none
