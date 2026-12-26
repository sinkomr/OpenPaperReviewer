# Review of "Experimentally Determined Anisotropic and Temperature-Dependent Electron-Phonon Coupling in the Weyl Semimetal WTe2"

| | |
|---|---|
| Paper | arXiv:2612.06166v1 |
| Notices on the paper | none found on https://arxiv.org/abs/2612.06166v1 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines inelastic X-ray scattering (IXS) linewidths of WTe2 at 17 and 297 K with a DFT Lindhard susceptibility to obtain mode-resolved electron-phonon matrix elements |g(q)|^2, and reads their direction and temperature dependence as a signature of a Lifshitz transition. The measured phonon energies agree with calculation (B-01), and the fitted widths at 297 K are of the size of the three-phonon calculation (B-03). The interpretation is not established: |g|^2 has no error bars, many of the widths it implies are far below the likely instrumental resolution, part of its temperature and direction dependence comes from the calculated denominator, and only two temperatures were measured with the Fermi-surface change put in by hand. The single most important reason is that the attribution and the "probe of topology" claim rest on an input of the analysis (D-02, D-07).

**In plain language.** The authors shone X-rays on a layered metal-like crystal to see how quickly its lattice vibrations die out. They then used a computer model of the electrons to turn this into how strongly electrons and vibrations interact. The uncertainties are not shown and much depends on the model, so the stated reasons for the changes with temperature are not yet demonstrated. Several sentences also disagree with the paper's own graphs.

## 2. What the paper establishes

- Phonon energies measured at 17 and 297 K follow the calculated dispersion, with no visible softening at the precision of the figure (B-01, B-02).
- At 297 K fitted linewidths are comparable in typical size to the calculated phonon-phonon widths (B-03).
- A temperature-dependent susceptibility with interband terms and occupied and empty bands was computed; it is strongly anisotropic in the model (D-01).
- Calculated lattice thermal conductivity at room temperature agrees with a published measurement and earlier calculations (E-01, apart from the citation numbers); a bulk crystal along a reads higher (about 18 against 10 W/mK) [C-003].
- The literature search made here found no earlier momentum-resolved IXS study of this coupling in WTe2 (F-01, low confidence); a preprint studies related anisotropy by electron diffuse scattering [C-007].

## 3. Main problems

### 3.1 Critical

#### I-1: The Lifshitz transition is assumed, not detected (D-02, D-07)

Data exist at two temperatures. The chemical potential at each is taken from earlier work and built into the susceptibility that divides the linewidth. Thermal broadening, the assumed shift, fit noise and the DFT subtraction all change together, and no calculation separates them. So the data cannot show that the transition causes the differences, nor that the method senses Fermi-surface topology. **Resolve with:** linewidths at several temperatures bracketing 160 K, a feature visible in the raw widths, and calculations varying chemical potential and smearing separately.

### 3.2 Major

#### I-2: Linewidths, resolution and subtraction (A-02, B-06, C-01)

The main text does not state the energy resolution or how it enters the fits. APS 30-ID reports 1.3-1.7 meV [C-002] (the paper does not name its beamline). Fig. 2c shows fitted 17 K widths down to about 0.003 meV, and the values in Figs. 3-4 imply widths down to about 0.0014 meV (LM1 on Gamma-X: 2 x 2.1 meV^2 A^2 x 0.33 A^-2 eV^-1; see C-01). Whatever exceeds the three-phonon calculation is assigned to electrons, with no background, defect or isotope term; an earlier linewidth inversion removed such a background [C-006]. **Resolve with:** resolution-convolved refits, upper limits, spectra, and a per-mode table of widths with errors.

#### I-3: The susceptibility and its input (A-04, A-05, A-06)

Eq. (4) has a measure of dk/2pi for a two-dimensional zone, and vanishes at the omega = 0 that labels Fig. 5, so what was divided into the linewidth is not defined. The 45 meV shift is not varied; in the cited work it is a computed 14 meV change scaled up for a thermopower model [C-001]. That work reports that both pairs of hole pockets vanish [C-001]; the paper's model removes two of four pockets. **Resolve with:** the numerical definition and code, a shift that reproduces the measured Fermi surface, and a sensitivity band.

#### I-4: Size and origin of the anisotropy and temperature dependence (C-02, C-03, D-04, D-05)

Large |g|^2 on the zone boundary comes from a calculated susceptibility two to three orders smaller there, at comparable widths. The largest X-S rise, 31-fold in |g|^2, is 2.6-fold in linewidth; the rest is the change in the calculated denominator. A common instrumental floor in the widths would produce the same anisotropy. The offered explanation for the sign change is qualitative. **Resolve with:** I-2 and I-3, then a forward prediction of linewidth ratios.

#### I-5: Statements that the figures do not bear out (C-04, C-05, C-06, C-08)

- X-S is said to be stronger at 17 K; at the q nearest X it is four times weaker (C-04).
- S-Y values are higher at 297 K, but without uncertainties (C-05).
- X-Gamma-Y is said to be comparatively consistent apart from LM1 on Gamma-X; 9 of 22 paired Gamma-Y points differ by more than a factor of three, and the median change (2.7-fold) is not far below that on X-S-Y (4-fold) (C-06).
- Transverse-mode changes are said to be small; they reach about 70-fold (TM3) (C-08).

**Resolve with:** a stated criterion with error bars applied equally to all directions, and corrected text.

#### I-6: Weyl-carrier robustness (D-06)

No Weyl state, electron lifetime or decoherence rate is measured or calculated. **Resolve with:** k-resolved scattering rates at the Weyl points, or removal.

#### I-7: Thermal conductivity as evidence (E-03, E-04, E-05)

The calculation contains only three-phonon scattering and is compared with one thermoreflectance sample [C-004]. The in-plane average of the calculation does exceed that sample below 160 K, though the [100] curve alone lies within its error bar near 150 K. A bulk single crystal measured along a has about 42 and 30 W/mK at 100 and 150 K [C-003], above the calculated [100] values of 32 and 20. Electron scattering of phonons is documented at cryogenic temperatures [C-003], but this gap does not identify it, and the IXS widths are not used, so it does not validate them. **Resolve with:** conductivity of the IXS crystals and a calculation that includes isotope and electron-phonon rates.

## 4. Minor and cosmetic points

- LM1 on Gamma-X changes by 0.5-2 orders, not 2-3 (C-07).
- The 17 K excess over three-phonon widths is typically nearer two orders than three (B-04).
- "Anharmonic scattering dominates" at 297 K: it is comparable (B-05).
- Crystal quality and the ARPES agreement cannot be checked without the SI (A-01, A-03).
- The need for interband terms is asserted (A-07); the response does not fall everywhere at 297 K (D-03); "overall comparable" has no defined average (C-09).
- The electron/lattice ratio cites polycrystalline data giving about four (E-02) [C-005]; single-crystal data do bear out the factor of five [C-003].
- Earlier conductivity calculations are [54, 55], not [50, 51] (E-01).
- The inversion scheme is established [C-006] (F-02); the applications are outlook (F-03).
- Refs. [27]/[43], [28]/[44], [29]/[45] are duplicates. By its title, [27], cited for the FP-LAPW method, is a perovskite phonon study (title only; not opened).
- Panels (c)-(d) of Fig. 4 are longitudinal modes although cited for transverse ones; Fig. 5a and b use different colour scales.

## 6. References

[19] supports the transition and the 45 meV model value but not "two of four" pockets. [52] supports the electron/lattice ratio only in part. [53] supports the plotted measurement. [35] supports its background use and supplies data that qualify the thermal argument. [23] supports the precedent. All five were read as arXiv versions.

## 7. Methods

Resolution handling and linewidth isolation are the main gaps; the susceptibility's definition and input are untested; two temperatures give no control for the attribution; the conductivity comparison omits the mechanism it is meant to show; no |g|^2 uncertainties or data statement. Sound: dispersion measurement and room-temperature conductivity check.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1-3.

1. Refit all spectra with the measured resolution; quote upper limits (I-2).
2. Measure several temperatures across 160 K (I-1).
3. Recompute chi with stated definition, varied chemical potential and smearing separately (I-1, I-3).
4. Add error bars to every |g|^2 and release spectra and code (I-4, I-5).
5. Measure conductivity on the same crystals and compute it with EPC and isotope rates (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: mode-resolved EPC measured | established in part |
| C-02: strong directional anisotropy | established in part |
| C-03: temperature dependence | established in part |
| C-04: X-S stronger at 17 K | established in part |
| C-05: S-Y stronger at 297 K | established in part |
| C-06: X-Gamma-Y consistent except LM1 | established in part |
| D-02: due to the Lifshitz transition | not established |
| D-07: probe of Fermi-surface topology | not established |
| E-03: conductivity overestimated below 160 K | established in part |
| E-04: evidence for EPC scattering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal quality | 1 | Cannot Evaluate | Minor | High |
| A-02 | Linewidth fits and error bars | 2 | Cannot Evaluate | Major | Medium |
| A-03 | Band structure agreement | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | Extraction relation | 2 | Partially Supported | Major | Medium |
| A-05 | Chemical potential input | 2 | Partially Supported | Major | High |
| A-06 | Hole pockets buried | 2 | Contradicted | Major | Medium |
| A-07 | Interband terms | 1 | Unsupported | Minor | High |
| B-01 | Dispersion agreement | 1 | Supported | none | High |
| B-02 | No softening | 1 | Supported | none | Medium |
| B-03 | 297 K widths vs DFT | 1 | Supported | none | Medium |
| B-04 | Three orders at 17 K | 2 | Partially Supported | Minor | Medium |
| B-05 | Anharmonicity dominates at 297 K | 2 | Partially Supported | Minor | Medium |
| B-06 | EPC dominates at 17 K | 2 | Unsupported | Major | Medium |
| C-01 | EPC measured | 2 | Partially Supported | Major | Medium |
| C-02 | Anisotropy | 2 | Partially Supported | Major | Medium |
| C-03 | Temperature dependence | 2 | Partially Supported | Major | Medium |
| C-04 | X-S stronger at 17 K | 2 | Partially Supported | Major | High |
| C-05 | S-Y enhanced at 297 K | 2 | Partially Supported | Major | Medium |
| C-06 | Gamma-directions consistent | 2 | Partially Supported | Major | Medium |
| C-07 | LM1 range | 1 | Contradicted | Minor | High |
| C-08 | Transverse modes small | 2 | Contradicted | Major | Medium |
| C-09 | Overall comparable | 2 | Unsupported | Minor | Medium |
| D-01 | Calculated response anisotropy | 2 | Supported | none | Medium |
| D-02 | Lifshitz attribution | 2 | Unsupported | Critical | Medium |
| D-03 | Reduced response at 297 K | 2 | Partially Supported | Minor | Medium |
| D-04 | Zone-boundary EPC | 2 | Partially Supported | Major | Medium |
| D-05 | Explanation of sign change | 2 | Unsupported | Major | Medium |
| D-06 | Weyl carrier robustness | 3 | Unsupported | Major | High |
| D-07 | Probe of topology | 3 | Unsupported | Critical | High |
| E-01 | Room-temperature kappa agrees | 1 | Partially Supported | Cosmetic | High |
| E-02 | Electronic kappa small | 2 | Partially Supported | Minor | Medium |
| E-03 | Overestimate below 160 K | 2 | Partially Supported | Major | Medium |
| E-04 | Evidence for EPC scattering | 2 | Partially Supported | Major | Medium |
| E-05 | Validation of linewidths | 2 | Unsupported | Major | High |
| F-01 | Gap in literature | 1 | Supported | none | Low |
| F-02 | Framework advance | 2 | Unsupported | Minor | Medium |
| F-03 | Applications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., PRL 115, 166602 (2015), arXiv version | full_text | confirmed |
| C-002 | Said et al., J. Synchrotron Radiat. 27, 827 (2020) | full_text | confirmed |
| C-003 | Xie et al., Sci. China Phys. Mech. Astron. 67, 287014 (2024), arXiv version | full_text | confirmed |
| C-004 | Qian et al., APL 112, 241901 (2018), arXiv version | full_text | confirmed |
| C-005 | Jana et al., JPCM 27, 285401 (2015), arXiv version | full_text | confirmed |
| C-006 | Qin et al., PRL 105, 256402 (2010), arXiv version | full_text | confirmed |
| C-007 | Akbiyik et al., arXiv:2606.15853v2 (preprint) | abstract | confirmed |

The novelty statement under F-01 rests on a single web search and is rated Low confidence.

## Appendix C: Limits of this review

- The supplementary information was not available (not on arXiv; no published version found on the listing).
- Five sources were read as arXiv versions, their published versions not opened; one preprint was read at abstract level.
- The resolution figure assumes the APS 30-ID instrument; the paper does not name the beamline. If another spectrometer was used, the number changes but should still be stated.
- Plot values are digitised from the figures (about 5-15% on |g|^2; factor about 1.5 on pixel medians of Fig. 2).
- No raw spectra, data or code were available.
