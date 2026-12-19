# Group D: Interpretation for nodal structure

Passages re-read: Sec. III (p. 6), Sec. II.A (pp. 3-4), Fig. 2, Fig. 3 (mode positions along the edges of the weight triangle), Table I, App. A.2 (RRR values), App. B.1.

### D-01: Point-node exponents 2 and 4

**Check.** Ref. [47] was not opened [C-006]. Prozorov and Giannetta [C-007] (full text) tabulate the same low-temperature exponents for the axial p-wave state with two point nodes, n = 2 for the node axis parallel to the vector potential and n = 4 for it perpendicular, and n = 3 and 1 for the polar (line-node) state, matching the paper's statements here and for line nodes. The citation content is standard.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Expected signature of point nodes in composite modes

**Claim (verbatim).** "We would expect this to manifest as a distinct anisotropy between a few modes consistent with the parallel-to-nodes results and many more modes consistent with the perpendicular-to-nodes results" (Sec. III, p. 6)

**Internal evidence.** The expectation is stated, not derived. The method the paper uses assumes, following Ref. [31] [C-001], that at T << Tc "λ would decompose linearly with the same current induced weights wi". Under that assumption a single pair of point nodes along axis j gives, for each mode, Delta lambda = w_j c_2 T^2 + (1 - w_j) c_4 T^4 (schematically). The T^2 term dominates at low temperature for any mode with appreciable w_j. Using the axial-state coefficients tabulated in [C-007] (superfluid density 1 - pi^2 t^2 along the nodes and 1 - (7 pi^4/15) t^4 perpendicular, t = T/Delta0) with Delta0 = 0.29 meV (3.4 K) and the fit window up to Tc/3 (t up to about 0.21): for w_j = 0.2 the T^2 term is 0.2 x 9.87 x 0.21^2 = 0.087 and the T^4 term 0.8 x 45.5 x 0.21^4 = 0.071 at the top of the window, and the T^2 term dominates below that, so the fitted exponent would be a little above 2 rather than 4. Only modes with w_j below about 0.05-0.1 would show exponents near 3-4. The expected pattern under the paper's own decomposition is therefore the reverse of D-02: most modes near 2, with larger exponents confined to a narrow band of modes with almost no current along the node axis. Fig. 3 shows such edge modes exist (along w_a = 0, w_c = 0 and w_b = 0), but the paper does not report alpha for them separately, and their w_i uncertainties (+/-0.1 or more) are comparable to the band width.

**Literature.** [C-001] for the linear decomposition; [C-007] for the coefficients. Ishihara et al. [C-005], axis-resolved, show what single-direction measurements give.

**Alternatives.** If the weights did not add linearly in the superconducting state, the expectation would change; the paper relies on linear addition elsewhere.

**Standard practice.** Compute the expected exponent for each mode from its w_i under each candidate nodal state, and compare (AH-3).

**Strongest reading.** For pure-direction currents the exponents are 2 and 4 (D-01); the paper's expectation for composite modes is not derived, and under its own linear-weight assumption it does not follow.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-001; C-007
- **Would settle it:** for each candidate state (nodes along a, b or c), the predicted exponent for every mode from its fitted w_i, compared with the measured alpha.

### D-03: Inconsistent with a single pair of point nodes under weak scattering

**Claim (verbatim).** "The power-law results are inconsistent with a single pair of point nodes on the Fermi surface under weak scattering." (Abstract; Sec. III; Conclusions)

**Internal evidence.** The paper's argument is D-02 (expected anisotropy not seen) plus B-01 and B-03 (exponents near 2 everywhere). D-02 does not hold as stated, so the absence of "many modes near 4" is what a single pair of point nodes would also give for most composite modes. What could discriminate are modes with near-zero weight along a candidate node axis: for nodes along b (B2u), the many modes on the w_b = 0 line (Fig. 3), including the CVT modes, show alpha near 1.7 (Fig. 2a, Table I), which, if their w_b are close to zero, does argue against nodes along b. For nodes along a or c the edge modes are not analysed. Sample 23B, a needle, has a higher mean alpha (2.34) and alpha_R (3.39) than the others; its w-space location is not discussed. The weak-scattering premise is judged in D-05.

**Literature.** Independent axis-resolved data (Ishihara et al., [C-005], full text) found exponents "all nearly equal to 2 or less than 2, which is again inconsistent with all the cases of the single component order parameter", and proposed multiple point nodes. That conclusion comes from single-direction measurements and supports the paper's conclusion in substance; it is not the paper's own evidence. Gu et al. [C-009] (abstract) by contrast favour a non-chiral B3u state from surface data, which is one pair of point nodes along a.

**Alternatives.** (1) Composite mixing (D-02). (2) Unitary-limit scattering, which gives T^2 for any nodal state (D-05). (3) Fit-window and lambda0 effects on alpha (B-03). Each could make a single-pair state look isotropic with alpha near 2; none is excluded by a measurement in the paper.

**Standard practice.** Mode-by-mode predictions for each candidate (AH-3), an estimate of the unitary crossover temperature against the fit window (AH-2).

**Strongest reading.** The composite data show no mode group with exponents near 4; modes with almost no b-axis current having alpha near 1.7 argue against a single pair of nodes along b if their weights are accurate. A general exclusion of a single pair of point nodes under weak scattering is not established by these data alone, though it is in line with axis-resolved work [C-005].

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2, Fig. 3, Table I; C-001; C-005; C-007
- **Would settle it:** the mode-by-mode comparison under D-02, restricted to edge modes with small w_i uncertainty.

### D-04: Line nodes unlikely from residual loss

**Claim (verbatim).** "The case of line nodes is, additionally, particularly unlikely since the residual loss values we observe are less than our estimate of the universal d-wave prediction for many modes." (Sec. III, p. 6)

**Internal evidence.** Table I shows minimum R0/omega^2 of 0.00-0.15 Ohm ps^2 in five of six runs, and Fig. 3 shows many purple points (about 0-2) against the benchmark arrow at 2.1. The logic is sound in form: an intrinsic universal residual loss is a floor, and extrinsic loss can only add, so values well below it argue against line nodes. Two weaknesses: the benchmark is about pi times too large (C-04), so the threshold should be about 0.68 Ohm ps^2 and fewer modes fall below it; and R0 values carry no uncertainty, with some at exactly 0.00, which may be fit bounds (P-27). The benchmark also depends on lambda_L = 1.5 µm and Delta_max = 0.29 meV, while Table I gives lambda0 ranges of 0.6-3.9 µm; R0 scales as lambda_L, so the threshold moves by a factor of several across that range. The composite nature of R0 (line-node loss only for currents in the nodal plane) is not considered.

**Literature.** [C-003] for the universal sigma00 with the factor 1/pi; Ref. [48] not opened [C-004].

**Alternatives.** Fits pinned at R0 = 0 would make low values artefacts; not excluded.

**Standard practice.** R0 with uncertainties; benchmark with its range from lambda_L uncertainty.

**Strongest reading.** Several modes have residual loss well below even the corrected universal line-node value, which argues against line nodes if those R0 values are well determined; "many modes" depends on the factor of pi and on lambda_L.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Table I, Fig. 3, Fig. 6b; C-003
- **Would settle it:** R0 with fit uncertainties for every mode, compared with the benchmark computed with the 1/pi prefactor and each mode's own lambda0.

### D-05: Unitary scattering argued against

**Claim (verbatim).** "For both the p- and d-wave cases under unitary scattering, α ≈ 2 is predicted [47]. However, the high RRR values of the crystals and consistent appearance of the Xs(T) peaks below Tc argue against this interpretation." (Sec. III, p. 6)

**Internal evidence.** The RRR values quoted (145, 53, 14 for rho_a, rho_b, rho_c) are for bars from another crystal of batch 28 and from another batch; the RRR of the measured crystals is not measured, and App. A.2 notes that bulky MSF samples like 28 "tend to have lower RRR values". These RRRs are well below those of the MSF bars in Ref. [56] [C-010] (about 1000 and 350 for a and b). The Xs peaks (A-07, A-08) show omega tau of order one near Tc, not the scattering rate of nodal quasiparticles below Tc/3. The paper gives no estimate of the crossover temperature T* below which unitary scattering produces T^2, which is the standard comparison (AH-2; [C-007]: "These states lead to a T 2 variation of the penetration depth below a crossover temperature T*"). Ref. [31] [C-001] estimated Gamma_imp of about 0.054 meV for the CVT crystals from fits it describes as "very poor"; taken at face value with T* about 0.83 sqrt(Gamma Delta0) [C-007], this gives T* about 0.10 meV, about 1.2 K, above the whole fit window. That estimate is not reliable, but it shows the question is open.

**Literature.** [C-007] for T*; Hirschfeld and Goldenfeld (unverified, [C-008]) for the original result.

**Alternatives.** Unitary scattering is the ordinary explanation for T^2 in a nodal superconductor; it is argued against, not tested.

**Standard practice.** Estimate T* from an independent scattering rate (residual resistivity of the measured crystal, or the normal-state omega tau) and compare with the fit window (AH-2).

**Strongest reading.** The crystals are relatively clean in the normal state, which makes strong unitary scattering less likely but does not exclude a unitary crossover within the fit window.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, App. A.2; C-001; C-007; C-010
- **Would settle it:** an estimate of T* for the measured crystals compared with the fit window, or alpha from fits restricted to the lowest temperatures.

### D-06: Excitations as for currents near point nodes in all directions

**Claim (verbatim).** "Our data, apparently, demonstrates excitations out of the ground state on the order of currents near points nodes for all current directions, without any apparent anti-nodes." (Sec. III, p. 6)

**Internal evidence.** All runs have exponents near or below 2 (Table I), and Fig. 2 shows no clear region of large exponents. Because each composite mode mixes directions (D-02), "for all current directions" would need either axis-resolved data or the edge-mode analysis, which is not given.

**Literature.** [C-005] (axis-resolved) is consistent with near-2 exponents along all three axes.

**Alternatives.** Composite mixing; unitary scattering.

**Standard practice.** As D-02.

**Strongest reading.** Every composite mode shows a low-T exponent near or below 2.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Table I; C-005
- **Would settle it:** alpha for modes on the edges of the weight triangle, with w_i uncertainties.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03 (E-02, E-05)
- Registry changes made in this phase: none
