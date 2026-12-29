# Scrutiny, group C: Lattice-constant tuning

### C-01: small lattices share features

**Claim (verbatim).** "the key electronic features are same as the larger one in Fig. 1(e) as compared in Fig. S4" (p. 8)

**Internal evidence.** At 3.5 nm, Fig. 3e peaks at gN 1.9 (-0.085 V) against 2.4 (-0.10 V) in Fig. 1c, and Csite reaches 20 % (3k) against 32 % (2f). Peak positions agree; amplitudes do not.

**Literature.** None.

**Alternatives.** Flake and boundary differences may account for the amplitudes.

**Standard practice.** P-2.

**Strongest reading.** Flat-band energy agrees between the two 3.5 nm lattices.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4 (not supplied)
- **Would settle it:** Supply Fig. S4.
- **Summary:** The direct comparison is in Fig. S4; main-text values differ (peak gN 1.9 vs 2.4, Csite 20 % vs 32 % at 3.5 nm).

### C-02: flat-band energy shifts with constant

**Claim (verbatim).** "The spectra show the shift in the flat-band energy for different lattice constants, while the key spectral features of the frustrated hopping model are consistently observed in all lattices." (p. 8, Fig. 3d-f)

**Internal evidence.** Peaks near +0.026, -0.085, -0.215 V, each with lower-energy bumps. Check: taking the Cu(111) surface-state onset near -0.44 eV (textbook value, not opened here), (E - onset)·a² = 4.5, 4.3, 4.3 eV nm², nearly constant as for free-electron folding.

**Literature.** None needed.

**Alternatives.** None that would produce this scaling without the CO lattice.

**Standard practice.** Stated at innermost sites only.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d-f
- **Summary:** Peaks move from +0.03 to -0.09 to -0.22 V with similar lineshapes, as confinement scaling predicts.

### C-03: fitted NN hopping

**Claim (verbatim).** "Fitting the spectra with the tight-binding model produces the NN hopping amplitude of 64, 48, and 29 meV" (p. 8)

**Internal evidence.** No fitted curves appear. Checks: Dirac energy E_flat - 3t gives -0.17, -0.23, -0.30 V, near the dips in Fig. 3d-f; 1/a² scaling from 64 meV gives 50 and 32 meV against 48 and 29.

**Literature.** [C-002] shows fitted tight-binding curves with stated overlap and NNN terms.

**Alternatives.** Lifetime broadening and overlap integrals trade against t in a fit.

**Standard practice.** P-3, P-16.

**Strongest reading.** t is roughly 60, 50 and 30 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3d-f
- **Would settle it:** Fitted curves over data with model, broadening and parameter uncertainties.
- **Summary:** Values are consistent with peak-to-dip positions and 1/a² scaling, but no fit, procedure or uncertainty is shown.

### C-04: fitted NNN hopping

**Claim (verbatim).** "(NNN) hopping amplitude of 0, 0, and 2 meV for lattice constants of 3.1, 3.5, and 4.4 nm" (p. 8)

**Internal evidence.** 2 meV is 3 % of the 71 mV FWHM; its determination from a spectrum needs a shown sensitivity.

**Literature.** A dimerized kagome lattice with CO on Cu(111) at about 2.7 nm needed NNN hopping of 18.8 meV with stronger NN hopping of 75 meV [C-002]; the geometry differs, but it makes exactly zero at 3.1 nm a point to justify.

**Alternatives.** Fit degeneracy with broadening or overlap.

**Standard practice.** P-3, P-16.

**Strongest reading.** NNN hopping is not constrained by what is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-002
- **Would settle it:** Fit residuals versus NNN hopping, or a muffin-tin band structure fit per lattice.
- **Summary:** No fit or sensitivity is shown; 2 meV is small against 71 mV linewidth, and zero at smaller spacing is not explained.

### C-05: flat-band FWHMs

**Claim (verbatim).** "The corresponding FWHMs of the flat-band peaks are 100, 93, and 71 mV for these lattice constants." (p. 8)

**Internal evidence.** Half-height widths read with a baseline at the adjacent minimum give about 110, 100 and 80 mV (±15), in the stated order.

**Literature.** None.

**Alternatives.** Baseline choice changes the values by over 10 mV.

**Standard practice.** P-3.

**Strongest reading.** The peak narrows with increasing lattice constant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d-f
- **Would settle it:** State the line-shape fit and uncertainties.
- **Summary:** Widths are roughly readable from the spectra, but baseline, fit and uncertainty are not defined.

### C-06: bandwidth vs hopping

**Claim (verbatim).** "The flat-band bandwidths increase much more slowly than the hopping constant, in contrast to the dispersive-band bandwidths that are expected to scale linearly with the hopping constant." (p. 8)

**Internal evidence.** 100/71 = 1.41; 64/29 = 2.21. The second half is an expectation, not a measurement.

**Literature.** None.

**Alternatives.** STS linewidth here is dominated by broadening of the surface-state quasiparticles by CO scattering and modulation, which also varies with lattice constant; it does not isolate intrinsic flat-band dispersion (NNN is stated as 0 at two spacings, yet widths differ).

**Standard practice.** P-6.

**Strongest reading.** Total peak width grows sublinearly with t.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Separate intrinsic and lifetime widths by modelling, and measure a dispersive-band width.
- **Summary:** FWHM rises 1.4 times while t rises 2.2 times, but the peak width includes lifetime broadening and dispersive widths are not measured.

### C-07: CLS features at all constants

**Claim (verbatim).** "Across all three lattice constants, the characteristic CLS features emerge at the flat-band energy that is absent at dispersive-band energies" (p. 8, Fig. S5)

**Internal evidence.** Fig. 3h,i show clear oval site spots; Fig. 3g shows a connected bright network. Fig. 3j gives Csite about 3 % at 10 mV (lattice/bond 1.06), maximum 4.5 %, against 20 % and 14 % at the other spacings and 16 % off resonance in Fig. 2f. Dispersive-energy maps are only in Fig. S5. The best reply is Fig. 3j itself: Csite rises from about -2 % to 4.5 % at resonance, a rise of 6 points against 8 (3k) and 9 (3l). That establishes a contrast resonance, but not the site-localized pattern the text reads from Fig. 3g.

**Literature.** None.

**Alternatives.** At 3.1 nm the bond position may lack resolution, or overlap may spread weight onto bonds; either way the signature is weak.

**Standard practice.** P-4, P-15.

**Strongest reading.** A Csite resonance exists at all three spacings; clear site-localized maps are shown for 3.5 and 4.4 nm only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g,j; paper: Fig. S5 (not supplied)
- **Would settle it:** Unclipped 3.1 nm maps at flat and dispersive energies against calculated maps.
- **Summary:** A contrast resonance appears at all three spacings; at 3.1 nm it is about 3 % at the mapped energy and Fig. 3g shows no elongated site spots.

### C-08: Csite maximum at flat band

**Claim (verbatim).** "Consistently, the Csite reaches its maximum at the flat-band energies" (p. 8, Fig. 3j-l)

**Internal evidence.** Read from the panels at 350 dpi: dashed line +26 ± 5 mV in Fig. 3d and 3j, Csite maximum +55 ± 10 mV, maps and Fig. 4d-f at 10 mV. The offsets are inside the 100 mV linewidth.

**Literature.** None.

**Alternatives.** Sparse sampling does not explain a 30-45 mV offset at the sampled spacing.

**Standard practice.** P-11.

**Strongest reading.** Csite peaks at the flat-band energy at two of three spacings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d,j
- **Would settle it:** State one flat-band energy per lattice and the rule used to pick it.
- **Summary:** Holds at 3.5 and 4.4 nm; at 3.1 nm the maximum is near +55 mV, against 10 mV for the maps and about +26 mV for the marked line.

### C-09: robustness to hopping

**Claim (verbatim).** "These results show that the CLS-based real-space features remain evident at the flat-band energy upon changes in the lattice constant, reflecting the robustness of the flat-band states against the change of hopping constant." (p. 8; abstract; conclusion)

**Internal evidence.** Peaks persist (C-02). Peak site contrast varies from 4.5 % to 20 % across spacings, although its rise from the off-resonance value (6 to 9 points, Fig. 3j-l) is similar (C-07).

**Literature.** Flat bands in the NN model follow from geometry for any hopping value [C-001], so persistence under uniform scaling of t is expected and is a consistency check more than a stress test.

**Alternatives.** Changing the lattice constant also changes broadening, overlap and the relation between CO size and site size; these are not separated.

**Standard practice.** P-9.

**Strongest reading.** Flat-band peaks persist over t from about 29 to 64 meV, with clear site contrast at the two larger spacings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Contrast versus spacing predicted by a muffin-tin model and compared quantitatively.
- **Summary:** A flat-band peak persists at all three spacings; the real-space signature is weak at 3.1 nm, and an NN kagome flat band exists for any t by construction.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
