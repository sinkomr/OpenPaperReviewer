# Group E: CEF analysis of NdGaSi

Passages re-read: Sec. IV.A (p. 7–9), Sec. IV.B (p. 10–12), Tables IV–V, Fig. 4 (viewed at 250 dpi), Fig. 7. Recalculations: the reviewer diagonalised the paper's CEF Hamiltonian with the Table IV parameters (Stevens operators for J = 9/2, gJ = 8/11) and computed χ(T), M(B) and moments; method and numbers are in 05_methods.md. The calculation reproduces the Table V levels (0, 16.16, 32.81, 63.15, 83.76 K; differences ≤ 0.15 K from rounding) and eigenvectors (GS −0.986|7/2⟩ + 0.163|−1/2⟩ − 0.038|−9/2⟩), so Tables IV and V are consistent with each other.

### E-01: Fit uniqueness and constraint

**Claim (verbatim).** "A CEF scheme obtained this way must reproduce both observables, which excludes parameter sets that fit one but fail the other, as detailed in [58]. The small number of symmetry-allowed parameters in D2d ... makes the fit considerably better constrained." (Sec. IV.A.2, p. 9)

**Internal evidence.** The demonstration is in the SI (not supplied). The main text gives no parameter uncertainties, correlations, fit range, weights or χ0 values (P-36–P-39). The reduction to three parameters comes mainly from fixing B60 = B64 = 0, a choice, not from symmetry (D2d allows five).

**Literature.** For NdAlSi, [50] needed INS peaks plus Cm and still fitted nine parameters to two resolved INS peaks [C-001]; bulk-only CEF fits are known to admit several solutions, which is why INS is normally used (P-44).

**Alternatives.** Other parameter sets, including ones with non-zero sixth-order terms or a |±9/2⟩-dominated ground state, could fit Cm and χ comparably; not excluded in the main text.

**Standard practice.** A parameter-space scan or profile showing a unique minimum; tests with B60, B64 free (P-36, P-37, P-45).

**Strongest reading.** Not determinable without the SI.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. IV.A.2 (refers to SI [58])
- **Would settle it:** the SI uniqueness analysis, plus a refit with B60 and B64 free.

### E-02: The CEF fit reproduces χ along both axes

**Claim (verbatim).** "we have simultaneously fitted the χ(T) along both c-and a-directions (Fig 4b) using Eq. 3, together with Cm(T) (Fig. 4c) using Eq. 4 above TC" (Sec. IV.A.2, p. 9), with Fig. 4b captioned "Black lines indicate the CEF fit (Eqn. 3)".

**Internal evidence.** Fig. 4b plots (χ − χ0)⁻¹ in units of 10² mol Oe/emu. Read from the figure, the data and black lines reach ≈ 2.03 (B ∥ a) and ≈ 1.33 (B ∥ c) at 300 K, and ≈ 1.35 and ≈ 0.95 at 200 K: two straight lines with slopes differing by ≈ 50% up to 300 K. With the Table IV parameters and Eq. 2–3 (including λc, λab), the reviewer's calculation gives 1.87 (a) and 1.73 (c) at 300 K, and 1.26 and 1.13 at 200 K; the model curves become parallel above ≈ 150 K, as they must when all CEF levels lie below 84 K. It matches Fig. 4b only near 100 K (0.65 and 0.53). No CEF scheme whose levels lie below ≈ 90 K (as Cm and the entropy require, E-05, E-06) can produce a 50% difference in Curie slopes at 300 K: from the high-temperature expansion, the observed offset would need |B20| ≈ 4 K, about five times the fitted value, which would push levels to several hundred kelvin. So the black lines in Fig. 4b cannot be the Table IV model, and the Table IV parameters do not reproduce the plotted susceptibilities. The χ0 values, which change the plotted data, are not given.

**Literature.** Standard CEF result: anisotropy of 1/χ at T ≫ Δ reduces to a constant offset set by B20 (the basis of Eq. 5 and [88]).

**Alternatives.** A misprint in Table IV; different (unreported) χ0 per axis; plotting of a different parameter set. Each would change what Table IV, Table V and the GS purity mean; none is stated.

**Standard practice.** Fit curves generated from the reported parameters, with χ0 values, residuals and fit range (P-11, P-16, P-27, P-38).

**Strongest reading.** Some model curve was drawn through the χ data, but the reported parameter set does not reproduce the susceptibility data shown.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Table IV; Eq. 2–3
- **Would settle it:** the χ0 values and the fit curves recomputed from Table IV, or the parameter set actually used for Fig. 4b.

### E-03: B20 agrees with the Wang estimate

**Check.** −0.775 K (Table IV) and −0.72 K (Eq. 5) agree within 8%, as stated. The Weiss temperatures used in Eq. 5 are not reported (θa − θc ≈ −20.7 K is implied), so the estimate cannot be re-derived, and it is hard to reconcile with the large high-temperature anisotropy plotted in Fig. 4b (E-02). The narrow statement of agreement between two quoted numbers holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Ground-state doublet ~97% pure |±7/2⟩

**Claim (verbatim).** "A CEF analysis that fits the susceptibilities along both axes and the magnetic specific heat simultaneously yields a ground-state doublet that is ∼ 97% pure" (Abstract); "The CEF analysis of NdGaSi results in a GS doublet that is ∼97% |±7/2⟩ with a small |∓1/2⟩ admixture (Table V)." (Sec. IV.B, p. 10)

**Internal evidence.** Table V follows from Table IV (recomputed: 97.3% |±7/2⟩, 2.7% |∓1/2⟩, 0.1% |∓9/2⟩). But the paper's own measurements are inconsistent with that doublet:
1. Moment. A doublet that is ≥ 97% |±7/2⟩ carries at most gJ·3.5 ≈ 2.55 µB; the paper gives mc ≈ 2.46 µB (p. 11). The measured moments are 2.9 µB (M(B ∥ c), 2 K, Fig. 1a) and 3.031 µB (SCND, 5 K, Table II), 18–23% higher. A field or molecular field along c couples only states sharing M components and cannot raise the moment of this doublet appreciably: the reviewer's mean-field calculation with Table IV (λc included) gives Mc = 2.45 µB at 1 T and 2.50 µB at 9 T, 2 K. The discrepancy is acknowledged (E-08) but not resolved.
2. Fit. The parameter set does not reproduce the plotted χ anisotropy (E-02).
3. Model. Sixth-order terms were fixed to zero; uniqueness is deferred to the SI (E-01); no spectroscopy (INS) constrains the levels (P-44); the local CEF in a disordered lattice is not D2d (A-06).
A |±9/2⟩-dominated doublet (up to 3.27 µB) would be closer to the measured moment; nothing in the paper excludes such a scheme.

**Literature.** For NdAlSi the same type of analysis gives 2.75 µB for its mixed GS [C-001], against a measured saturation of 2.9(1) µB [C-002].

**Alternatives.** A different GS composition; exchange-induced mixing beyond mean field; systematic error in both moment measurements (would need ≈ 15–20% in the same direction).

**Standard practice.** INS determination of the level scheme, uncertainty on GS composition, and a check that the GS reproduces the ordered moment (P-10, P-43, P-44).

**Strongest reading.** NdGaSi has a strongly Ising (c-axis) ground doublet with a large moment; that it is ~97% |±7/2⟩ is inconsistent with the paper's own measured moments.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Table II (mc = 3.031 µB); Fig. 1a (2.9 µB); Sec. IV.B p. 11 (mc ≈ 2.46 µB); Tables IV–V
- **Would settle it:** inelastic neutron scattering on NdGaSi to measure the CEF levels and transition intensities directly.

### E-05: Levels at 16–84 K agree with Cm

**Check.** Fig. 4c shows the Eq. 4 curve following Cm above ≈ 12 K, peaking ≈ 6 J/mol K near 12 K and decaying to ≈ 1 J/mol K at 80 K. The agreement is shown; Cm alone does not fix level energies uniquely, and the LaGaSi subtraction carries unquantified error (Fig. 4a shows LaGaSi above NdGaSi at ≈ 100–250 K; P-28). The narrow claim of agreement holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: Entropy reaches R ln 2 and R ln 10

**Check.** Fig. 4c inset shows Sm crossing R ln 2 (5.76 J/mol K) near 8 K and approaching R ln 10 (19.1 J/mol K) by 80 K. For the fitted levels the reviewer calculates S(80 K) ≈ 18.6 J/mol K, consistent. Data stop at 80 K, so "near 100 K" is an extrapolation, and the phonon subtraction is not mass-scaled (P-28); the inference that all levels lie below ≈ 90 K is reasonable.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: M(B) at 15 K independently validates the scheme

**Claim (verbatim).** "As an independent validation, Fig. 4d compares the M(B) data at 15 K (above TC) with the CEF calculation using the same parameters. ... The good agreement ... further supports the derived CEF scheme." (Sec. IV.A.2, p. 9)

**Internal evidence.** In Fig. 4d the B ∥ a curve follows the data; for B ∥ c the calculation lies below the data above ≈ 3 T (≈ 2.28 vs ≈ 2.45 µB at 9 T, ≈ 7%), the same direction as the moment deficit in E-04. The reviewer's mean-field calculation with Table IV gives Mc(15 K, 9 T) ≈ 1.98 µB, lower than the plotted 2.28, so the plotted curve may not come from the Table IV parameters either (the molecular-field convention is not fully specified, so this is a note). The 15 K data are not independent of the parameters' derivation in the sense of testing the GS moment, since at 15 K and 9 T M is far from saturation.

**Alternatives.** The agreement for B ∥ a is expected for many schemes with strong c-axis anisotropy.

**Standard practice.** Residuals and a test at low temperature and high field, where the GS moment matters (P-38).

**Strongest reading.** The model reproduces M(B ∥ a) at 15 K and M(B ∥ c) at low field, and underestimates M(B ∥ c) at high field.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** the calculated curves from Table IV, with the molecular-field convention stated, overlaid on M(B) at 2 K and 15 K.

### E-08: Moment discrepancy is a point-charge-model limitation

**Claim (verbatim).** "It is slightly smaller than the observed saturation moment (∼ 2.9 µB). This discrepancy is a known limitation of the point-charge model, which treats the CEF as a purely electrostatic potential and neglects the inter-ionic exchange interactions [37, 38, 89]." (Sec. IV.B, p. 11)

**Internal evidence.** The CEF parameters were not obtained from a point-charge model: "the symmetry-allowed Blm are treated as free parameters and determined from experimental observables" (Sec. IV.A, p. 7). Exchange was included through λi (Eq. 3, 7). So neither stated cause applies to the analysis performed. The difference (2.46 vs 2.9 µB, or 3.03 µB from SCND) is 18–23%, not "slightly smaller".

**Literature.** [37, 38, 89] were not opened; the statement is judged on the paper's own description of its method.

**Alternatives.** The ground-state composition is different from Table V (E-04).

**Standard practice.** Reconcile the GS moment with the measured ordered moment (P-43).

**Strongest reading.** The fitted GS moment falls short of the measured moment by ≈ 20%; the offered explanation does not apply to the method used.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.A p. 7 (free-parameter fit); Eq. 3, 7; Sec. IV.B p. 11
- **Would settle it:** a calculation of the ordered moment from the full CEF + exchange model compared with 3.03 µB, or an INS-constrained scheme.

### E-09: Sample 2 reproduces the CEF parameters

**Claim (verbatim).** "to verify reproducibility, we performed an identical fit on a second grown crystal from the batch (Sample 2). The extracted CEF parameters agree well with those obtained for Sample 1 (see SI [58])" (Sec. IV.A.2, p. 9)

**Internal evidence.** In the SI only (not supplied). Both crystals come from the same batch (P-41), so this tests measurement and fit repeatability, not growth reproducibility.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV.A.2 (SI [58] not supplied)
- **Would settle it:** the Sample 2 parameters and fits from the SI.

### E-10: mc ≈ 2.46 µB, ma = mb ≈ 0.13 µB, gc/gab ≈ 19

**Check.** Recomputed from Table IV: ⟨Jz⟩ = 3.382, mc = 2.460 µB; in-plane doublet matrix element of Jx gives 0.129 µB (contributions from the |∓1/2⟩ and |∓9/2⟩ admixtures), so gc/gab ≈ 19. The arithmetic is correct for the stated ground state (whose validity is E-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-11: The fit confirms the effective CEF respects average D2d

**Claim (verbatim).** "our fit (Table IV) confirms that the effective CEF respects the average D2d symmetry of the disordered lattice." (Sec. IV.B, p. 10)

**Internal evidence.** The fit included only D2d-allowed terms (B20, B40, B44; Sec. IV.A.1). A fit that excludes m = ±2 terms by construction cannot test whether they are present. No fit with lower-symmetry terms is reported for comparison.

**Alternatives.** A distribution of local CEFs with m = ±2 terms (A-06) could fit bulk χ and Cm similarly well.

**Standard practice.** Compare fits with and without symmetry-lowering terms, or use INS linewidths (P-36, P-46).

**Strongest reading.** A D2d-form Hamiltonian was fitted; whether the effective CEF has D2d symmetry was assumed, not tested.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.A.1 (Hamiltonian restricted to D2d terms); Table IV
- **Would settle it:** a fit including B22, B42 (or INS) showing these terms are consistent with zero.

### E-12: 4f charge-cloud shapes

**Check.** Using Eq. 10 with Stevens factors for Nd3+ and the l = 2, 4, 6 m = 0 terms, the reviewer obtains for the Table V ground state a density larger at the pole than at the equator (0.41 vs 0.22, prolate along c) and for the [50] NdAlSi ground state the reverse (0.14 vs 0.26, oblate), matching the description of Fig. 7. The SI derivation (Sec. S6) was not available, but the result is reproducible from the main text.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-04 (F-06, F-09, G-01, G-02)
- Registry changes made in this phase: none
