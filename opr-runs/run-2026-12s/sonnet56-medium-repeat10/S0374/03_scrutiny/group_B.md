# Group B: First-principles calculations

### B-01: Metallic bands

**Check.** Fig. 2c shows bands crossing E_F near Γ, consistent with the semimetal reported in ref. 20 [C-002] and with metallic R(T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-002
- **Summary:** Bands visibly cross E_F.

### B-02: Orbital character

**Check.** Fig. 2c colouring shows Se-p weight below E_F and Ta-d weight on conduction bands with Se admixture; Ni is weak near E_F. Spin-orbit coupling is not mentioned, which is a note for Ta 5d states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** The projection shows the stated character.

### B-03: Fermi surface

**Check.** Fig. 2d shows a small closed pocket at Γ and thin sheets further out; small size agrees with ref. 20 [C-002]. 'Anisotropic' is visible; no anisotropy of velocity along b is quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-002
- **Summary:** Small pockets and sheets are shown.

### B-04: Band structure and e-ph anisotropy

**Claim (verbatim).** "the dominance of the Ta-Se chain network in the electronic structure facilitates the enhancement of e-ph coupling along the Ta chains parallel to the b-axis" (Sec. 2.2, p. 5)

**Internal evidence.** Orbital weight and Fermi-surface shape do not give a coupling matrix element or its direction dependence; none is computed. The sentence calls this a plausible origin.

**Literature.** Nesting-free CDWs can arise from momentum-dependent coupling [C-013], which must be calculated to be located.

**Alternatives.** Ta-d weight at E_F is compatible with any coupling anisotropy.

**Standard practice.** A q- and mode-resolved coupling calculation is the usual support.

**Strongest reading.** The Ta-Se states are candidates for coupling to lattice distortions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; C-013
- **Would settle it:** Calculate mode- and q-resolved electron-phonon coupling.
- **Summary:** No coupling quantity was calculated to connect orbital weight to a b-axis enhancement.

### B-05: Instability at the CDW vector

**Claim (verbatim).** "this finite-𝑞 instability occurs close to the experimentally reported CDW modulation vector" (Sec. 2.3, p. 6)

**Internal evidence.** Fig. 3a plots Y2-Γ-M2. The lowest branch is about -70 cm-1 at Γ and at both path ends, and is positive in between (a minimum of about +15 cm-1 roughly a third of the way out from Γ, about +40 cm-1 halfway). Imaginary frequencies are confined to roughly the first sixth of Γ-Y2 from Γ and the last quarter near Y2 (read from a 500 dpi crop, ±0.05 of the path).

**Literature.** In the conventional notation the paper uses for q=(0, 0.483, 0), the Y point is at (0, 2π/b, 0) [C-002]. q=0.483 b* is therefore about halfway from Γ to Y, where Fig. 3a shows no instability. In the usual C-centred monoclinic path convention, Y2 is (-1/2, 1/2, 0) in primitive reciprocal coordinates [C-017], which is (0, 1, 0) in conventional units, so the Γ-Y2 segment runs along b* from 0 to 1 and q_b=0.483 is at 48% of it. The paper does not state its path coordinates; the primitive coordinate 1/2 may have been read as q_b=0.5. M2 in the same convention is (0, 1, 1/2), so the Γ-M2 segment is not along b* alone.

**Alternatives.** The other reading, that the path end is q_b=0.5, would need the supercell and k-path setting, which are not stated. Under that reading the instability is equally strong at Γ and M2 and is not selective for the CDW vector. A 1×2×1 supercell gives exact frequencies only at commensurate points [C-011]; values between are interpolated.

**Standard practice.** A CDW claim from harmonic phonons normally shows the minimum at or near the measured q on a converged mesh (P-18, P-19).

**Strongest reading.** The harmonic calculation finds lattice instabilities of equal depth at Γ and zone-boundary points; none is shown to be at 0.483 b*.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-002; C-017
- **Would settle it:** Plot the dispersion along Γ to (0,1,0) in conventional b* units with a supercell commensurate near q_b≈0.5 (for example 1×4×1), marking q=0.483.
- **Summary:** The figure shows stable modes midway from Γ to Y, where the CDW vector lies.

### B-06: Γ instability

**Claim (verbatim).** "The strong low-energy instability at Γ reaches approximately -70 cm-1, and the symmetry analysis identifies an unstable mode as a Raman-active 𝐵𝑔 phonon" (Sec. 2.3, p. 6)

**Internal evidence.** Fig. 3a and Table S1 (-70.51 cm-1, Bg) agree. No convergence test with q mesh, smearing or cutoff is shown.

**Literature.** Instabilities found by supercell force constants are exact at commensurate points [C-011], so the Γ value does not depend on interpolation.

**Alternatives.** A zone-centre instability would imply a q=0 distortion, which the paper does not report experimentally; it may reflect the functional, smearing, k sampling or missing anharmonic renormalisation.

**Standard practice.** Convergence tests and a relaxation along the unstable mode are usual.

**Strongest reading.** The stated PBE setup gives an imaginary Bg mode at Γ; its physical meaning for Ta2NiSe7 is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Table S1
- **Would settle it:** Follow the unstable Bg eigenvector, compare energies, and test convergence.
- **Summary:** The number is computed, but an unobserved q=0 instability is left unexplained.

### B-07: Ta(2)-Se character of the instability

**Claim (verbatim).** "the instability is strongly associated with vibrations due to the distortions involving the Ta (2)-Se octahedral chains" (Sec. 2.3, p. 6)

**Internal evidence.** Below zero frequency all projected densities are near zero on the plotted scales; Ta2 is slightly above Ta1, and neither Se curve is visibly distinct. The panels use different horizontal scales. No eigenvector of the unstable mode is shown.

**Literature.** No outside source applies.

**Alternatives.** Ta(1) and Se motion could carry comparable weight that the scales hide.

**Standard practice.** The unstable eigenvector or a zoomed, common-scale PDOS would show the assignment.

**Strongest reading.** Ta(2) carries somewhat more weight than Ta(1) in the unstable region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3b-d
- **Would settle it:** Show the unstable-mode eigenvector and its atomic weights.
- **Summary:** The figure shows only a small Ta2 excess and nothing specific to Se.

### B-08: Calculated versus measured modes

**Claim (verbatim).** "All the experimentally observed characteristic Raman modes and their symmetry analysis show good agreement with the phonon calculation" (Sec. 2.4, p. 7)

**Internal evidence.** Most frequencies agree within about 10 cm-1. Symmetries differ for N7 (measured Ag, paired with 86.32 Bg), N9 (Ag, 119.18 Bg) and N17 (Bg, 224.71 Ag). The SI states two exceptions, at ~119 and ~227 cm-1, not three. Several calculated modes have no observed partner.

**Literature.** Ref. 28 studied these modes [C-006].

**Alternatives.** Nearest-frequency pairing with 20 Ag and 10 Bg candidates can look good by chance for dense spectra.

**Standard practice.** Acceptable for assignment if exceptions are listed.

**Strongest reading.** Frequencies broadly agree; symmetries agree for most modes, with at least three exceptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Re-pair N7 or list it as a third exception.
- **Summary:** Table S1 has a symmetry mismatch the text does not list.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-07
- Registry changes made in this phase: none
