# Phase 3: Group D: Strain model and composite calculation

### D-01: Thermal expansions

**Claim (verbatim).** "The linear thermal expansions from 2000 K to 3 K are −1.87% and −2.55% for the Ru metal and the in-plane direction of Sr2RuO4, respectively [53, 56]" (Sec. III, p. 4; Appendix B)

**Internal evidence.** Only the two numbers are given. The title of [56] states 77–300 K, so a value to 2000 K is an extrapolation at least for Ru.

**Literature.** The abstract of [53] describes neutron diffraction and gives no expansion value [C-011]; [56] could not be reached [C-014]. [16], also cited for the mismatch, gives none in its abstract [C-002].

**Alternatives.** A lower effective stress-free temperature (plastic or diffusional relaxation at high T) would reduce λ.

**Standard practice.** State the extrapolation and vary λ (P-13); the sensitivity study does not vary it.

**Strongest reading.** λ = 0.68 % is an order-of-magnitude, probably upper, estimate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: reference list entry [56]; C-011; C-014
- **Would settle it:** Show the data and extrapolation, and FEM results for λ scaled by 0.5 and 1.
- **Summary:** The cited data appear to stop far below 2000 K; the extrapolation is not described and the sources were not readable.

### D-02: Trend implies compression

**Claim (verbatim).** "the experimental trend (Sxx < Syy) suggests that the precipitation of Ru lamellae induces a compressive strain along the x direction (ε[100] < 0)" (Sec. III, p. 4)

**Internal evidence.** The sign of ε[100] beside a stiff, less-contracting inclusion follows from thermal mismatch (Fig. 3(a)), independently of S. Reading it back from S assumes strain is the cause; Syy/T in the eutectic lies below the pure b curve, whereas uniform compression raises S[010] by about 50 % (Fig. 2(e)).

**Literature.** [16] is cited for the strain model; its abstract does not mention one [C-002].

**Alternatives.** Shunting, interface phases, c-axis mixing.

**Standard practice.** An independent strain measurement (P-8).

**Strongest reading.** The calculated anisotropy sign and the elastic strain sign are compatible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f), Fig. 2(e), Fig. 3(a)
- **Would settle it:** Local strain mapping (Raman, micro-XRD or EBSD) near lamellae.
- **Summary:** Compression beside the long faces follows from the elastic model; the thermopower trend alone does not establish it.

### D-03: FEM compression

**Check.** Fig. 3(a,c) shows this; the tips show the opposite sign. It is a result of the stated 2D rigid-inclusion model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), Fig. 3(c)
- **Summary:** Fig. 3(a) and the histogram show compression beside the long faces.

### D-04: FEM anisotropy

**Check.** 0.0344/0.0315 = 1.09 at 100 K (Fig. 4(a)), far below the uniform-strain ratio. Shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Fig. 4(b)
- **Summary:** Fig. 4 shows FEM ratios near 1.09–1.03 against about 2.2–1.7 for uniform strain.

### D-05: Sensitivity

**Check.** Sign robust over the five variants; magnitude is not (excess over 1 at 100 K from 0.055 to 0.18), as the appendix states. Mismatch, inclusion stiffness and composite rule are not varied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8, Table II
- **Summary:** All five variants give Syy/Sxx above 1 (about 1.02–1.18).

### D-06: Two-component model

**Check.** Recomputed for a square domain with a 2 %, 1:10 lamella (w = 0.0447, l = 0.447), σ = 0.72 and 1.6 (×1e7 S/m), Ru S = 0, uniform thermal conductivity: Sxx/S0 = 0.980, Syy/S0 = 0.974, ratio 0.994. Agrees. Applying the two series/parallel orders the other way round gives 0.986; either is too small to matter. Changing the Ru S by of order S0 moves the ratio by about 1 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Appendix E
- **Summary:** An independent estimate gives Syy/Sxx = 0.994.

### D-07: T dependence consistent

**Claim (verbatim).** "the calculated thermopower anisotropy tends to increase with lowering temperature, which is qualitatively consistent with the experimental results" (Appendix D, p. 8)

**Internal evidence.** From 300 to 100 K: FEM 2 % case about 1.035 to 1.097, experiment 0.96 to 1.30; no sign change in FEM.

**Literature.** Not applicable.

**Alternatives.** The static 3 K strain map and missing scattering physics, both named by the paper.

**Standard practice.** Quantify the comparison (P-7).

**Strongest reading.** Same direction of change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** None beyond a quantitative statement.
- **Summary:** Direction agrees; the calculated change (about 1.03 to 1.10) is far smaller than observed (0.96 to 1.30).

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
