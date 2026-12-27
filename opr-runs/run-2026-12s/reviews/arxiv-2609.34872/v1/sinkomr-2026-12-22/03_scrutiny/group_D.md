# Phase 3: Group D: Excited states and thermal escape in sample C

### D-01: RT shift of 5 K spectra

**Check.** InP emits near 1.42 eV at 5 K (Fig 2) and its PR feature at room temperature is near 1.34 eV (Fig 6), about 75-80 meV apart, not 50. Barrier and dot shifts differ from that again. Comparisons between shifted PLE and RT PR therefore carry a few tens of meV of uncertainty, comparable with the spacing of the features being matched.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 2-8
- **Would settle it:** Measure PL and PLE at 300 K, or give a measured shift for each material.
- **Summary:** One rigid shift does not fit all features in the paper's own spectra.

### D-02: Absorption between dots and barrier

**Check.** Fig 8

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The PLE of C rises well below the barrier emission and has two shallow maxima near 1.10 and 1.12 eV.

### D-03: Three fitted PR energies

**Claim (verbatim).** "From this analysis we obtain three optical transition energy values: 0.94 eV, 1.06 eV and 1.12 eV." (p8, Fig 9, Eq. 1)

**Internal evidence.** Fig 9 shows a fit that follows the data. No D, Γ, Θ, uncertainties or fit range are given. In this review the data and fit curves were digitized from Fig 9 and refitted with Eq. 1 (Topic 1 of 05_methods.md). Fitting the printed fit curve recovers 0.937, 1.055, 1.116 eV, which validates the procedure. Fitting the data with the same model and n = 3 gives 0.954, 1.093, 1.096 eV with a residual no larger than that of the published curve.

**Literature.** The source cited for n = 3 was not reachable [C-005]. Excited states about 150 meV above the ground state have been reported by PR in InAs/InGaAlAs/InP dashes [C-001], so a large spacing is not implausible in itself.

**Alternatives.** Changing the fit window moves the second energy from about 1.01 to 1.09 eV; n = 2 gives 0.97, 1.09, 1.12 eV; a fourth oscillator changes all energies. Components 2 and 3 are broad, overlapping and largely cancel.

**Standard practice.** No parameter uncertainties or stability test (P-2, P-10).

**Strongest reading.** The structure in the PR spectrum can be described by three oscillators with a lowest one near 0.94-0.95 eV; more than one transition lies above it, at energies not determined to better than several tens of meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig 9, Eq. 1
- **Would settle it:** Publish data and fit parameters with uncertainties and correlations; repeat PR with better signal-to-noise, or at low temperature.
- **Summary:** A refit of the plotted data shows the upper two energies are not fixed by the spectrum.

### D-04: Lowest transition as ground state

**Check.** Fig 8, Fig 9

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 0.94 eV agrees with the shifted PL peak (0.938 eV); refits mostly give 0.94-0.97 eV, though the PR feature is weak and the PL shift is assumed.

### D-05: PLE agreement with fit

**Claim (verbatim).** "they agree well with the PLE maxima shown in Fig. 8." (p8)

**Internal evidence.** The PLE trace of Fig 8 was read from the figure pixels. It rises monotonically through 1.06 eV (at most a slight shoulder near 1.07 eV) and has maxima near 1.097 and 1.123 eV (±0.005), separated by a dip of about 2.5 %. So the 1.12 eV transition has a counterpart and the 1.06 eV one has none.

**Literature.** None needed.

**Alternatives.** The maxima could be wetting-layer or barrier-tail absorption, or an uncorrected excitation-power dependence of the OPO; the paper does not state that the PLE is normalised. The assumed 50 meV shift also moves the whole PLE scale (D-01).

**Standard practice.** PLE normalisation not stated (P-13).

A shift error (D-01) could bring the 1.097 eV maximum to 1.06 eV, but the two maxima are 26 meV apart and the two fitted energies 60 meV, so no single shift matches both to better than about 17 meV.

**Strongest reading.** One fitted energy (1.12 eV) coincides with a PLE maximum within the shift uncertainty.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig 8
- **Would settle it:** Show the PLE on an expanded scale, normalised, with the fitted energies marked, or measure PLE at 5 K against low-temperature PR.
- **Summary:** Fig 8 has no PLE maximum at 1.06 eV; its two maxima are near 1.10 and 1.12 eV.

### D-06: Excited-state separation

**Claim (verbatim).** "Absorption spectroscopy on the finalized structure confirms substantial energy separation between the quantum dot ground and excited states" (Abstract; p8 (120 meV and 60 meV); Conclusion)

**Internal evidence.** PR and PLE show absorption between the dot emission and the barrier. The 120 meV spacing rests on the 1.06 eV fit energy, which is not stable (D-03) and has no PLE counterpart (D-05). The body says the PR data suggest "at least one QD excited state", weaker than "confirms" in the abstract. At 10 mW the 5 K PL of C (Fig 4) shows one broadened band and no resolved peak 120 meV above it.

**Literature.** PR on InAs/InGaAlAs/InP dashes found excited states about 150 meV above the ground state [C-001], and modulation spectroscopy also sees wetting-layer transitions in this materials family [C-002].

**Alternatives.** Wetting-layer states, a second dot-size family, and barrier-tail states can give features in this range. The paper itself invoked wetting-layer states for sample A. Nothing excludes them for C.

**Standard practice.** No morphology, calculation or wetting-layer identification (P-5, P-11).

**Strongest reading.** Sample C has absorption features between the ground-state emission and the barrier that may include dot excited states; their spacing from the ground state is tentative.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 8, 9; C-001; C-002
- **Would settle it:** Low-temperature PLE or single-dot spectroscopy resolving the p-like resonance, or excited-state emission at high pumping, with a wetting-layer reference and an eight-band k·p estimate from measured dot sizes.
- **Summary:** Absorption above the ground state is seen, but its assignment and the 120 meV value are not established.

### D-07: Escape suppressed

**Claim (verbatim).** "effectively suppressing thermal carrier escape even at elevated temperatures." (Abstract; p8; Conclusion)

**Internal evidence.** The only support is that the fitted optical spacings, 120 and 60 meV, correspond to 1400 and 700 K. All emission data are at 5 K; PR is at room temperature only. No intensity, lifetime or threshold is measured against temperature.

**Literature.** In related InAs/InAlGaAs/InP dots, hole escape to the barrier was determined to be a primary PL quenching mechanism [C-003]. An optical transition spacing is the sum of electron and hole contributions, so it does not give the single-particle spacing that limits escape; hole spacings are normally the smaller part.

**Alternatives.** Escape can proceed through hole states, the wetting layer or directly to the barrier with thermally activated prefactors much larger than one. A spacing of 4.6 kT at 300 K (Boltzmann factor about 0.01 before degeneracy) does not by itself fix the loss rate.

**Standard practice.** Temperature-dependent PL with an Arrhenius analysis is the usual test (P-12).

**Strongest reading.** If the spacing were confirmed it would exceed kT at room temperature, which would be favourable. Suppression of escape has not been shown. The Conclusion words it more cautiously ("should allow to minimize carrier losses", p9), but the Abstract states it as a result, and even the cautious form depends on a spacing that is tentative (D-06).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p2-3 (no temperature-dependent measurement of emission intensity or lifetime); p8; C-003
- **Would settle it:** Temperature-dependent PL and time-resolved PL of sample C from 5 K to above 350 K with activation energies; laser threshold against temperature.
- **Summary:** No temperature-dependent emission, lifetime or device measurement was made.

### D-08: Temperature equivalents

**Check.** arithmetic

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 120 meV/k_B = 1393 K and 60 meV/k_B = 696 K; the arithmetic is right whatever the status of the spacings.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05, D-06, D-07
- Registry changes made in this phase: none
