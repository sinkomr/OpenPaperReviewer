# Group E: Electronic-structure calculations

Passages re-read: II.B (p. 2), IV (pp. 8-9), V (p. 10), Figs. 6 (zoomed), 7, 8, S6, S7. Reference read: [16] (C-005, abstract only).

### E-01: MBJGGA gives a 27 meV trivial gap; "the compound is a narrow-gap semiconductor"

**Claim (verbatim).** "The MBJGGA-derived band structure for the non-magnetic phase (NMO) of DyPtSb, presented in Fig. 6 (a), suggests that this compound is a semiconductor with a very narrow band-gap of 27 meV. A topologically trivial band order is predicted" (IV, p. 8; abstract: "revealed that the compound is a narrow-gap semiconductor")

**Internal evidence.** Fig. 6(a) shows Γ6 (s-like) just above Γ8 at Γ, consistent with a small trivial gap. The result is fragile within the paper's own calculations. GGA at the same lattice parameter gives a zero gap with inverted order (Fig. S7(a)). A 1 % smaller lattice parameter raises the MBJGGA gap to 0.25 eV (Fig. 6(b)). The FM MBJGGA+U calculation gives a partially inverted order (Fig. 6(c)). The lattice parameter used is the GGA-optimized one, whose value is not given and is not compared with experiment; no experimental lattice parameter is reported at all (A-02). GGA typically overestimates lattice constants by about 1 %, the size of change that alters the gap tenfold here. How the Dy 4f electrons are treated in the "non-magnetic" calculation (open-core or otherwise) is not stated. The paper itself warns that "the comparison should not be overinterpreted".

**Literature.** [16] (C-005, abstract) finds that across 28 half-Heuslers the band-inversion strength depends on "the atomic charge of constituents and the lattice parameter", in line with the sensitivity seen here. [42] (MBJ functional) and [62] (MBJ for half-Heuslers) were not opened.

**Alternatives.** At the experimental lattice parameter the order could be trivial with a larger gap, or inverted. The measured transport (weak, non-activated ρ(T) with n ~ 10¹⁸ cm⁻³) does not decide between these.

**Standard practice.** Report the lattice parameter used and compare it with experiment; show the result at the experimental lattice parameter; state the 4f treatment and test the conclusion's sensitivity to U and to the functional (T-FIRST-PRINCIPLES 1, 3, 4, 6; P-25, P-26).

**Strongest reading.** At the GGA-optimized lattice parameter, MBJGGA gives a 27 meV gap with trivial order; across functionals and ±1 % lattice parameter the calculations place DyPtSb near the boundary between trivial and inverted order, so "the compound is a narrow-gap semiconductor" is one of several calculated outcomes.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6(a)-(c), S7(a); II.B; C-005
- **Would settle it:** The calculation repeated at the experimentally measured lattice parameter (with that parameter reported from XRD).

### E-02: 1 % smaller lattice parameter gives a 0.25 eV gap

**Check.** Fig. 6(b) shows Γ6 about 0.25 eV above the Γ8 maximum, as stated. A model result reported as computed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: GGA gives zero gap with inverted order

**Check.** Fig. S7(a) shows Γ8 at E_F above Γ6, i.e. inverted order with the Fermi level at the Γ8 touching point, as stated; Fig. S7(b) shows trivial order after 1 % compression, also as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: FM MBJGGA+U: partial inversion, about 15 meV gap, close to the boundary

**Check.** Fig. 6(c) shows Γ8 above Γ6 (labels inverted relative to Fig. 6(a)) with a small gap at E_F; together with E-01 to E-03 this supports "appears to lie close to the boundary" as a statement about the calculations. Only NM and FM configurations were computed; the AFM ground state was not (P-25), which matters for 2 K in zero field but less for the field-polarized regime, which the FM calculation approximates.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Valence bands change strongly with magnetization direction

**Check.** Fig. 7 shows FM MBJGGA+U bands within ±0.15 eV for magnetization along [001], [011] and [111], with visibly different valence-band maxima and E_F crossings. This is the stated model result. The calculation assumes full ferromagnetic Dy moments, whereas the measured moment is about 6 μB/f.u. at 7 T (A-06), so the calculated splittings are an upper bound for the experiment; that is a note.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: Band anisotropy can account for the observed transport anisotropy

**Claim (verbatim).** "reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (IV, p. 9; also "the calculations provide a consistent framework for understanding the transport anisotropy")

**Internal evidence.** No transport quantity (AMR, conductivity tensor) was calculated; the link is qualitative. In the AMR geometry (I ∥ [010], B in the (010) plane), B passes through [001] (θ = 0°), [101] (45°) and [100] (90°). [001] and [100] are equivalent directions of the cubic lattice, so magnetization-direction-dependent bands (Fig. 7) can modulate ρ with period 90°, a four-fold component, but cannot make ρ(0°) differ from ρ(90°). The two-fold component, which dominates the AMR at 4 K and at low fields (C-02; Fig. S4), therefore cannot come from this band anisotropy (see the symmetry note in group C). The calculations compare [001], [011] and [111]; the relevant [001] vs [101] difference is present, which could bear on the four-fold part.

**Literature.** None cited.

**Alternatives.** For the two-fold part: sample shape and demagnetization, current distribution, crystal misorientation, strain (C-06). For the four-fold part: anisotropic magnetic scattering from the Dy 4f moments, independent of band changes.

**Standard practice.** A calculation that predicts the measured AMR (e.g. Boltzmann conductivity versus magnetization direction), so that it can disagree with the data (T-FIRST-PRINCIPLES 7; P-27, P-29).

**Strongest reading.** The calculated dependence of the bands on magnetization direction could contribute to the four-fold AMR component; it cannot account for the two-fold component, and no transport property was computed.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Fig. 3(a); Fig. S4(a)-(d)
- **Would settle it:** A calculated AMR (conductivity tensor versus magnetization direction in the (010) plane) compared with C4(B), and AMR measured on a second crystal of different shape to test whether C2 is extrinsic.

### E-07: DOS consistent with the optical conductivity

**Claim (verbatim).** "The overall DOS obtained from the calculations is consistent with the optical conductivity measurements. In particular, the absence of a broad linear frequency dependence in σ1 (ω) and the low density of states near EF indicate that the low-energy excitations in DyPtSb are markedly different from those reported for Dirac-like half-Heusler compounds [46]" (IV, p. 9)

**Internal evidence.** Fig. 8 (FM) shows a very low DOS within about −0.2 to +0.3 eV of E_F and rising DOS beyond, which goes with the low σ1 below about 0.3 eV and the rise above (Fig. 4(b)). No σ1(ω) was computed from the bands, so the consistency is qualitative. Fig. S6 compares σ1 with the NM DOS and assigns a 2.5 eV "E_gap" (see D-11), which is not consistent with the narrow-gap description.

**Literature.** [46] computed σ1 from the band structure and compared it with the data (C-001); this paper does not.

**Alternatives.** Not applicable beyond D-08.

**Standard practice.** A computed σ1(ω) compared with the measured one (P-26, P-27).

**Strongest reading.** The calculated DOS, low near E_F and rising above a few tenths of an eV, agrees qualitatively with the shape of σ1.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 4(b); Fig. S6; C-001
- **Would settle it:** A calculated σ1(ω) compared with Fig. 4(b).

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (D-12, F-03), E-04 (F-03), E-06 (F-02)
- Registry changes made in this phase: none
