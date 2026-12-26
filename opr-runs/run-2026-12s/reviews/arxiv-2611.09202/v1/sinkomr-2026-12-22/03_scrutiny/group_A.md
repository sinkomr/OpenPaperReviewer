# Phase 3: Group A

### A-01: (-400) spot shape changes

**Check.** Fig. 1c shows a near-round spot at 0.9 GPa and an elongated, skewed one at 2.9 GPa. One reflection at three pressures fixes no symmetry, but it does show a change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The detector images show the described change of shape.

### A-02: anomaly in c, a, b near 6.5 GPa

**Claim (verbatim).** "An abrupt change of the c axes parameter can be seen around P = 6.5 GPa. At this pressure value, the lattice suddenly expands along the b axes and simultaneously contracts along the a axes." (p. 4)

**Internal evidence.** Fig. 1a,b, read from the panel: a/a0 falls from 0.980 (6.45 GPa) to 0.972 (7.0), but b/b0 (0.990 to 0.989) and c/c0 (0.904 to 0.902) still follow the lower-pressure trend at 7.0 GPa. b jumps to 0.993 and c to 0.886 only at 7.8 GPa. So an anomaly exists, but the three steps are not resolved as simultaneous and the onset lies between 6.45 and 7.8 GPa. The 7 GPa point, used for the Pmm2 refinement in Table 1, has b and c on the low-pressure branch.

**Literature.** Refs. 21 [C-003] and Kozlenko et al. [C-005] report the orthorhombic cell stable to 7.6 and 8 GPa at room temperature. The temperatures differ, so this is not a conflict.

**Alternatives.** A two-phase interval between 6.45 and 7.8 GPa would give the same staggered steps; no data separate this from a sharp transition.

**Standard practice.** Pressure points through the interval and data on decompression (P-7, P-14).

**Strongest reading.** A discontinuity in the lattice parameters occurs between 6.45 and 7.8 GPa at 30 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a,b
- **Would settle it:** Refinements at several pressures between 6.45 and 7.8 GPa.
- **Summary:** A discontinuity is shown, but a steps at 7.0 GPa and b, c only at 7.8 GPa.

### A-03: anomaly near 2 GPa in a and b

**Claim (verbatim).** "A zoom of the in-plane lattice parameters presented in Fig. 1b), not only shows the P = 6.5 GPa anomaly, but also another anomaly around P = 2 GPa." (p. 4)

**Internal evidence.** Fig. 1b draws straight lines only above about 2 GPa and none below. Slopes read from the plot: a/a0 about -3.9e-3 per GPa (0.19-1.9) and -3.2e-3 (2.15-6.45); b/b0 about -2.5e-3 and -1.5e-3. These are decreases of roughly 18% and 40%, with reading uncertainty of about 0.001 in each ratio.

**Alternatives.** Smooth stiffening. The paper's own equation of state (K0 = 27.1 GPa, K' = 8.4) gives a tangent bulk modulus K0 + K'P of 28.7 GPa at 0.19 GPa and 43.9 GPa at 2 GPa, so volume compressibility falls by about 35% by 2 GPa with no transition at all. A slope decrease of 18-40% in a and b is what that curvature can produce. Nothing in the paper excludes it.

**Standard practice.** A fit with and without a break, with residuals, and uncertainties on a and b (P-7, P-16).

**Strongest reading.** The in-plane parameters compress less steeply above 2 GPa than below; a break, as opposed to curvature, is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; p. 5
- **Would settle it:** A test of one smooth EoS per axis against a two-branch fit over 0-6.5 GPa.
- **Summary:** The slope change is within what smooth compressional stiffening would give; no fit comparison is shown.

### A-04: Pmmn to monoclinic P21/m

**Claim (verbatim).** "We observe a cascade of pressure-induced structural transitions from the orthorhombic P mmn to monoclinic P 21 /m phase at ≈ 1.5 GPa" (Abstract; p. 4)

**Internal evidence.** Support in the main text: spot elongation (Fig. 1c), the Fig. 1b slope change (A-03) and one refinement at 2.9 GPa (Table 1: RF 0.0543/0.0570, 20 parameters). The refined angle is beta = 90.02(2)°, which equals 90° within one standard uncertainty, so the metric gives no monoclinic evidence. No Pmmn refinement of the same 2.9 GPa data is shown in the main text, and no reflections violating the Pmmn glide condition are reported. The onset is given as 1.5 GPa (abstract), about 2 GPa (p. 4-5), and 1.8 GPa (Fig. 1 line).

**Literature.** Ref. 5 finds one EoS adequate to 3.5 GPa at room temperature by powder XRD [C-001]; refs. 21 and Kozlenko et al. find Pmmn to 7.6-8 GPa at room temperature [C-003, C-005]. None is at 30 K.

**Alternatives.** (a) Pmmn retained with anisotropic peak broadening from strain or a mosaic that grows with load: an elongated spot does not exclude it. (b) Smooth compression (A-03). (c) The magnetic change ref. 7 reports from about 1 GPa at 5 K [C-002], acting on the lattice without lowering symmetry.

**Standard practice.** Systematic-absence violations, a Hamilton R-ratio test against Pmmn and an added-symmetry check (P-21) [C-007, unverified]; the supplement may hold some of this but was not available.

**Strongest reading.** Diffraction spot shape changes between 0.9 and 2.9 GPa at 30 K; a model with atoms free to move in x can be refined against the 2.9 GPa data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 1, p. 4
- **Would settle it:** Pmmn and P21/m refinements of the same 2.9 GPa data, with the list of observed glide-forbidden reflections.
- **Summary:** A change is seen, but beta equals 90° within 1σ and no main-text test prefers P21/m over Pmmn.

### A-05: polar Pmm2 phase

**Claim (verbatim).** "followed by the emergence of a polar orthorhombic P mm2 phase ≈ 6.5 GPa" (Title; Abstract; p. 5)

**Internal evidence.** The case is: split reflections (Fig. 1c), poor agreement for Pmmn and P21/m, and an acceptable Pmm2 refinement at 7 GPa (Table 1: RF 0.0453/0.0541, 100 observed reflections, 26 parameters, about 3.8 per parameter). The competing agreement factors are only in Tables S5-S6. No absence violations, significance test, absolute-structure or domain analysis, or size of the polar displacements is given in the main text. The paper's own DFT says relaxation drives the structure "even closer to the ideal Pmmn", with Pmmn frequencies within 1 cm-1 (p. 10, B-08), so it gives no support for a distinct polar distortion. The measured Raman line count is also not explained by Pmm2 (below).

**Literature.** Ref. 21 keeps inversion symmetry above 7.6 GPa at room temperature from IR/Raman exclusion [C-003]; Kozlenko et al. report pseudo-orthorhombic Pmmn to 8 GPa and a possible transition near 8 GPa [C-005]. Different temperature, so not a contradiction.

**Alternatives.** (a) A fragmented or strained crystal or two coexisting cells after a first-order transition: several split maxima are expected, and four maxima do not by themselves indicate loss of inversion. (b) A lower-symmetry but centrosymmetric cell or a superstructure. (c) Pseudosymmetry: an acentric subgroup adds positional freedom and lowers R without the distortion being real. Nothing shown in the main text excludes these.

**Standard practice.** Polarity is normally backed by glide-forbidden reflections, a significance test and a symmetry check (P-21), and an independent probe such as second-harmonic generation (P-10, P-11). Raman check (P-22): Pmm2 with six atoms gives 5A1+5B1+5B2. For light along c, the usual platelet orientation (assumed; the paper does not state it), only A1 (and A2, of which there are none) scatters in backscattering, because B1 and B2 need a field component along c; with NA 0.35 and n of about 3, leakage is of order 1%. So about 5 strong lines are expected; Fig. 2a shows about 13 at 10.7 GPa. The authors could reply that strain relaxes selection rules and all 15 modes appear; but then the lines near 150-180 cm-1 should match calculated modes, and they do not (B-09).

**Strongest reading.** The structure changes between 6.45 and 7.8 GPa; a Pmm2 model can be refined against the 7 GPa data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Table 1, p. 5, p. 10, Fig. 2a
- **Would settle it:** Second-harmonic generation through the transition at low temperature, and publication of the absence violations and Pmmn/P21/m/Pmm2 refinements of the same data.
- **Summary:** Polarity rests on a model choice whose tests are not shown; the paper's own DFT relaxes back to Pmmn and Raman counts do not fit.

### A-06: equation of state parameters

**Check.** Recomputed: the BM3 form with V0 = 131.25 Å3, K0 = 27.1 GPa, K' = 8.4 gives 130.36 Å3 at 0.19 GPa (quoted 130.41(11)) and V/V0(0.19) = 0.877 at 6.45 GPa (Fig. 1a: 0.876). The printed unit of K0, "GP a−1", should be GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted parameters reproduce the plotted volumes; the unit is misprinted.

### A-07: first transition is second order

**Claim (verbatim).** "The first transition near 2 GPa is second-order transition without any measurable discontinuity in the evolution of the unit cell volume with pressure." (p. 5)

**Internal evidence.** No volume step is visible near 2 GPa in Fig. 1a. Absence of a resolved step bounds its size; it does not fix the order, and no order parameter against pressure is given.

**Alternatives.** No transition at all (A-03) gives the same continuous V(P).

**Strongest reading.** Any volume discontinuity near 2 GPa is below the resolution of Fig. 1a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** The order parameter (atomic x shift) against pressure with uncertainties.
- **Summary:** Continuity of volume is shown; second order is not demonstrated.

### A-08: second transition is probably first order

**Check.** Between 6.45 and 7.8 GPa a, b, c and V all depart from the lower-pressure trend, b upward (Fig. 1a,b). The hedged inference of a first-order transition follows, with the onset caveat of A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A step in b and departures in all parameters are visible.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
