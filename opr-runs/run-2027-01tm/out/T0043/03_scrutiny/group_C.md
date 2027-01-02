# Phase 3: Group C, Scaling analysis

### C-01: A refit of the digitized points reproduces the quoted offset; residuals are about 0.01×10^-8 m^3/C

**Claim (verbatim).** "In the paramagnetic state, the measured Hall coefficient follows the modified Fert-Levy relation remarkably well" (p.5; Fig. 3c,d)

**Check.** A refit of digitized Fig. 3c points for T ≥ 150 K gives R0 = −1.16×10^-9 m^3/C and residual rms 1.2×10^-10 m^3/C, in agreement with the quoted fit (R0 = −1.19×10^-9). Units of A_M are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 3c,d
- **Summary:** Residuals of a refit of the digitized points are about 0.01×10^-8 m^3/C.

### C-02: The high-temperature fit cannot tell which power of ρ multiplies M

**Claim (verbatim).** "indicating that incoherent magnetic skew scattering dominates the Hall response" (p.5)

**Internal evidence.** Above 150 K ρmag changes by only 356 to 417 µΩ cm while M changes by more than three times, so the fit tests proportionality to M, not the power of ρ. Refit with R_H = R0 + B ρmag^2 M over the same points: rms 2.7×10^-10 m^3/C against 1.2×10^-10 for ρmag M. M alone, with no resistivity factor, fits better still (0.8×10^-10). All are below the size of the plotted symbols, so the range 150 to 225 K does not select a power of ρ (P-23).

**Literature.** Skew scattering gives a term linear in ρxx and intrinsic/side-jump one quadratic in ρxx [C-001, C-002]; Fert and Levy treat skew scattering in Ce compounds [C-005].

**Alternatives.** Intrinsic AHE times M; nothing excludes it.

**Strongest reading.** The high-T Hall coefficient is proportional to M times a weakly varying factor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Eq. 3; C-001; C-002
- **Would settle it:** Data spanning a wide range of ρxx at fixed M (different crystals, residual resistivities).
- **Summary:** Above 150 K, M alone, ρM and ρ^2 M all fit within symbol size, so no scattering mechanism is selected.

### C-03: The linear-in-ρ extrapolation misses the low-temperature data by 11 to

**Claim (verbatim).** "magnetic skew scattering alone cannot fully account for the Hall response once long-range ferromagnetic order is established" (p.5; Fig. 3d)

**Check.** Fig. 3d and a refit show the linear-in-ρ form overshooting R_H by 1.0 to 1.9×10^-8 m^3/C at 20 to 80 K. A model built for incoherent paramagnetic scattering would not be expected to hold below T_C, so this is a limited statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.5; Fig. 3d
- **Summary:** The linear-in-ρ extrapolation misses the low-temperature data by 11 to 25%.

### C-04: The deviation largely disappears with the ordinary intrinsic form ρ^2 M

**Claim (verbatim).** "the evolution of the Hall response is governed not only by magnetic scattering but also by changes in the underlying electronic structure" (p.5)

**Internal evidence.** The only evidence is the misfit of a skew-scattering form. R_H = R0 + B ρmag^2 M(8 T), fitted only to T ≥ 150 K with T-independent B, reproduces the whole curve: predicted/measured = 8.11/7.75 (20 K), 8.55/8.50 (50 K), 9.33/9.04 (80 K), 9.48/9.01 (100 K), 9.27/8.59 (110 K), 8.70/7.79 (120 K). It gives the maximum and the low-temperature fall. Residuals are 5% or less up to 80 K and at most 12% (120 K). Moving the fit window between T ≥ 130 and T ≥ 175 K keeps residuals below 80 K within 10%, against 8 to 28% for ρM (P-23). The intrinsic form properly takes the total ρxx, not ρmag. With total ρxx (from Eq. 2 up to 140 K, from Fig. 1c above) the same fit is within 4% up to 80 K and 11% everywhere, so the choice does not carry the result. A two-term form R0 + a ρmag M + b ρmag^2 M with constant a and b, fitted to all 16 points, is within 4% except at 225 K (13%, where R_H is smallest).

**Alternatives.** This is the intrinsic (or side-jump) mechanism with fixed electronic structure; ρ falls below T_C as spin disorder freezes out.

**Literature.** The ρ^2 term is the standard intrinsic form [C-001, C-002].

**Strongest reading.** Skew scattering of Fert-Levy type does not describe the ordered state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c,d, Fig. 1c; C-001
- **Would settle it:** Decompose into a(M)ρ + b(M)ρ^2 on crystals of differing residual resistivity; test whether b/M depends on T.
- **Summary:** A ρ^2 M form fitted above 150 K is within 5% up to 80 K and 12% everywhere, so no electronic change is required.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: splits or merges, or none: none
