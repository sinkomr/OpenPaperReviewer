# Group A: samples and electronic structure

### A-01: composition checked by EDX and EPMA

**Claim (verbatim).** "The doping levels were cross-verified with the electron probe microanalysis (EPMA) across different regions of the crystals. The results show a consistent doping level with EDX and homogeneous elemental distributions throughout the samples." (p. 5)

**Internal evidence.** EDX maps for one crystal are shown (Fig. 1e) and look uniform at the micrometre scale. No EPMA number, no per-spot scatter and no uncertainty on x appear in the paper or the SI. The Fig. 3f legend gives x = 0.09 where the text and Fig. 2 give 0.10, which suggests an uncertainty of at least 0.01.

**Literature.** No reference is cited and none is needed.

**Alternatives.** Fe clustering or Fe-rich inclusions below about 1 μm, or below about 0.1 at.%, would not show in EDX maps. That scale matters here because ppm amounts of metallic Fe matter for group C.

**Standard practice.** A table of EPMA spot analyses with standard deviations is the usual evidence (P-3, P-13). For the trends in the paper, x to ±0.05 would do; the gap does not change a conclusion.

**Strongest reading.** Fe is incorporated and is uniform at the resolution of the EDX maps, with nominal contents known to unstated precision.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Fig. 1e; Fig. 3f
- **Would settle it:** A table of EPMA analyses (number of spots, mean, standard deviation) for every crystal used.
- **Summary:** EDX maps are shown, but the EPMA cross-check and the uncertainty on x are not.

### A-02: no impurity phases

**Claim (verbatim).** "These results indicate that the crystal structure of Rh17-xFexS15 is essentially retained upon Fe substitution, with no impurity phases formed." (p. 6; Fig. 1g; Fig. S2)

**Internal evidence.** All reflections in Fig. 1g and Fig. S2 index to the Rh17S15 structure, and the lattice expansion is stated. This supports the first half of the sentence. Patterns are shown for x = 0 and 0.67 only.

**Literature.** Trace iron from handling and dust gives ferromagnetic signals well below what diffraction can detect [C-008].

**Alternatives.** Laboratory powder XRD typically misses phases below about 1 wt%. The room-temperature ferromagnetic signal at stake corresponds to 1 to 70 ppm by mass of metallic Fe (see C-04), so an impurity thousands of times too small for XRD would be enough. Magnetic impurities therefore remain open.

**Standard practice.** Phase purity at the level that matters for magnetism needs a magnetic or microscopic test, not XRD (P-17).

**Strongest reading.** The structure is retained and no second phase is present above the XRD detection limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1g; Fig. S2; p. 6; C-008
- **Would settle it:** A stated XRD detection limit, and element-specific magnetometry or acid-etch tests for ferromagnetic trace phases.
- **Summary:** XRD shows the structure is retained but cannot exclude ppm-level magnetic phases, which are the ones that matter here.

### A-03: flat bands and van Hove singularities

**Check.** The weakly dispersing segments in Fig. 1b line up with the two peaks in the density of states in Fig. 1c at the stated energies. This is a nonmagnetic DFT result and is presented as one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The calculated bands and density of states show the features described.

### A-04: measured γ is three times the band value

**Check.** 113/35.2 = 3.2, as stated. The measured value agrees with earlier work (B-01). An enhancement of 3.2 over DFT, including electron-phonon coupling (1 + λ ≈ 1.6 with the paper's own λ = 0.57), still leaves a factor of about 2, so moderate electronic correlations are a fair reading for pristine Rh17S15.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio is 3.2 and exceeds what the paper's own electron-phonon coupling can account for.

### A-05: strong topological phase with indices (1; 011)

**Claim (verbatim).** "Our calculations reveal that the system is in a strong topological phase characterized by Z2 indices (1; 011), where v0 = 1 indicates nontrivial bulk topology." (p. 5; Fig. 1d; Fig. S1)

**Internal evidence.** Two statements on the same page conflict with the claim. First, the space group is Pm-3m. Its three-fold axis along [111] permutes kx, ky and kz, so the planes kx = π, ky = π and kz = π are equivalent and the weak indices must be equal: (000) or (111). The set (011) cannot occur in a cubic crystal. Second, the paper calls the compound an enforced semimetal whose Fermi-level crossings "cannot be gapped without breaking crystalline symmetries". A Z2 index needs a gap between the occupied and empty bands over the whole zone.

**Literature.** Fu and Kane describe (ν1ν2ν3) as components of a reciprocal lattice vector, which must respect the crystal symmetry, and name a bulk energy gap as a necessary condition [C-005]. Ref. 29 is a catalogue whose entry (enforced semimetal) disagrees with a strong-topological-insulator label at this filling.

**Alternatives.** A gap closing or a band-selection change between the kx and ky, kz calculations, a Wannier model that does not keep cubic symmetry, or a band manifold other than the one at the Fermi level would each give unequal weak indices.

**Standard practice.** Compute the indices from parity eigenvalues at the eight time-reversal-invariant momenta for a named, gapped band manifold (P-18). Pm-3m has inversion, so this is a direct check.

**Strongest reading.** The compound is an enforced semimetal in nonmagnetic DFT and shows surface states on (001). The strong index and the weak indices as given are not valid results for this crystal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 (space group Pm-3m); p. 5 (indices; enforced semimetal); C-005
- **Would settle it:** Parity eigenvalues at the eight invariant momenta, with the band manifold and its gap stated.
- **Summary:** Weak indices (011) are forbidden by cubic symmetry, and a Z2 index is undefined for the enforced semimetal the paper describes.

### A-06: origin of the enhanced γ

**Claim (verbatim).** "characterized by an enhanced Sommerfeld coefficient γ arising from the flat topological band and many-body correlations" (Abstract, p. 2; also pp. 5, 12)

**Internal evidence.** The enhancement itself holds: γ = 113 against a DFT value of 35.2 mJ/mol K² (A-04). DFT already contains the flat bands and their van Hove peaks, so the flat bands are part of the 35.2, and the remaining factor of 3.2 is by definition what the band structure does not explain. The word "topological" rests on A-05, which does not stand, and nothing in the paper links the band topology to γ.

**Literature.** Ref. 45, on the same compound, computes a multiband Fermi surface [C-010]; ref. 19 quotes γ = 105 mJ/mol K² and a factor of 5 over an earlier band calculation [C-001], so the size of the factor depends on the calculation.

**Alternatives.** Electron-phonon coupling accounts for part of the ratio (1 + λ ≈ 1.6 from the paper's own λ). A Fermi level displaced by about 10 to 30 meV by sulphur off-stoichiometry would move it onto a van Hove peak and raise the band value. The nonmagnetic calculation may also differ from the real ground state if local moments exist, as the paper argues. None is discussed.

**Standard practice.** Attribution to a particular band would need ARPES or quantum oscillations giving band-resolved masses, or a DMFT calculation (P-6).

**Strongest reading.** γ of pristine Rh17S15 is about three times the DFT value, which indicates many-body enhancement in a compound that has flat bands near the Fermi level. That the flat band, or its topology, causes the enhancement is a proposal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2; p. 5; Figs. 1b-c; C-005
- **Would settle it:** Band-resolved masses from ARPES or quantum oscillations, compared with DFT band by band.
- **Summary:** The threefold enhancement holds; assigning it to a flat topological band does not follow, since DFT already includes the band and its topology is not established.

### A-07: moment appears for U of 5 eV or more

**Check.** Fig. S18 shows zero moment up to U = 5 eV, about 0.02 μB at 5.5 eV and about 0.12 μB at 6 eV, as the text says. The text cites Fig. S17, which is the XRD figure; that is a labelling slip. The SI text also mentions moments for U < 3 eV with disorder, without showing the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S18 shows the stated onset.

### A-08: DFT+U said to prove correlation-driven moments

**Claim (verbatim).** "This finding strongly supports the notion that the local magnetic moments in Rh17S15 indeed originate from strong e-e correlations." (p. 12)

**Internal evidence.** The calculation gives no moment until U = 5 eV and needs about 6 eV to reach 0.1 μB. That is evidence for correlation-driven moments only if U of about 6 eV is realistic for Rh 4d states in a metallic sulfide, and the paper gives no estimate. The SI says that with disorder moments appear "even for U < 3 eV", without data; that would point to disorder as much as to correlations.

**Literature.** Constrained-RPA values for 4d oxides are lower: 2.86 eV for SrRhO3 [C-009]. Values of U depend on the orbitals chosen, so this is a guide and not a value for Rh17S15. At U of about 3 eV the paper's own curve gives zero moment. The three cited works concern NiO and cuprates, which are 3d oxides.

**Alternatives.** Moments from trace magnetic impurities or defects; a Curie-like susceptibility from the van Hove peaks within 30 meV of the Fermi level, whose thermal smearing gives a temperature-dependent Pauli term. Neither is tested.

**Standard practice.** Quote a calculated U for the compound, or use a method suited to metals such as DFT+DMFT (P-6).

**Strongest reading.** A moment can be produced in DFT+U at U ≥ 5 eV. At U near 3 eV the same calculation gives a nonmagnetic state, so it does not support the mechanism until the larger U is justified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12; Fig. S18; SI text before Fig. S18; C-009
- **Would settle it:** A constrained-RPA U for Rh17S15, with the moment calculated at that value.
- **Summary:** The moment needs U near 6 eV, about twice the calculated value for a rhodium oxide; no justification is given.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04, A-05 (used in groups A, C and E)
- Registry changes made in this phase: none
