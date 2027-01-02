# Phase 3: Group F, Yb valence and crystal field

### F-01: majority Yb3+

**Claim (verbatim).** "our XPS measurements reveal that more than 50% of Yb in YbMnBi2 adopt the 3+ valence state and carry magnetic moments" (Discussion, p. 17)

**Internal evidence.** The fit assigns one Yb2+ peak near 191 eV (4d3/2) and states that its 4d5/2 partner near 180 eV is too small to see (p. 28). The partner of a 4d doublet should be the stronger one (degeneracy 6 against 4), unless multiplet effects are invoked, which do not apply to closed-shell Yb2+. So part of the intensity counted as Yb3+ may belong to Yb2+. No fraction or error is quoted. Curie estimate: 0.5 free doublets per formula unit with m = 2.22 μB give M = 0.5 m² B/(k_B T) = 0.039 μB at 7 T and 300 K in plane; the measured total, Mn included, is about 0.023 (Fig. 1e).

**Literature.** Ref. 78 was not opened. XPS after 2 keV sputtering can alter valence; this is not assessed.

**Alternatives.** A much smaller bulk Yb3+ fraction (surface or sputter-induced), or strong antiferromagnetic Yb correlations.

**Standard practice.** A constrained doublet fit with uncertainty, or XAS/Mössbauer (P-11).

**Strongest reading.** Some Yb3+ is present in the bulk (F-02); its fraction is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d, Fig. 1e, p. 28
- **Would settle it:** Bulk-sensitive valence measurement (L3-edge XANES or HAXPES) with a quoted fraction.
- **Summary:** Fit lacks the stronger Yb2+ partner and the implied moment exceeds the measured magnetization.

### F-02: CEF excitations show Yb3+

**Check.** Three dispersionless modes at 92, 164 and 180 meV lose intensity with |Q| and sit above the phonon and magnon bands (Fig. 7a–f), as expected for 4f¹³ crystal-field transitions. No non-magnetic reference is shown, and no absolute intensity, so the fraction is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Discussion, p. 17
- **Summary:** Q-dependence and energies support crystal-field excitations of Yb3+.

### F-03: crystal-field ground state

**Claim (verbatim).** "yields a ground-state Kramers doublet dominated by the |𝐽𝑧 | = 1/2 components" (Discussion, p. 17)

**Internal evidence.** Diagonalizing the quoted Stevens parameters reproduces levels of 92.1, 163.6, 180.2 meV, intensity ratios 0.17 : 1 : 0.83, a ground state 0.985|∓1/2⟩ + 0.17|±7/2⟩, and hence g ≈ (4.4, 4.4, 0.88).

**Literature.** Standard Stevens formalism.

**Alternatives.** Five parameters are fixed by five numbers (three energies, two ratios), so there is no goodness-of-fit test and other solutions may exist.

**Standard practice.** A global fit with uncertainties (P-2).

**Strongest reading.** A self-consistent model with a |Jz| = 1/2 ground doublet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 38–40
- **Summary:** Quoted parameters reproduce the levels, ratios and g factors.

### F-04: reconciling small susceptibility

**Claim (verbatim).** "this explains why the bulk susceptibility is much smaller than expected for independent free Yb3+ moments" (Introduction, p. 8)

**Internal evidence.** The reduced g_c lowers only the c-axis response; in plane g ≈ 4.4, larger than free-ion g_J = 1.14 times typical projections. Coupling and valence fluctuation are named but not quantified.

**Literature.** Refs. 52–54 concern other Ce and Yb compounds and were not opened.

**Alternatives.** A Yb3+ fraction far below 50% (F-01).

**Standard practice.** A quantitative susceptibility model (P-11).

**Strongest reading.** The crystal field suppresses the c-axis response only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, Methods p. 40
- **Would settle it:** Fit χ_ab(T) and χ_c(T) with the CEF model plus Mn.
- **Summary:** The in-plane shortfall is not explained quantitatively.

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
