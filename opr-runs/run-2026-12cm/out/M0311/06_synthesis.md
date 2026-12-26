# Review of "Imaging uphill intervalley exciton scattering in monolayer MoSe2"

| | |
|---|---|
| Paper | arXiv:2612.05920, v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time-resolved, momentum-resolved photoemission on one monolayer MoSe2 flake: a Q-valley signal appears after pumping the K-valley exciton, weakens on cooling, and sits 50 ± 20 meV higher than the K signal, while the K decay depends on pump fluence at 90 K but not at 300 K. These observations largely stand. The mechanism drawn from them is weaker. The most important reason is that the pump stays at 1.60 eV while, by the exciton temperature dependence in a source the paper itself cites, the exciton moves from about 1.58 eV at 300 K to 1.65 eV at 90 K, so temperature and pump detuning change together. Second, the 90 K fluence dependence is too steep to follow simple exciton-exciton annihilation, and its link to missing intervalley scattering is not tested. Separately, the stated laser power and spot size give a peak fluence twice the quoted value.

**In plain language.** Light creates bound electron-hole pairs in a one-atom-thick crystal, and the experiment watches some of them move to a state with slightly more energy. That movement is seen and becomes much weaker when the sample is cold. The experiment does not yet show that cold alone is the reason, because cooling also shifts the colour of light the material absorbs while the laser colour was kept the same.

## 2. What the paper establishes

- Momentum-separated signals at K and Q at the exciton energy, with different time dependence (B-01), with well-documented sample preparation and time response (A-01, A-03).
- Under a fixed 1.6 eV pump at 95 µJ/cm², the Q/K peak ratio falls from about 45 % to 15 % between 300 and 90 K (B-02).
- The Q photoemission peak lies above the K peak at 300 K and 225 µJ/cm², with the same sign at all 18 delays analysed (D-01, D-02). The two statistical error estimates agree.
- K traces are fluence-independent at 300 K and become faster with fluence at 90 K (C-01, C-03, C-05, C-06). Q decay at 300 K shows no fluence dependence (B-05).
- The paper states that fitted decay times are not assigned to single processes and that the Q/K intensity is not a scattering rate. Those limits are appropriate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Temperature and pump detuning change together (A-04, B-04, E-01)

The paper says the pump resonantly excites the A exciton at 1.6 eV, and shows this only at 300 K. The Varshni fit of Arora et al. [C-001] for monolayer MoSe2 gives 1.647, 1.631 and 1.577 eV at 90, 150 and 300 K (a monolayer on sapphire at 30 K is at 1.652 eV [C-009]), so the 1.600 eV pump goes from 23 meV above the exciton to 47 meV below it. A 55 fs pulse has about 33 meV bandwidth. Less excess energy at low temperature could by itself reduce the population reaching a state about 50 meV higher. The observed Q suppression therefore does not isolate phonon-assisted thermal activation. The K signal at 90 K shows that the pump is still absorbed, but the traces are normalized and do not show at what detuning. The three Q/K ratios do not follow one activation energy (apparent 6 to 21 meV), though they are not equilibrium population ratios. The flake's substrate and growth differ from the source, so its own low-temperature exciton energy is the missing number. Resolution: optical spectra at each temperature and a series at fixed detuning.

#### I-2: The link between the fluence dependence and intervalley scattering is not tested (C-08)

At 90 K, τ1 goes from 124 ± 18 fs at 180 to 52 ± 7 fs at 225 µJ/cm² (ratio 0.42 ± 0.08). Annihilation added to a constant rate cannot give a ratio below 0.80 for that step (C-07, minor, since the paper offers annihilation only as an example). The 95 to 180 µJ/cm² step is within errors, so the trend rests largely on the highest fluence. Trap saturation [C-012], ionization at high density, off-resonant excitation and drift between acquisitions are not tested. Annihilation is reported in MoSe2 at room temperature [C-010], where this experiment sees no fluence dependence; substrate and density differ, and the comparison extrapolates from much lower densities. No measurement changes intervalley scattering at fixed temperature, so "increasing with the lack of intervalley scattering" is a hypothesis. The paper's wording is hedged, but its conclusion says the data reveal this competition (p. 5). What stands: the K fast decay depends on fluence at 90 K. It would be falsified as a scattering effect if the dependence persisted when the Q population is restored at 90 K by tuning the pump.

#### I-3: A "distinct regime" relative to tungsten compounds (F-05)

No tungsten sample is measured. The uphill energy ordering differs from reported W-based cases and agrees with calculations for MoSe2. The distinct dynamical regime rests on I-1 and I-2.

## 4. Minor and cosmetic points

- A-05: the stated 6.3 to 35.5 mW, 100 kHz, 0.95 transmission, 27° incidence and 1/e² diameters of 400 × 425 µm give a Gaussian peak fluence, 2E cos θ/(π wx wy), of 80 to 450 µJ/cm², not 40 to 225 (the quoted numbers are the average over the 1/e² ellipse). The absorbance also leaves out the Au mirror 30 nm below; an estimate here puts the substrate factor at about 0.6 to 1.2 rather than 0.51, so densities would be roughly 2 to 5 times those stated (about 10¹³ to 10¹⁴ cm⁻²). Minor because the comparisons are relative and the excitonic argument does not use the number. If the diameters were the uncorrected two-photon image widths, the first factor would not apply.
- C-07: the 90 K step in τ1 is too steep for annihilation alone; trap filling and other causes are untested.
- A-06: the excitonic assignment is argued from 300 K behaviour and the lack of large shifts; it is not tested at the highest density at 90 K.
- B-03: the fitted Q onset delay (10-15 ± 5-10 fs) is marginal and far below the 70 fs response; 83 fs rise-to-maximum is not an independent delay.
- C-02: τ1 ≈ 40 fs is shorter than the response and has no sensitivity test against the fixed width.
- C-04: τ1 at 150 K is mostly intermediate, but the values are consistent with no fluence dependence (χ² = 3.0, 3 degrees of freedom).
- C-05 (note): at 225 µJ/cm², τ1 is 52 fs at 90 K and 77 fs at 150 K, the reverse of the ordering quoted at 95.
- C-09: redistribution at 300 K limiting recombination is proposed without a population estimate.
- E-03: phonon occupation and Q/K intensity agree in sign only. E-02 cites the energy correctly; a zone-edge M-point phonon of nearly that energy, though not a K-point one, carries the K-to-Q momentum [C-011].
- F-02: only the monolayer WSe2 part was checked (Cannot Evaluate). F-03: reference [21] concerns MoS2, not MoSe2.
- F-06: the Zenodo identifier was not registered on 2026-12-26.
- ΔE is quoted at 200 fs in the main text and 150-210 fs in the supplement; its uncertainty is statistical only.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Support their use: [8], [19], [22] (KQ above KK in MoSe2), [12] (W comparison and assignment), [36] (photoemission energy), [45] (LA mode at 19 meV). Support in part: [31] (room-temperature exciton energy; it also implies the low-temperature shift of I-1), [38] (downhill scattering in bilayers, cited for thermally activated transfer), [39], [46], [60]. Does not support: [21] for a MoSe2 number. Could not access: [20].

## 7. Methods

Sample preparation, fit model and time response are described well enough to follow, and the ΔE uncertainty is checked two ways. Gaps: resonance not tracked with temperature; fluence conversion and absorbance; no sensitivity test for sub-response times; no systematic budget for ΔE; one data set per condition on one flake; data not yet deposited.

## 8. What would settle the open questions

1. PL or reflectance of the probed spot at 90 and 150 K, and a temperature series at fixed pump detuning (smallest set for I-1; nothing is Critical).
2. At 90 K, a pump-energy series that changes Q population at fixed absorbed density, with absolute K and Q intensities (I-2).
3. τ1 at five or more fluences at 90 K with repeats, fitted with a rate equation (I-2).
4. Corrected fluence and a multilayer absorbance (A-05).
5. Refits with the response width varied; a static-band check of the K-Q energy offset; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: K and Q exciton signals | established |
| B-02: Q/K falls on cooling | established |
| B-04: thermally activated transfer | established in part |
| C-06: fluence dependence grows on cooling | established |
| C-08: nonlinearity from lack of scattering | established in part |
| D-01: ΔE = 50 ± 20 meV | established |
| E-01: uphill activated pathway | established in part |
| F-05: distinct regime | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CVD flake on hBN | 1 | Supported | none | High |
| A-02 | PL peak at 1.6 eV | 1 | Supported | none | High |
| A-03 | Instrument resolutions | 1 | Supported | none | Medium |
| A-04 | Pump resonant with A exciton | 2 | Partially Supported | Major | Medium |
| A-05 | Peak fluence 40-225 µJ/cm² | 1 | Contradicted | Minor | Medium |
| A-06 | Signal is excitonic | 2 | Partially Supported | Minor | Medium |
| B-01 | K and Q exciton signals | 2 | Supported | none | Medium |
| B-02 | Q/K falls on cooling | 2 | Supported | none | High |
| B-03 | Delayed Q onset | 2 | Partially Supported | Minor | Medium |
| B-04 | Thermally activated K-Q transfer | 2 | Partially Supported | Major | Medium |
| B-05 | τQ = 580 fs | 1 | Supported | none | High |
| C-01 | 300 K traces fluence-independent | 1 | Supported | none | High |
| C-02 | τ1 ≈ 40 fs, τ2 = 860 fs | 1 | Partially Supported | Minor | Medium |
| C-03 | 90 K decay speeds up with fluence | 2 | Supported | none | Medium |
| C-04 | 150 K intermediate | 1 | Partially Supported | Minor | High |
| C-05 | τ1 at three temperatures | 1 | Supported | none | High |
| C-06 | Fluence dependence grows on cooling | 2 | Supported | none | Medium |
| C-07 | Consistent with annihilation | 2 | Partially Supported | Minor | Medium |
| C-08 | Nonlinearity from lack of scattering | 2 | Partially Supported | Major | Medium |
| C-09 | Redistribution limits recombination | 2 | Unsupported | Minor | Medium |
| D-01 | ΔE = 50 ± 20 meV | 2 | Supported | none | Medium |
| D-02 | Consistent with higher KQ | 2 | Supported | none | Medium |
| E-01 | Uphill activated pathway demonstrated | 2 | Partially Supported | Major | Medium |
| E-02 | Phonon ≈ 20 meV | 1 | Supported | none | Medium |
| E-03 | Suppression tracks phonon occupation | 2 | Partially Supported | Minor | Medium |
| F-01 | Prior work mostly downhill | 1 | Supported | none | Medium |
| F-02 | W-based energetics | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Theory: KQ 30-130 meV up | 2 | Supported | none | Medium |
| F-04 | Not previously resolved | 2 | Supported | none | Low |
| F-05 | Distinct regime | 2 | Partially Supported | Major | Medium |
| F-06 | Data on Zenodo | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Arora (2015) | full_text | confirmed |
| C-002 | M. Selig (2018) | full_text | confirmed |
| C-003 | E. Malic (2018) | full_text | confirmed |
| C-004 | G. Berghäuser (2018) | full_text | confirmed |
| C-005 | H. Yu (2019) | full_text | confirmed |
| C-006 | T. Deilmann and K. S. Thygesen (2019) | metadata | unverified |
| C-007 | J. Madéo et al. (2020) | full_text | confirmed |
| C-008 | D. Christiansen (2019) | full_text | confirmed |
| C-009 | S. Helmrich et al. (2021) | full_text | confirmed |
| C-010 | N. Kumar (2014) | full_text | confirmed |
| C-011 | S. Bae et al. (2022) | full_text | confirmed |
| C-012 | B. Liu et al. (2017) | abstract | confirmed |
| C-013 | M. Dendzik et al. (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- The K-signal absolute levels and acquisition times are not reported, so the detuning effect could not be sized.
- [20] was not read; [10], [11], [16]-[18], [47] and other background references were not opened.
- Sources other than [45] were read as arXiv versions or, for [46], as an abstract.
- The text of the erratum on [12] was not accessed.
- The multilayer absorbance estimate is this review's own, with assumed optical constants and polarization.
- Values read from plots carry reading errors of a few fs or about 0.01 eV. Raw data were not available.
