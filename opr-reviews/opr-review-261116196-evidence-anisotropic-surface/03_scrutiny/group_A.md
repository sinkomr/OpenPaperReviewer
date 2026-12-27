# Group A: Samples, measurement and processing

Passages re-read: Sec. I-II (pp. 1-3), App. A.1-A.2 (pp. 7-9), App. B.2 (pp. 9-12); Figs. 1, 3, 4, 5, 7; Table II.

### A-01: 130 modes in total

**Check.** The count is stated three times and the figures show of the order of a hundred or more points across the samples; 31 of the modes come from Ref. [31] [C-001], which reports B39 and B40. The paper does not give the number of modes per sample or per orientation of sample 28 (Q-1), so the total cannot be recounted from the paper.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Dense coverage of induced-current-weight space

**Claim (verbatim).** "This collection of modes densely samples most of the space of induced-current weights, where only a small region was previously sampled." (Sec. I, p. 2)

**Internal evidence.** Fig. 3 shows points spread over most of the (w_a, w_c) triangle: along all three edges, near the b corner and through the interior, with visibly sparser coverage in the interior around w_a 0.4-0.6, w_c 0.1-0.3. In Ref. [31] the CVT points lie mostly along the w_b = 0 line and near the a corner, which matches "only a small region was previously sampled". The coverage is of estimated weights; the horizontal and vertical error bars on w_i in Fig. 3 are often +/-0.1 to +/-0.2 in the interior, so neighbouring modes are not cleanly resolved in w-space.

**Literature.** Ref. [31] [C-001] introduced the weights and reported the CVT data.

**Alternatives.** None needed for the coverage statement itself; whether the estimated w_i describe the superconducting-state currents is judged under A-03.

**Standard practice.** A count of modes per region, or a histogram of w_i, would make "densely" checkable (P-17); optional.

**Strongest reading.** The estimated weights of the 130 modes cover most of the weight triangle, much more of it than the CVT data of Ref. [31].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001

### A-03: Induced-current weights from the normal-state resistivity tensor

**Claim (verbatim).** "We are, however, able to use the characteristic anisotropy of the normal state dc resistivity tensor to estimate the fractions of the induced screening currents which flow in each crystallographic direction, which we call the induced-current weights wi" (Sec. II, p. 2)

**Internal evidence.** Eq. A1 fits sqrt(Rs Xs) in the normal state as a weighted sum of sqrt(mu0 omega rho_i/2), giving G, X0 and w_i (App. A.2). The resistivity inputs are bars from another crystal of batch 28 (rho_a, rho_b; RRR 145 and 53) and from a different MSF batch (rho_c; RRR 14). The paper notes its rho_c/rho_a anisotropy is about 10-fold while Ref. [56] finds about 50-fold. Fig. 5 shows the normal-state loss rising smoothly toward the c corner, which is what Eq. A1 builds in, so it is a consistency check of the fit, not an independent test of the weights. The weights are then used for superconducting-state quantities (lambda, Rs, R0). Ref. [31] [C-001] states the assumption behind this: at T << Tc "λ would decompose linearly with the same current induced weights wi", demonstrated there for lambda0. No test of sensitivity of the w_i to the choice of rho tensor is shown (P-16), and the known orientations of sample 28 in its three runs are not used as a check of the fitted weights.

**Literature.** [C-010] (Ref. [56], full text) reports "ρc/ρb ... reaches a factor of 50 just above Tc" with RRR about 1000 (a) and 350 (b), much cleaner bars than those used here. The weights for sample 28 therefore rest on resistivity of lower quality and on a c-axis bar from another batch.

**Alternatives.** (1) The superconducting screening currents need not follow the normal-state weights, because in the superconducting state the field penetration in each direction is set by lambda_i rather than by the normal skin depth; nothing in the paper tests this beyond the citation of Ref. [31]. (2) A different rho_c (for example the 50-fold anisotropy of Ref. [56]) would move modes along the c direction in w-space; not tested.

**Standard practice.** An estimate of how w_i change with the input tensor, and a cross-check against the known crystal orientation of the three sample-28 runs (P-16, P-22).

**Strongest reading.** Eq. A1 gives, for each mode, an estimate of the normal-state current mix that reproduces the normal-state loss; that these estimates describe the superconducting-state current distribution, and how robust they are to the resistivity inputs, is assumed from Ref. [31] and not shown here.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. A.2, Eq. A1, Table II, Fig. 5; C-001; C-010
- **Would settle it:** recompute the w_i with alternative rho tensors (for example Ref. [56]'s anisotropy) and show how far the modes of Fig. 3 move, and compare fitted w_i with the known orientations of runs 28a, 28b, 28c.

### A-04: Quadratic low-temperature resistivity

**Check.** Fig. 4 (right) shows MSF rho_a, rho_b, rho_c with quadratic fits up to 6 K that follow the points; Table II gives A and B for each. Routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Resistivity hierarchy compared with Ref. [56] and CVT

**Claim (verbatim).** "the hierarchy of the dc resistivity tensor components for MSF samples in our measurement agrees with that of Ref. [56]; however, this is different from the CVT result, for which the magnitudes of ρa and ρb are flipped in this hierarchy." (App. A.2, p. 8)

**Internal evidence.** In Fig. 4 the MSF rho_a exceeds rho_b only above about 8-9 K; at low temperature Table II gives A(a) = 8.02e-2 and A(b) = 8.89e-2 µΩ m, so rho_b > rho_a as T → 0, the same order as for CVT (Fig. 4, left). The "flip" therefore holds above about 9 K, not near Tc where the superconducting analysis applies.

**Literature.** [C-010] confirms the large c-axis anisotropy; the a-vs-b ordering in Ref. [56] was not extracted in this review.

**Alternatives.** Not applicable.

**Standard practice.** State the temperature range of the comparison.

**Strongest reading.** MSF rho_a exceeds rho_b above about 9 K, unlike CVT; near Tc the two are nearly equal with rho_b slightly larger, as in CVT.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Table II
- **Would settle it:** state the temperature range over which the hierarchy is compared and the range used in the Eq. A1 fits.

### A-06: Power chosen per mode for linear response

**Check.** App. B.2 describes the procedure (bounds on |S21| vs power; optimal power at the minimum of the upper bound) and Fig. 7 shows it for one mode at three temperatures and for the empty resonator. That it was done for every mode is asserted; the procedure itself is clear and reasonable (P-36).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: Reactance peak in all data

**Check.** Fig. 1 shows the Xs peak for one mode of sample 28; Ref. [31] [C-001] states that "A peak in Xs (T) below Tc is observed in all measured modes of both UTe2 samples" for the CVT crystals. For the MSF modes the claim is asserted with one example; "to some degree" is appropriately hedged.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: Reactance peaks indicate long mean free paths

**Claim (verbatim).** "These peaks are a sign of long quasiparticle mean free paths [40–45]." (Sec. II, p. 3)

**Internal evidence.** Fig. 1 shows the peak; no quantitative analysis of the peak (omega tau) is given for the MSF modes in this paper.

**Literature.** Ref. [31] [C-001], which analyses the peak for the CVT crystals following Hein, Ormeno and Gough (Ref. [41]), says the peak occurs where the superfluid fraction is about omega tau/2 and that "the universal observation of a reactance peak for UTe2 may be indicative of a larger value of ωτ than that of Nb and NbSe2", while it also finds "ωτ ≲ 1 just below Tc". Refs. [40]-[45] were not opened in this run.

**Alternatives.** The peak shows that omega tau is not small near Tc; it does not measure the scattering rate at the nodes at low temperature, which is what matters for D-05.

**Standard practice.** A quantitative omega tau estimate per mode for the MSF samples, as Ref. [31] did for CVT; optional for this claim.

**Strongest reading.** The peaks indicate a quasiparticle relaxation time long enough that omega tau is of order one near Tc at microwave frequencies, i.e. relatively clean crystals.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-001

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03 (every w-space map), A-07, A-08 (D-05)
- Registry changes made in this phase: none
