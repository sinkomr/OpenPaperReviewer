# Phase 3, group E: Distribution function and temperatures

### E-01: Electron-hole imbalance at 0.6 ps

**Check.** Digitized gain above EF is several times (about 4-8) the loss below, as intensities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4A
- **Summary:** Digitized gain above EF is several times the loss below, as intensities.

### E-02: Balance after 6 ps

**Check.** Net change of counts between -0.35 and 0.6 eV is about 2 percent or less at 6 and 9 ps (gain/loss about 0.9-1.3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4A
- **Summary:** At 6 and 9 ps the net change of counts in the window is about 2 percent or less.

### E-03: Moving kink

**Claim (verbatim).** "This “kink” seems to move to lower E-EF values up to ~6 ps." (Sec. IIIC, p. 13)

**Internal evidence.** Fig. 4B shows a slope change near 0-0.1 eV at early delays. No position is defined or plotted against delay. The text says 'around E-EF' with no value.

**Literature.** None.

**Alternatives.** A sum of occupied-state spectrum and a hot tail changes slope where the two cross, and the crossing moves as the tail cools, with no non-thermal distribution.

**Standard practice.** Define and fit the position (P-13). (P-9, P-19)

**Strongest reading.** The log-scale spectra change slope near EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Would settle it:** Kink position versus delay, compared with a hot Fermi-Dirac model.
- **Summary:** A change of slope near EF is visible; its position and motion are not measured.

### E-04: Kink as non-equilibrium fingerprint

**Claim (verbatim).** "We, therefore, consider it a fingerprint of a non-equilibrium electron distribution between 0 and 6 ps." (Sec. IIIC, p. 13)

**Internal evidence.** Digitized Fig. 4B tails (0.1-0.55 eV) were fitted by (E + 0.35 eV) × f(E,T): rms residual in ln N of 0.04 at 0.6 ps (T about 2000 K), 0.05 at 2 ps (1450 K), 0.09 at 4 ps and 0.13 at 6 ps, against 0.11 at 9.1 ps (0.1-0.3 eV). Near EF, the ratio to the -2 ps spectrum was fitted by a ratio of Fermi functions (T, mu free; -0.2 to 0.3 eV): rms 0.07-0.10 at 0.6-6 ps and 0.09 at 9 ps. These tests ignore resolution.

**Literature.** Crepaldi et al. [C-002] and Wang et al. [C-003] describe the Bi2Se3 surface state by hot Fermi-Dirac functions from their first resolved delays (300 and 250 fs). Hajlaoui et al. [C-004] (Bi2Te3) could not fit 0.1-0.4 ps spectra, fit 2 and 3 ps, and state that recovery takes a few ps.

**Alternatives.** Hot Fermi-Dirac plus cold bulk background; time resolution averaging different temperatures.

**Standard practice.** Fit each delay with density of states × Fermi-Dirac convolved with resolution (P-26). (P-21, P-26)

**Strongest reading.** The spectra differ from the pre-pump ones up to 6 ps; non-thermal character is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B; C-002; C-003; C-004
- **Would settle it:** Global fit of all delays with T(t), mu(t) and one fixed density-of-states/matrix-element factor, with residuals.
- **Summary:** No thermal model is tested by the paper at intermediate delays; simple tests here fit them no worse than 9 ps.

### E-05: Equilibrium description before and after

**Claim (verbatim).** "Figure 4C demonstrates that before time-zero and after ~6 ps 𝑓(𝐸, 𝑡) can be described by a FermiDirac distribution" (Sec. IIIC, p. 13)

**Internal evidence.** In Fig. 4C the data lie below the dashed curve from about 0 to 0.07 eV (about 0.9 against 1.05 at EF) and are noise above about 0.3 eV. Only the -2 and 9 ps curves enter; 6 ps is not tested.

**Literature.** None needed.

**Alternatives.** A ratio cancels any common factor, so it cannot show that each curve is separately Fermi-Dirac.

**Standard practice.** Fit each EDC (P-26). (P-13, P-26)

**Strongest reading.** The -2/9 ps ratio is consistent with two Fermi functions over about 0.07-0.3 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Would settle it:** Separate fits of the -2, 6 and 9 ps spectra.
- **Summary:** The ratio fits from about 0.07 to 0.3 eV only, departs near EF, and a ratio does not test each function.

### E-06: Not Fermi-Dirac in between

**Claim (verbatim).** "implying that for times in-between this is not the case" (Sec. IIIC, p. 13)

**Internal evidence.** Only the -2/9 ps ratio is compared with a model. The inference does not follow logically.

**Literature.** See E-04 [C-002] [C-003].

**Alternatives.** Intermediate delays may be Fermi-Dirac with higher temperature and shifted chemical potential.

**Standard practice.** P-26. (P-21, P-26)

**Strongest reading.** Nothing about intermediate delays follows from Fig. 4C.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13, Fig. 4C
- **Would settle it:** Fermi-Dirac fits at 0.6, 2, 4 and 6 ps.
- **Summary:** Fitting at two delays implies nothing about other delays; no intermediate delay is tested.

### E-07: Temperatures 300 K and 395 K

**Claim (verbatim).** "This results in good agreement for T-2ps = 300 K, i.e. room temperature before arrival of the optical pump, and T9ps = 395 K." (Sec. IIIC, p. 13)

**Internal evidence.** Fig. 4C matches the dashed curve above about 0.07 eV. For E much above kT the ratio depends only on 1/T1 - 1/T2, so 395 K follows from taking T1 = 300 K, which the paper takes from room temperature. The raw tails of Fig. 4B (0.08-0.25 eV) are broader: about 360-410 K at -2 ps and 500-600 K at 9.1 ps, for a flat or linear density of states.

**Literature.** None needed.

**Alternatives.** A matrix element or density of states rising with energy, which cancels in the ratio, could reconcile a 300 K sample with the raw slopes. Heating by the 120 kHz pump or non-Gaussian resolution tails could instead make 300 K too low. The paper says the density of states is not accurately known.

**Standard practice.** Fit each EDC with resolution, density of states and matrix-element factor, and give uncertainties (P-26). (P-9, P-10, P-26)

**Strongest reading.** If the pre-pump distribution is a 300 K Fermi function and nothing else changes, the 9 ps one is near 395 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B; paper: Fig. 4C
- **Would settle it:** Direct fits of the -2 and 9 ps EDCs with a measured resolution function.
- **Summary:** The ratio fixes only an inverse-temperature difference; 395 K is conditional on an input 300 K, and no uncertainty is given.

### E-08: Resolution suffices for the temperature change

**Claim (verbatim).** "our experimental resolution of 10-20 meV (see section II) enables unambiguous access to such small temerature changes" (Sec. IIIC, p. 13)

**Internal evidence.** Section II states no resolution measurement. See E-07 for the pre-pump slope.

**Literature.** None.

**Alternatives.** Extra broadening in the probe or analyzer.

**Standard practice.** P-25. (P-25)

**Strongest reading.** A change in tail slope between -2 and 9 ps is clearly visible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2, 13, Fig. 4B
- **Would settle it:** Fermi-edge resolution measurement.
- **Summary:** The resolution is not measured, and the raw pre-pump tail is broader than a 300 K function with a simple density of states.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-07
- Registry changes made in this phase: none
