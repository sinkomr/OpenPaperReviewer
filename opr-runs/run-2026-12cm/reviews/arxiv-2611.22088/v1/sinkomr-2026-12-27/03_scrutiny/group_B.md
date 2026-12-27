# Group B: Landau model and derived numbers

### B-01: Eq. 3 algebra

**Claim (verbatim).** "The analytically calculated flexoelectric coefficients (Methods I) are" (p.4, Eq. 3)

**Internal evidence.** Recomputed: from w(z) = (C d z/P0) µ + (κ/χ²) µ², with µ = χf + C d z and <z²> = h²/12, the average is w = κf² + (C² d² h²/(12 P0))(1 + κP0/χ²), as printed in Methods I (checked on the page image, p.15). With κ = -3χ²/(2P0) this gives -3χ²f²/(2P0) - C²d²h²/(24 P0), matching Eq. 3.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Met. The electrostatic assumption is judged under B-02.

**Strongest reading.** Eq. 3 follows if P is allowed to vary freely with z with no electric field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods I, pp.14-15
- **Summary:** Within the stated assumptions, Methods I and Eq. 3 recompute correctly.

### B-02: depolarization is harmless

**Claim (verbatim).** "We also note that this term is susceptible to depolarizing effects, which we have neglected to simplify the analysis. Such simplification will not alter qualitatively the results but may reduce them quantitatively" (p.6)

**Internal evidence.** Calculation from the paper's own M1.4 with the electric field kept: F*'(P) - 2qGzP - fG = E(z). With no free charge, D = ε0εb E + P is uniform (εb: background permittivity), and short circuit gives ∫E dz = 0. P is then nearly uniform because ε0εb is much smaller than the susceptibility χ. Solving to second order, the h² term of Eq. 3 is multiplied by about -2ε0εb/χ: with ε_r = 1800 and an assumed εb of 10 to 100, 1% to 11% of its size, with the opposite sign (checked numerically). The f² term is unchanged. The z-dependent polarization of Methods I carries bound charge whose field was dropped.

**Literature.** Tagantsev and Yurkov treat surface piezoelectricity with D continuity and the short-circuit condition and find that the response is set by the depolarizing field [C-004].

**Alternatives.** Internal screening by mobile charge (dielectric relaxation time well below the 1 s period) could restore an inhomogeneous P; the term would then depend on conductivity and frequency and would not be intrinsic. Not tested.

**Standard practice.** A thickness-resolved polar model must satisfy Gauss's law (P-21).

**Strongest reading.** The h² term of Eq. 3 holds only if the bound charge inside the beam is compensated by mobile charge.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1; paper: Methods I (M1.4); C-004
- **Would settle it:** Redo the minimization with D continuity; measure the harmonic against frequency (0.1-100 Hz) and resistivity.
- **Summary:** Uniform D and short-circuited electrodes reduce the h-squared term one to two orders and reverse its sign.

### B-03: flexo-thickness mechanism dominates

**Claim (verbatim).** "It is this thickness-squared dependence that makes the effect dominant at macroscopic scales" (p.6)

**Internal evidence.** The mechanism needs the h² term of Eq. 3, which the depolarizing field almost removes and reverses (B-02). Its experimental support is w proportional to h² (D-04), but the harmonic amplitudes scale as about G^2.7 to G^3, so w is not defined. The paper's caveat (p.6) allows only a quantitative reduction, and its agreement of A with experiment is what it offers against the caveat (D-05).

**Literature.** Ref. 14 shows that a bimorph-like gradient of piezoelectric coefficient gives a bending response linear in curvature [C-001]; it does not provide a G² term. A surface layer analysis with electrostatics is in [C-004].

**Alternatives.** Internal screening by mobile charge could restore the term (relaxation time well below 1 s; not shown). Also axial stretch at the clamp (even in G, odd in polarity); ferroelastic domain-wall motion; strain-dependent piezoelectric coefficient.

**Standard practice.** Predicted G, h and frequency dependences should all match before a mechanism is assigned.

**Strongest reading.** The harmonic grows with thickness at fixed gradient (D-06); why is open. That keeps the observation but none of the mechanism.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; paper: Fig. S11; C-004; C-001
- **Would settle it:** A thickness series on an axially free fixture with frequency sweep; the mechanism predicts G^2 h^2, frequency independent.
- **Summary:** The model term nearly cancels under electrostatics, absent screening, and the data it is matched to are not quadratic.

### B-04: threshold thickness

**Claim (verbatim).** "The threshold value is ht ≡ 3 f⁄(qP0 ) ~1 to 10 μm, using standard values for BTO" (p.6)

**Internal evidence.** q = Q C = 0.0425 m4/C2 x 150e9 Pa = 6.4e9 V m/C. qP0 = 6.4e9 x 0.10 C/m2 = 6.4e8 V/m. h_t = 3f/(qP0) with f = 1-10 V gives 4.7-47 nm. With a single-crystal P0 = 0.26 C/m2 it gives 1.8-18 nm. The stated range is larger by a factor of about 200. A transverse Q of 0.6-0.8 times Q33 raises h_t by at most 1.7.

**Literature.** None needed: arithmetic on the paper's values.

**Alternatives.** No choice of the listed parameters reaches micrometres.

**Standard practice.** Show the substitution (P-14).

**Strongest reading.** The threshold is a few to a few tens of nanometres. The mm ceramics are then even further into the thick limit (p.9), so the bulk analysis stands; the 8 nm film is thin-limit only at the upper end of f, a caveat for Eq. 4 and the film test, which C-06 judges separately.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6; paper: Methods II, p.16; paper: Fig. S2
- **Would settle it:** Print the numerical substitution and revisit Eq. 4 and the film comparison.
- **Summary:** The stated inputs give nanometres, not micrometres.

### B-05: neutral gradient in thin films

**Claim (verbatim).** "the total bending-induced polarization of BTO thin films (h<<ht) will be zero when" (p.6, Eq. 4)

**Internal evidence.** G' = -µ/(2w) = P0/(3χf) is where dP/dG = 0. There ΔP = µG'/2, not zero; ΔP = 0 occurs at 2G'. The text calls G' the point where 'the total bending-induced polarization ... will be zero', while p.6 earlier defines it correctly as zero effective coefficient. The quoted 10^5-10^6 m-1 follows with µ of order 0.1 µC/m and P0 = 0.26 C/m2 (7e5 m-1). The thin-limit condition is the h_t of B-04.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** State which quantity vanishes.

**Strongest reading.** The effective coefficient dP/dG vanishes at P0/(3χf).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 4
- **Would settle it:** Reword to 'the effective coefficient will be zero'.
- **Summary:** The algebra gives a turning point, not zero polarization change; the thin limit also needs h well below h_t, which is nanometres.

### B-06: substituting physical parameters gives G prime

**Claim (verbatim).** "By substituting the relevant physical parameters of BTO into the equation, we get A ~ 50 C/m2, and G’=0.28 m-1" (p.9)

**Internal evidence.** G' = 0.28 m-1 equals µ/(2w) = 35e-6/(2 x 62e-6), both measured. With µ = χf, ε_r about 1800 (Fig. S2A) and f = 1-10 V, µ would be 0.016-0.16 µC/m, 200-2000 times below 35 µC/m; the measured value would need f of about 2e3 V. The first expression, χf/(Ah²), is twice -µ/(2w); the second, 3f/(q²χP0h²), is right. A: with q²χ²P0/6, ε_r = 1800 and Q33 I get about 170 C/m2, and with a transverse ratio 0.6-0.8 about 60-110; so 50 needs an unstated choice of ν and χ.

**Literature.** Hong and Vanderbilt find that fixed-field bulk beam coefficients of BaTiO3 are a fraction of a µC/m [C-003], far below 35.

**Alternatives.** The paper notes that experimental coefficients exceed DFT ones because of piezoelectric contributions (p.8), which explains a large measured µ but means G' then rests on measured, not predicted, µ and w [C-001].

**Standard practice.** Separate predicted from measured inputs.

**Strongest reading.** A of order 50-100 C/m2 can be reached from the listed parameters; G' = 0.28 m-1 is a data-derived value, not a prediction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.9; paper: Table S1; paper: Methods II
- **Would settle it:** Tabulate the inputs for A and G' with uncertainties.
- **Summary:** G prime uses the measured linear coefficient, far from chi f with the stated f, and one formula lacks a factor of two.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
