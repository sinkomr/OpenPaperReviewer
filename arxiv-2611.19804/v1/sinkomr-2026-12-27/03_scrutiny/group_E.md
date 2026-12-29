# Group E: Origin of the splitting

### E-03: Rashba-type anisotropy would need an unusual term

**Claim (verbatim).** "For Rashba-type splitting, a C2v symmetric interaction with decoupled kx and ky terms can theoretically lead to a nodal or nearly nodal splitting [28], although this type of term is unusual for a 3-dimensional system like FeSb2 ." (p. 3)

**Internal evidence.** The states are two-dimensional surface states (B-02), so bulk dimensionality does not set their spin-orbit terms. Space group Pnnm, surface normal b: the glide and screw operations that shift by b/2 do not survive at a (010) surface; the mirror normal to c does. With only that mirror (kz → -kz, σx → -σx, σy → -σy) and time reversal, the linear terms allowed are H = A kx σz + kz (B σx + C σy), with A, B, C independent. Then ΔE = 2 sqrt(A² kx² + (B² + C²) kz²): any ratio of splitting along kx to kz is allowed, including a near-node on kx. This is the pattern observed, with no magnetism.

**Literature.** Table I of [C-011] lists independent linear terms for a surface with one mirror, as well as for C2v.

**Alternatives.** Not applicable.

**Standard practice.** P-6: the surface point group should be stated.

**Strongest reading.** Anisotropic spin-orbit splitting with a near-node is generic at this surface.

**Defence.** The authors could reply that p. 3 already allows a Rashba origin and tests it by temperature and doping. The sentence still presents the observed anisotropy as hard to get from spin-orbit coupling, which is what would leave magnetism as the natural reading; the severity stays Major.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a, p. 3; C-011
- **Would settle it:** A slab calculation with spin-orbit coupling, or spin-resolved ARPES.
- **Summary:** At a (010) surface with a single mirror, anisotropic spin-orbit splitting is ordinary.

### E-04: Te result excludes Rashba

**Claim (verbatim).** "This further indicates that the band splitting in the undoped compounds is inconsistent with Rashba-type splitting: Rashba splitting is determined by the crystal surface symmetry and spin-orbit coupling [27], but these parameters are expected to remain approximately the same between FeSb2 and FeSb1.8 Te0.2 ." (p. 4)

**Internal evidence.** D-03 shows the splitting is much reduced. The size of a Rashba splitting also depends on the surface potential gradient and on the orbital make-up and asymmetry of the surface wave function, not only on symmetry and atomic spin-orbit strength. Doping 10 % of the anion sites changes the carrier density (hence band bending) and adds disorder. None of this is measured or calculated.

**Literature.** Ref. [27] was not opened. [C-004] and [C-014] show the doping changes the ground state.

**Alternatives.** Changed surface potential; a different termination; residual splitting below 0.04 Å^-1.

**Standard practice.** P-6.

**Strongest reading.** Te substitution strongly reduces the splitting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4b
- **Would settle it:** Calculated or measured dependence of the splitting on surface band bending, for example by alkali dosing, against temperature or doping.
- **Summary:** Doping changes the surface potential and disorder, so a spin-orbit splitting need not stay the same.

### E-01: magnetic order rather than Rashba

**Claim (verbatim).** "suggesting that the splitting arises from a magnetic order rather than Rashba effects." (Abstract)

**Internal evidence.** Two observations are offered. Temperature: the splitting stops being resolvable while the line broadens (C-02, C-04). Doping: it is much reduced in one Te-doped sample (D-03), which does not exclude spin-orbit coupling (E-04). Symmetry does not require magnetism (E-03). No magnetic probe, spin resolution, ordering temperature or time-reversal test is reported. The size, ΔE of roughly v Δk ≈ 0.53 eV Å × 0.077 Å^-1 ≈ 40 meV [C-003], does not discriminate.

**Literature.** [C-002] reported the same anisotropic splitting without assigning a magnetic origin. [C-003] sees it persist to 1.5 K with no abrupt reconstruction down to the plateau.

**Alternatives.** Spin-orbit splitting at the surface; two distinct surface bands (quantum-well subbands, or states derived from the two Fe sites); neither needs order and neither is excluded.

**Standard practice.** P-10, P-11: a claim of new magnetic order normally shows a magnetic signal (spin-ARPES, dichroism, XMCD, muons or similar).

**Strongest reading.** The splitting's origin is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03, E-04
- **Basis:** paper: Fig. 1a, Fig. 3c, 3d, p. 4
- **Would settle it:** Spin-resolved ARPES: the spin pattern of a time-reversal-symmetric spin-orbit splitting is odd in k, a collinear magnetic exchange splitting is even.
- **Summary:** Neither the temperature nor the doping test separates magnetism from spin-orbit splitting.

### E-02: spectroscopic evidence for surface magnetism

**Claim (verbatim).** "Spectroscopic evidence for unconventional surface magnetism in the Kondo insulator FeSb2" (Title)

**Internal evidence.** The only route to magnetism is E-01. The paper itself says (p. 5) that "the observation of splitting alone does not pin down the magnetic structure"; that caveat concerns which structure, while the title asserts that magnetism is evidenced.

**Literature.** As E-01.

**Alternatives.** As E-01.

**Standard practice.** P-11.

**Strongest reading.** Spectroscopic observation of an anisotropic splitting of surface states, of undetermined origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Figs. 2-4, p. 5
- **Would settle it:** Any direct magnetic or time-reversal-breaking signal from the surface.
- **Summary:** No measurement distinguishes a magnetic from a non-magnetic origin.

### E-05: structural distortion unlikely

**Claim (verbatim).** "The surface distortion scenario is unlikely as the splitting is only about 4.5% of the Brillouin zone along the kz direction." (p. 4)

**Internal evidence.** The estimate addresses folding by a long-period modulation (about 26 cells with Δk = 0.077, B-08). A distortion that keeps the cell (relaxation, a change of termination) or two terraces could give two contours without folding and is not addressed.

**Literature.** None cited.

**Alternatives.** q = 0 relaxation, subbands, terraces.

**Standard practice.** P-6: low-energy electron diffraction would test reconstruction.

**Strongest reading.** Long-period band folding is implausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4-5
- **Would settle it:** LEED or STM of the cleaved surface.
- **Summary:** Excludes long-period folding only.

### E-06: conventional antiferromagnetism ruled out

**Claim (verbatim).** "We can rule out conventional antiferromagnetism as it is not expected to produce band splitting." (p. 5)

**Internal evidence.** Asserted. It holds for bulk bands with a translation or inversion combined with time reversal [C-001]. At a surface inversion is broken and spin-orbit coupling splits bands whether or not there is such order.

**Literature.** [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-15.

**Strongest reading.** Conventional antiferromagnetism alone, without spin-orbit coupling and with the protecting symmetry intact, gives no exchange splitting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Stating the surface symmetry assumed.
- **Summary:** True only where a symmetry that a surface can break survives.

### E-07: ferromagnetism unlikely

**Claim (verbatim).** "A q = 0 magnetic order such as ferromagnetism is also rather unlikely, due to the extremely anisotropic splitting and drastically different dispersions of the split bands beyond a simple rigid energy shift" (p. 5)

**Internal evidence.** The dispersion argument is not established (B-04). Exchange splitting together with surface spin-orbit coupling can be anisotropic, so anisotropy alone does not exclude it.

**Literature.** The form in [C-011] shows how spin-orbit terms are anisotropic at such surfaces.

**Alternatives.** Ferromagnetism with spin-orbit coupling.

**Standard practice.** P-6: XMCD or remanent-field tests.

**Strongest reading.** An isotropic exchange splitting alone would not explain the anisotropy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: p. 5, Fig. 2g
- **Would settle it:** XMCD from the surface.
- **Summary:** Rests partly on an unshown difference in dispersion and neglects spin-orbit coupling.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
