# Group F: Defect densities across splits and significance

### F-01: σ stable near 1.0

**Claim (verbatim).** "We find that the defect density is relatively stable across the BLP, Jc , TBE, and EBL-Man splits with values close to σ = 1.0 GHz−1 µm−2 ." (Sec. V, p.5; Fig. 6)

**Internal evidence.** Fig. 6: BLP 0.97, Jc 0.85 to 1.07, TBE 0.92, EBL-Man 1.01. Spread ±13% about 0.96, larger than several error bars (Jc150 against Jc200 differ by about 2.5 combined errors).

**Literature.** None.

**Alternatives.** Wafer-to-wafer scatter.

**Standard practice.** P-3.

**Strongest reading.** These groups give σ between 0.85 and 1.07 within the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** The plotted values are close to 1.0 as described.

### F-02: σ independent of oxidation time

**Claim (verbatim).** "defect density is independent of oxidation time in the tested parameter range." (Sec. V, p.5)

**Internal evidence.** Jc values scatter 0.85 to 1.07 without a monotonic trend. One group per Jc; the oxidation times are not given.

**Literature.** None.

**Alternatives.** A dependence smaller than about 25% is not excluded.

**Standard practice.** P-20.

**Strongest reading.** No monotonic dependence beyond about 25% is seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Bound on the slope with wafer scatter.
- **Summary:** Absence of a trend, not demonstrated independence.

### F-03: Manhattan gain from geometry alone

**Claim (verbatim).** "is fully accounted for by the change in junction geometry, reducing the number of defects in the junction without reducing the density." (Sec. V, p.5-6)

**Internal evidence.** σ for EBL-Man (1.01) equals BLP, so within the model geometry accounts for the gain over BLP. But EBL-Man is an EBL split and EBL has σ = 0.80; relative to EBL the Manhattan group has higher density, which the text calls unclear. Jc also differs (700 A/cm²). The conclusion depends on the Manhattan field model, not shown.

**Literature.** None.

**Alternatives.** Opposing changes in density and geometry; model error for the second geometry.

**Standard practice.** P-8.

**Strongest reading.** Within the model, EBL-Man needs no lower density than BLP to explain its τD.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. V
- **Would settle it:** Manhattan junctions across two areas in one process.
- **Summary:** Holds against BLP only, and only within the model.

### F-04: EBL resist less prone to defects

**Claim (verbatim).** "this suggests that the EBL resist is less prone to defects when applied to our Dolan bridge geometry." (Sec. V, p.6)

**Internal evidence.** Only σ (0.80 against 0.97) is offered, for one geometry; the same lithography with Manhattan junctions gives 1.01. No materials analysis.

**Literature.** None.

**Alternatives.** Wafer scatter (Jc groups span 0.85 to 1.07), edge profile, dimensions, processing differences.

**Standard practice.** P-8.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Surface analysis and replicate wafers.
- **Summary:** No test separates resist from other causes.

### F-05: EBL plus BOE reduces σ

**Claim (verbatim).** "Switching to an electron beam lithography process and cleaning the wafer with a buffered oxide etch process prior to junction deposition shows a reduction in σ." (Abstract; Sec. VI)

**Internal evidence.** Fig. 6: BLP 0.97, EBL 0.80, EBL-BOE 0.56. The BOE value is well below every other group. The EBL value is only just below the Jc200 value (0.85), a nominally unchanged-density split. Each treatment appears to be one group with no wafer replicate (wafer numbers not given); EBL-BOE has about 57 to 60 qubits. Error bars cover resampling of qubits only.

**Literature.** [8] found that surface treatments before junction deposition, including HF-based ones, did not significantly change strong-defect density, though quality factors changed about threefold (Nb on Si) [C-006]. The paper cites [8] but not this result.

**Alternatives.** Wafer or chip variation; a reduction of background loss in the flux qubit (see D-02) that the fit must express as lower σ; BOE acting on substrate interfaces absent from the model (D-01).

**Standard practice.** P-7, P-19, P-25: replicate wafers for both arms, and a measure of background loss.

**Strongest reading.** The single EBL-BOE group has longer τD and a lower fitted σ than the other groups. A reproducible process effect on junction TLS density is likely worth testing but not yet shown; for EBL alone the change is within group-to-group scatter.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. V; C-006
- **Would settle it:** Several EBL and EBL-BOE wafers processed side by side, with flux-qubit T1 and spectroscopic TLS counts.
- **Summary:** One unreplicated group per treatment and background loss not separated.

### F-06: BOE improves the barrier

**Claim (verbatim).** "this implies the BOE clean would need to be improving the junction barrier to see the observed σ reduction." (Sec. V, p.6)

**Internal evidence.** If 86% of TLS loss were junction-barrier loss at one density, removing all other TLS could lower σ by at most 14%, and EBL to EBL-BOE is about 30%; the arithmetic follows. It depends on the model having only junction and metal-air oxides with equal density (D-01).

**Literature.** [8] attributes strong defects to the barrier but saw no cleaning effect [C-006].

**Alternatives.** Substrate interfaces next to the junction with a higher density, which a pre-deposition BOE would treat directly; background loss; wafer variation.

**Standard practice.** P-8.

**Strongest reading.** A conditional inference within the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Sec. IV
- **Would settle it:** Include substrate interfaces and test them separately.
- **Summary:** Rests on a model that omits the interfaces BOE treats.

### F-07: EBL and EBL-BOE improved density

**Claim (verbatim).** "Two wafer splits resulted in improved defect density: EBL and EBL-BOE." (Sec. V, p.6)

**Internal evidence.** Point estimates are lower for both (0.80, 0.56). EBL lies within or near the spread of the unchanged-density splits (0.85 to 1.07).

**Literature.** None.

**Alternatives.** Wafer scatter.

**Standard practice.** P-19.

**Strongest reading.** EBL-BOE is lower; EBL is marginal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Replicate wafers.
- **Summary:** The EBL reduction is not resolved from split scatter.

### F-08: Rapid evaluation of interventions

**Claim (verbatim).** "Our technique enables rapid evaluation of interventions that aim to mitigate junction defects by quantifying their impact." (Sec. VI, p.6)

**Internal evidence.** About 1500 qubits characterized, with resolved differences between some splits (EBL-Man, EBL-BOE, EBL against BLP) and single-TLS validation (C-06).

**Literature.** None.

**Alternatives.** Attribution of differences to junction TLS is the open point (D-02), not the ability to measure differences.

**Standard practice.** P-12.

**Strongest reading.** The measurement gives a fast per-qubit number that separates large process differences.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5
- **Summary:** Large differences between groups are resolved.

### F-09: In line with previous and transmon estimates

**Claim (verbatim).** "These results are in line with previous estimates of defect densities [6, 11] and our transmon measurements" (Sec. I, p.1)

**Internal evidence.** Flux-qubit values 0.56 to 1.07 against 0.5 [11] and 0.70 (transmons).

**Literature.** [11] agrees to within about 2× [C-008]. [6] gives densities for surfaces and leads (for example 2 GHz⁻¹µm⁻²), not a barrier value [C-004]. [10] gives 0.22 [C-007], [15] 0.20 [C-011].

**Alternatives.** d was chosen from the same fit, which moves σ.

**Standard practice.** P-15.

**Strongest reading.** Same order of magnitude as phase-qubit and these transmon values; not as other recent values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-007; C-008; C-011
- **Would settle it:** Compare at matched thresholds and dipole moments.
- **Summary:** Order-of-magnitude agreement with some sources only.

## Group F summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
