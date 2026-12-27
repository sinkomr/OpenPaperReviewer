# Group B: Magnetization and crystal field

### B-01: Yb saturation moment

**Claim (verbatim).** "yields a saturation moment of Msat = 1.825(5) µB ." (Sec. III B, p. 3; Fig. 2(a))

**Internal evidence.** The label reads 1.825(5) µB, but the dashed fit line in Fig. 2(a) meets H = 0 at 1.79 ± 0.01 µB (2.22 µB at 7 T). The point-charge doublet of Table IV gives a powder-average saturation moment of 1.83 µB (computed for this review from the eigenvectors).

**Literature.** No outside source needed.

**Alternatives.** The line may be drawn from a different fit range or version of the fit than the label.

**Standard practice.** P-15.

**Strongest reading.** A saturation moment near 1.8 µB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Replot the line from the quoted fit parameters.
- **Summary:** Plotted fit intercept, 1.79, differs from the quoted 1.825 µB.

### B-02: Yb Brillouin description

**Claim (verbatim).** "5, and 10 K are all well reproduced by a Jeff = 1/2 Brillouin function including the Van Vleck term, yielding an average effective Landé factor of g ≈ 3.48." (Sec. III B, p. 3-4)

**Internal evidence.** The curves follow the data in outline but not point by point: at 5 K and 7 T the data are near 1.94 µB and the fit near 2.01 µB, and the data lie above the fits near 1 T and, at 1.8 K, above the curve at 7 T. No residuals or per-temperature g values are given for Yb.

**Literature.** No outside source needed.

**Alternatives.** Powder averaging of a strongly anisotropic g tensor would cause such deviations; the Table IV doublet is strongly Ising-like (principal g about 7.2, 0.8, 0.3, computed here).

**Standard practice.** P-2.

**Strongest reading.** An effective g near 3.5 describes M(H) to within a few percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Fit with a powder-averaged anisotropic g and show residuals.
- **Summary:** Fits show visible systematic deviations; reproduction is approximate.

### B-03: Yb low-T Weiss temperature sign

**Claim (verbatim).** "θL = −0.22(1) K and µeff = 3.76 µB , indicating weak antiferromagnetic interactions." (Sec. III B, p. 4)

**Internal evidence.** The Curie-Weiss fit over 1.8-10 K does not subtract the Van Vleck term that the same section finds in M(H). The high-field slope in Fig. 2(a), about 0.062 µB/T, is about 0.035 emu/mol, about 20% of chi at 10 K. Removing it from the fitted chi(T) at 1.8 and 10 K moves theta from -0.22 K to about +0.2 K and the moment from 3.76 to about 3.3 µB (two-point estimate made for this review).

**Literature.** No outside source needed.

**Alternatives.** Van Vleck background, powder anisotropy, and the fit window can each set the sign.

**Standard practice.** P-4, P-10. The sign of a 0.2 K Weiss temperature needs the background removed.

**Strongest reading.** The Yb interactions are weak, |theta| of a few tenths of a kelvin at most.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, Fig. 2(a,c)
- **Would settle it:** A Curie-Weiss fit of chi minus chi_VV with a stated fit window.
- **Summary:** The sign of theta is not robust to the Van Vleck background.

### B-04: Two-level gap versus CEF

**Check.** The fitted gap is 80.8(8) K and the point-charge first level 221.7 K, a factor of 2.7. Both give a doublet well separated from kelvin temperatures, which is all that "qualitatively" can carry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Table IV
- **Would settle it:** Inelastic neutron scattering of the crystal-field levels.
- **Summary:** Both show a gap, but values differ by a factor of 2.7.

### B-05: CEF Jeff = 1/2 doublet

**Claim (verbatim).** "Crystal-electric-field calculations confirm a Jeff = 1/2 ground-state doublet in K3 Yb(PO4 )2" (Abstract)

**Internal evidence.** Yb3+ is a Kramers ion, so every level on the low-symmetry 2e site is a doublet. Table IV eigenvectors are orthonormal (checked here), and the ground doublet gives a powder saturation moment of 1.83 µB, matching the measured 1.825 µB. M(H), chi(T) and the 6 T specific heat are consistent with an isolated doublet.

**Literature.** The software cited is a standard point-charge tool [C-011].

**Alternatives.** A point-charge model can misplace excited levels by large factors, as the gap mismatch in B-04 shows; isolation on the ADR scale does not depend on that precision.

**Standard practice.** P-20.

**Strongest reading.** An isolated Jeff = 1/2 ground doublet.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table IV, Fig. 2
- **Summary:** Kramers symmetry, magnetization and the calculation agree on an isolated doublet.

### B-06: Gd Brillouin description

**Check.** The J = 7/2 curves with g = 1.958-1.968 follow Fig. 2(b) closely at all three temperatures, apart from a small excess at high field at 1.8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** Brillouin curves match the plotted Gd magnetization.

### B-07: Gd Weiss temperature

**Claim (verbatim).** "A CW fit over the entire temperature range results in µeff = 7.74 µB and θ = 1.8(1) K." (Sec. III B, p. 5)

**Internal evidence.** With mu_eff = 7.74 µB, C = 7.49 emu K/mol. A Weiss temperature of +1.8 K would make chi = C/(T - theta) diverge at 1.8 K. Fig. 2(d) shows chi = 3.93 ± 0.05 emu/mol at the lowest temperature, which corresponds to |theta| of about 0.1 K. The opposite sign convention, theta = -1.8 K, gives 2.08 emu/mol and does not fit either. The M(H) data at 1.8 K follow the free-ion curve (B-06), which also excludes a 1.8 K interaction scale. The same value is repeated in Sec. III D.

**Literature.** No outside source needed.

**Alternatives.** A fit offset (for example a background or a fit dominated by high temperatures, where a 1.8 K intercept is poorly determined) would give such a value.

**Standard practice.** P-13, P-14.

**Strongest reading.** Gd is close to a free S = 7/2 paramagnet down to 1.8 K, with |theta| well below 1 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b,d)
- **Would settle it:** Refit 1/chi below about 30 K with diamagnetic and demagnetization corrections and report theta with its window.
- **Summary:** theta = +1.8 K is incompatible with the plotted chi and M(H) at 1.8 K.

### B-08: Gd exchange inferred from theta

**Claim (verbatim).** "the Weiss temperature of K3 Gd(PO4 )2 (θ = 1.8 K) substantially exceeds the estimated dipolar scale, indicating that additional exchange interactions" (Sec. III D, p. 8)

**Internal evidence.** The argument compares theta = 1.8 K with E_D = 0.248 K; theta is contradicted by the paper's data (B-07), and |theta| near 0.1 K would be below the dipolar scale. The zero-field specific heat peak near 0.4 K (Fig. 3c) does point to a scale above the nearest-neighbor dipole value, but the paper does not use it for this argument, and dipole sums over many neighbors were not computed.

**Literature.** The prescription of [40], which the paper says it follows, is 2 mu_eff^2 with the free-ion moment [C-007]; for Gd it gives about 0.69 K (computed here), larger than the 0.4 K peak.

**Alternatives.** Full dipolar lattice sum, zero-field splitting of the S = 7/2 multiplet, or exchange.

**Standard practice.** P-7.

**Strongest reading.** Some interaction or splitting of order 0.1-1 K acts on the Gd multiplet; its origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Sec. III D, Figs. 2(d), 3(c); C-007
- **Would settle it:** A corrected theta plus a dipolar lattice sum compared with the zero-field specific heat.
- **Summary:** The inference rests on a Weiss temperature the data do not allow.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
