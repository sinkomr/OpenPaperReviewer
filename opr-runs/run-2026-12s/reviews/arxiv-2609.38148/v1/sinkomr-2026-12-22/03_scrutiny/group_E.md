# Phase 3: Group E, Phase stiffness

### E-01: λ(0) of order 1 µm

**Claim (verbatim).** "The inferred λ(0) is of order 1 µm, consistent with an independent analysis of the 2D phase stiffness." (Abstract)

**Internal evidence.** Sec. III takes λ0 as input. Sec. IV–Fig. 6 fit values from 1.1 to 5.8 µm. Sec. V gives λ0 ≲ 1.2 µm from onset coincidence. No measurement here yields λ0.

**Literature.** [30] (C-001) measures 0.52 µm in FeTe, the same order. [18] (C-003) supplies T_BKT from which the paper derives 0.90 µm for a Bi2Te3/FeTe film.

**Alternatives.** None beyond what is discussed above.

**Standard practice.** Items P-13, P-23.

**Strongest reading.** An upper limit of roughly 1 µm on λ0 follows if screening onsets require T_BKT close to Tc; it is consistent with the assumed input.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Sec. V, Fig. 6; C-001
- **Would settle it:** Direct λ0 on these films.
- **Summary:** λ(0) is assumed from a Drude estimate, not inferred; the stiffness argument gives only an upper limit.

### E-02: Upper bound on λ(0)

**Claim (verbatim).** "which requires TBKT ≳ 0.9 Tc and hence, from Table II, λ(0) ≲ 1.2 µm at d = 10 nm" (Sec. V)

**Internal evidence.** Table II and Eq. (3) reproduce (T0_BKT 82 K at 1.095 µm, 38.5 K at 1.595 µm). The bound assumes d (scales as √d), a clean d-wave ρs(t) near Tc, and that both onsets fix T_BKT/Tc to 0.9; no I–V or universal-jump data exist, as the paper says. 4TL is among the five coinciding samples yet is fitted with 1.595 µm.

**Literature.** [84] supplies the jump condition (record only).

**Alternatives.** If the whole 35–60 UC FeTe layer superconducted, the bound would relax by up to about a factor of two (calculation); that runs against the interface picture. [26] (C-005) estimates 2.5–5 nm for another FeTe bilayer, which would tighten it.

**Standard practice.** BKT signatures on the same films (P-25). Items P-25.

**Strongest reading.** For a 6–10 nm layer, λ0 of several µm is hard to reconcile with screening near 11 K. Sec. V states the thickness, its √d scaling, that no BKT transition is observed, and that the estimate is only a bound, so the finding calls for a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 1, Fig. 5, Table II
- **Would settle it:** I–V exponent on companion pieces and a measured thickness.
- **Summary:** The bound is conditional on d, a d-wave ρs near Tc and an unquantified onset criterion; the paper states most of this, and its 4TL fit exceeds the bound.

### E-03: BKT does not explain low curves

**Check.** T0_BKT = πħ²d/(8µ0e²k_Bλ²) gives 82 K at 1.095 µm and 38.5 K at 1.595 µm, 3.5 to 7.5 times 11 K (the text says 4–7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** For λ(0) of 1.1–1.6 µm and d = 10 nm the arithmetic holds.

### E-04: Comparison with He et al.

**Check.** [18] gives T_BKT = 10.1 K, Tc = 11.1 K, d = 7.0 ± 1.1 nm. Scaling Table II (1.095 µm at 0.91, d = 10 nm) by √0.7 gives 0.92 µm (0.84–0.99), within a few percent of the quoted values. It is a model-derived λ0, not a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; paper: Sec. V
- **Summary:** The inputs match the source and the value follows.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
