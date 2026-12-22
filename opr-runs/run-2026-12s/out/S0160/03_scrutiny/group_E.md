## Group E: Pulse-width analysis

### E-01: intrinsic field-free jc0

**Claim (verbatim).** "Current pulse width-dependent switching measurement reveals a low intrinsic critical magnetic-field-free switching current of 1.8×10^7 A/cm2" (Abstract; Conclusion)

**Internal evidence.** Fig. 3d spans 67-400 μs (0.8 decade) and Ic0 is the value at 1 ns, 4.8 decades below the shortest pulse. A least-squares refit of points read from the panel (±0.1 mA) gives Ic0 = 3.7-8.5 mA for the four branches (standard errors 1.2-2.2 mA); per cross, averaging the polarities, 6.3 ± 1.4 mA (left) and 5.4 ± 1.0 mA (right), i.e. jc0 about 3.0e7 and 2.5e7 A/cm2 against 2.0e7 and 1.8e7. Also 4.6 mA gives 0.376 x 4.6 mA / 8.0e-11 cm2 = 2.16e7, not 2.0e7. The abstract quotes the lower cross.

**Literature.** Eq. (1) is cited to Koch et al., a spin-transfer study of a nanomagnet [C-012, abstract]. Ref. 55 data extend to 300 ps and show a different short-pulse behaviour [C-002].

**Alternatives.** Scatter and drift rather than a thermal-activation slope; partial multidomain switching, where a macrospin barrier need not apply.

**Standard practice.** P-14, P-16: several decades of pulse width.

**Strongest reading.** Partial switching occurs at about 1.3-1.5e7 A/cm2 at 67-400 μs; an extrapolated jc0 is of order 1e7 but uncertain by about a factor of two or more.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-002
- **Would settle it:** Ic from 1 ns to 1 ms with repeated switching probability.
- **Summary:** The extrapolated value is poorly fixed and a refit gives higher values.

### E-02: thermal stability factor 50

**Claim (verbatim).** "a high thermal stability factor of 50" (Abstract; p. 4; Fig. 3d)

**Internal evidence.** With Eq. (1), Δ = Ic0/slope per ln τ. Refit of Fig. 3d: slopes per e-fold are 0.42±0.18, 0.08±0.15, 0.34±0.10, 0.06±0.12 mA (L 0→1, L 1→0, R 1→0, R 0→1), giving Δ = 20, 53, 21, 58; two slopes are consistent with zero, for which Δ is unbounded. Per cross, polarity-averaged, Δ ≈ 25 and 27. The lines drawn in Fig. 3d do give Δ ≈ 41/54 (left) and 43/59 (right), i.e. the quoted 47 and 50, but they are not least-squares fits of the plotted points (error-bar-weighted fits give 21-48 per branch; the 400 μs left 0→1 point lies about 3.5 error bars below its line). The fit procedure is not stated. The quoted ±5 (10 %) is smaller than the 20-30 % quoted on Ic0 itself. The abstract's 50 is one cross.

**Literature.** Eq. (1) source [C-012].

**Alternatives.** The fitted slope is mostly noise; also Δ of a multidomain partial reversal in a 2 μm cross is a nucleation barrier, not a bit retention factor.

**Standard practice.** P-3, P-14, P-16.

**Alternatives to the refit.** Omitting the 300 and 400 μs points moves branch Δ to anywhere from about 20 to over 100.

**Strongest reading.** The data show Ic changes little between 67 and 400 μs.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Eq. (1)
- **Would settle it:** Switching-probability or Ic data over at least three decades of pulse width, with the fit procedure stated.
- **Summary:** The drawn lines give 50, but refits of the plotted points give about 20 to 65; Δ is not fixed by these data.

### E-03: Pt current fraction

**Check.** A uniform parallel-film estimate gives σ_Pt t_Pt/(σ_Pt t_Pt + σ_FGT t_FGT) = 13.2/25.8 = 51 %; spreading into the side arms (Fig. 4a, cross about 0.7 of arm density) plausibly reduces this to 37.6 %. The conductivities are stated inputs; how measured is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Methods
- **Summary:** Consistent with a parallel-film estimate with current spreading.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
