# Group D: Photoluminescence and vibronic analysis

### D-01: 2E to 4A2 assignment

**Check.** Kim et al. assign the multi-peak band P at about 1.3 eV to phosphorescence from 2Eg to 4A2g, below about 100-150 K, and the broad band F at 1.13 eV to fluorescence from 4T2g above that [C-001, full text]; Riesner et al. attribute the continuum "predominantly" to 2Eg → 4A2g with a 4T2g contribution [C-007, abstract only]; Gu et al. assign the room-temperature PL peaks (1.32 and 1.43 eV) to spin-allowed quartet transitions [C-003, full text of preprint]. So the assignment holds for the low-temperature spectra; at 300 K the paper's Fig. 5e shows a band at 915 nm (1.35 eV) with a second at 978 nm (1.27 eV), a regime in which Kim et al. find P negligible above 150 K. The paper itself says the spectra are 2E-derived at 300 K, where the source it cites assigns spin-allowed emission.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-003; C-007
- **Summary:** correct below ≈ 150 K; at 300 K the cited sources point to a different emission.

### D-02: Sub-peaks appear on cooling

**Check.** Fig. 5b,c,e and Fig. S11: sub-structure at 900-1000 nm grows on cooling and sharpens below TN; Kim et al. describe the same (P emerges at 100 K, clearer separation at 50 K) [C-001]. The "below 150 K" intensity enhancement agrees with their "P is negligible above 150 K".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the structure grows on cooling, as in [C-001].

### D-03: S from the replica intensity ratio

**Claim (verbatim).** "We calculated S from the relative intensities of the first-order phonon replica and the zero-phonon transition" (p. 10)

**Internal evidence.** (i) The printed relation I_n = I_ZPL e^(-S) S^n/n! carries an extra factor e^(-S) that would make I1/I0 = S e^(-S), not S; the text then uses S = I(0-1)/I(0-0). (ii) At 120 K the Gaussian components have FWHM ≈ 35 nm (≈ 50 meV) and are spaced by 29 meV (≈ 20 nm); decompositions of four overlapping bands of that width are not unique, and no fit uncertainty is reported (the error bars of ≈ ± 0.01-0.02 in Fig. 5f are smaller than any plausible decomposition spread). (iii) At 300 K (Fig. 5e) the two Gaussians are at ≈ 915 and ≈ 978 nm, ≈ 87 meV apart with FWHM ≈ 100 nm (≈ 130-150 meV), so the "0-1/0-0" ratio there (S = 0.24) is the ratio of two broad bands, not of a ZPL and a 29 meV replica. (iv) Kim et al. find that above ≈ 100-150 K the emission is not the P band but the fluorescence F band [C-001]; the step of S between 140 and 170 K (Fig. 5f) coincides with that crossover, and mixing of components of two different transitions would cause a step in this ratio without any change of electron-phonon coupling. (v) The PL methods (excitation, power, spectrometer, detector) are missing from Sec. 2 (P-2). The 40 K spacings I read from Fig. 5b are 33, 35 and 30 meV (± 3), not 29 meV.

**Strongest reading.** A ratio of two fitted Gaussian components of the PL band is tabulated against T; below ≈ 140 K it describes the P band, above ≈ 170 K it is a different quantity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, 5e, 5f; C-001
- **Would settle it:** PL spectra with stated conditions at 5-10 K steps from 100 to 200 K, with ZPL and replica positions and widths held fixed across temperatures, and the P and F bands separated.
- **Summary:** S at ≥ 170 K compares unlike bands, and below that the fits overlap strongly and have no uncertainty.

### D-04: S rises "at T*"

**Claim (verbatim).** "Interestingly, it also showed a sudden rise ... at~T*." (p. 10)

**Internal evidence.** Fig. 5f: S = 0.81 at 140 K, 0.23 at 170 K, no point between; T* is drawn at ≈ 140 K. The step lies between 140 and 170 K, not at 120 K; S at 60-140 K is flat within ≈ ± 0.05, so the rise is between 140 and 170 K, 20-50 K above the Raman T*.

**Strongest reading.** S (as defined) is ≈ 0.8 from 45 to 140 K and ≈ 0.2-0.4 from 170 to 300 K, with the change between 140 and 170 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f
- **Would settle it:** the points between 140 and 170 K.
- **Summary:** the step is real in the plot but sits at 140-170 K, not 120 K.

### D-05: Vibronic progression and electron-phonon coupling (headline)

**Claim (verbatim).** "The setting of vibrionic progression in photoluminescence spectra suggests the strengthening of electron-phonon coupling around T*." (abstract)

**Internal evidence.** The observation is that sub-structure becomes resolved on cooling (D-02), and that a ratio of components, S, is ≈ 0.8 below 140 K and ≈ 0.2-0.4 above 170 K (Fig. 5f). The inference to "strengthening of electron-phonon coupling" needs S to be a Huang-Rhys factor at all temperatures; D-03 shows it is not above ≈ 170 K. The resolution of vibronic sub-peaks also improves simply as thermal broadening falls.

**Literature.** Kim et al. [C-001] state that 4A2g and 2Eg have the same t2g³ configuration and "their equilibrium coordinates are very close" (along the breathing coordinate of their Fig. 2b; they add that if the sub-peaks are a progression, the 2Eg minimum must be displaced along another normal coordinate, which they associate with a mode at 256.6 cm⁻¹), treat the progression as an assumption, and find that P is negligible above 150 K because of thermally activated reverse intersystem crossing (barrier ≈ 10 meV); their 298 to 4 K shift of the 0-0 peak is only 5 meV, which they read as hardly affected by "electron-lattice interaction". Gu et al. and Riesner et al. describe temperature-dependent Fano structure in the same spectral region [C-003, C-007]. Gu et al. report the PL structure appearing below TN.

**Alternatives.** (i) The P/F emission crossover at 100-150 K [C-001]. (ii) Narrowing of sub-peaks with falling temperature. (iii) Fano or magnon/phonon sideband structure [C-003, C-007].

**Standard practice.** A temperature dependence of S needs the same transition tracked through the temperatures, with uncertainties (P-29, P-31).

**Strongest reading.** The PL sub-structure (Fig. 5, S11) becomes resolved below about 150 K, in the temperature range where the PL changes from fluorescence to phosphorescence; a strengthening of electron-phonon coupling is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. S11; C-001
- **Would settle it:** time-resolved or polarisation-resolved PL separating the P and F bands, with replica positions and intensities tracked from 50 to 200 K.
- **Summary:** sub-structure emerges below about 150 K; the coupling-strength reading is confounded by the P/F crossover.

### D-06: B4 mediates the progression

**Claim (verbatim).** "confirming that the octahedral shear vibrational mode (B4 Raman mode) primarily mediates this vibronic progression" (p. 16)

**Internal evidence.** The spacing is read once, at 120 K, as ≈ 29 meV (Fig. 5c); at 40 K I read 33, 35 and 30 meV (± 3) from Fig. 5b. 29 ± 3 meV corresponds to 234 ± 25 cm⁻¹, a range (210-258 cm⁻¹) that contains A4 (215 cm⁻¹, 26.7 meV), B4 (231, 28.6 meV) and B5 (255, 31.6 meV) of Table S1, while A5 (266.5 cm⁻¹, 33.0 meV) matches the 40 K spacing (conversion: 1 meV = 8.066 cm⁻¹, so 29 meV = 233.9 cm⁻¹; recomputed in Phase 7). Kim et al. associate a spacing of ≈ 32 meV with a mode at 256.6 cm⁻¹ (their label B7) [C-001]. B4 is "Cr-S octahedra shearing" and of B symmetry; a Franck-Condon progression from a displaced equilibrium requires a totally symmetric coordinate, and the paper's own ΔQ = √(6m) Δr (p. 15) is the breathing coordinate. So the mode chosen is not the one its formula describes. Reply the authors could make (Phase 7): B4 at 231 cm⁻¹ (28.6 meV) matches the 120 K spacing of 29 meV better than A4 (26.7) or B5 (31.6). Answer: the match holds at one temperature with a spread of ± 3 meV from the overlapping Gaussians, the 40 K spacing (30-35 meV) is nearer B5 and A5, no series of spacings is shown, and the symmetry point stands; "confirming" is not met, and "consistent with B4 among several modes" is what the data allow. The paper gives the B4 wavenumber as 231 (Table 1, Table S1) and 234 cm⁻¹ (p. 15); Fig. 2d shows 233.1-233.5 cm⁻¹.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c, Table S1, p. 15; C-001
- **Would settle it:** the spacing measured at several temperatures with uncertainty, and a calculation of which modes couple to the 2E-4A2 transition.
- **Summary:** a 29 ± 3 meV spacing fits several modes and Kim et al. associate another, so "confirming" is not shown.

### D-07: Distortion changes ΔQ

**Claim (verbatim).** "Around T*, the octahedral modification in CrS6 leads to changes in the effective Cr-S bond length" (p. 15)

**Internal evidence.** The paper gives S = K(ΔQ)²/2ħω and ΔQ = √(6m) Δr and then asserts that Δr changes at T*; no value is given. Calculation: with ħω = 29 meV (ω = 4.4×10¹³ s⁻¹), m = 32 amu (S atom), six ligands, S = 0.8 gives Δr = (2ħS/6mω)^½ ≈ 0.035 Å, and S = 0.23 gives ≈ 0.019 Å. So the paper's claim needs a state-to-state Cr-S displacement of ≈ 0.02-0.035 Å (about 0.8-1.5% of a 2.4 Å bond; the bond length is an assumption) and a change of ≈ 0.016 Å between 170 and 140 K, for a transition that stays within the t2g³ configuration, where Kim et al. state that the equilibrium coordinates are "very close" along the breathing coordinate [C-001]; the same authors infer a displacement along another, non-breathing, coordinate if the sub-peaks are a progression, so the breathing displacement used in the paper's formula is not what [C-001] supports either. A change of the lattice parameters at the 0.1-0.15% level [C-002] (≈ 0.004 Å) is 4-5 times smaller. The estimate scales as (S/mω)^½ and depends on the assumed mass and mode; it does not show the claim false, only that the claim carries a number it does not test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 15, Fig. 5f; C-001; C-002
- **Would settle it:** a calculation of the Cr-S displacement between the 4A2 and 2E states, and the measured Cr-S bond length through 100-200 K.
- **Summary:** no value for Δr is given, and the one that S implies is large for a spin-flip transition.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
