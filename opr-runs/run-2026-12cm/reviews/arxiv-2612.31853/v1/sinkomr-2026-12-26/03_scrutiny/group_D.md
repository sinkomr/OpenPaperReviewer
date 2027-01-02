# Scrutiny, group D: Vacancy

### D-01: surviving CLSs

**Check.** Removing an inner site of the 30-site flake leaves 6 flat states (numerical diagonalization), spanned by the combinations with zero vacancy amplitude, including the sum of the two hexagons sharing that site.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 10; C-001
- **Summary:** Correct in the NN model; the calculation here finds six flat states survive, including the merged two-hexagon loop.

### D-02: modulation confined to NNs

**Claim (verbatim).** "the modulation induced by the vacancy is confined to the nearest bonding and lattice sites, confirming the highly localized nature of CLS" (p. 10, Fig. 4c)

**Internal evidence.** Exact projector calculation, vacancy at an inner site: nearest neighbours change by -24 to -27 %, six of the ten sites at 1.73 and 2 NN distances by -18 to -32 %. The exact LDOS rises nowhere, so the gain at vacancy-neighbour bonds (p. 10, red in Fig. 4c) is also absent. The recipe with one common constant changes no remaining site (up to one overall factor) and reproduces Fig. 4c; normalized per combination it changes sites by -0.7 to +6 %.

**Literature.** Bergman et al. note that flat-band states include larger loops built from contiguous plaquettes [C-001]; removing a site removes one independent state, whose weight was spread over several sites.

**Alternatives.** Finite size does not explain it: on 19 to 91 hexagons, sites at 1.73 NN still lose 13-15 % and two at 2 NN lose 10-14 %. NNN terms and broadening were not calculated.

**Standard practice.** P-17.

**Strongest reading.** The vacancy removes all weight at the vacancy and redistributes flat-band weight over the neighbouring hexagons and beyond nearest neighbours.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; paper: Eqs. 2-3; C-001
- **Would settle it:** Recompute Fig. 4b,c with the orthonormal flat-band states.
- **Summary:** In the exact flat-band LDOS of the same NN model, six sites beyond nearest neighbours lose 18-32 % of their weight; confinement comes from the summation recipe.

### D-03: CO makes vacancy

**Check.** Figs. 4e,h show the target-site maximum removed (a small central dot remains at 4.4 nm). Blocking a site with CO to remove it was used before [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,h
- **Summary:** The maps show strong suppression at the blocked site; the spectra supporting it are in Fig. S9.

### D-04: difference maps construction

**Claim (verbatim).** "Difference maps of g N (𝒓, 𝑉𝐵 ) obtained by subtracting Fig. 3(g) and Fig. 3(i) from (e) and (h), respectively." (Fig. 4 caption, p. 9)

**Internal evidence.** Colour bars: 3g,i 0.7-1.3; 4e,h 0.9-1.5. Mean grey (0-255) in the lower, defect-free half after registration: 3i 155.7, 4h 154.2; 3g 108.9, 4e 107.4. With these bars the two maps differ by about +0.19 in gN there (0.2 - 1.5/255×0.6), about five times the ±0.04 full scale, which should render solid red. Panels 4f,i are white there.

**Literature.** None.

**Alternatives.** A mislabelled bar on 4e,h is the simplest explanation: read on the 0.7-1.3 scale, the registered difference in the defect-free half averages -0.004 (4.4 nm) and 0.000 (3.1 nm), as 4f,i show. An undisclosed offset would also explain it.

**Standard practice.** P-7, P-8, P-11.

**Strongest reading.** One pair of colour bars is wrong, or the maps were offset before subtraction. A uniform offset would not change the pattern in 4f,i.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g,i; paper: Fig. 4e,f,h,i
- **Would settle it:** Correct colour bars or state the offset and alignment used, and release the unsubtracted map arrays.
- **Summary:** Unperturbed areas of 4e,h and 3g,i have the same grey level on colour scales offset by 0.2, yet the difference maps are near zero there within ±0.04.

### D-05: difference maps show compact localization

**Claim (verbatim).** "Both difference maps exhibit the spatial modulation consistent with the CLS-based prediction [Fig. 4(f) and 4(i)], demonstrating the compactly localized nature of electronic states in molecular kagome lattices." (p. 10; conclusion)

**Internal evidence.** Both maps show a strong loss at the added CO and lobes on either side, decaying with distance. Comparison with Fig. 4c is visual. The lobes reach the neighbouring lattice sites, where Fig. 4c has almost no change and the exact calculation has a large loss (D-02). The colour scales of the construction do not agree (D-04, minor). The authors' best reply is that 4f,i repeat Fig. 4c: central loss, two side losses, gains between. The exact NN flat band has no gains, but measured maps also contain other states within the linewidth and scattering from the added CO, so the gains do not select the recipe.

**Literature.** CO blocking of sites is established [C-002].

**Alternatives.** Any added CO is a local scatterer and changes the nearby LDOS at every energy, flat band or not. No difference map at a dispersive energy is shown.

**Standard practice.** P-4 not met; P-6 not met.

**Strongest reading.** Adding a CO at a kagome site changes the conductance most strongly at and near that site.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,f,i; C-001; C-002
- **Would settle it:** The same difference maps at dispersive energies, and quantitative comparison with calculated finite-lattice difference maps.
- **Summary:** A local vacancy-induced modulation is seen; the prediction it is matched to is not the model LDOS, and no control separates it from ordinary local scattering.

### D-06: trace from NNN hopping

**Claim (verbatim).** "Such trace comes from the finite NNN hopping, providing a clear visualization of vacancy-induced perturbations in the formation of flat bands in molecular kagome lattices." (p. 10, Fig. 4i)

**Internal evidence.** No vacancy calculation with NNN hopping is shown. The exact NN flat band predicts changes beyond nearest neighbours (D-02). Fig. 4i also has large-area faint structure at the level of its noise. The authors could reply that the trace is clearer at 4.4 nm, where NNN is 2 meV, than at 3.1 nm, where it is 0; those values are not shown to be constrained (C-04), and the two maps also differ in scan quality and energy.

**Literature.** None.

**Alternatives.** NN flat-band redistribution; ordinary scattering by the added CO; scan-to-scan normalization differences; noise. None excluded.

**Standard practice.** P-6, P-13: no noise floor.

**Strongest reading.** Fig. 4i shows weak structure beyond the nearest neighbours.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4i; paper: p. 8; C-001
- **Would settle it:** Calculated difference maps with and without NNN hopping, and a repeat pristine-minus-pristine map as noise floor.
- **Summary:** The NN-only flat band already changes sites beyond nearest neighbours, and NNN hopping was not calculated for the vacancy; the attribution is not shown.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
