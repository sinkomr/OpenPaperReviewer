# Phase 3: Group F, Excitation, leakage and the third level

### F-01: Excitation curve agreement

**Claim (verbatim).** "it qualitatively reproduces the measured external flux dependence, including the two-peak structure near the IFQ and the HFQ and the appreciably larger excitation rate at the HFQ" (Sec. IV D, p. 7)

**Internal evidence.** Medians from the vector data: ΔΓ↑ = 11.2 ms⁻¹ at 0, 10.8 at 0.1, 11.5 at 0.25, 14.0 at 0.3 and 23.9 at 0.5 Φ0. The model has a peak at 0 (about 7.6 at exactly 0 against 3.8 at 0.1 Φ0, recomputed) that the data do not show. The model also lies 1.5 to 3.5 times below the data away from 0 flux. The larger rate at half flux is reproduced.

**Literature.** Not a literature question.

**Alternatives.** Leakage into |3⟩ (F-02) could fill in the dip around the model peak: the recomputed sum of 0→1 and 0→3..6 is 14.6, 11.9, 11.9 at 0, 0.1, 0.25 Φ0, much flatter and near the data. That is a different model from the dotted curve this sentence describes.

**Standard practice.** The paper itself states a quantitative disagreement (Sec. IV D), and Sec. V claims success for de-excitation only, so no conclusion rests on this sentence. (P-10, P-11)

**Strongest reading.** The dotted curve reproduces the rise toward half flux and underestimates the rate everywhere; it does not reproduce a two-peak structure in the data, because the data have one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Residuals of ΔΓ↑ against flux near 0.
- **Summary:** The measured excitation rate has no peak at 0 flux.

### F-02: Leakage explains the inversion

**Claim (verbatim).** "We therefore identify leakage to higher excited states as a plausible explanation for the observed apparent rate inversion." (App. K 1, p. 21)

**Internal evidence.** Only |3⟩-|6⟩ are read as |1⟩. At 0.5 Φ0 the 0→3 rate vanishes (Fig. 14a) and 0→3..6 sums to about 2.1 ms⁻¹ (recomputed with x_qp fitted here). Model 0→1 plus this is about 18 ms⁻¹, below the model and measured de-excitation (about 20) and ΔΓ↑ of 24. Further out 0→3 grows: below about 0.44 and above 0.56 Φ0 the sum exceeds model de-excitation (12 against 8 at 0.3), so leakage does produce an inversion on the flanks. The other route, |2⟩, has a predicted 0→2 of about 12 ms⁻¹, but |2⟩ is resolved, the measured ΔΓ02 is below about 1 ms⁻¹, and the three-level fit keeps the inversion (Fig. 12a). Leakage during the readout or injection pulse happens at the same bias for every delay and so mainly shifts offsets.

**Literature.** No outside source bears on this.

**Alternatives.** A non-thermal distribution (App. K 2) fits better but needs a width the paper argues against; measurement-induced transitions; a model with more than one QP temperature. None is established.

**Standard practice.** A leakage budget against the excess would be expected (P-17); the paper says quantification is beyond its scope (Sec. IV D) and names readout of leakage states as the main limitation (Sec. V).

**Strongest reading.** Leakage into |3⟩ plausibly explains the apparent inversion on the flanks of the half-flux region, not between about 0.45 and 0.55 Φ0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 11(a), 13, 14(a), 12(a)
- **Would settle it:** Readout that resolves |3⟩ and |4⟩ (or shelving or a different readout flux) at half flux under injection.
- **Summary:** Simulated leakage gives an inversion on the flanks but not near half flux, where the measured inversion is largest.

### F-03: De-excitation insensitive to leakage

**Check.** The argument holds for |3⟩-|6⟩, which stay in the |1⟩ cluster. For |2⟩, Fig. 12(a) shows ΔΓ10 essentially unchanged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cluster separation and the three-level refit support it.

### F-04: Third level changes little

**Check.** Fig. 12(a) matches Fig. 4(c), and the refit x_qp is the same 3.6×10⁻⁶. A simulation using the Fig. 11 rates shows the omitted Γ20, Γ21 change fitted Γ01 and Γ10 by about 6 percent or less.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure and refit agree; a simulation of the omitted terms moves 0↔1 rates little.

### F-05: Dropping decay of level 2

**Claim (verbatim).** "the terms proportional to Γ20 and Γ21 do not contribute to the initial population dynamics to linear order in time. We therefore restrict the analysis to the four transition rates" (App. J 2, p. 20)

**Internal evidence.** Fig. 11 gives Γ20 + Γ21 = 141 ms⁻¹ after injection (lifetime 7 µs), so the product with 16 µs is 2.3. Simulating full three-level dynamics with those rates and fitting the restricted model returns Γ02 = 0.55 for a true 1.1 ms⁻¹, and 5.7 for a true 12; Γ01 and Γ10 move by at most about 6 percent.

**Literature.** Elementary kinetics.

**Alternatives.** Not applicable.

**Standard practice.** Check the neglected terms with the measured rates (P-7). (P-7)

**Strongest reading.** The restriction is adequate for the 0↔1 rates, not for the absolute size of Γ02 and Γ12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11 caption; App. J 2
- **Would settle it:** Fit with Γ20 and Γ21 fixed to the values measured in the three-preparation dataset.
- **Summary:** True to linear order, but the 16 µs window is longer than the level-2 lifetime, biasing Γ02 about twofold.

### F-06: Misread level 2

**Claim (verbatim).** "our simulations predict larger values of ∆Γ02 and ∆Γ12 than those observed experimentally [Fig. 14], suggesting that a fraction of the |2⟩ population is misidentified as |0⟩ or |1⟩." (App. K 1, p. 22)

**Internal evidence.** Fig. 14(a) predicts 0→2 near 12 ms⁻¹ at half flux; Fig. 12(b) shows below about 1, or about twice that after the bias of F-05. Fig. 11(a) shows a separate |2⟩ cluster. No misassignment fraction is measured.

**Literature.** None.

**Alternatives.** The thermal model with a single Tqp and x_qp is wrong for transitions that need about 2.6 GHz; a colder or non-thermal distribution would lower 0→2.

**Standard practice.** An assignment matrix would be measured (P-17). (P-17)

**Strongest reading.** The model and the measured rates into |2⟩ disagree; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 11(a), 12(b), 14(a)
- **Would settle it:** Measured readout assignment matrix for the three states under injection.
- **Summary:** The shortfall is more than tenfold at half flux although level 2 is well resolved; a model error is as likely.

### F-07: Athermal alternative

**Check.** App. K 2 uses kBTqp/h = 0.20 GHz and δµ/δΔ = 0.81, against 1.16 GHz from the transmon. The added argument about relaxation times was not checked against [32]; the fit was not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated parameters and the tension with the transmon width are as described.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
