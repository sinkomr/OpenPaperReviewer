# Group A: Method and analysis

### A-01: Larmor phase encodes the d-spacing distribution

**Check.** The relations are consistent: for a Gaussian of FWHM ε, σ = ε/2√(2 ln 2) and exp(−φ²σ²/2) = exp[−φ²ε²/(16 ln 2)], as printed; the inversion formula follows. The method is used the same way in Ref. [31] [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard relation; algebra checks.

### A-02: P0 is temperature independent

**Claim (verbatim).** "full P (ϕtot ) scans indicate that P0 is nearly temperature independent in the tetragonal phase within experimental uncertainty." (Sec. II, pp. 3–4)

**Internal evidence.** No P0 values, uncertainties or plot are given. Most widths in Figs. 2–4 are single-φ values, ε ∝ √ln(P0/P), so they depend directly on this. The φ used is not stated. Where the two methods overlap near x = 0.044, single-φ and full-scan values differ by up to about 1–2×10⁻⁴ (11.8 at 62 K against 9.8 at 59 K), though they are not at identical temperatures.

**Literature.** Nothing cited.

**Alternatives.** A temperature-dependent P0 would add a false temperature dependence; scans are said to exclude it, but are not shown.

**Standard practice.** P0 against temperature with uncertainties (P-17).

**Strongest reading.** The authors checked P0 in full scans; the reader cannot see the result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** A plot of P0(T) with error bars for each sample, and the φ used for each single-φ curve.
- **Summary:** Asserted with no values, although most width data depend on it.

### A-03: The single-Gaussian description is valid in the tetragonal phase

**Claim (verbatim).** "full P (ϕtot ) scans were used to check the validity of the single-Gaussian description." (Sec. II; Sec. III says the tetragonal-phase decay "is well described by the single-Gaussian model")

**Internal evidence.** Figs. 2(a),(b) and 4(a),(c),(e) show fits, but the captions do not say which model each curve uses. Well above Ts (78 K, x = 0.044) a monotonic decay is seen. At or near Ts the curves are not single Gaussians: x = 0.044 at 60 K (Ts ≈ 60 K) has a plateau, x = 0.058 at 37.8 K (Ts ≈ 38 K) turns up slightly at large φ, and Ba0.83K0.17Fe2As2 at 90 K and FeSe at 90 K dip and recover. At 37.3 K, x = 0.058, the plotted full-scan value is 8.8×10⁻⁴ and the single-φ value 14.3×10⁻⁴ (digitized, Fig. 2(d)).

**Literature.** Ref. [32] notes that when δ is too small to resolve, splitting and broadening are hard to separate [C-003].

**Alternatives.** The factor between 14.3 and 8.8 at Ts is what an unresolved splitting would give in a single-φ inversion; the paper does not discuss it.

**Standard practice.** Fit residuals, and one- against two-component comparison near Ts (P-19).

**Strongest reading.** A single Gaussian describes the scans well above Ts; near Ts it does not, and the single-φ widths there absorb whatever splitting or two-phase signal is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a),(b),(d), 4(a),(c)
- **Would settle it:** Full scans at several temperatures between Ts and Ts + 15 K with one- and two-component fits and residuals.
- **Summary:** Holds well above Ts; fails at the temperatures that steer the Curie–Weiss fits.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
