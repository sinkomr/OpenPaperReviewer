# Group D: H-LaAlO3 structure

### D-01: Protons introduced by ionic liquid gating

**Claim (verbatim).** "the protons are introduced via ionic liquid gating" (p. 11)

**Internal evidence.** S7a: TOF-SIMS H counts in H-LaAlO3 are about 200 against about 80 in pristine LaAlO3 (log plot), a factor of about 2.4 with a large background. Methods describe gating of NdNiO3/LaAlO3 films (pp. 19-20), elsewhere "crystals" (p. 21). Which layer or crystal was imaged is not said. The estimate ~2.5 H per cell (p. 21) is checked against SrCoO2.5, a different material, and Fig. 4 says ~2.0.

**Literature.** Not checked.

**Alternatives.** Hydrogen mainly in the nickelate, at surfaces or from ionic liquid, water or preparation.

**Standard practice.** Depth profile through the stack, quantified, and specimen provenance (P-11).

**Strongest reading.** The gated sample shows more H signal than the pristine one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 19-21; Fig. S7a
- **Would settle it:** A description of the imaged specimen and a calibrated H depth profile of it.
- **Summary:** Extra H is indicated, but which material was imaged and how much H it holds are unclear.

### D-02: Transition to a polar monoclinic phase

**Claim (verbatim).** "the hydrogenation transforms the nonpolar R3̅c phase to a polar monoclinic one29" (p. 11)

**Internal evidence.** S8b,c show O and La offsets with a common direction in one region. No pristine-region displacement maps, diffraction refinement or symmetry analysis.

**Literature.** Ref. 29 [C-004] is a study of domain walls in Pb(Zr,Ti)O3; it cannot support this statement.

**Alternatives.** Specimen or beam tilt and residual coma shift O relative to cations in HRTEM and would give a uniform apparent polarization.

**Standard practice.** The same maps on pristine LaAlO3 under the same alignment, and a tilt check (P-3).

**Strongest reading.** The hydrogenated region shows apparent polar displacements (about 33 µC cm^-2 by the paper's point-charge estimate; my recomputation from the averaged values in the text gives about 30 and 7 for the two components).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b,c, S8; C-004
- **Would settle it:** Displacement maps of pristine LaAlO3 and diffraction evidence of the symmetry.
- **Summary:** Apparent displacements are shown; the cited reference is unrelated and the phase assignment is not established.

### D-03: DFT confirms the structure

**Claim (verbatim).** "The result is confirmed by our first-principles calculations, which shows that the H, with a content of ~ 2.0 H per unit cell, tends to locate within the Al-O (001) planes" (p. 11)

**Internal evidence.** Fig. 4g shows one relaxed model. No competing configurations, energies or computed displacements are compared. The calculated H-H bond is about 75 pm (p. 22); the model's projected spacings, which could be compared with the measured ones, are not given. Methods (p. 22) state that the polar structure is "well reproduced", without numbers.

**Alternatives.** Other H arrangements, hydroxyls or molecular H2.

**Standard practice.** Formation energies of several configurations and a numerical comparison with measured displacements.

**Strongest reading.** A relaxed model with 2 H per cell can be built.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4g; pp. 21-22
- **Would settle it:** Energies and displacements for competing H sites against the measurement.
- **Summary:** One relaxed model is shown with no quantitative comparison of displacements, H positions or competing configurations.

### D-04: La valence slightly reduced

**Claim (verbatim).** "a redshift of La-M4,5 edges by 0.20 eV and an increase of M5/M4 peak ratio from 0.88 to 0.95, indicating that the La valence state is slightly reduced30 due to proton injection" (p. 11)

**Internal evidence.** Fig. 4h: the shift is about one 0.18 eV channel; the H-LaAlO3 peaks are visibly narrower, so resolution or conditions differed, which also changes a peak-height ratio. No integrated-intensity ratio or repeats.

**Literature.** Ref. 30 not opened.

**Alternatives.** Energy drift, resolution, thickness, background subtraction.

**Standard practice.** Dual EELS or zero-loss alignment, several spectra, integrated ratios (P-2).

**Strongest reading.** The two spectra differ slightly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h; p. 21
- **Would settle it:** Repeated, energy-referenced spectra at matched resolution.
- **Summary:** The differences are within what acquisition conditions can produce.

### D-05: Dimers, trimers and polymers of hydrogen

**Claim (verbatim).** "Of particular interest is the observed aggregation of hydrogen into dimers, trimers and even polymers in the local unit cells" (p. 11)

**Internal evidence.** Fig. 4d circles clusters of up to four maxima a few tens of pm apart inside weak background. The separations (mode 33 pm, minimum 14 pm) are below the two-maxima limit for 39 pm peaks (33 pm) and below the 46 pm information limit. Projected spacings can be shorter than the 75 pm H-H bond of the DFT model, but no projection of that model is compared.

**Literature.** An H-H dimer in another oxide was reported by the paper's ref. 41 (not opened).

**Alternatives.** Speckle from noise and processing; chance projection of H at different depths (which would not be aggregation).

**Standard practice.** P-3, P-8.

**Strongest reading.** Weak intensity maxima cluster in places.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Figs. 4a,d,f, S9c
- **Would settle it:** Clusters reproduced in successive frames at a dose and interval where damage is negligible, and absent from H-free LaAlO3 under the same analysis.
- **Summary:** The clusters are finer than the image can resolve and no null test excludes noise.

### D-06: Minimum spacing 14 pm and modal values

**Claim (verbatim).** "our statistical analysis reveals that the minimum dH-H, dH-H-MP and dFH-H-MP values are14 pm, 32.8 pm and 39.3 pm, respectively" (p. 11)

**Internal evidence.** Histograms Fig. 4f and S9c. Calculation: peaks of FWHM 39.3 pm show two maxima only above 0.849 × 39.3 = 33 pm; 14 pm would need FWHM < 16.5 pm, at the lowest bin of S9c. The inset profile of Fig. 4d shows shallow maxima 14 pm apart, the paper's best reply; no noise level or repeat is given, and four such peaks would each need a width far below the 39 pm mode. 14 pm is the smallest value of a distribution, not a resolution measured on a known separation. Number of images, cells and pairs not stated; no uncertainty.

**Alternatives.** Two-peak fits to noise give arbitrarily small separations.

**Standard practice.** P-2, P-3, P-7, P-8.

**Strongest reading.** The analysis returned fitted positions as close as 14 pm.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4a,f, S9c
- **Would settle it:** A separability test on simulated and experimental pairs of known spacing at the recorded dose.
- **Summary:** The smallest fitted spacing is presented as a resolution, far below the peak width and information limit.

### D-07: Wave plus particle simulation reproduces the image

**Claim (verbatim).** "By combining wave- and particle-based simulations for LaAlO3 and hydrogen, respectively, we reproduce the experimental image of H-LaAlO3" (p. 11)

**Internal evidence.** Methods (pp. 20-21): the in-specimen H-only intensity is normalized by its mean, unity is subtracted, and the result is added to the lens-simulated image; H positions, amount and intensity are tuned to the experiment. The sum is not the image of any structure: it omits the lens for H and interference between H and lattice. Agreement is therefore built in. Fig. 4e also differs visibly from 4d at an O position. Elsewhere the paper's simulations give broad H (Figs. 3a, S9d); S9 does not say which forward model it uses, and S9b looks nearly the same as the combined image of S6f.

**Alternatives.** Any set of bright spots can be matched this way.

**Standard practice.** One forward model for all atoms (P-9).

**Strongest reading.** The heavy sublattice is reproduced by multislice.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 20-21; Figs. 4d,e, S6f
- **Would settle it:** Multislice and lens simulation of the full H-containing cell matching H spots without added layers.
- **Summary:** Hydrogen spots are added by hand to the simulated image, so the match cannot test them.

### D-08: Thickness limits of 25 and 15 nm

**Claim (verbatim).** "the interpretable specimen thickness can be up to ~25 nm. Due to affection of imaging artefacts, this thickness limit decreases to ~ 15 nm in TiHx" (pp. 11-12)

**Internal evidence.** S10 and S11 use the added-layer simulation; no noise, no experiment at known thickness. The ptychography reconstruction used 27 slices of 1.5 nm (40 nm), so at least that data set was from a region modelled as much thicker.

**Alternatives.** Not applicable.

**Standard practice.** Experimental thickness series (P-9).

**Strongest reading.** The hybrid model shows H spots to those depths.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Figs. S10, S11; p. 20
- **Would settle it:** Images of measured-thickness wedges compared with full multislice.
- **Summary:** The limits follow from a simulation that adds H without the lens.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
