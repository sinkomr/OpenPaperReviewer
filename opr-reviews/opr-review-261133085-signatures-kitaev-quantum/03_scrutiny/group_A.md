# Group A: Samples and measurement method

### A-01: Flake thicknesses

**Check.** AFM step heights in Figs. S1d (8.4 nm marked), S2c (~95 nm) and S3d (~150 nm) agree with the quoted values. One profile per flake is shown, so the ± values describe one line cut rather than thickness uniformity over the region probed by the laser (P-27); this does not affect the thickness labels themselves.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Field shifts the f− transition

**Check.** With γ ≈ 28 GHz/T, f− = 2.87 GHz − γB is ≈ 2.60 GHz at 9.59 mT and ≈ 2.09 GHz at 27.86 mT (recomputed), so the two fields probe frequencies ~0.5 GHz apart. The statement is standard NV physics. Note: Eq. 4 describes the filter as centred on the zero-field frequency and summed over both transitions, which does not match the single-transition measurement described here (Q-13); this is a description error in Methods, not in this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: NV–NV spacing and cross-relaxation

**Claim (verbatim).** "Given the implantation dose of 1013 cm-2 of our NVs,42 corresponding to an average NV–NV separation of ~30 nm, the cross-NV relaxation is unlikely to be the dominant mechanism." (p.6)

**Internal evidence.** The dose (10^13 cm^-2) is a nitrogen dose, not an NV density; the NV yield is not stated. Recomputing, a mean spacing of ~30 nm corresponds to an NV areal density of ~1×10^11 cm^-2, i.e. a ~1% conversion yield; yields of 0.3–3% would give ~58–18 nm. The order of magnitude is plausible, but the number is not derived in the paper.

**Literature.** Refs [60]–[62] are cited for cross-relaxation and heterogeneity in NV ensembles; they were not opened in this run.

**Alternatives.** The argument addresses NV–NV cross-relaxation only. It does not explain why heterogeneity appears under the thick flakes but not off-flake or under flake-1, which share the same implantation; a spatially varying NV–flake coupling (coverage, gaps) is a different alternative, treated in D-06.

**Standard practice.** NV density from a measured yield or from counted fluorescence would make the argument quantitative (P-4).

**Strongest reading.** At the implantation dose used, NV–NV dipolar cross-relaxation is plausibly slow compared with the ms-scale relaxation measured; the ~30 nm spacing assumes an unstated ~1% yield.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; Methods p.9
- **Would settle it:** The NV areal density of this diamond (yield), and the same off-flake T1 curves at low temperature showing no fast component — the latter is already shown in Fig. S6.

### A-04: Charge-state contribution dismissed

**Claim (verbatim).** "The low-temperature onset of the bi-exponential behavior also makes a charge-state-related contribution less likely." (p.6)

**Internal evidence.** No measurement or reasoning is given for why charge-state dynamics should depend less on temperature than the effect claimed. The measurement subtracts a reference sequence without a π pulse (Methods, p.10), which would cancel charge-state recombination that is independent of the spin state; the paper does not invoke this, and does not show the two unsubtracted traces.

**Literature.** None cited.

**Alternatives.** NV−/NV0 conversion and its dark recovery are temperature dependent and can be altered by an absorbing, photoactive overlayer; under a ~38 mW beam a flake can also change local charge environment. Nothing in the paper tests this.

**Standard practice.** T-DEFECT-QUBITS 2 (P-20) asks for the charge-state fraction or for showing that the spin-contrast signal is free of charge dynamics; showing the two raw sequences (with and without π pulse) under the thick flake at 10 K would do it.

**Strongest reading.** The reference subtraction should suppress spin-independent charge dynamics, but the paper's stated reason (the low onset temperature) does not by itself exclude a charge-state contribution.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; Methods p.10
- **Would settle it:** The raw PL traces with and without the π pulse under flake-2 at 10 K, showing whether the fast component appears in both (charge) or only in the difference (spin).

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (C-03), A-03 and A-04 (D-06)
- Registry changes made in this phase: none
