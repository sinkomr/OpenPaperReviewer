# Review of "Unambiguous determination of the THz conductivity in driven YBa2Cu3O6+x"

| | |
|---|---|
| Paper | arXiv:2610.29892v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures how mid-infrared pumping changes the optical constants of underdoped YBa2Cu3O6.48 at the pump frequencies, and uses the changed penetration depth and reflectivity to re-reconstruct earlier THz data. The measurement is a useful one: the depth falls and the reflectivity rises with fluence, and the new THz reconstruction keeps a low-frequency upturn in σ2. The stronger statements do not follow as written. The two corrections remove only about a third of the sublinear fluence dependence, the 1/ω law is not demonstrated by the points or fits, and at 19.3 THz the new low-frequency σ2 is about two thirds of the published response, partly because the equilibrium pump depth used differs from the earlier one without saying so. Assumptions left in the reconstruction (depth value, inversion model, pulse conditions) are not tested.

**In plain language.** The authors checked how the material's surface optics change while a strong laser pulse hits it, and redid an earlier calculation with that information. That is a real improvement. It explains only part of an earlier puzzle, and it does not by itself show that the material becomes a superconductor.

## 2. What the paper establishes

- Under pumping, the apical-phonon response at 15–21 THz changes, the reflectivity rises and the inferred penetration depth falls, monotonically with fluence (B-02 to B-05). The reviewer recomputed δ and R from the plotted ε and they agree with Fig. 2.
- Using these values raises the fitted fluence exponent by about 0.1–0.2 (C-05), and the iteration on that exponent converges (C-03).
- For 16.5 THz pumping the new and linear-profile spectra nearly coincide (D-04).
- A thinner excited layer requires a larger local change (C-01), and this applies to any experiment with a deeper probe (E-06, E-07).
- The phase-stable, field-resolved mid-IR experiment is a sound design for this question.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The corrections explain only a minority of the sublinearity (C-06)

The abstract attributes the sublinear growth "in large part" to reflectivity and depth. Fits to Fig. 4 give exponents of 0.55→0.67 (19.3 THz) and 0.60→0.72 (16.5 THz); 1 would be linear. That closes about 27–29% of the gap (28–38% using the first-iteration values printed in Fig. S2). Reading uncertainty on each exponent is about ±0.02. Ref. [8] also reported a field-linear (F^0.5) scaling of the superfluid response, which is not compared. **Resolve:** exponents with errors for each correction separately.

#### I-2: The magnitude relative to the published result is not retained at 19.3 THz (D-05)

The blue curves are labelled "Ref [8]", but are not Ref. [8]'s published values. Ref. [8]'s Fig. 3 at 19.2 THz gives σ2 of about 26.5, 13.8, 7.0 and 2.2 Ω⁻¹cm⁻¹ at 0.39–0.76 THz; the blue points are 21.9, 10.4, 4.7, 0.6 and the new red points 17.0, 7.4, 2.7, −1.2 (±0.7). Measured from equilibrium, the new values are about two thirds of the published ones. Ref. [8] used a pump depth of 0.7 µm; the paper uses 0.89 µm at 19.3 THz, on a steep flank of the resonance, and does not say that this changed. Ref. [8]'s own tests show the depth value matters and the layer model barely does. At 16.4 THz the two agree. **Resolve:** overlay the published spectra and justify the depth.

#### I-3: The 1/ω law and the superconducting interpretation (D-02, E-03)

σ2 does rise toward low frequency. But for 19.3 THz the added σ2 times frequency falls from about 7.9 to 4.8 THz·Ω⁻¹cm⁻¹ between 0.375 and 1 THz, and the two-fluid curves sit about 3 Ω⁻¹cm⁻¹ above the points at 0.6–0.9 THz. The fits are unspecified. σ1 increases at all frequencies. The THz data are the same as in Ref. [8], so the reconstruction is not independent evidence. Ref. [8] rejected a simple Drude fit to its own reconstruction; this is not repeated for the new, smaller response. What stands is that the spectral shape survives the correction. **Resolve:** joint fits of two-fluid and Drude-only models with parameters and residuals.

#### I-4: Remaining assumptions and matching of conditions (A-05, B-01, E-01)

The paper does not clearly describe how the pumped mid-IR optical constants were inverted from the measured reflection, although the probe samples a depth comparable to the excited one. It gives no pump duration, bandwidth or field, while Ref. [8] used two quite different pulse types. A single exponential depth is used although depth depends on fluence, and no spectrum is shown for a saturation profile. "Unambiguous" therefore holds only for the equilibrium-constants assumption that was replaced. **Resolve:** state the inversion and pulse parameters and give an error budget.

## 4. Minor and cosmetic points

- Cosmetic, Fig. 2d: the bottom y tick reads 0 but the equal tick spacing and the text values show it is 0.5 µm (B-06).

![Fig. 2d with equally spaced ticks labelled 0, 1, 1.5](figures/fig2d_axis.png)

*Compare the tick spacing with the labels. From Fig. 2d of K. Kaj et al., arXiv:2610.29892v1; cropped and resized.*

- "Nearly frequency independent" σ1 increase: it falls from about 4.8 to 1.4 Ω⁻¹cm⁻¹ across the band (D-01).
- The 81% and 92% superfluid ratios agree with the plotted points, but the fits behind them are unspecified and have no uncertainty (D-03).
- The simple saturation form fits worse than a power law, visibly so at low fluence; this does not exclude saturation in general (C-08).
- The absorbed-fluence factor should use R averaged over the pump pulse; the peak-delay value probably overstates the correction (C-02).
- The similar scaling of Δσ1 and Δσ2 is shown for one pump frequency (C-04). The "partial compensation" explanation has no decomposition (D-06).
- r0 is taken from literature spectra on other crystals, so not every input is measured here (E-02). The Physica C source has an erratum (doi:10.1016/j.physc.2005.10.016, not read) that is not cited.
- "Consistent with a dissipation-less superfluid" should note the added dissipation (E-04).
- Supplement p. 10 swaps figure numbers (S1/S2), and S2 ends by pointing to main-text Figs. 2 and 3.
- The 16.5 THz absorbed fluence reaches 6.48 mJ/cm², above 7.8 × (1 − 0.26) = 5.8; incident fluences for the THz data should be stated.
- No data or code statement; sample given as O6.48 here and O6.5 in Ref. [8].

## 6. References

Refs. [15], [7] and [9] (preprint) support their use. Ref. [8] supports the experiment and qualitative result, but its published 19.2 THz values differ from the curves labelled with it. Ref. [23] supports the Fano description, though it prefers a rotated Lorentzian for its own fits. Uncited and relevant: the group's comment comparing profiles for K3C60 (arXiv:2303.10169), and Katsumi et al. (arXiv:2209.01633) on the ambiguity of a 1/ω response.

## 7. Methods

Sound: CEP-stable field-resolved mid-IR detection; iteration of the profile exponent; δ and R consistent with the plotted ε. Gaps: inversion model, pulse characterisation, uncertainties, two-fluid details, profile comparison in the spectra, data availability.

## 8. What would settle the open questions

The first three are the smallest set for the Major findings.

1. Overlay with Ref. [8]'s published spectra, with data set, delay, depth value and pulse stated (I-2, I-4).
2. One-at-a-time and combined corrections, with exponent uncertainties (I-1).
3. Two-fluid and Drude-only fits to the new spectra, with parameters and errors (I-3).
4. The mid-IR inversion with raw ΔE traces and pump spectrum (I-4).
5. Reconstructed spectra for linear, power-law and saturation profiles (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: complex fluence-dependent response resolved | established in part |
| B-03: penetration depth decreases | established |
| B-04: reflectivity increases | established |
| B-05: monotonic with fluence | established |
| C-05: dependence steeper after correction | established |
| C-06: sublinearity "in large part" due to the two effects | established in part |
| D-02: 1/ω divergence of σ2 | established in part |
| D-05: magnitude of earlier response retained | established in part |
| E-01: ambiguity removed | established in part |
| E-03: superconducting interpretation confirmed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Probe depth exceeds pump depth | 1 | Supported |  | Medium |
| A-02 | Model choice changes magnitude | 1 | Supported |  | High |
| A-03 | Fano description of the phonons | 1 | Supported |  | High |
| A-04 | Only these phonons give the response | 1 | Supported |  | High |
| A-05 | Same conditions as the THz experiment | 2 | Partially Supported | Major | High |
| B-01 | Complex optical constants resolved | 2 | Partially Supported | Major | Medium |
| B-02 | Phonon response strengthens | 2 | Supported |  | Medium |
| B-03 | Penetration depth decreases | 2 | Supported |  | Medium |
| B-04 | Reflectivity increases | 2 | Supported |  | Medium |
| B-05 | Monotonic fluence dependence | 2 | Supported |  | Medium |
| B-06 | Penetration depth minima, Fig. 2d | 1 | Supported |  | High |
| C-01 | Ignoring δ change underestimates the local change | 1 | Supported |  | High |
| C-02 | Absorbed-fluence correction | 2 | Partially Supported | Minor | Medium |
| C-03 | Iteration converges | 1 | Supported |  | Medium |
| C-04 | Real and imaginary parts scale alike | 1 | Partially Supported | Minor | Medium |
| C-05 | Dependence steeper after correction | 2 | Supported |  | High |
| C-06 | Sublinearity attributed in large part | 2 | Partially Supported | Major | High |
| C-07 | Power law fits better than saturation | 2 | Supported |  | Medium |
| C-08 | Saturation model ruled out | 2 | Partially Supported | Minor | Medium |
| D-01 | σ1 increase frequency independent | 1 | Partially Supported | Minor | High |
| D-02 | 1/ω divergence of σ2 | 2 | Partially Supported | Major | Medium |
| D-03 | Superfluid density ratios | 2 | Partially Supported | Minor | Medium |
| D-04 | 16.5 THz results nearly coincide | 1 | Supported |  | High |
| D-05 | Magnitude of earlier response retained | 2 | Partially Supported | Major | Medium |
| D-06 | Partial compensation explains small difference | 2 | Unsupported | Minor | Medium |
| E-01 | Ambiguity removed | 2 | Partially Supported | Major | High |
| E-02 | All inputs measured or self-consistent | 2 | Partially Supported | Minor | High |
| E-03 | Superconducting interpretation confirmed | 3 | Partially Supported | Major | Medium |
| E-04 | Consistent with dissipation-less superfluid | 2 | Partially Supported | Minor | Medium |
| E-05 | Novelty of the approach | 2 | Supported |  | Low |
| E-06 | Corrections apply generally | 1 | Supported |  | High |
| E-07 | Other materials may differ in either direction | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., PRX 10, 011053 | full_text (preprint) | confirmed |
| C-002 | Dodge et al., PRL 130, 146002 | full_text (preprint) | confirmed |
| C-003 | Homes et al., Can. J. Phys. 73, 663 | full_text (preprint) | confirmed |
| C-004 | Ribak et al., PRB 107, 104508 | full_text (preprint) | confirmed |
| C-005 | Rosenberg et al., arXiv:2505.00514 | full_text (preprint) | confirmed |
| C-006 | Buzzi et al., arXiv:2303.10169 | full_text | confirmed |
| C-007 | Katsumi et al., arXiv:2209.01633 | abstract | confirmed |
| C-008 | Homes et al., erratum, Physica C 432, 316 | metadata | unverified |

## Appendix C: Limits of this review

- Published versions were not opened; sources were read as preprints, parts of Refs. [7] and [9] only.
- All values "read" from plots are the reviewer's digitisation of the PDF figures; the underlying data are not public.
- Refs. [2]–[4], [10]–[14], [16], [17], [19]–[21] were not checked; other background records were checked for existence only.
- The erratum to Ref. [24] was not read, so its effect on r0 is unknown.
- No person has checked this review.
