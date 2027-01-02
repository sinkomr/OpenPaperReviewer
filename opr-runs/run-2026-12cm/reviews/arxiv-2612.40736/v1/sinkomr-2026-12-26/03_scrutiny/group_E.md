# Phase 3: Group E, band parameters and conclusions

### E-01: Hybridization strength from Γ splitting

**Check.** **Internal evidence.** Splittings are measured (Fig. 6a) and agree with EDC peaks in Figs. 4b, 5b to about 0.015 eV.

**Derivation.** Two coupled states with uncoupled offset Δ0 and coupling t split by ΔE = sqrt(Δ0² + (2t)²), so 2t = sqrt(ΔE² - Δ0²) (P-14). Δ0 = 0 for a homobilayer, so ΔE = 2t. For heterobilayers Δ0 is not zero. Taking Δ0 from Fig. 3a (about ±0.2 eV): WSe2/WS2, ΔE 0.63, Δ0 0.44, 2t ≈ 0.45 eV; MoSe2/WS2, 0.55, 0.03, 0.55 eV. At these central values the order of the two reverses; within ±0.2 eV on Δ0 the order is not determined. Within one composition Δ0 is fixed, so trends with angle are not affected by it.

**Sweep of 2t (eV)**

| Δ0 \ ΔE | 0.45 | 0.55 | 0.63 | 0.69 |
|---|---|---|---|---|
| 0 | 0.45 | 0.55 | 0.63 | 0.69 |
| 0.2 | 0.40 | 0.51 | 0.60 | 0.66 |
| 0.4 | 0.21 | 0.38 | 0.49 | 0.56 |

**Strongest reading.** Γ splittings are measured for all bilayers; they equal twice the coupling only for homobilayers. For heterobilayers they are upper bounds. The two-level model neglects other bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 6a
- **Would settle it:** Report 2t using each heterobilayer's monolayer Γ offset on a common energy reference.
- **Summary:** Heterobilayer splittings include the monolayer offset.

### E-02: Linewidths 0.16 to 0.33 eV

**Check.** Fig. 6c spans 0.165 to 0.333 eV. Removing the 45 meV resolution in quadrature changes 0.165 to 0.159 eV, a 4% effect. The widths are Lorentzian fits and include inhomogeneous broadening, which the paper says (p. 7) raises the apparent intrinsic width. No Voigt fit is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5b, 6c
- **Summary:** Range matches Fig. 6c; resolution matters little.

### E-03: Overview for selecting heterostructures

**Check.** **Internal evidence.** Fig. 6 gathers three parameters for 14 bilayers, and Fig. 3 gives monolayer values. These are useful.

**Gaps.** No numerical table; the legend merges the two stacking orders (WS2/WSe2 and WS2/MoSe2 are not named), so the 'stacking' dependence cannot be read off; K-Γ values conflict with the spectra (E-04); the stated data DOI is not registered (E-12); one sample per point with scatter the paper calls uncontrolled (E-11).

**Strongest reading.** A first survey of approximate band parameters, not yet a reference set for choosing a heterostructure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-011
- **Would settle it:** A per-sample table with stacking order, angle, all parameters and errors, and the deposited data.
- **Summary:** A survey exists but cannot yet be used as reference values.

### E-04: Fig. 6b values against the spectra

**Check.** **Internal evidence.** Captions say ticks mark the K and Γ band energies. Tick differences measured at 600 dpi (±0.015 eV) against Fig. 6b:

| Sample | Ticks | Fig. 6b | Difference |
|---|---|---|---|
| WSe2/WSe2 7° | 0.235 | 0.156 | +0.08 |
| WS2/WSe2 0.6° | 0.19 | 0.249 | -0.06 |
| WS2/MoSe2 13° | 0.025 | 0.076 | -0.05 |
| MoSe2/WS2 2° | 0.12 | 0.162 | -0.04 |

Five other panels agree within 0.02 eV. Γ ticks match the EDC peaks to 0.015 eV, so the calibration is sound. Quoted errors are 0.01-0.025 eV. The Γ splittings (Fig. 6a) do reproduce.

**Alternatives.** The ticks could come from one photon energy and Fig. 6 from a three-energy average; then the spread between energies is several times the plotted errors. Either way ticks, points or errors need correction.

**Strongest reading.** ΔE_K-Γ is known to about ±0.08 eV, not ±0.01-0.02.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 5a, 6b
- **Would settle it:** The K and Γ EDC fits for every sample at all three photon energies.
- **Summary:** Four of nine spectra disagree with Fig. 6b.

### E-05: Composition effect on K-Γ offset

**Check.** Fig. 6b: WSe2/WS2 0.25-0.33 eV against MoSe2/WS2 0.08-0.16 eV. The ordering survives the tick values (0.29, 0.19 against 0.025, 0.12). A permutation test on the heterobilayer points by composition gives p ≈ 0.015, treating each sample as one point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 6b
- **Summary:** Groups are separated even with the larger uncertainty.

### E-06: MoSe2/MoS2 splitting rises with angle

**Check.** Two samples, 0.588 at 16.5° and 0.628 eV at 25°. Two points with sample-to-sample scatter up to 0.11 eV elsewhere do not make a trend; the paper itself later says scatter could explain it (p. 7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** More angles with replicates.
- **Summary:** Two points within the known scatter.

### E-07: Reconstruction explains small-angle scatter

**Check.** No structural measurement is made. The pairs compared differ in composition; WSe2/WS2 at 1.1° and 1.5° agree (0.630, 0.632 eV). The hypothesis would be falsified if domain imaging showed no reconstruction in the outlying samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 6a
- **Would settle it:** Piezoresponse or electron-microscopy imaging of the measured samples.
- **Summary:** Offered explanation, untested.

### E-08: No splitting-linewidth correlation

**Check.** Recomputed from Fig. 6a and 6c, Pearson r = 0.07 over 14 points. The statement is correct as an observation. With mixed materials it has little power to exclude trapped impurities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, 6c
- **Summary:** No correlation is visible.

### E-09: Impurity scattering as linewidth source

**Check.** **Internal evidence.** No linewidth against momentum or energy is shown (P-15).

**Literature.** Ref. [31] [C-003] attributes broadening across the Brillouin zone in aligned WS2/WSe2 to minibands, so a roughly constant width does not by itself select impurities.

**Alternatives.** Inhomogeneity within the 4 µm spot (named by the paper, p. 7), strain, unresolved minibands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Would settle it:** Linewidth against momentum for each valley, compared with a monolayer on the same substrate.
- **Summary:** No data shown, and the test does not discriminate.

### E-10: Variability due to PDMS and strain

**Check.** **Internal evidence.** No correlation of any band parameter with Si 2p intensity, and no strain measurement, is shown; the defect images are not shown.

**Alternatives.** Analysis uncertainty (E-04 shows 0.04-0.08 eV disagreements), twist-angle error, position on the sample, potential variations.

**Standard practice.** Replicates and a control fabrication (P-5, P-6).

**Strongest reading.** Nominally similar samples differ; the cause is open, and PDMS and strain are candidates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; Figs. 2c, 6
- **Would settle it:** Band parameters against Si 2p/W 4f ratio, and replicates made without the gel step.
- **Summary:** Cause asserted without a test.

### E-11: Composition controls heterobilayers

**Check.** **Internal evidence.** Fig. 6b: the offset separates by composition (permutation p ≈ 0.015). Fig. 6a: splitting does not clearly (p ≈ 0.1); MoSe2/WSe2 alone spans 0.54-0.65 eV, overlapping the other materials. MoSe2/WS2 offset varies by a factor of two with angle (0.076-0.162 eV). No repeat of the same composition and angle exists, so twist effect and sample variability are not separated.

**Alternatives.** Part of each heterobilayer splitting is the monolayer offset, which differs by composition (E-01), so splitting does not measure the interaction alone.

**Strongest reading.** K-Γ offset depends on composition; no systematic twist dependence is detectable with these samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Replicates at fixed composition and angle.
- **Summary:** Holds for the offset, weakly for the splitting.

### E-12: Data on Zenodo

**Check.** On 2026-12-26 doi.org returned 404 for 10.5281/zenodo.25522498 and the Zenodo API answered that the identifier is not registered [C-011]. It may be reserved and not yet published.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; C-011
- **Would settle it:** Publish the record, with per-sample raw data.
- **Summary:** The data cannot be reached at the stated identifier.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
