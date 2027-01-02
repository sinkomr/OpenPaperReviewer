# Group F: Calculation

### F-01: Parameter-free calculation

**Claim (verbatim).** "The calculation is parameter free, relying only on the band structure obtained from the DFT manifold, which was tuned to match our ARPES measurements, and with the Fermi level fixed" (Results, p. 6)

**Internal evidence.** The β calculation has no fitted amplitude. Its E_F follows ARPES, but Fig. 3's curve corresponds to the −230 meV rigid shift of ED Fig. 3 while the text quotes about 200 and 220 meV. τ is fitted when data and calculation are compared (D-02).

**Standard practice.** P-17 not met.

**Strongest reading.** A rigid-band DFT β with no fitted amplitude and an experiment-guided E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods; ED Fig. 3
- **Would settle it:** State functional, mesh, broadening, temperature, SOC and the shift used.
- **Summary:** E_F is taken from experiment with a value that differs between passages; broadening, temperature, mesh and spin treatment are unstated.

### F-02: Theory–data agreement

**Claim (verbatim).** "Without any phenomenological tuning parameters, the theory shows excellent agreement with the spectral position of the observed plateau, its abrupt onset, and its sudden quenching at the long-wavelength Pauli edge." (Results, p. 6)

**Internal evidence.** Read from the embedded Fig. 3 image: at 1800 nm data 1.22 ± 0.17, curve about 1.7 (steep there); at 1900 nm data 1.52 ± 0.11, curve 2.27; at 6000 nm data 0, curve about 0.95. The calculated rise is about 60–120 nm (25–45 meV) to the short-wavelength side of the measured one. The plateau spans agree, with the height set by the τ fit (D-02).

**Alternatives.** Pump bandwidth and thermal smearing could account for much of the onset offset; neither is quoted for data or calculation. At the long edge the curve is still at 40% of its plateau where the data are zero. From the spacing of the ED Fig. 3 curves, a node at 0.24 eV would lower the calculated value at 6000 nm to roughly 0.5, not to zero (estimate).

**Strongest reading.** The calculation reproduces the position of the window to within about 100 nm at onset and between the 5300 and 6000 nm points at cutoff; the edges do not agree in detail.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, ED Fig. 3, Fig. 2c, 2d
- **Would settle it:** Calculation convolved with the pump spectrum at the measured node depth, plus points between 5300 and 6000 nm.
- **Summary:** The window position roughly agrees, but the calculated rise comes earlier than the data and the curve is near 0.95 at 6000 nm where the data are zero.

### F-03: Calculated plateau value

**Claim (verbatim).** "Its plateau value, 𝐶<$= ≃ 2.17, closely tracks the measured 𝐶./0 and both lie modestly above the ideal topological invariant 𝐶 = 2" (Results, p. 6)

**Internal evidence.** The measured value is scaled with a τ chosen to match the calculation, so closeness is not a test.

**Literature.** The ab initio study of Le et al. [C-010] finds a plateau close to 4β0 from 0.1 to 0.5–0.6 eV for RhSi with E_F at the fourfold point; Chang et al. [C-001] find saturation at four times the Weyl value. The supplement of [C-008] reports +2.

**Alternatives.** A spinless band structure summed without the factor of two would give about 2.17 where 4.3 is physical; the paper does not say what was done.

**Standard practice.** P-16.

**Strongest reading.** The calculated spinless-scale plateau is slightly above 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Eq. (M2), Results p. 6; C-010; C-001
- **Would settle it:** State the spin treatment and recompute.
- **Summary:** Independent DFT and theory for RhSi with E_F at the Γ fermion give a plateau near 4β0; agreement of the magnitudes is also built into τ.

### F-04: Γ-localized integrand

**Claim (verbatim).** "Across the entire plateau window, the momentum-resolved integrand of 𝛽(𝜔) is concentrated in a small region of the Brillouin zone surrounding Γ." (Results, p. 6)

Fig. 4d shows one surface around Γ. Its photon energy is not stated, so 'entire window' rests on the band alignment: R-point transitions stay blocked in Fig. 4c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d
- **Summary:** Fig. 4d and the Γ/R energy alignment in Fig. 4c support a Γ-centred integrand.

### F-05: Effect of rigid shift

**Check.** ED Fig. 3 shows this. Its shape agrees with the sign change reported by Ni et al. for undoped RhSi [C-003]. The overall normalization is the subject of E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 3; C-003
- **Summary:** ED Fig. 3 shows the sign change at zero shift and the positive window for shifted E_F.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03, F-05
- Registry changes made in this phase: none
