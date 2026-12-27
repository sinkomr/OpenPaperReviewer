# Group B: Three-dimensional electronic structure of the STO film

Passages re-read: pp. 4–5; Fig. 2 and caption (rendered at full resolution); Methods (ARPES). The kz calculation referred to below is set out in 05_methods.md, Topic 1.

### B-01: Periodic γ intensity modulation, period ≈ 1.645 Å⁻¹

**Check.** Fig. 2a shows γ spectral weight strong near 75 eV and 153 eV and suppressed near 103 eV, with the period marked by an arrow (≈ 5.0 to 6.6 Å⁻¹ on the kz axis). The period is read off a plot with V0 = 10 eV assumed; it is insensitive to V0 at the 1–2% level over 5–20 eV (Topic 1). No uncertainty is given, but the observation is plain.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: 3.82 Å, comparable to intra-bilayer Ni–Ni spacing

**Check.** 2π/1.645 Å⁻¹ = 3.820 Å, reproducing the stated value (P-9). The intra-bilayer Ni–Ni distance in La3Ni2O7-type structures is close to 4 Å (twice the apical Ni–O bond; value recalled, not re-verified), so "comparable" is fair.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Modulation is a bilayer matrix-element effect

**Check.** An intensity period equal to 2π/d with d the intra-bilayer spacing is the signature of interference between emission from the two layers of a bilayer; ref. [30] (C-002) reports a strong photon-energy-dependent matrix-element effect on the γ band in compressively strained films, and ref. [16] (C-001) attributes γ intensity changes with photon energy to matrix elements. Refs. [34], [35] were not opened. The interpretation is the standard one and fits the measured period.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001; C-002

### B-04: β band quasi-two-dimensional

**Check.** In Fig. 2a the β feature runs nearly straight along kz over 49–180 eV. The paper itself qualifies this with a finite photon-energy dependence of the β pocket (C-03, Fig. S5, not supplied). As worded ("weak kz dependence", "quasi-two-dimensional") the claim matches Fig. 2a and ref. [16] (C-001), which reports quasi-2D dx²−y² bands in a related film.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Difference between 75 and 153 eV demonstrates intrinsic kz dependence of γ

**Claim (verbatim).** "The pronounced difference in the γ-band Fermi-crossing momenta at these two photon energies demonstrates the intrinsic kz dependence of the γ band…" (p. 5)

**Internal evidence.** Reduced kz is never stated. With the paper's V0 = 10 eV (Fig. 2a caption) and c ≈ 20.15 Å (Fig. 1c), 75 and 153 eV lie 1.88 Å⁻¹ apart at the γ crossing, i.e. 3.0 periods of the γ band's kz dispersion (4π/c ≈ 0.62 Å⁻¹), so at essentially the same reduced kz; over V0 = 5–20 eV the separation stays 2.9–3.1 periods (Topic 1). The "different phases of the intensity modulation" refer to the 1.645 Å⁻¹ matrix-element period, not the band period; both energies sit near its maxima. No kF values are given, and in Figs. 2g,h the γ peak lies near k∥ ≈ 0.3 Å⁻¹ at both energies.

**Literature.** Ref. [16] (C-001): γ periodicity "follows… half the unit cell". Ref. [30] (C-002): "negligible photon energy dependence for the γ band" at 144–160 eV. kz broadening averages over part of the period (C-011).

**Alternatives.** Matrix-element or final-state differences at equal reduced kz; different overlap with β and γ′; different fits. None is excluded.

**Standard practice.** P-16 requires the band's own periodicity, V0 fixed from it, and kz broadening considered; not done. Required for this claim.

**Strongest reading.** The γ crossings at 75 and 153 eV are not identical in appearance; on the paper's own kz scale the two energies probe nearly the same reduced kz, so intrinsic kz dispersion is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a caption (V0 = 10 eV), Fig. 1c, Figs. 2g–h; C-001; C-002; C-011
- **Would settle it:** a γ kF(kz) map through at least one full 4π/c period, with V0 fixed from the observed periodicity and kF values with uncertainties.

### B-06: γ crosses EF at both kz sections in the STO film

**Claim (verbatim).** "Importantly, the γ band crosses EF at both kz sections, indicating that the γ Fermi surface extends across the measured kz range in the tensile-strained STO-grown film." (p. 5)

**Internal evidence.** Figs. 2g and 2h show γ dispersions reaching EF with MDC peaks (white arrows) at 75 and 153 eV; Figs. 2c and 2d show γ contours around M̄. So γ crosses EF in the STO film at both photon energies. The inference "across the measured kz range" rests on two energies that, by the calculation in B-05, probe nearly the same reduced kz; across the rest of the 49–180 eV scan, γ is suppressed by the matrix element (Fig. 2a) and its crossing is not shown.

**Literature.** Ref. [16] (C-001) found γ crossing EF at both kz ~ 0 and kz ~ π in superconducting (La,Pr,Sm)3Ni2O7/SLAO films, so a γ Fermi surface extending over all kz in some films is plausible.

**Alternatives.** The γ band might fail to cross EF at reduced kz not sampled; nothing measured here excludes it.

**Standard practice.** As for B-05 (P-16).

**Strongest reading.** In the STO film the γ band crosses EF at 75 and 153 eV, which on the paper's kz scale is close to a single reduced kz; that its Fermi surface is open along kz is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Figs. 2a, 2g, 2h; C-001
- **Would settle it:** γ kF at photon energies chosen to sample reduced kz near 0 and near π (as in ref. [16]) for the STO film.

### B-07: γ′ may arise from correlations

**Check.** Fig. 2h shows a nearly vertical intensity near M̄ at 153 eV. The paper offers correlation only as a possibility. Ref. [16] (C-001) reports and discusses similar "waterfall-like" vertical features near M as correlation effects associated with the γ band top. The hedged statement is supported as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; C-001

### B-08: Earlier study established appreciable γ kz dispersion

**Check.** Ref. [16] (C-001), read in full (preprint), reports that "the dz2-derived γ band displays a distinct kz dispersion while consistently crossing EF" in (La,Pr,Sm)3Ni2O7/SLAO films. The citation is accurate. Note that the same source reports γ crossing at all measured kz in its superconducting films, which bears on E-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
