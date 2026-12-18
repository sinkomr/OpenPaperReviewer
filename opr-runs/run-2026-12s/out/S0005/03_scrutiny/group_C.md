# Group C: Symmetry analysis and models

### C-01: the pure mLD1 model is excluded

**Claim (verbatim).** "The pure mLD1 model fits the measured magnetic profiles poorly and has an independent difficulty: threefold symmetry forces its structure factor at Q = k1 to be longitudinal." (Sec. IV B, p. 5)

**Internal evidence.** The symmetry argument (S5B): at Q = k1 the threefold rotation about [111] leaves Q unchanged, the mLD1 character is +1, so C3 F = F, F is parallel to [111] and the component perpendicular to Q, the only one neutrons see, is zero. This is a correct and standard argument. The profile statement rests on the DMC data: χ² = 23.78 for mLD1 against 15.99 for the one-parameter mLD2 ideal helix (S5B), but both are poor fits and the paper itself says that DMC residuals are structured even for free intensities (S2), so the profile comparison is weak and the symmetry argument carries the exclusion. The paper states that the small-angle argument "does not assert extinction of all wide-angle mLD1 reflections".

**Literature.** The observed small-angle satellites are cited to [7] and [9] (Ishikawa 1976; Grigoriev 2006). Neither was opened in this run (C-006, C-010); small-angle magnetic scattering from MnSi near the origin is the basis of the well-known helical picture, and [11] (read, C-001) also starts from the helical structure with k along ⟨111⟩.

**Alternatives.** A mixture of irreps (not considered: a second-order transition from the paramagnetic phase selects a single irrep at the transition, and the paper treats only single irreps, as is customary).

**Standard practice.** Landau-type single-irrep analysis; adequate.

**Strongest reading.** Pure mLD1 cannot produce the observed {k} satellite near the origin and is not supported by the DMC profile.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The C3 argument is sound; the small-angle observation is cited, not re-opened here.

### C-02: MSSG of the single-arm mLD2 model

**Check.** The basis in Eq. 1 gives a_h = √2 a_c, c_h = √3 a_c, γ = 120° (recomputed from the stated vectors), k·c_h = −3k so g = −3k, and the 4a orbit splits into 3a and 9b (four Mn sites per primitive cell, three primitive cells in the R-centred cell), as stated. The group symbol and identifier are the ISODISTORT result and were not rederived here. The paper checks it by matched R3 and constrained P1 refinements that give identical χ² (Table S7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The geometry is correct; the identifier is the software output and the paper cross-checks it numerically.

### C-03: the cubic 3+4D construction

**Claim (verbatim).** "An explicit four-arm 3 + 4D cubic superspace construction presented here combines four interpenetrating helices" (Abstract; Sec. IV B)

**Internal evidence.** The construction is given by Table I (12 operations plus an anti-unitary centring), Eq. 2 (the Mn orbit) and Eq. 3. It was checked in this review by computer:
(i) all 144 products of two Table I operations are again in the set, modulo lattice translations (0 failures);
(ii) for each of the 12 operations the internal permutation agrees with the geometric action of the rotation on the four propagation vectors, Rᵀ k_j = k_perm(j) (0 mismatches);
(iii) Eq. 3 transforms covariantly: for random amplitudes m_i and phases α_i, the moment at Mn2, Mn3, Mn4 follows from Mn1 through the operations of Eq. 2 and the threefold stabilisers of Mn1 (operations 3 and 6, with the ±1/3 shifts) reproduce the Mn1 function to 10⁻¹⁵;
(iv) with the ideal-helix relations of Eq. 4, the four sites give one common function equal to Eq. 5 (deviation 10⁻¹⁵ over 2000 random points), and Eq. 6 equals Eq. 5 under the substitution given in Sec. V.
What was not rederived: the group-theory step from the 8-dimensional irrep to the operators (the paper's Table I) and the identification of the fixed-phase-sum subgroup with MSSG No. 19.3.146.7.m26.2 (S11), both software or hand derivations in the paper that its checks reproduce.

**Literature.** The idea follows the paper's own MnGe construction [13] (read, C-005). The construction attributes a key observation (the phase translation (−1/3, ...)) to a private communication [29]; the paper then derives it explicitly, so a reader does not need [29].

**Alternatives.** None for the claim as a construction. Whether it describes the real sample is a different claim (D-10, G-02).

**Standard practice.** An explicit set of operators, closure verified, and a comparison with the tabulated fixed-phase-sum group are what a careful construction shows; all are present (S9C, S11).

**Strongest reading.** A symmetry-adapted, internally consistent four-arm cubic modulation family exists with the stated relations; its ideal-helix member has equal first-harmonic functions at all four Mn sites.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; Eq. 2–5; S9C; S11
- **Summary:** Closure, covariance and the common-field result were reproduced numerically.

### C-04: Eq. 3 is the most general first-harmonic modulation

**Check.** Covariance under every operation tested in C-03 holds for arbitrary parameters, so Eq. 3 lies within the symmetry-allowed set. That it is all of the set follows from the dimension of the irrep (8 real parameters, S9A counts 12 − 8 + … = 8); the paper notes that the tabulated MSSGs of the reduced models allow 24, so "most general" means within the cubic 3+4D symmetry, not within any tabulated MSSG. This was not rederived independently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eq. 3 is symmetry-covariant for arbitrary parameters; completeness rests on the irrep dimension.

### C-05: eight parameters in both descriptions

**Check.** For the single-arm R3 model the eight real coefficients are the number allowed by the MSSG (2 at 3a plus 6 at 9b, S5). For the four-arm model the eight come from the cubic 3+4D construction; the same paragraph states that the tabulated lower-symmetry MSSGs permit 24, and Sec. VII says that the construction "selects a constrained family within these broader models". The statement is correct as qualified; the qualification is in the same section.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True for the single-arm MSSG and for the extended 3+4D family; the 24-coefficient comparison is stated.

### C-06: extinction dictates a transverse circular helix

**Claim (verbatim).** "Simultaneous extinction of the two satellite groups around {100} dictates a transverse circular-helix model." (Abstract; Sec. IV C)

**Internal evidence.** The derivation is Eq. 4 with S6A (Eqs. S10–S13). It was reproduced here from Eq. S10 and the Mn orbit positions: for Q = (1 + k, k, k) and (−1 + k, k, k) the conditions that the component of F perpendicular to Q vanishes form four complex equations in the four complex amplitudes. A singular value decomposition gives singular values 2.83, 2.16, 1.88 and 0 (rank three, one-dimensional null space), and the null vector is Z = Z0(1, 1, e^{iπ/3}, e^{−iπ/3}), exactly S13; with it the full structure factor at (100) vanishes to 10⁻¹⁶. Physically, the null solution makes the four Mn sites carry one common Fourier vector, and (100) is a systematically absent reflection of the 4a orbit (a − a + b − b = 0), so the satellite vanishes for any common vector; the circular, transverse form of that vector is fixed by the threefold symmetry of the mLD2 site Mn1 (h1 ∝ (1, ω, ω⁻¹)). The statement is an implication of exact extinction within the eight-parameter mLD2 family, and that is what it says.

**Literature.** [11] (C-001) reaches a helix with moments rotating in planes perpendicular to local threefold axes and a small phase shift (−2°) between orbits; the present result agrees with it to the precision of the powder data (D-08).

**Alternatives.** Departures from exact extinction inside the data's sensitivity (C-07); structures outside the eight-parameter family, which would need lower symmetry. How large the departures can be is not stated in the paper. In this review, a calculation for a single-arm sum with a Lorentz factor and no form factor (approximate) shows that random relative departures of 5 %, 10 % and 20 % rms in the four complex amplitudes give I100/I110 of about 0.2 %, 0.9 % and 3.5 %, so the measured 0.64(39) % (95 % limit 1.3 %) bounds such departures to roughly 10–15 % rms.

**Standard practice.** The ideal limit is derived symbolically and checked numerically in the paper; the sensitivity of the extinction to departures is not translated into a bound on the model parameters (P-21). The next claims (C-07, D-06) address the limit.

**Strongest reading.** If the {100}±k satellites are exactly absent, the eight-parameter mLD2 family must reduce to the equal-amplitude, fixed-phase circular helix. For the data, this holds to within departures of the order of 10 % in the coefficients.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 4; S6A, Eqs. S10–S13
- **Summary:** The implication is correct (reproduced numerically); the data constrain it only to a finite bound.

### C-07: consistent with exact extinction, small departures not excluded

**Check.** The statement is the paper's own limit on C-06 (also S6A: "Finite experimental sensitivity defines a bound about this ideal limit, not a proof of exact zero intensity"). It agrees with B-04 (1.6σ). Nothing to add.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The caveat matches the 1.6σ central value of the {100} test.

### C-08: coherent four-arm superposition versus the single-arm model

**Check.** Recomputed: with the common field of Eq. 5 and independent x4, x5, x6 (x7 fixed by the section sum), ⟨|M|²⟩/m4k² = 6.00 (expected 6) for three values of the phase sum and three values of α0, the maximum of |M| reaches 3.999 m4k (bound 4 m4k, Eq. S14) and the minimum is 0.006 m4k for α0 = 0, Σ = 0 but 0.10–0.20 m4k for the other sections tested. Powder intensities add over arms (cross terms between different arms average to zero in the incommensurate structure), and the equal-intensity normalisation m4k = m1k/2 follows from (V/4) m1k² × 4 domains = V m4k² × 4 arms. The statement is correct, and the zero of the moment appears only for particular phase choices, as the paper says ("for the illustrated phase choice").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Same rms, maximum 4 m4k and identical powder intensity were reproduced numerically.

## Group C summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-08
- Registry changes made in this phase: none
