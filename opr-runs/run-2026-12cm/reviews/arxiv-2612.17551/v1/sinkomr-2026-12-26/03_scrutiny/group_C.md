## Group C: Spectral-weight suppression

### C-01: Suppression near E_F at intermediate dosing

**Claim (verbatim).** "revealing a suppression of spectral weight near EF over a finite intermediate dosing range before a recovery at higher dosing." (p.3)

**Internal evidence.** Fig. 2c: after Fermi–Dirac division the lowest peak sits below E_F over several doses. The curves are smoothed, stacked and unlabelled in dose. The Methods refer to suppression "observed in the raw spectra" (p.9), but no raw EDCs at k_F are shown. The extracted band of Fig. 2b stays below E_F at every momentum plotted, so it is not clear where k_F is.

**Literature.** Symmetrization and its errors from a wrong k_F or chemical potential, which give spurious narrow features, are documented [C-010].

**Alternatives.** (1) The momentum used is not a Fermi crossing, so a peak below E_F is just the band energy. (2) Disorder and the Coulomb potential of the alkali ions broadening or gapping states at low coverage. (3) Electron–boson coupling or matrix-element changes. (4) Fermi-level or resolution error. None is excluded by a measurement.

**Standard practice.** Show k_F selection from MDCs, raw EDCs, a metallic Fermi-edge reference per dose, and temperature or repeat data (P-13).

**Strongest reading.** At some intermediate doses the near-E_F peak in one device lies below E_F by roughly the resolution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c,d; Methods p.9; C-010
- **Would settle it:** raw EDCs at an MDC-determined k_F for each dose, with a gold or graphite Fermi edge measured alongside.
- **Summary:** A peak below E_F is shown; that it is suppression at a Fermi crossing is not.

### C-02: Dip in R7G, none in Bernal

**Claim (verbatim).** "the symmetrized R7G spectra exhibit a pronounced suppression near EF, whereas no corresponding feature is observed in the nearby Bernal-stacked heptalayer graphene (B7G) region" (p.3)

**Internal evidence.** Fig. 2d: F1-2 to F1-4 show two maxima near ±0.016 eV (±0.004) with a shallow dip, about a tenth of the peak height as read; F1-1 shows none. The B7G curves (B1, B2) have maxima 0.1 to 0.2 eV wide, on which a narrow dip would be a weak test; only two doses are shown. F1 labels are used for device D2 (Fig. 2) and for device D4 (ED Fig. 6).

**Literature.** Symmetrized two-peak shapes need a correct k_F [C-010].

**Alternatives.** As C-01. B7G differs in band structure, linewidth and momentum, so its lack of a dip does not exclude them.

**Standard practice.** A reference with a sharp Fermi edge at matched doses (P-5).

**Strongest reading.** A shallow dip appears in three symmetrized R7G curves and in neither of two Bernal curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Bernal and R7G spectra at every dose with comparable linewidth, unsmoothed, with noise estimates.
- **Summary:** The dip is shallow, and the Bernal curves are too broad and few to be a sharp control.

### C-03: No Fermi-level shift

**Claim (verbatim).** "We find no such shift over the dosing range where the suppression appears in R7G (Fig. 2)." (Methods p.9)

**Internal evidence.** Fig. 2 shows only two broad symmetrized Bernal curves; no Fermi-edge position against dose, and no uncertainty on it.

**Literature.** A chemical-potential error produces spurious features on symmetrization [C-010].

**Alternatives.** A drift of a few meV cannot be seen in curves of this width.

**Standard practice.** Plot the fitted Fermi-edge position against dose with errors (P-5).

**Strongest reading.** No large drift is visible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Methods p.9; C-010
- **Would settle it:** Fermi-edge fits from B7G or a metal for every dose.
- **Summary:** No Fermi-edge data are shown at the meV level the dip requires.

### C-04: Suppression signals correlations

**Claim (verbatim).** "We resolve a W-shaped conduction-band concomitant with suppressed spectral weight near the Fermi level, signaling that electronic correlations are at work." (abstract)

**Internal evidence.** The only argument is that single-particle calculations show no such feature (p.3). The paper's Methods state that it cannot "uniquely identify its microscopic origin" (p.9), and the main text calls correlations "a possible origin". The abstract says the data signal them.

**Literature.** No cited work measures this feature.

**Alternatives.** Alkali-induced disorder, electron–phonon coupling, a momentum away from k_F, and Fermi-level or symmetrization error (C-01) are all absent from the single-particle calculation too, so its failure does not point to correlations. The Bernal region receives the same alkali dose and shows no dip, but its curves are about 0.1 eV or more wide and its bands differ, so this does not exclude disorder acting on the narrow R7G states.

**Standard practice.** Temperature, density and disorder dependence, or a quantitative interaction calculation (P-6, P-8).

**Strongest reading.** A feature of unestablished origin, for which correlations are one hypothesis. The paper says as much on p.3 ("a possible origin") and p.9; the abstract does not. A hypothesis that no measurement favours over the alternatives is not a narrower result, hence Critical.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: abstract; p.3; Methods p.9
- **Would settle it:** dependence of the dip on temperature and on disorder at fixed density, after k_F and E_F are established.
- **Summary:** No measurement separates correlations from disorder, phonons or analysis effects.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
