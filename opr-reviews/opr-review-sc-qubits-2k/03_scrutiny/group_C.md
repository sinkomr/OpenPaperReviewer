# Group C: Coherence from 50 to 400 mK

Re-read before this group: Sec. 4 p. 11, Fig. 4 (page image viewed), S4 and Fig. S3; reference [5] Appendix H and Sec. IV.A, reference [38] Eqs. (1)-(2).

### C-01: Coherence times tracked to 400 mK

**Check.** Fig. 4 shows T1 and T2* means of five measurements with standard-deviation bars from 50 mK to 400 mK (T2*) and to 450 mK (T1). T1 falls from ≈1.93 to ≈1.05 µs, T2* from ≈2.1 to ≈0.35 µs. The text and abstract give 400 mK while Fig. 4a has a point at 450 mK, a minor inconsistency (P-3). The scatter between neighbouring points is within the error bars (P-20).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: T1(T) fitted by the model of Appendix H of [5]

**Check.** The model in [5] Appendix H is 1/T1 = [1 + coth(ħωq/2kT)]/(2T1,0) + 1/Tqp(T), combining qubit heating by its environment with quasiparticle tunnelling [C-001]. The black dashed curve in Fig. 4a passes within the error bars of all points. The fit parameters (T1,0 and the gap) are not reported (P-45, P-46), but the claim is only that the model fits, which the figure shows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: T1(T) dominated by the quasiparticle population

**Claim (verbatim).** "The underlying physics appears to be dominated by the quasiparticle population, governed by Eqs. (1) – (2) of Ref. [38], which likewise produce good agreement with the measured data as shown in the dotted green line." (Sec. 4, p. 11)

**Internal evidence.** Fig. 4a shows a green dotted curve close to the data; no fitted parameter (gap, residual density, activation energy) is reported. Recomputation: with the paper's own predicted gap, Δ ≈ 0.85 × 1398 µeV ≈ 1188 µeV, and kB × 450 mK = 38.8 µeV, the thermal quasiparticle fraction of [38] Eq. (1), √(2πkT/Δ) e^(−Δ/kT) = 0.45 × e^(−30.6) ≈ 2 × 10⁻¹⁴, is negligible at every temperature in Fig. 4. A thermal-quasiparticle explanation would need a gap several times smaller than the paper's own prediction.

**Literature.** [5], whose model is the black curve, concludes for Nb trilayer-junction qubits that "decoherence is unaffected by quasiparticles up to 1 K" and that quasiparticle tunnelling would begin to matter only above about 1.1 K; it attributes the mild T1 decrease to qubit heating from its environment [C-001]. [38] Eq. (1) is the thermal-plus-residual quasiparticle density and Eq. (2) a parity-switching rate activated over the gap difference δΔ between the junction electrodes [C-005]; Eq. (2) could give an activated T1 dependence with a non-equilibrium density, but the paper does not say which form, δΔ or density it used.

**Alternatives.** Qubit heating by its bath alone: T1(T) = 2T1,0/[1 + coth(hfq/2kBT)] with T1,0 = 1.93 µs and hfq/kB = 0.420 K gives 1.69, 1.45, 1.26 and 1.17 µs at 200, 300, 400 and 450 mK, against measured ≈1.72, 1.30, 1.22 and 1.05 µs: agreement within the error bars with no quasiparticle term. Nothing in the paper distinguishes this from a quasiparticle mechanism (P-29, P-44).

**Standard practice.** Attributing a T1 change to a mechanism needs the environmental and designed limits excluded first and the fitted parameters shown to be physical (P-29, P-45). Neither is done.

**Strongest reading.** T1 decreases by about a factor of two between 50 and 450 mK, and both model curves fit. The mechanism is not identified; the parameter-free heating term accounts for the data on its own.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Sec. 3 (85% gap); C-001; C-005
- **Would settle it:** the fitted gap and quasiparticle density of the green curve, and a comparison with the heating-only model by a stated criterion, ideally extended to 1 K where the two predictions separate.

### C-04: Fitted T2* models describe the data within resolution

**Claim (verbatim).** "The existing data and fitted models describe the observed temperature dependence within the resolution of the present measurement series." (Sec. 4, p. 11)

**Internal evidence.** Fig. 4b: the Bose-Einstein model of [39] (green dotted) passes through or near all points. The readout-dephasing model of [5] (black dashed) does not: at 50 mK it gives ≈1.6 µs against 2.13 ± ≈0.3 µs measured; at 150 mK ≈1.4 µs against ≈1.05 ± 0.15 µs; at 400 mK ≈0.65 µs against ≈0.35 ± 0.07 µs, each outside the error bar. The green curve is plotted with a sharp kink between 100 and 150 mK, which suggests it was evaluated only at the data temperatures and joined by straight lines. No fit parameters are reported (P-46). Fig. S3 repeats the comparison for Tφ without parameters.

**Literature.** In [5] the readout-dephasing model (their Eq. 1) is parameter-free, built from independently measured χ, γ and fR [C-001]; here it is described as a "fit", and which quantities were fitted is not stated.

**Alternatives.** Not applicable beyond the model comparison.

**Standard practice.** Residuals or a stated goodness-of-fit for each model (P-43, P-44).

**Strongest reading.** T2* falls about sixfold from 50 to 400 mK, and a Bose-Einstein form with free parameters fits it; the readout-dephasing model of [5] does not fit within the error bars.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** the fitted parameters of both T2* models with uncertainties, and the residuals.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
