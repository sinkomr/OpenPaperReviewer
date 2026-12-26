# Group A: Samples and characterization

Re-read before writing: pp. 3–4, Methods pp. 14–15 (Table 1), SI-1 (Table 2, Table 3, Fig. S1), Fig. 1b.

### A-01: Sn content rises with carbon

**Claim (verbatim).** "X-ray diffraction and Rutherford backscattering spectroscopy show that higher carbon incorporation promotes higher effective Sn concentrations, increasing from 14 at.% in C0 to 17 at.% in C18." (p. 3; Table 1)

**Internal evidence.** Table 1: Sn (RBS) 13.5, 15.5, 15.3, 18.0 %; Sn (XRD) 14.4, 15.2, 14.6, 16.1 % for C0, C6, C12, C18. The endpoints (≈ 14 → ≈ 17 %, averaging the two methods) hold. The trend is not monotonic: C12 has less Sn than C6 by both methods (15.3 vs 15.5 % RBS; 14.6 vs 15.2 % XRD). RBS and XRD differ by up to 1.9 points (C18), and no uncertainties are given (P-3). The XRD and RBS data themselves are not shown.

**Literature.** [20] is cited for the growth; not read in this run.

**Alternatives.** XRD-derived Sn depends on the assumed strain state and on how C is treated in Vegard's law; RBS is direct. The RBS–XRD gap growing with C is consistent with C altering the lattice parameter, which the paper does not discuss.

**Standard practice.** Composition measured on the films (P-25): yes. Uncertainties and the strain model for XRD: missing (needed only for the "monotonic" reading).

**Strongest reading.** C0 has the least and C18 the most Sn; C6 and C12 have similar Sn (≈ 15 %), so "higher carbon promotes higher Sn" holds between C0 and the carbon samples and at C18, not step by step.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, p. 15
- **Would settle it:** Sn content with uncertainties for each film, and the XRD strain analysis including C.

### A-02: CBr4 flow is the only growth variable, so Sn promotion is a lattice effect of carbon

**Claim (verbatim).** "the only growth process free parameter is the C precursor gas (CBr4 ) flow rate while other partial pressures are held constant, implying that the promoted Sn incorporation is related to carbon’s effect on the lattice and not growth conditions." (p. 3)

**Internal evidence.** Methods confirm that only CBr4 flow was varied, with N2 adjusted to keep total flow (p. 14). That makes carbon incorporation the experimental variable.

**Alternatives.** CBr4 also delivers Br to the growth surface; halide surface chemistry can change Sn incorporation independently of C in the lattice. Nothing in the paper separates the two.

**Standard practice.** P-24: growth conditions are given in outline with a pointer to [20].

**Strongest reading.** Adding CBr4 is the only change between runs, so the Sn change follows from it; whether via C in the lattice or Br at the surface is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 14
- **Would settle it:** a growth with a non-carbon bromine source at the same Br flux.

### A-03: Sn content far below the predicted topological threshold

**Check.** Table 1 (13.5–18 %) is well below the ≈ 28 % global-composition threshold the paper cites [15–17]; the paper's own Fig. 1d places the films in the direct-gap regime. Note that [22], cited on p. 2, predicts topological phases at 10–15 % with short-range order; the claim refers to global composition and is correct as such.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Carrier density rises with carbon; all films p-type

**Check.** Positive Hall slopes (Fig. S1a,b) and Table 2 (n3D = 0.32, 1.34, 3.83 × 10¹⁹ cm⁻³ for C6, C12, C18) and ECV profiles (Fig. S1c: C0 ≈ 10¹⁸, C6 ≈ 10¹⁹, C12 ≈ 4 × 10¹⁹, C18 ≈ 10²⁰ cm⁻³) agree on the ordering. "Confirmed by Hall" holds for the trend only: ECV values are about three times the Hall values, and the ECV profiles vary by up to ~5× with depth (C18), so the films are not uniformly doped (P-28). C0 has no Hall value in Table 2; its Rxy in Fig. S1a,b is steep and nonlinear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: C0 thermally activated, carbon samples nearly temperature independent

**Check.** Fig. S1d: C0 resistance rises from ≈ 700 Ω (250 K) to ≈ 3300 Ω (5 K); C6 from ≈ 185 to ≈ 235 Ω; C12 and C18 ≈ 75–90 Ω throughout. As stated. The consequence, drawn in A-06 and B-01, is that C0 is in a different conduction regime at 5 K from the carbon films.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: The Fermi-level shift has only a weak effect on the magnetotransport

**Claim (verbatim).** "A meaningful Fermi level shift relative to the valance band edge may also affect other properties of magnetotransport, however, this influence is expected to be weak in the present devices (Supplementary Materials SI-4)." (p. 4)

**Internal evidence.** SI-4 discusses alternative NLMR mechanisms; none of its subsections estimates how the Fermi level affects magnetotransport. The carrier density changes about twelvefold from C6 to C18 (Table 2) and the mobility fourfold, and C0 is frozen out at low temperature (A-05). The out-of-plane MR at 9 T falls from ≈ 15 % (C6) to ≈ 5 % (C18) (Fig. 2c), in step with (µB)² = (0.05·9)² ≈ 0.20 for C6 and (0.012·9)² ≈ 0.012 for C18, which shows that the doping change does affect the magnetotransport strongly.

**Literature.** The paper itself says the Fermi level "influences the strength of chiral-anomaly" (p. 4). For the chiral anomaly the Fermi-level position relative to the nodes is the controlling quantity ([C-006] stresses "the chemical potential close enough to the Weyl point is crucial").

**Alternatives.** Every carbon-dependent trend (B-06, C-03, D-01) can equally be a trend with carrier density or mobility.

**Standard practice.** P-15, P-30: the Fermi-level and doping dependence is the standard control for a chiral-anomaly claim; it is not done.

**Strongest reading.** None; the statement is asserted, and the paper's own data show strong doping effects on the magnetoresistance.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI-4 (no such analysis); Table 2; Fig. 2c; C-006
- **Would settle it:** the same measurements on GeSn films without carbon doped to the same hole densities as C6–C18 (or gate- or doping-tuned CGeSn at fixed carbon).

### A-07: High crystalline quality of C6 and C12

**Check.** One HR-TEM image of C12 (Fig. 1b) shows a coherent lattice over a few nanometres and a clean interface over ≈ 100 nm. No image is shown for C6, but the paper presents C12 as the example. Adequate for a routine quality statement (P-29 noted).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-06 (confounding of carbon with doping and with the C0 conduction regime)
- Registry changes made in this phase: none
