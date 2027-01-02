# Phase 3: Group E

### E-01: Spin decoherence suppresses the SOC matrix element

**Claim (verbatim).** "spin fluctuations reduce the coherence between spin components, effectively suppressing the SOC-induced hybridization matrix element" (pp. 3-4)

**Internal evidence.** Fig. 4g is a schematic. No dependence of V_eff on moment fluctuation is derived, no V_eff is extracted at any temperature, and no fluctuation time scale is compared with the photoemission time or with ħ/V. With V ≤ 1.3 meV from Fig. 1d, that time scale is set by about 0.5 ps.

**Alternatives.** The temperature dependence may not involve hybridization at all (D-04).

**Standard practice.** A model calculation with disordered moments, compared with data (P-11).

**Strongest reading.** This is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4g, p. 5
- **Would settle it:** Spectral functions for disordered local moments with SOC, compared with extracted V_eff(T).
- **Summary:** A mechanism is asserted with no calculation or measurement of it.

### E-02: Lifetime difference reduces the two-level splitting

**Check.** Diagonalising Eq. (1) gives Eq. (2); at ε1 = ε2 the real splitting is 2 Re sqrt(V² - δΓ²). Kozii and Fu [C-007] use the same structure with two lifetimes. Ref. [48] [C-006] concerns Hermitian interband SOC and does not give the non-Hermitian form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eigenvalues of Eq. (1) give Eqs. (2) and (3).

### E-03: Electron band broadens by about 60 meV

**Claim (verbatim).** "the electron band exhibits a pronounced increase of ∼ 60 meV in the full width at half maximum (FWHM) as the temperature increases from 20 to 60 K" (p. 5, Fig. 4f)

**Internal evidence.** Read values: 0.099 eV at 20 K, 0.175 eV at 60 K: 76 ± 25 meV. Most of it occurs between 20 and 30 K. Fig. 3c gives "HWHM" at Γ of about 130 meV at 20 K and 175 meV at 60 K, i.e. FWHM 260 and 350 meV, 2-2.5 times Fig. 4f at k = -0.1 Å^-1 where the band is nearly flat; one label is probably wrong. The hole width is taken at 0.45 eV, away from the crossing.

**Standard practice.** Resolution and background treatment of the fits (P-8, P-23).

**Strongest reading.** The electron-band width rises by several tens of meV from 20 K to 40 K and then saturates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 4f
- **Would settle it:** The fitted EDCs and a corrected width label.
- **Summary:** Fig. 4f gives a step of about 75 meV between 20 and 30 K, and Fig. 3c widths conflict with it.

### E-04: Scattering-rate difference of 15 meV

**Claim (verbatim).** "implying that the band-dependent scattering rate difference develops by ∼ 15 meV" (p. 5)

**Internal evidence.** FWHM change 60 meV gives ΔΓ1 = 30 meV and Δ(δΓ) = 15 meV, if Γ2 is constant. Eq. (3) needs δΓ itself. The hole FWHM is 0.067-0.078 Å^-1; times 5.6-9 eV Å it is 0.38-0.70 eV, so Γ2 ≈ 0.19-0.35 eV against Γ1 ≈ 0.05 eV (20 K) and 0.09 eV (60 K). Then δΓ ≈ -(0.08 to 0.15) eV at 20 K and -(0.06 to 0.12) eV at 60 K: |δΓ| falls on warming. These widths are best read as upper bounds on scattering rates (resolution, disorder and overlapping bands add to them; reviewer's judgement). For a strictly two-dimensional state the peak width can be identified with the photohole lifetime [C-010], but none of these other contributions is separated here, so the true values are not known.

**Literature.** Velocity 5.6 eV Å for the nodal line NL3, a neighbouring crossing, from [C-001], used as a lower value; 9 eV Å is the slope of Fig. 2d.

**Standard practice.** Convert both widths to energy and propagate uncertainties (P-4, P-24).

**Strongest reading.** The electron-band half-width changes by about 30-40 meV between 20 and 60 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 4f; C-001, C-010
- **Would settle it:** Γ1 and Γ2 in the same units at the crossing energy, with resolution removed.
- **Summary:** It is the change of δΓ; δΓ itself, which Eq. (3) uses, is much larger and of the other sign.

### E-05: Non-Hermitian damping plays a key role

**Claim (verbatim).** "non-Hermitian effects arising from band-dependent damping play a key role in the temperature evolution of SOC-induced hybridization" (p. 5; abstract)

**Internal evidence.** No spectrum is fitted to Eq. (1). Eq. (3) gives zero real splitting whenever |δΓ| ≥ V. With V ≤ 1.3 meV (Fig. 1d), δΓ could switch the splitting on only if |δΓ| were below about 1 meV at low temperature. The paper quotes only a change of 15 meV, and the widths converted in E-04 suggest |δΓ| of tens of meV at 20 K, in which case the splitting is zero at both temperatures. Either way the effect would be at most 2.5 meV. With a larger V of 50-80 meV (needed for the inside-crossing shift, D-04), the widths converted in E-04 give |δΓ| larger at 20 K than at 60 K, which would reduce the gap more at low temperature, the opposite of the proposal. The conversion carries the caveat stated in E-04.

**Alternatives.** Band-dependent damping can exist without affecting any observed feature.

**Standard practice.** Fit of A(k,ω) from Eq. (1) to data (P-11, P-23).

**Strongest reading.** Eq. (3) shows that a lifetime difference can in principle reduce a splitting.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (3), Figs. 1d, 4f, p. 5
- **Would settle it:** V_eff(T) and δΓ(T) extracted at the crossing from a fit, showing |δΓ| rising past V_eff on warming.
- **Summary:** The paper never shows that δΓ changes the gap in the needed direction, and its own widths do not suggest it.

### E-06: A unique platform with combined control

**Claim (verbatim).** "GdAg2 can be regarded as a unique platform in which the SOC hybridization is controlled by the combined effects of reduced effective SOC coupling … and band-dependent scattering rates" (p. 5)

**Internal evidence.** Summary of the two mechanisms; uniqueness is not compared with any other system.

**Strongest reading.** A candidate system for study.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04, E-01, E-05
- **Basis:** paper: p. 5
- **Would settle it:** As for E-01 and E-05.
- **Summary:** It rests on D-04, E-01 and E-05.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-05
- Registry changes made in this phase: none
