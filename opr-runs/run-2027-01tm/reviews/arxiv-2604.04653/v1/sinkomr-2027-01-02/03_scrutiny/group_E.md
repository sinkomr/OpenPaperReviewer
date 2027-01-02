# Scrutiny, group E: Electronic structure (DFT)

### E-01: strong kz and flatter in-plane dispersion

**Claim (verbatim).** "Electronic structure calculations show strong dispersion along the quasi-1D direction and relatively flatter bands in the transverse plane" (Abstract; Fig. 2b,d)

**Internal evidence.** In Fig. 2d, bands along Γ–X–M vary by 0.5–0.8 eV over a path of π/a = 0.27 Å⁻¹, against π/c = 0.77 Å⁻¹ for Γ–Z, so they look flatter partly because the path is short. Approximate slopes at crossings: about 2.7 eV Å (X–M) and 4.5 eV Å (Γ–Z), each ±50% from the plot. No velocities, plasma frequencies or conductivity tensor are given. Fig. 3a has closed and tubular pockets as well as sheets.

**Literature.** —

**Alternatives.** A three-dimensional metal with moderate anisotropy.

**Standard practice.** Quantify ⟨vz²⟩/⟨vx²⟩ over the Fermi surface. (P-10)

**Reply open to the authors.** The claim is qualitative and relative: Figs. 2b and 2d (right panels, p. 3) show bands crossing EF steeply along kz, and the in-plane bands are less steep. A velocity ratio near 2 satisfies "relatively flatter".

**Strongest reading.** As claimed, with a moderate, unquantified anisotropy. This does not by itself show quasi-one-dimensional behaviour, which is judged under F-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3a
- **Would settle it:** Report the DFT plasma-frequency or conductivity anisotropy.
- **Summary:** Bands are steeper along kz than in plane, though on reading the plots only by a factor of order 2.

### E-02: mobility matches DFT

**Claim (verbatim).** "This result supports the experimentally observed low carrier mobility in PtPb3Bi." (p. 4)

**Internal evidence.** Mobility depends on scattering time, which DFT bands do not give; the sample mean free path is about atomic spacing (D-02).

**Literature.** —

**Alternatives.** Disorder and grain boundaries.

**Standard practice.** A transport calculation and single-crystal directional data. (P-12)

**Strongest reading.** The low mobility reflects strong scattering in this sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, SM p. 13
- **Would settle it:** Anisotropic resistivity of single crystals.
- **Summary:** No mobility is calculated, and a polycrystal resistivity dominated by disorder cannot be matched to band flatness.

### E-03: pronounced nesting

**Claim (verbatim).** "giving rise to pronounced Fermi surface nesting in the kx –ky plane" (Abstract; Fig. 3b)

**Internal evidence.** Some contours at kz = π/c have straight segments; others at other kz are strongly curved. No nesting function, χ(q) or wavevector.

**Literature.** —

**Alternatives.** Straight segments on one slice need not produce a susceptibility peak.

**Standard practice.** Lindhard susceptibility, and phonons for CDW. (P-9, P-12)

**Strongest reading.** Parts of the Fermi contours are flat on some kz slices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Compute χ(q) and phonon softening.
- **Summary:** Nesting is judged from contour shapes; no susceptibility or nesting vector is computed.

### E-04: nontrivial topology

**Claim (verbatim).** "The flow of Wannier charge centers, together with surface-state dispersion, establishes nontrivial band topology." (Abstract; Fig. 2e–g)

**Internal evidence.** Fig. 2e shows a separation along Γ–X–M–Γ, not over the whole plane. In Fig. 2f one branch crosses the dashed line among dense, nearly flat WCCs. No kz = π plane or 3D indices; the surface map in Fig. 2g is hard to assign. The calculation is for the undistorted cell although a CDW is claimed below 280 K.

**Literature.** The WCC partner-switching test is standard [C-010].

**Alternatives.** A trivial surface resonance; a different index once the CDW cell is used.

**Standard practice.** For a centrosymmetric crystal, parity eigenvalues give an independent check. (P-10, P-25)

**Strongest reading.** In DFT for the high-temperature structure, the chosen bands have Z2 = 1 on kz = 0, if the plane-wide gap holds. This is a calculation, not an observation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e–g; C-010
- **Would settle it:** Plane-wide minimum direct gap, parity analysis, kz = π indices.
- **Summary:** DFT indicates an odd Z2 index on the kz = 0 plane for one band partition; the gap is shown only along lines and the other planes are not reported.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: none
