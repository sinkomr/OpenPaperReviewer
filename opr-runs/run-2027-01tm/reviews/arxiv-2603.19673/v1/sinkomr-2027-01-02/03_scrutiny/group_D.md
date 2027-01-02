# Phase 3: Group D, Anisotropy model

### D-01: Canted ground state

**Claim (verbatim).** "We show that low-temperature ground state is a coherent canted ferrimagnet stabilized by competing second- (K1) and fourth-order (K2) magnetic anisotropy." (Abstract)

**Internal evidence.** Torque shows a low-field split (B-02). The ESR argument fails (C-03) and the ESR coefficients are not established (C-05). K1, K2 alone give a cone 22 degrees out of plane and the full set 42 degrees at 5 K (reviewer calculation from F). 'Coherent' is not tested by any measurement of domains or correlation.

**Literature.** Neutron data give about 10 degrees [C-001]; the paper does not compare.

**Alternatives.** In-plane ground state with field-induced split; domains; demagnetization.

**Standard practice.** P-3, P-10.

**Strongest reading.** The low-temperature torque departs from single-term easy-plane behaviour, consistent with the canting neutrons report; its K1-K2 origin and angle are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 3e; C-001
- **Would settle it:** Zero-field moment direction on these crystals (neutron or polarized probe) together with anisotropy coefficients that reproduce it.
- **Summary:** Canting is reported by neutrons and consistent with torque; the stated K1-K2 origin and coherence are not shown.

### D-02: Necessity of K3

**Claim (verbatim).** "Crucially, torque requires a substantial symmetry-allowed sixth-order term (K3)" (Abstract)

**Internal evidence.** Using F, minimising for theta_M and locating the maxima of d sin(theta_H - theta_M)/dtheta_H (the paper's definition of theta_c), the 5 K set (-2.40, 1.40, 0.92 T) gives half-separations of 40-42 degrees at 0.8, 2, 5 and 9 T; measured values are 16.4, 14.4, 12.5 degrees at 2, 5, 9 T. The large-field limit checks analytically: extrema of the second derivative of the anisotropy energy. Assumes single domain, equilibrium, shape terms absorbed in K1. With K1/M = -2.4 T, K2/M = 0.5 T, K3 = 0 the split is 9 and 11 degrees at 5 and 9 T (none at 0.8, 2 T), so persistence at high field alone does not call for K3. A coarse reviewer grid over K1-K2 (K3 = 0) found no set matching all three fields; K1, K2, K3 sets were not searched.

**Literature.** None needed.

**Alternatives.** K2 with other values; demagnetization; non-macrospin moments (two Mn sublattices); domains.

**Standard practice.** P-8 not met.

**Strongest reading.** Some term beyond K1 is needed in a single-macrospin description; a sixth-order term of this size is not shown to be needed or adequate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3d,e, equation p.4
- **Would settle it:** Direct fit of the computed extrema of d(tau/H)/dtheta_H to theta_c(H,T), with and without K3, K1 and K2 free, residuals shown.
- **Summary:** The quoted K1-K3 predict half-separations near 40 degrees against 12-19 measured, and high-field splitting arises without K3.

### D-03: K3 sustains canting

**Claim (verbatim).** "which provides near-plane stiffness and sustains canting at high fields" (Abstract)

**Internal evidence.** In-plane alignment occurs at H = 2(K1+2K2+3K3)/M: 0.8 T without K3, 6.3 T with it (5 K). So K3 as quoted sustains canting under in-plane field to about 6 T, not at 9 T. Torque maxima at 9 T in the model come from curvature of F, not from canting.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-8.

**Strongest reading.** A positive K3 of this size extends the model's canted range to about 6 T for H//ab.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: equation p.4, Fig. 3e
- **Would settle it:** Computed canting angle against field with the quoted values, compared with a field-resolved moment-direction measurement.
- **Summary:** K3 raises the H//ab alignment field from 0.8 to 6.3 T, but at 9 T the model magnetization is aligned.

### D-04: K1-K2 exclusion

**Claim (verbatim).** "We show that a K1-K2-only free-energy model cannot reproduce the full 𝜃𝑐 (𝐻) evolution" (Conclusion)

**Internal evidence.** The diamonds (22.4, 15.5, 4.7 degrees) equal 90 - arcsin sqrt(-K1/2K2) from Fig. 3e (22.2, 15.0, 6.8; the last is very sensitive to rounding): the zero-field cone angle, a different quantity from the extrema half-separation at 2-9 T. Computed as in the data, the quoted K1-K2 pair gives 54, 48 and 45 degrees at 2, 5 and 9 T, so it does not collapse but also does not match. A coarse reviewer grid found no K1-K2 set matching the three fields. No K1-K2 fit to torque is shown.

**Literature.** None needed.

**Alternatives.** Other K1-K2 values (see D-02).

**Standard practice.** P-8.

**Strongest reading.** The ESR-quoted K1, K2 do not reproduce theta_c(H).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d,e
- **Would settle it:** Best-fit K1-K2 to theta_c(H) computed as in the data, with residuals.
- **Summary:** The orange points are zero-field cone angles, not theta_c; only the quoted K1-K2 pair is shown to fail, and the K3 model fails too.

### D-05: Quantitative description

**Claim (verbatim).** "The extracted hierarchy – K1 < 0 (easy-plane tendency) K2 > 0 and K3 > 0 (additional near-plane stiffness) – therefore provides a compact quantitative description" (Discussion, p.6)

**Internal evidence.** From Fig. 3e the zero-field cone angle is 41.9, 43.1, 46.6 degrees at 5, 20, 40 K, rising with temperature; theta_c computed as in the data is about 40 degrees (D-02). 2|K1|/M = 4.8 T for c-axis saturation. K1, K2 at 40 K have error bars as large as the values, and K2 is consistent with zero; how they follow from H//ab points alone is not stated.

**Literature.** Neutrons: about 10 degrees [C-001]; c-axis saturation above 13 T [C-005], about 9 T [C-006].

**Alternatives.** The plotted values could be mis-scaled or the printed F different from that used.

**Standard practice.** P-2, P-8, P-10.

**Strongest reading.** The signs indicate easy-plane anisotropy with higher-order corrections; the numbers do not describe the data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3d,e, equation p.4; C-001; C-005
- **Would settle it:** Corrected coefficients that reproduce theta_c, ESR and c-axis magnetization together.
- **Summary:** The coefficients give a 42-47 degree zero-field cone and about 40 degree theta_c, unlike the measured 12-19.

### D-06: Simulated theta_c(T)

**Claim (verbatim).** "our simulation of the 𝜃𝑐 (𝑇) with K1-K2-K3 higher-order anisotropy model supports the non-monotonic temperature dependence" (Discussion, p.6; Fig. 3d)

**Internal evidence.** The blue axis reads 'a.u.' although theta_c is an angle. Torque vanishes at 0 T, and 15 T exceeds the data range. The solid curve starts at 23.5 degrees and falls; the cone angle from Fig. 3e starts at 41.9 and rises to 46.6 by 40 K. The text gives no temperature law for K or M.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** A simulation with unstated inputs gives a maximum near 30 K in one curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d,e
- **Would settle it:** SI Section 6 and curves computed at the measured fields with the Fig. 3e values, on the data's axis.
- **Summary:** The curves are on an arbitrary axis, at 0 and 15 T where nothing was measured, and do not follow from Fig. 3e.

### D-07: Coefficient crossing

**Check.** Correct as a general statement about an angular expansion. It does not show that a truncation at sixth order has converged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6
- **Summary:** Coefficients of a power series need not be ordered; contributions depend on angle.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-04, D-05, D-06, D-07
- Registry changes made in this phase: none
