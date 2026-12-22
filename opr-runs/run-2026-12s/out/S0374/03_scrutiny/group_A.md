# Phase 3: Group A, structure, electronic structure and premises

### A-01: transition at 61 K

**Claim (verbatim).** "Heat-capacity and electrical transport measurements identify an incommensurate CDW transition at ~ 61 K." (Abstract p1; Sec. 2.2, Fig. 2a,b)

**Internal evidence.** Fig. 2a shows a Cp peak at about 61 K and Fig. 2b a resistance upturn with a dR/dT dip at 61–63 K. Cp is given in µJ/K with no sample mass, which does not affect the temperature.

**Literature.** Fleming et al. report an incommensurate modulation by x-ray and electron diffraction [C-006]; Watson et al. measure Tc = 59.5 K and quote up to 63 K in the literature [C-005]. The transition temperature is sample dependent, which the paper states.

**Alternatives.** A transport anomaly alone could have other causes; the coincident thermodynamic anomaly makes a phase transition the ordinary reading.

**Standard practice.** Two independent probes (P-5). Neither determines the wave vector; incommensurability is imported, and correctly.

**Strongest reading.** As written, read with the cited diffraction work.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; C-005; C-006
- **Summary:** Cp peak, R upturn and dR/dT dip agree at 61 ± 1 K; incommensurability rests on the cited diffraction work.

### A-02: structure and phase

**Check.** The Rietveld fit (χ² ≈ 1.44) indexes the observed reflections; no uncertainties are given on the cell parameters, which no conclusion needs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1a
- **Summary:** Refinement shows a consistent C2/m pattern.

### A-03: band structure

**Check.** Fig. 2c shows this. Watson et al. also find occupied states of mainly Se 4p (with some Ni 3d) and Ta2-derived conduction bands, and note that GGA overestimates the band overlap [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-005
- **Summary:** Consistent with an independent calculation and ARPES study.

### A-04: Fermi surface topology

**Claim (verbatim).** "The Fermi surface occupies a small fraction of the Brillouin zone and exhibits a pronounced anisotropic topology, which reflects the quasi-1D and metallic electronic character" (Sec. 2.2, Fig. 2d)

**Internal evidence.** Fig. 2d shows a closed pocket around Γ, extended in all three directions, together with thin sheets. No nesting function is computed.

**Literature.** Watson et al. report that PBE-type GGA substantially overestimates the hole–electron overlap relative to ARPES, so the size and shape of the surface are uncertain [C-005].

**Alternatives.** Spin–orbit coupling and functional choice can change the pockets; neither is addressed.

**Standard practice.** Comparison with ARPES or an improved functional, and a statement on spin–orbit coupling.

**Strongest reading.** PBE gives a metal with a small, anisotropic Fermi surface having both three-dimensional and open parts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-005
- **Would settle it:** Recompute with spin–orbit coupling and a functional matched to ARPES.
- **Summary:** Small anisotropic surface is shown; quasi-1D character is mixed and PBE overlap is overstated.

### A-05: chains favour e-ph along b

**Claim (verbatim).** "the dominance of the Ta-Se chain network in the electronic structure facilitates the enhancement of e-ph coupling along the Ta chains parallel to the b-axis" (Sec. 2.2)

**Internal evidence.** Only band energies, orbital weights and a Fermi surface are shown. No electron–phonon matrix element, linewidth or coupling constant was computed (SI Sec. I.G).

**Literature.** No source is cited.

**Alternatives.** Ta–Se states at E_F with weak or isotropic coupling would give the same band plot.

**Standard practice.** A DFPT electron–phonon calculation resolved by mode and wave vector (P-12).

**Strongest reading.** The states at E_F are largely Ta–Se chain states, so coupling to Ta–Se vibrations is a reasonable hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Sec. I.G
- **Would settle it:** Mode- and q-resolved electron–phonon matrix elements.
- **Summary:** Band character does not give an e-ph coupling strength or its direction.

### A-06: strong-coupling ratios

**Claim (verbatim).** "the 2𝛥𝐶𝐷𝑊 (0) ratio ~16 > 3.52 ( 𝛥𝐶𝐷𝑊 ~ 41meV[23] and TCDW ~ 61 K) exceeding the BCS limit" (Introduction p2)

**Internal evidence.** 2 × 41 meV / (0.08617 meV/K × 61 K) = 15.6. The companion ratio is written Δ/ħθD, which is not dimensionless; Δ/k_Bθ_D = 41/18.1 = 2.3 is what was evidently computed.

**Literature.** The STM abstract reports "a large energy gap of 41.0 ± 3.0 meV" below an onset of 52.5 K and does not say whether this is Δ or 2Δ [C-004]. If it is 2Δ, the ratio is 7.8 at 61 K (9.1 at 52.5 K). ARPES resolved no CDW gap [C-005], which the paper does not mention.

**Alternatives.** The STM feature could be a gap of different origin or the full 2Δ.

**Standard practice.** State the gap definition and use the transition temperature of the same sample.

**Strongest reading.** If the STM feature is a CDW gap, the ratio is well above the weak-coupling value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004; C-005
- **Would settle it:** The definition of the gap in ref. [23] and a gap measurement on these crystals.
- **Summary:** Ratio exceeds 3.52 either way, but the value 16 depends on reading 41 meV as Δ.

### A-07: FSN insufficient

**Claim (verbatim).** "Taken together, these assessments and available experimental evidence indicate that FSN is insufficient to solely drive CDW in this system." (Introduction p2)

**Internal evidence.** No new evidence; the sentence rests on citations.

**Literature.** Watson et al. find no plausible nesting at q and a possible nesting at 2q [C-005]. Ref. [27], to which the sentence is attributed, states that its calculated Fermi surfaces indicate "the dominant role of FSN in the CDW mechanism" [C-007]: the opposite conclusion. The same reference is cited for the strong-coupling limit; its abstract says nothing on that.

**Alternatives.** Nesting at 2q or nesting on calculated surfaces remains a published alternative.

**Standard practice.** Cite the opposing result as opposing and address it.

**Strongest reading.** ARPES shows no nesting at the primary wave vector; whether nesting matters is disputed in the literature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-007; C-005
- **Would settle it:** Correct the attribution and discuss the nesting result of ref. [27].
- **Summary:** ARPES supports no nesting at q, but the cited ref. [27] concludes that nesting dominates.

### A-08: anisotropy route unexplored

**Claim (verbatim).** "intrinsic anisotropy may provide an alternative and largely unexplored route to directionally tune the quantum interactions" (Introduction p3)

**Internal evidence.** Asserted.

**Literature.** Zhao et al. (ref. [28]) already report temperature-, wavelength- and polarization-dependent Raman spectra of Ta2NiSe7 flakes and conclude on anisotropic electron–phonon interactions [C-008]. It studies flakes and does not address the CDW coupling constants.

**Alternatives.** Not applicable.

**Standard practice.** State what the new work adds over ref. [28].

**Strongest reading.** Directional tuning is little explored; anisotropic Raman response of this compound has been studied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** A comparison with ref. [28].
- **Summary:** Anisotropic electron-phonon Raman work on this compound already exists and is cited only for orientation.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04
- Registry changes made in this phase: none
