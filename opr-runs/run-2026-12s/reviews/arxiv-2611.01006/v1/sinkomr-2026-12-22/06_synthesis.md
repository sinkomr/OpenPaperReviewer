# Review of "Excited-state-induced nonlinearity and polarity reversals in the thermocurrent through a quantum dot"

| | |
|---|---|
| Paper | arXiv:2611.01006v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper models a two-level quantum dot with rate equations to explain extra extrema and sign reversals in the thermocurrent, and compares the model with one noise-heated GaAs/AlGaAs dot. The central model idea holds: an excited level adds a channel that can oppose the ground level, and the published curves are reproduced by an independent implementation. The stated conditions for reversals are incomplete, and with the paper's own Fig. 4a parameters the additional zeros disappear above about 0.8 K although the reversed current itself keeps growing. The measured device shows a sign change at one drive level, but the fitted model does not describe it quantitatively, so the assignment of the device to the slow-relaxation, strong-coupling regime is not established. That last point is the most important.

**In plain language.** A tiny electron trap was heated on one side and the resulting current measured. The theory that a second energy level can flip the current's direction is reasonable. The match between that theory and the measurement is much weaker than the paper says.

## 2. What the paper establishes

- The model and its main qualitative behaviour (B-01, C-01, C-02, C-03, C-04, C-08) and, as a statement about the model, that a strongly coupled excited level can dominate the current (F-02).
- Zero-drive thermocurrent with the expected peak-dip shape (D-05), excited-state lines in pulsed-gate spectroscopy (D-03), and a lever arm consistent with the diamonds (D-02).
- An early experimental observation of reversals and a fitted-shift model are cited correctly (A-05, A-06).
- Measured points are shown with error bars and the device's rates and spacing are obtained from separate measurements.

## 3. Main problems

### 3.1 Critical

#### I-1: The device regime is not established (E-05)

The only support offered is the fit, which does not describe the data (I-2). The strongest reply is that the sign change itself (Fig. 5d) implies the regime. In the paper's model with the drain held at 347 mK, additional zeros do need Γ_E of at least about 10 Γ_G and γ below Γ_E. That holds only if the excited state causes the sign change and the drain stays cool. Neither is shown, and with a drain at 0.5 K or more the same model gives no additional zeros (I-3). What would resolve it: an independent measurement of the excited-state rates, both temperatures at drive, and a fit that passes a goodness-of-fit test.

### 3.2 Major

#### I-2: The model does not describe the data quantitatively (E-04, E-01, E-02, E-03)

The curve in Fig. 5e does not match the data closely. Its extrema sit about 0.04 meV, one gate step, below the data's (0.065, 0.16, 0.277 against 0.11, 0.20, 0.32 meV); at 0.07 meV the data has a small local maximum where the model has a minimum. Amplitudes differ by factors of 4.2, 1.75 and 1.8 at the extrema, not all "within about three", and differences reach 5.7 pA against error bars near 0.2 pA. The abstract says "about three", the Fig. 5 caption and III.D "within an order of magnitude", and the Introduction "within the experimental uncertainties". The plotted curve starts at 0.025 meV; the same equations and parameters give +22 pA at zero detuning and +43 pA at -0.049 meV, where the data are about +1 and +4 pA. Summed squared residuals on the fitted half (points read from the figure, unweighted) are about 100 pA² for the paper's curve and 45 pA² for a flat zero line. The relaxation rate has no visible effect on the curve below tens of MHz, T_L sits at its imposed lower bound, and no uncertainties are given. What would resolve it: overlay and residuals over the whole range and a fit with confidence intervals.

#### I-3: Source-only heating is assumed, and other origins are not excluded (D-08, E-08, D-07, D-09)

T_R is held at its zero-drive value at 60 mVpp. The cited earlier work on a similar setup [C-003] finds the drain heating nearly as much as the source. Its data stop at 40 mVpp and do not by themselves give the 0.6-1.0 K window. With a drain at 0.5 K or more (T_L = 0.62 K) the paper's model gives no additional zeros at all, so the assumption carries the model explanation. Rectification of the noise voltage by the asymmetric dot (barrier ratio about 4.8 from Fig. S3) can produce gate-dependent structure [C-008]; the source-drain swap used in the earlier work (for the feature seen with no applied noise) does not cover this trace. Only two drive levels are shown, so the described emergence and development of a reversal is not displayed. Settle with several drive levels, a swap, and both temperatures fitted.

#### I-4: The conditions for reversals are overstated (C-05, C-06)

Additional zeros occur only in a window that the criterion does not give: at T_L = 0.5 K, γ≈0, for Γ_E/Γ_G about 5-28; above it one zero remains near -ΔE and the current between -ΔE and 0 is wholly reversed. Relaxation slower than the excited-state rate is not strictly necessary, though the counter-examples are weak or need extreme rates. With the Fig. 4a parameters the additional zeros are present at T_L = 0.45-0.8 K and gone from 0.85 K; the reversed current keeps growing, but the zeros do not. A parameter map would replace the statements.

#### I-5: The simulations lie outside the stated validity regime (B-03)

The paper requires k_BT above the level broadening. For Γ_E = 50 GHz the width ħ·2Γ_E is 66 µeV (33 µeV even for ħΓ_E) against 0.86 µeV at 10 mK and 8.6 µeV at 0.1 K; for the fitted 39 GHz it is 51 µeV against 30 and 53 µeV. A broadened-level calculation is needed to show which features survive.

#### I-6: The line shape as a working probe is not yet shown (F-01)

The model is sensitive to Γ_E and to fast relaxation, which is established in simulation. No rate has been recovered from data with an uncertainty and checked independently.

## 4. Minor and cosmetic points

- Ref. [29] does not attribute the nonlinearity to an excited state; its second channel is a second Coulomb resonance of one orbital (A-02). Ref. [8] models a single orbital (A-03).
- A second-order expansion in thermal bias can give an extra zero algebraically (A-04). "Not studied systematically" is undefined (A-01).
- "At least three orders of magnitude" should read about 2.7 (E-06).
- SM VI defines E_E = E_G + ΔE; Fig. 5e needs E_E = E_G - ΔE (E-07).
- Γ_eff uncertainty should be about ±0.054 GHz, not ±0.015; S1-S2 include spin, the model does not (D-01).
- ΔE has no uncertainty; the construction allows 0.23-0.26 meV (D-04).
- T_L and T_R differ by 25 mK with no drive (D-06).
- Fig. S2 shows two examples, not all parameters (C-07). "Arbitrary biases" needs the sequential-tunnelling qualifier (B-02).

## 6. References

Refs. [15], [26], [49] support their use ([26] read as abstract); [8] and [32] in part; [29] does not. Abstract-only reading: [24], [25], [26], [34], [40], [48]. An uncited work a reader would expect is Erdman et al., Phys. Rev. B 95, 245432 (2017), on multilevel-dot thermoelectrics with master equations [C-007]. The record check of the reference list found no mismatch among the records that could be looked up.

## 7. Methods

Rate equations are correctly written for a spinless model and reproduce the figures; spectroscopy on the same device is a sound basis for input values. Gaps: broadening condition, spin convention, thermometry and rectification control at drive, fit reporting, and no data or code.

## 8. What would settle the open questions

1. (Smallest set for the Critical finding) Overlay the model on all data with residuals and confidence intervals, and measure the excited-state rates independently.
2. Repeat at 60 mVpp with source and drain exchanged, at several drive levels, with both temperatures fitted.
3. Publish a map of the number of zeros over Γ_E/Γ_G, γ/Γ_G and temperature.
4. Repeat the calculation with level broadening.
5. Release data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Excited state as a second channel | established |
| C-05: Criterion for extra reversals | established in part |
| C-06: Reversals versus thermal bias | established in part |
| D-07: Emergence and development of the features | established in part |
| D-08: Noise drive as source heating | established in part |
| D-09: Assignment to the N-electron excited state | established in part |
| E-01: Positions of extrema | established in part |
| E-02: Amplitude agreement | established in part |
| E-05: Device regime | not established |
| F-01: Line shape as a probe | established in part |
| F-02: Excited states can dominate | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Origin not studied systematically | 1 | Partially Supported | Minor | Medium |
| A-02 | What Ref. [29] attributed the nonlinearity to | 1 | Contradicted | Minor | High |
| A-03 | What Ref. [8] modelled | 1 | Partially Supported | Minor | High |
| A-04 | Second-order theory and zeros | 1 | Partially Supported | Minor | Medium |
| A-05 | Ref. [15] model | 1 | Supported | none | High |
| A-06 | Early nonlinear observation | 1 | Supported | none | Medium |
| B-01 | Rate equations | 1 | Supported | none | High |
| B-02 | Arbitrary biases | 1 | Partially Supported | Minor | High |
| B-03 | Sequential-tunnelling validity condition | 1 | Contradicted | Major | High |
| C-01 | Excited state as a second channel | 1 | Supported | none | High |
| C-02 | Enhancement on the positive side | 1 | Supported | none | High |
| C-03 | Trends with Γ_E and γ | 1 | Supported | none | High |
| C-04 | Fast-relaxation limit | 2 | Supported | none | High |
| C-05 | Criterion for extra reversals | 2 | Partially Supported | Major | High |
| C-06 | Reversals versus thermal bias | 2 | Partially Supported | Major | High |
| C-07 | Fig. S2 generality | 2 | Partially Supported | Minor | High |
| C-08 | Shifted zero crossing | 1 | Supported | none | High |
| D-01 | Ground-state tunnel rate | 1 | Partially Supported | Minor | High |
| D-02 | Lever arm | 1 | Supported | none | Medium |
| D-03 | Excited-state lines | 1 | Supported | none | Medium |
| D-04 | Level spacing | 1 | Partially Supported | Minor | Medium |
| D-05 | Zero-drive thermocurrent shape | 1 | Supported | none | High |
| D-06 | Zero-drive temperatures | 2 | Partially Supported | Minor | Medium |
| D-07 | Emergence and development of the features | 2 | Partially Supported | Major | High |
| D-08 | Noise drive as source heating | 2 | Partially Supported | Major | Medium |
| D-09 | Assignment to the N-electron excited state | 2 | Partially Supported | Major | Medium |
| E-01 | Positions of extrema | 2 | Partially Supported | Major | High |
| E-02 | Amplitude agreement | 2 | Partially Supported | Major | High |
| E-03 | Agreement within uncertainties | 2 | Contradicted | Major | High |
| E-04 | Fitted parameters | 2 | Unsupported | Major | High |
| E-05 | Device regime | 2 | Unsupported | Critical | Medium |
| E-06 | Orders of magnitude | 1 | Contradicted | Minor | High |
| E-07 | Sign of the excited-state energy | 1 | Contradicted | Minor | High |
| E-08 | Fit constraint from Ref. [32] | 2 | Unsupported | Major | Medium |
| F-01 | Line shape as a probe | 2 | Partially Supported | Major | High |
| F-02 | Excited states can dominate | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sierra & Sánchez 2014 | full_text | confirmed |
| C-002 | Svilans et al. 2016 | full_text | confirmed |
| C-003 | Gireesan et al. 2026 | full_text | confirmed |
| C-004 | Svensson et al. 2013 | full_text | confirmed |
| C-005 | Staring et al. 1993 | abstract | confirmed |
| C-006 | Bonet et al. 2002 | full_text | confirmed |
| C-007 | Erdman et al. 2017 | full_text | confirmed |
| C-008 | Vavilov et al. 2005 | full_text | corrected |
| C-009 | Sánchez & López 2013 | abstract | confirmed |
| C-010 | Beenakker & Staring 1992 | abstract | confirmed |
| C-011 | Dzurak et al. 1997 | abstract | confirmed |
| C-012 | Fujisawa et al. 2002 | abstract | confirmed |
| C-013 | Reddy et al. 2007 | abstract | confirmed |
| C-014 | Beenakker 1991 | abstract | confirmed |

## Appendix C: Limits of this review

Data points were read from a figure (about ±0.005 meV, ±0.15 pA); the refits are unweighted and approximate. Numerical checks use this review's implementation of the paper's equations. No raw data or code exist to check. Published versions of several works were not opened; arXiv versions were used. Some references were read only as abstracts, and six reference records could not be looked up (rate limit). No level-broadening calculation was done.
