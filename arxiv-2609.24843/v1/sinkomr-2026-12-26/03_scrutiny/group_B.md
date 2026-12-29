# Phase 3: group B

### B-01: Fermi surface of the annealed film

**Claim (verbatim).** "After Te annealing, the FS of the stoichiometric 20-UC FeTe film exhibits a hole pocket (labeled B1) and a weakly discernible electron pocket (labeled S1) at Γ̅, together with two nearly overlapping electron pockets at M̄"

**Internal evidence.** Fig. 1i draws circles for B1 (radius ≈0.23 Å⁻¹), S1 and M3/4. M3 and M4 appear as one feature in Figs. 1l and 3; no two-peak analysis is shown. B1 near EF rests on a parabola extrapolated from data ending near k ≈ -0.38 Å⁻¹ (Fig. 2c).

**Literature.** Three hole bands near Γ were reported for Te-annealed FeTe films [C-002].

**Alternatives.** The M feature could be one broad band or two split ones.

**Standard practice.** P-8: maps without MDC fits.

**Strongest reading.** A large electron contour at M̄ and spectral weight at Γ̅ consistent with S1 and a hole band B1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1i,l, 2c, 3
- **Would settle it:** MDC fits resolving two M contours and the B1 kF.
- **Summary:** Two M pockets are not resolved and the B1 contour is extrapolated.

### B-02: Intrinsic low-energy structure established

**Claim (verbatim).** "These results establish the intrinsic low-energy electronic structure of superconducting FeTe and identify the electronic states most relevant to superconductivity."

**Internal evidence.** Counting with the paper's own method and values: two M pockets (kF = 0.272 Å⁻¹) minus one hole pocket (B1, kF ≈ 0.24 Å⁻¹ read from Figs. 1i, 2c) over the BZ area 2.647 Å⁻² gives +0.11 electrons/Fe (+0.08 to +0.13 for kF(B1) = 0.28 to 0.20). Stoichiometric FeTe should give zero. The result depends on there being two M pockets, as the paper states: with only one, the excess would be about +0.02. Cancelling it needs a further hole pocket of kF ≈ 0.30 Å⁻¹. Data are at one He I photon energy (one kz), 30 K, above Tc, with M3/M4 unresolved.

**Literature.** Fe1+xTe was reported nearly compensated [C-008]. Prior Te-annealed film ARPES exists [C-002].

**Alternatives.** Residual interstitial Fe or other electron doping; surface or substrate charge; a missed hole pocket (DFT in Fig. 4b has two hole bands crossing EF, with kz dependence); degeneracy assumption wrong. None is tested.

**Standard practice.** P-17, P-18: no compensation check, no photon-energy dependence, no composition measurement in this paper. No gap measurement links particular states to superconductivity.

**Strongest reading.** The strongest reply from the paper is that the claim concerns the low-energy bands, not a full Fermi-surface volume, and that p. 10 reports calculated hole bands that cross EF; those bands imply that hole states are missing from the map as measured. The paper maps the main bands visible at hν = 21.2 eV and 6 eV for an annealed, superconducting-recipe film. It does not show that the Fermi surface is complete, compensated, or that these states carry the pairing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1i, 2c, 3e; Methods p. 18; C-008
- **Would settle it:** Full Fermi-surface mapping at several photon energies with a Luttinger count, plus a composition measurement.
- **Summary:** The paper's own counting leaves about 0.1 excess electrons per Fe in the "stoichiometric" film.

### B-03: Doping of the as-grown film

**Claim (verbatim).** "an electron doping of 0.24 electrons/Fe, estimated from the measured Fermi pockets using the Luttinger sum rule"

**Internal evidence.** Counting with kF = 0.083 (Γ, Fig. 2d) and 2×0.323 Å⁻¹ (M, Fig. 3e) gives 0.256 e/Fe, not 0.24 (0.24 needs kF(M) ≈ 0.31). The M value is from cycle #1, for which p. 9 says fitting is not reliable.

**Literature.** Luttinger counting is standard; applied here to an antiferromagnetically ordered film (30 K < TN ≈ 58 K) without accounting for folding.

**Alternatives.** Incoherent spectra make kF uncertain; kz dependence.

**Standard practice.** P-4: no uncertainty.

**Strongest reading.** An electron excess of roughly 0.2-0.3 e/Fe, as a model input.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3e; p. 9; Methods p. 18
- **Would settle it:** Stated kF values and uncertainty used for the count, and an independent composition measurement.
- **Summary:** A rough estimate from features the paper calls unfittable.

### B-04: eDMFT reproduces as-grown data

**Claim (verbatim).** "These experimental features are well reproduced by our eDMFT calculations with an electron doping of 0.24 electrons/Fe"

**Internal evidence.** The calculation is paramagnetic at 116 K; the data are at 30 K, below TN ≈ 58 K. Bands are shifted 20 meV. The as-grown spectra (Fig. 1e,g) are very broad, so agreement constrains little.

**Literature.** Fe1.02Te spectra deep in the antiferromagnetic state show a peak-dip-hump line shape that changes with temperature [C-012].

**Alternatives.** A rigid-band or other doping level could match equally well; no comparison is shown.

**Standard practice.** P-7.

**Strongest reading.** Qualitative resemblance of a broad electron-like Γ feature and M weight.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e-h; Methods pp. 17-19; C-012
- **Would settle it:** Comparison with a calculation in the ordered state, or ARPES above TN.
- **Summary:** Qualitative agreement only, between a paramagnetic model and an ordered-state film.

### B-05: eDMFT matches stoichiometric data

**Claim (verbatim).** "Except for S1, which is a surface state discussed below, the remaining features match our eDMFT calculations for stoichiometric FeTe"

**Internal evidence.** Fig. 1k,m are plotted to -0.15 eV beside data plotted to -0.3 eV, so the calculated dispersion is compressed about twofold on the eye; bands are also shifted 17.5 meV. P. 6 says the calculated bands span a narrower energy scale.

**Literature.** Not needed.

**Alternatives.** Band labels could be assigned differently given broad features.

**Standard practice.** P-14.

**Strongest reading.** Band ordering and count agree; energies differ by about a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1j-m; p. 6
- **Would settle it:** Overlay on a common scale with a stated renormalization.
- **Summary:** Agreement holds for band ordering, not energy scale; the paper notes the difference.

### B-06: No orbital-selective Mott phase

**Claim (verbatim).** "The absence of the pocket near X̄ suggests that stoichiometric FeTe does not enter the orbital-selective Mott phase reported in a prior study"

**Internal evidence.** No weight near X̄ is visible in the #8 map (Fig. 1i) at hν = 21.2 eV.

**Literature.** Ref. 39 reports a broad arc near X in paramagnetic FeTe at 80 K with 72 eV photons, attributed to dz² [C-005].

**Alternatives.** Matrix elements, photon energy (kz) and temperature could remove that weight.

**Standard practice.** P-18.

**Strongest reading.** No X̄ weight is seen under these conditions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1i; C-005
- **Would settle it:** Map X̄ under ref. 39 conditions.
- **Summary:** Absence at one photon energy does not test the reported phase.

### B-07: dxy pockets favor inter-pocket scattering

**Claim (verbatim).** "yielding dxy-dominated hole and electron pockets that favor inter-pocket scattering"

**Internal evidence.** Orbital character comes from calculation (Figs. 1k,m, S18); no polarization analysis of the B1 or M3 pockets is shown. No susceptibility or nesting calculation accompanies "favor". Sizes differ (0.24 vs 0.27 Å⁻¹). The paper itself hedges this: p. 12 says coherence "may facilitate" the scattering and p. 13 calls it "a possible inter-pocket scattering channel despite their different sizes and imperfect nesting".

**Literature.** The paper cites refs. 53-57 for this; they were not opened.

**Alternatives.** Scattering strength depends on matrix elements and susceptibility, not orbital label alone.

**Standard practice.** P-11: one theoretical line.

**Strongest reading.** Calculations assign dxy character to a Γ hole and an M electron pocket, which would permit intra-orbital scattering between them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1k,m; p. 13
- **Would settle it:** Orbital-resolved susceptibility from a Fermi surface matched to the data, or polarization-dependent ARPES of B1 and M3.
- **Summary:** The orbital character is calculated and "favor" is not quantified.

## Group B summary

- Verdicts: 0 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
