# Group B: Symmetry argument and DFT

### B-01: C2⊥T makes the out-of-plane spin odd in momentum

**Check.** For any coplanar magnetic order without SOC, a twofold spin rotation about the normal to the spin plane combined with time reversal restores every moment, reverses k and reverses the out-of-plane spin, so that component is odd in k. The same protection is stated for the NiI2 helix in [8] ("odd-parity non-relativistic spin polarization σ⊥ , protected by U2⊥ T") [C-002], and the general framework is that of [2] [C-009] and of the classification in [24] [C-011]. The argument needs only coplanarity, so it applies to an ideal harmonic cycloid whatever its period.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A standard spin-group argument, stated the same way in the cited NiI2 work.

### B-02: Spin polarization proportional to the cross product of moments

**Check.** Ref. [39] was opened. Its abstract reports a "model derivation of the out-of-plane momentum-space spin polarization being proportional to the direct-space cross product of the coplanar non-collinear spin order" [C-004], which is what Eq. (1) and the sentence state. Note for later claims: mi × mj changes sign when the bond i → j is taken in the opposite direction, so Eq. (1) fixes a spin polarization that is odd in k, not a vector with a net direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work derives the stated proportionality.

### B-03: DFT gives an odd, out-of-plane spin polarization

**Claim (verbatim).** "Our DFT calculations reveal a collinear, out-of-plane spin polarization with a clear p-wave form." (p. 2, Fig. 1c)

**Internal evidence.** Fig. 1c maps ⟨Sz⟩ (z normal to the spin plane) over the plane containing P and q. The map changes sign under k → −k, as the symmetry of B-01 requires, with magnitude up to the ±0.4 of the colour scale. Only the out-of-plane component is shown; collinearity is not displayed but follows for generalized Bloch states of a spiral, whose in-plane spin density averages to zero. The pattern has more structure than a single nodal line: at fixed kP ≈ 0.25 Å⁻¹ the sign changes three times across kq (outer wings and inner lobes of opposite sign), and the polarization is concentrated on narrow features through Γ while most of the zone is near zero. The text says the map is of "the two spin-split top-most valence bands" (p. 2) without saying how two bands give one map, the units of ⟨Sz⟩ are not given, and the methods state no exchange-correlation functional, Hubbard U or atomic positions (p. 11).

**Literature.** The form agrees with the symmetry expectation of [C-009] and [C-004].

**Alternatives.** None for the parity, which symmetry fixes. The magnitudes depend on the unstated functional and U.

**Standard practice.** A DFT result should state functional, U and structure (P-2, P-30). The parity conclusion does not depend on them; the numbers do.

**Strongest reading.** A nonrelativistic spin-spiral calculation for BiFeO3 gives an out-of-plane spin polarization that is odd in k in one valence band, as symmetry requires. That is the claim, apart from "clear p-wave form", which describes a pattern with extra sign changes somewhat generously.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1c shows an odd out-of-plane spin map as symmetry requires; which of the two top bands is mapped, the units, the functional and U are unstated.

### B-04: Reversing the chirality reverses the calculated polarization

**Check.** Fig. 1c (right-handed, q ∥ [1̄10]) and Fig. 1d (left-handed, q ∥ [11̄0]) are sign-reversed copies of each other within what the figure resolves. This is what Eq. (1) and the symmetry require: the two structures are related by inversion of the spiral, which maps k to −k. The calculation is a consistency check and not an independent confirmation, since reversing q in a generalized-Bloch calculation produces the mirrored result by construction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c and 1d are sign-reversed, as required by symmetry.

### B-05: Spin splittings of approximately 100 meV in the two highest valence bands

**Claim (verbatim).** "Figure 1e shows the insulating band structure and the two highest spin-split valence bands, which exhibit large nonrelativistic spin splittings of approximately 100 meV." (p. 3, Fig. 1e)

**Internal evidence.** Fig. 1e shows four bands along −B–Γ–B. Read from the panel at 800 dpi (0.4 eV = 381 px): the two highest bands have maxima at −0.08 ± 0.01 and −0.12 ± 0.01 eV, so they are separated by 0.04 ± 0.015 eV there, and by ≈ 0.015 eV at ±B. The next pair has maxima at −0.40 and −0.46 eV and is separated by up to 0.10 ± 0.02 eV near 0.8 B. The stated value therefore matches the lower pair, not "the two highest" bands, which are split by less than half of it (P-17, P-18). No uncertainty, functional or U is given (P-3, P-30), and "insulating" cannot be checked because the conduction band and gap are not shown.

**Literature.** None cited.

**Alternatives.** A labelling slip (the lower pair meant), or a splitting quoted at a k point outside the plotted path.

**Standard practice.** A quoted splitting should say which bands and which k point, and how it depends on U (P-30).

**Strongest reading.** Without SOC, adjacent valence bands in the calculation are separated by 40 to 100 meV at places along B–Γ–B, the larger value in the third and fourth bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, p. 6, and text p. 3
- **Would settle it:** a plot of the band-to-band energy difference along the path, with the bands and k point of the quoted value named
- **Summary:** In Fig. 1e the two highest bands are about 40 meV apart; about 100 meV appears only between the next two bands.

### B-06: The 100 meV splitting is associated with the cycloidal order

**Claim (verbatim).** "we find a large nonrelativistic spin splitting of approximately 100 meV associated with the cycloidal order" (Abstract, p. 1)

**Internal evidence.** The only evidence is Fig. 1e (B-05). The paper shows no calculation without the cycloid (q = 0, collinear G-type order), so the part of the band separation that the spiral produces is not isolated (P-6, P-30). Where the separations in Fig. 1e are largest the line colour is near grey, that is ⟨Sz⟩ ≈ 0; the saturated odd-parity colour sits on the lower pair near Γ, where the bands are close. The sentence also lists CPGE among the methods behind the value, but no measurement in the paper determines a splitting. "Associated with" is meant causally: the summary speaks of "non-relativistic spin splitting originated from chiral cycloid exchange interactions" (p. 5).

A first-principles size check: a spiral of wave vector q displaces the two spin components by ±q/2 in k, so the odd-in-k energy difference it can produce to first order is about ħv·q. From Fig. 1e the steepest band slope is ≈ 0.35 eV over ≈ 0.18 Å⁻¹ ≈ 2 eV Å (taking |ΓB| ≈ 0.7 Å⁻¹; the zone corners B′ of Fig. 1c lie at ≈ 0.88 Å⁻¹, which would give ≈ 1.5 eV Å), and |q| ≈ 0.010 Å⁻¹ (A-07 block), giving ħvq ≈ 15 to 20 meV at most, and less over most of the path. The shift vanishes where the slope does, at the band maxima. A separation of 40 to 100 meV that survives where ⟨Sz⟩ ≈ 0 is therefore unlikely to be produced by the cycloid; it would have to exist already at q = 0.

**Literature.** Sources the paper cites describe ultrathin BiFeO3, without the cycloid, as having spin-split bands: [10] refers to the "d-wave altermagnetic order" of the ultrathin variant [C-003], and [29] to "symmetry-protected spin-split bands" where lower crystal symmetry and suppression of the cycloid combine [C-010]. Neither speaks of the bulk structure used here; the paper itself says the two Fe sublattices of the collinear motif "break T t symmetry" (p. 2). A q = 0 splitting, even in k, is the ordinary alternative, and only the missing reference calculation can show whether it is present.

**Alternatives.** (1) Even-parity (altermagnetic) splitting or plain band separation of the collinear state, with the spiral adding only the small odd-parity ⟨Sz⟩: not excluded. (2) Dependence on U: untested.

**Standard practice.** Attribution to the spiral needs the q = 0 reference and, ideally, the q dependence (P-30).

**Strongest reading.** The nonrelativistic calculation for the cycloid state gives non-degenerate valence bands 40 to 100 meV apart, carrying an odd-parity out-of-plane spin polarization that is appreciable only on parts of the zone. That narrower statement stands. That the 100 meV is caused by the cycloid, or that it was "found" with the help of CPGE, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, p. 6; Methods p. 11 (no q = 0 calculation); C-003; C-010
- **Would settle it:** the same band plot for collinear order (q = 0) and for two or three values of q, with the in-plane spin components shown
- **Summary:** A calculated band separation exists, but no collinear reference shows it comes from the cycloid, and a spiral of 63 nm period can shift bands by only about 20 meV.

### B-07: SOC changes the bands and polarization only slightly

**Claim (verbatim).** "Upon inclusion of SOC, only minor modifications of both the spin-splitting dispersion and the magnitude of the spin polarization are observed, as shown in Fig. 1f." (p. 3, Fig. 1f)

**Internal evidence.** Comparing Fig. 1e and 1f at 800 dpi: band energies move by ≈ 0.01 to 0.02 eV (for example −0.30/−0.315 eV at ±B without SOC against −0.29/−0.325 eV with it), and a gap of ≈ 0.015 eV opens where the four bands meet near Γ. Relative to the full dispersion (≈ 0.5 eV) this is minor. Relative to the 0.04 eV separation of the two highest bands, and to the ≈ 0.02 eV the spiral itself can contribute (B-06), it is not small. The line colours on the upper pair are visibly more saturated in f than in e, so the plotted ⟨Sz⟩ on those bands changes by an amount comparable to its nonrelativistic value. SOC is treated to first order only (p. 11).

**Literature.** None needed.

**Alternatives.** None; this is a reading of the figure.

**Standard practice.** "Minor" should be quantified, for example as a difference plot (P-18).

**Strongest reading.** SOC leaves the overall dispersion and the odd parity of ⟨Sz⟩ intact and shifts the bands by 10 to 20 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e against Fig. 1f, p. 6
- **Would settle it:** difference plots of band energies and ⟨Sz⟩ with and without SOC on a common colour scale
- **Summary:** SOC shifts are 10 to 20 meV: small against the dispersion, comparable to the splittings at issue, and the spin colouring visibly changes.

### B-08: The p-wave polarization is exchange driven

**Check.** The odd-parity ⟨Sz⟩ of Fig. 1c,d and the coloured bands of Fig. 1e are obtained with SOC switched off, so within the calculation they originate from exchange in the noncollinear structure; that is what the sentence claims. SOC is not negligible for the numbers (B-07), and the cycloid itself exists in BiFeO3 because of the DM interaction, a relativistic effect, which the sentence does not deny.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The odd-parity polarization appears in the calculation without SOC, which is what an exchange origin means.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 and B-02 (C-04, F-01, F-02), B-03 (F-01, F-02)
- Registry changes made in this phase: none
