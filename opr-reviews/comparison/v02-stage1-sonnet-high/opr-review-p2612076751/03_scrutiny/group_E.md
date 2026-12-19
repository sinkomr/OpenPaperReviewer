# Group E: First-principles calculations

### E-01: The calculations show a narrow-gap semiconductor

**Internal evidence.** The result depends on the functional, the lattice parameter and the magnetic state, all of which the paper tabulates in text only. Nonmagnetic MBJGGA gives a gap of 27 meV with trivial order (Fig. 6a). The same functional at a 1 % smaller lattice gives 0.25 eV, about ten times larger (Fig. 6b). GGA gives a zero gap with the Fermi level at a Dirac point and a "pronounced inversion" (Fig. S7a). For the ferromagnetic phase MBJGGA+U keeps the inversion "partially" and opens a gap of about 15 meV (Fig. 6c); GGA gives a complete inversion (Fig. S7c). The paper states that the electronic structure of half-Heusler systems depends strongly on the functional [16, 62]. The antiferromagnetic ground state (T_N = 2.2 K) is never calculated, and the paramagnetic state in which most of the transport was measured is represented by a nonmagnetic calculation whose treatment of the Dy 4f shell is not stated. Measurement does not match a semiconductor with a gap of this size in a simple way: the Drude weight at 5 K is large (omega_p about 180 meV) and the Hall densities are 10^17-10^18 cm^-3 (B-09), so the carriers come from doping or defects outside the calculation, and the discussion itself uses "low-carrier, narrow-gap semimetal". The supplement (Fig. S6 caption) also gives "E_gap about 2.5 eV" as an optical estimate from a broad band near 2.4 eV, which is a different quantity that the paper does not reconcile with 27 meV.

**Literature.** [C-008] (Feng et al.) lists LuPtSb among nine band-inverted candidates with a modified Becke-Johnson LDA potential, so the inverted or trivial ordering for Pt-based half-Heuslers is functional-dependent in the literature too. [C-009] ([16], abstract only) covers 28 compounds.

**Alternatives.** None needed; this is a statement about calculations.

**Strongest reading.** One calculation (nonmagnetic MBJGGA, equilibrium lattice) gives a gap of 27 meV; the paper's other calculations give zero gap, partial inversion, or a gap that is ten times larger, so "narrow-gap semiconductor" holds for one of several outcomes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 6, S7; paper: Sec. IV text; paper: Fig. S6 caption; C-008
- **Would settle it:** a calculation of the AFM ground state, with the Dy 4f treatment stated and U varied, and an ARPES or optical gap measurement.
- **Summary:** the 27 meV gap holds for one functional and state; GGA gives zero gap and the FM states give an inverted or 15 meV gap.

### E-02: Gap of 27 meV

**Check.** Fig. 6(a) shows a gap between the p-type Gamma8 valence bands and the s-type Gamma6 conduction band at the Gamma point. The value of 27 meV is a computed number that cannot be read off the plot to better than a few meV. It is quoted without uncertainty and, as E-01 shows, is very sensitive: 1 % lattice contraction gives 0.25 eV. The k-mesh and the plane-wave cutoff are given in the methods (16 x 16 x 16, 600 eV); how the 4f shell enters a nonmagnetic calculation is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6(a) shows a narrow gap; the number is a computed value that moves tenfold with a 1 % lattice change.

### E-03: Trivial band order, similar to LuPtSb [16]

**Internal evidence.** Fig. 6(a) marks the s-type Gamma6 states above the p-type Gamma8 bands, which is the trivial order.

**Literature.** [C-009] ([16], Al-Sawai et al., abstract only) is a study of 28 half-Heusler compounds, with LuPtSb among them, so I could not check what it concludes for LuPtSb. [C-008] ([62]), which the paper cites in the same paragraph for functional dependence, lists LuPtSb among nine candidates with band inversion in MBJLDA. The two statements need not conflict (different codes, potentials and lattice constants), but the paper does not say which result of [16] it means.

**Strongest reading.** The trivial order in the nonmagnetic MBJGGA band structure is shown in Fig. 6(a); the claim that LuPtSb has the same order in [16] was not checked in full text, and another cited source lists LuPtSb as inverted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 6(a); C-008; C-009
- **Would settle it:** the LuPtSb band structure of [16] at the functional used here.
- **Summary:** Fig. 6(a) shows trivial order; the comparison with LuPtSb rests on an abstract-only source and [62] lists LuPtSb as inverted.

### E-04: GGA gives a zero-gap system with E_F at the Dirac point

**Check.** Fig. S7(a) shows touching bands at Gamma with the Fermi level at the touching point, and the inversion of s and p character marked by the red and blue dots, as described. This is the usual GGA result for Pt-based half-Heuslers, in which GGA underestimates gaps and exaggerates inversion. The paper says so in its own words by pointing to the dependence on the functional (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S7(a) is a zero-gap, inverted GGA band structure as described.

### E-05: Pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization

**Internal evidence.** Fig. 6(c), (d) (ferromagnetic phase) differs visibly from Fig. 6(a), (b) (nonmagnetic): the valence bands near Gamma split, the Dirac point is lifted (a gap of about 15 meV) and the order of Gamma6 and Gamma8 changes in part. Fig. 7 shows the bands for three magnetization directions and they differ in the splitting of the valence bands. The paper writes that the splitting is seen "in all cases considered". Limits: all of this is for the ferromagnetic state with U_eff = 8 eV on the Dy 4f states, the 4f states lie near the Fermi level in this setup (Fig. 8) and the paper itself says that smaller U_eff does not shift them away, so the dependence on U, which I think is the largest uncertainty, is not shown. No energy splittings are tabulated and no uncertainty is given.

**Strongest reading.** In ferromagnetic MBJGGA+U calculations at U_eff = 8 eV, the valence bands near Gamma depend on the magnetization direction and differ strongly from the nonmagnetic bands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 6(c, d) and 7 show direction-dependent splitting in the FM state; the 4f treatment (U = 8 eV) is not tested.

### E-06: Band anisotropy can account for the observed transport anisotropy

**Internal evidence.** The statement is hedged ("can account for", "a possible explanation"). What the calculations show is that bands depend on the direction of an imposed magnetization in a ferromagnetic state (E-05). What the measurements show is a field-dependent two-fold plus four-fold angular magnetoresistance in a sample that is antiferromagnetic below 2.2 K and paramagnetic at the 4 K of Fig. S4(d). No Fermi surface, velocity or conductivity tensor is computed (the heading "Fermi surfaces" of Section S6 holds only GGA band plots), and the angle of the magnetization is not followed from the measured angle of the field. The ordinary orbital magnetoresistance of an anisotropic Fermi surface in a cubic crystal, which already gives angle-dependent rho(B, theta) with four-fold terms and needs no spin-polarisation, is not compared. The calculations therefore add plausibility but do not test the link.

**Strongest reading.** Magnetization-direction-dependent band splitting in the FM calculation is a possible source of anisotropic transport; no calculation connects it to the measured components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 7; paper: Sec. IV text (no Fermi-surface calculation)
- **Would settle it:** a computed Fermi surface and magnetoconductivity tensor for the polarized state at 7-9 T, compared with the measured C2 and C4.
- **Summary:** the anisotropic bands are shown; the link to the measured angular MR is only a hedged suggestion.

### E-07: Calculated DOS is consistent with the optical conductivity

**Internal evidence.** The DOS of the ferromagnetic MBJGGA+U calculation (Fig. 8) is small near E_F and "semiconductor-like", which is consistent in a loose sense with the absence of a broad linear sigma_1. No optical conductivity is computed, so the comparison is qualitative. The measured spectra show a Drude contribution with omega_p of about 180 meV, which needs 10^18 cm^-3 carriers that are outside the calculation (E-01), and a flat sigma_1 dominated by a broad band near 2.4 eV (Fig. S6). The experiment is on the paramagnetic crystal at 5 K, the calculation for the ferromagnetic state. The use of "absence of a linear frequency dependence" is itself tied to the caveats of D-06 and D-07.

**Strongest reading.** A low DOS at E_F is compatible with the lack of a linear interband term; a quantitative test needs a computed sigma_1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 8; paper: Figs. 4(b), S6
- **Would settle it:** a computed sigma_1(omega) for the same state, with a rigid shift of E_F to match the Hall density.
- **Summary:** "consistent" holds only qualitatively; the DOS is for a different magnetic state and no spectrum is calculated.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-06 (used in F-01, F-03, F-05, F-06)
- Registry changes made in this phase: none.
