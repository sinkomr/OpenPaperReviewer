# Phase 3: Group B, Surface flat band (TSFB)

### B-01: S-only surface flat band

**Claim (verbatim).** "A well-defined TSFB peak is observed only on the S-terminated surface" (Results, pp. 6-7; Fig. 4c)

**Internal evidence.** Fig. 4c (integrated EDCs) shows a broad peak at -40 meV on S and a flat curve on In; Fig. 4f (STS) shows a peak at -30 mV on S only. The In red curve of Fig. 4c is built from the data of Fig. 2d, which contain an unexplained rectangular region (B-07); the STS contrast does not depend on it.

**Literature.** No outside source needed.

**Alternatives.** Matrix-element suppression on In in ARPES is ruled out in effect by the independent STS result.

**Standard practice.** Two probes with an absent-effect comparison (P-6, P-12): met.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c,f
- **Summary:** ARPES and STS independently show a peak near -30 to -40 meV on the S surface and not on the In surface.

### B-02: TSFB binding energy

**Claim (verbatim).** "a robust Topological Surface Flat Band at ∼40 meV below the Fermi level on the Sulfur-terminated surface" (Abstract, p. 2)

**Internal evidence.** Fig. 4c and 4i give -40 meV, Fig. 4f gives -30 mV, and the laser second derivative (Fig. 2g) places the band at about -55 to -75 meV (read ±10 meV). No uncertainty is quoted (P-3).

**Literature.** None needed.

**Alternatives.** Second-derivative images can shift apparent positions of broad peaks; different photon energy and polarization sample different k_z and matrix elements. The paper discusses neither.

**Standard practice.** Fitted EDC peak positions with uncertainties for each probe.

**Strongest reading.** A band within about 30-70 meV below EF. Not marked headline: the conclusions depend on the band being close to EF, not on the figure 40.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Fig. 4c,f,i
- **Would settle it:** EDC peak fits of the laser data at the momenta of Fig. 2g.
- **Summary:** Probes give about 30 meV (STS), 40 meV (ARPES EDC, DFT) and 55-75 meV (laser second derivative).

### B-03: TSFB bandwidth

**Claim (verbatim).** "the TSFB exhibits an extremely narrow bandwidth of ∼30 meV" (Results, p. 7)

**Internal evidence.** Fig. 2b: band between about -20 and -55 meV (±10); Fig. 2g: about 20 meV over a shorter range. The EDC analysis itself is in Supplementary Fig. 5d (not supplied). The integrated peak in Fig. 4c is broader (about 80 meV), which is linewidth plus dispersion, not bandwidth.

**Literature.** None needed.

**Alternatives.** None that changes the order of magnitude.

**Standard practice.** Quote the momentum range over which the width is taken.

**Strongest reading.** The claim as written, over the momenta shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,g
- **Summary:** Visible dispersion in Fig. 2b is about 35 meV, consistent with about 30 meV.

### B-04: Calculated TSFB and its extent

**Claim (verbatim).** "this surface flat band lies within the bulk gap formed by the valence and conduction bands and extends almost entirely along" (Results, p. 6)

**Internal evidence.** Fig. 2c shows a surface branch near -20 to -40 meV from M toward Gamma; in Fig. 2b the marked box covers |k| = 0.25 to 0.8 inverse angstrom (M is at 0.675). Near Gamma it is not seen separately from the bulk continuum.

**Literature.** None needed.

**Alternatives.** Slab termination and Wannier-model choices, not described, can move surface bands.

**Standard practice.** Surface-projected weight shown with the termination model stated.

**Strongest reading.** The calculation has a weakly dispersive S-terminated surface branch over most of the outer half to two thirds of Gamma-M.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** Surface-weight-resolved calculation over the full path with the slab model stated.
- **Summary:** A calculated surface band exists on the outer part of the path; it is not resolved as a separate band near the zone centre.

### B-05: Weak-TI origin of TSFB

**Claim (verbatim).** "which is topologically protected by bulk weak topological insulator via the bulk-boundary correspondence" (Results, p. 6; Abstract)

**Internal evidence.** The paper quotes (z2,1 z2,2 z2,3 z4) = (1112) from [12] and states protection without analysing the measured face. The DFT of Fig. 2c shows a state but cannot by itself show it is protected.

**Literature.** Fu, Kane and Mele: with strong index 0, a face G has "0(4) Dirac points for mi = νi mod 2 ... and 2 Dirac points otherwise" [C-002]. With weak indices (111) in the primitive cell of [12] (C-001 uses the primitive cell), the vector (b1+b2+b3)/2 is parallel to the c axis, so the (001) face is the face with mi = νi: 0 or 4 crossings, that is, none guaranteed. [12] itself reports four Dirac cones on (001) and "an even number of 2D Dirac cones" [C-001].

**Alternatives.** Derivation (independent of the quote): inversion parities at the four surface TRIMs are pi(Gamma) = delta_Gamma*delta_T and pi(M) = delta_L*delta_F. The product of all eight bulk parities is the strong index, +1 here; by C3 the three M points are equivalent, so pi(Gamma)*pi(M)^3 = pi(Gamma)*pi(M) = +1, hence pi(Gamma) = pi(M) and no Kramers-partner switching is forced on (001). A state there can be an ordinary termination state, drumhead-like states of the bulk nodal rings, or a state protected by mirror symmetry (z4 = 2 allows a mirror Chern number). The paper tests none of these. The authors' best reply is that [12] computes four Dirac cones on (001) [C-001] and that Fig. 2c shows a surface branch: four is the "4" of "0(4)", allowed but not required, and a computed state does not show that the weak indices protect it.

**Standard practice.** Identify the dark surface of the weak index, or compute a mirror Chern number and show the state connects valence and conduction bands (P-24).

**Strongest reading.** An S-termination surface band exists (B-01). Its protection by the weak-TI indices does not follow. A mirror-symmetry protection is possible but is a different claim that the paper does not make.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-002; C-001; paper: p. 6
- **Would settle it:** Compute the mirror Chern number and the surface-state connectivity across the bulk gap for both terminations.
- **Summary:** Weak indices (111) do not require any surface state on the (001) face, which is the face measured.

### B-06: Novel flat-band mechanism

**Claim (verbatim).** "the originally highly dispersive Dirac surface states become dramatically compressed, generating a TSFB within a bulk gap" (Discussion, p. 11; Conclusion, p. 14)

**Internal evidence.** Fig. 2h is a drawing. No calculation tunes band overlap and follows a dispersive Dirac state into a flat one.

**Literature.** No source cited for the mechanism.

**Alternatives.** Surface states of any origin confined to a narrow projected gap are narrow because the gap is.

**Standard practice.** A model or DFT parameter sweep showing the compression.

**Strongest reading.** A narrow surface band lies where bulk conduction and valence bands overlap in projection.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2h; paper: p. 11
- **Would settle it:** A tight-binding or DFT sweep showing the surface dispersion flatten as the band overlap is tuned.
- **Summary:** The mechanism is shown only as a sketch and starts from protection that does not follow.

### B-07: In-terminated spectra of Fig. 2d

**Claim (verbatim).** "The original spectra for the two surfaces in panels (a) and (d) were both measured using linear horizontal (LH) polarized light with a photon energy of 34 eV" (Fig. 2 caption)

**Internal evidence.** In Fig. 2d and 2e a rectangle spanning k = -0.8 to -0.25 inverse angstrom and E - EF = 0 to -0.32 eV has a lighter background, a different noise texture and straight step edges; bands change intensity at its borders (figures/fig2de_crop.png, and visible in the embedded image of PDF p. 24). Neither the caption nor the text mentions it. It covers the Gamma-M region where the In surface is said to lack the TSFB.

**Literature.** None needed.

**Alternatives.** An inset with separately adjusted contrast, a second scan, or a different polarization or sample region would all produce such a rectangle; the paper does not say which, and this review draws no conclusion on how it arose.

**Standard practice.** Composite or locally re-scaled panels are stated in the caption, with boundaries marked (P-18).

**Strongest reading.** Panels d and e are mainly 34 eV In-termination data; the content and treatment of the rectangle are unknown. The S-only result is still carried by STS (B-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d,e
- **Would settle it:** A caption statement of what the rectangle is, and the unmodified In-termination spectrum over the full range.
- **Summary:** Panel d contains an undisclosed rectangular region with a different background and noise texture from its surroundings.

### B-08: DOS peak and correlations

**Claim (verbatim).** "the extremely narrow TSFB does indeed induce a sharp peak in the DOS near the Fermi level, significantly enhancing the electron-electron correlation effects" (Results, p. 7)

**Internal evidence.** Fig. 4f shows an S-only peak (full width roughly 60 meV). Nothing measures self-energy, mass renormalization, ordering or any correlation signature.

**Literature.** None cited.

**Alternatives.** A DOS peak at -30 to -40 meV, outside kT, need not produce any observable correlation effect.

**Standard practice.** Renormalization against DFT, or an ordered or gapped state.

**Strongest reading.** The S surface has a DOS peak about 30-40 meV below EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** Temperature- or doping-dependent spectra showing renormalization or a gap.
- **Summary:** The DOS peak is shown; no measurement of enhanced correlation is given.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
