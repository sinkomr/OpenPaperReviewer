# Review of "Phonon Signatures of Near-Room-Temperature Phase Transition in Quasi-One-Dimensional Bi4I4 Topological van der Waals Material"

| | |
|---|---|
| Paper | arXiv:2603.29189v1 |
| Notices on the paper | none found on arXiv or in the Crossref record of the published version (doi:10.1021/acsami.6c07650, not reviewed) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available. The arXiv version is reviewed; a journal version exists and may differ.

## 1. Summary

The paper reports polarized Raman spectra of Bi4I4 across its first-order alpha-beta transition near 300 K, with DFT phonon calculations. The central experimental result holds: on heating and cooling, mode frequencies, the 100 cm-1 linewidth and the 45/55 cm-1 intensity ratio step with hysteresis, at temperatures that agree with calorimetry. The weakest part is the comparison with theory. The "Exp" markers in Fig. 7 are not at the measured frequencies, and the agreement in shift direction depends on an unstated choice of which calculated modes correspond. The case for a complex Raman tensor, and the statement that the 633 nm laser switched the sample to the beta phase, are also weaker than written.

**In plain language.** The material changes its internal stacking near room temperature, and the paper shows convincingly that a laser-scattering measurement of its vibrations registers the change. The computer modelling agrees less cleanly than one figure suggests. The idea that the laser itself can flip the material has not been tested directly.

## 2. What the paper establishes

- The crystals show the transition in calorimetry (A-03) and both structures by single-crystal diffraction (A-04).
- Angle-resolved spectra separate Ag from Bg modes (B-01), and the 100 cm-1 mode behaves as Ag, against an earlier Bg label (B-02).
- Raman spectra resolve the transition with hysteresis (C-01, C-02, C-10). The 45/55 cm-1 intensity step is large and visible in the raw spectra (C-07).
- The 45 cm-1 mode softens by about 2 cm-1 (C-03); frequencies, linewidth and intensity all change and change back (C-06, C-09).
- The two calculated stackings give different phonon frequencies (D-04), with no imaginary modes (D-06).
- Methods done well: low excitation power in the temperature series, both sweep directions with fine steps near the transition, raw spectra shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The theory-experiment comparison is not what Fig. 7 shows (D-01, D-03)

Fig. 7c,d is captioned as showing experimentally observed modes. The spheres sit on calculated branches. For beta they read 22, 39, 51, 54, 90, 106, 110 and 128 cm-1 (+/-0.5), while the measured peaks in Fig. 5 are about 41, 56.7, 103 and 119 cm-1. The 128 cm-1 sphere equals the calculated value in Fig. 8h.

![Fig. 7d: spheres labelled Exp lie on DFT branches, one at 128 cm-1](figures/fig7d.png)

*What to look at: the sphere near 128 cm-1, against a measured beta mode near 119 cm-1. From Fig. 7d of Thiruthukkal Puthenveettil et al., arXiv:2603.29189v1; cropped.*

Using Fig. 8, the paired calculated shifts are -5, +1, +4 and +8 cm-1 for the 45, 55, 100 and 115 cm-1 modes, against measured values of about -2, +1.7, +1 and +2. Signs agree for these pairs. The alpha cell has about twice as many modes, Fig. 7 places other alpha modes near 50 and 60 cm-1, and no rule for pairing is given; another choice could reverse the 55 cm-1 sign. The supported statement is that, for the chosen pairs, DFT gets the signs. Resolution: plot measured values, match modes by eigenvector overlap, and include spin-orbit coupling or say why not.

#### I-2: The need for a complex, absorption-induced Raman tensor is not isolated (B-04)

No fitted magnitude or phase is given. A phase between tensor elements and a flat background added to a real tensor have the same effect on the parallel-polarized pattern (algebra in B-04). This review's fits of the digitized points give equal residuals for the two. A real tensor without background fails clearly for the 115 cm-1 mode at 633 nm, less strongly for the 100 cm-1 mode there, and differs little at 488 nm (Topic 2 of 05_methods.md). The background needed, up to about a third of the peak, is large for leakage, but none was measured. Complex elements are an accepted description for absorbing anisotropic crystals [C-009, C-010], so the interpretation is plausible. It would be shown by measuring the leakage background and fitting both geometries on one intensity scale. A phase-only origin would be falsified if a measured background accounted for the filled minima.

#### I-3: Laser-induced switching to the beta phase is not shown (C-13)

The 633 nm data were taken at about 800 uW without a cryostat and are assigned to beta on the basis of Supplementary Fig. S7, which was not available. Fig. 2 leans the same way (two of three peaks sit about 2 cm-1 higher at 633 than at 488 nm), without deciding it (C-12). No power series is shown, and power and wavelength change together. Heating large enough to cross 303 K is possible but marginal on a scaling from the low-power data (speculation: assumes similar spot and absorption). Resolution: a 633 nm power series at one spot, up and down. If the 45/55 signature does not switch with power, the claim is wrong.

## 4. Minor and cosmetic points

- B-05: the text says the phase term does not contribute in cross polarization; Table 1 shows it changes the amplitude.
- B-01: Fig. 2a shows strong 56 and 100 cm-1 peaks in cross polarization at 90 degrees, where Ag should vanish; trace scaling is not stated.
- B-03: the real-tensor comparison is only in S5 and S6.
- B-06: absorptive anisotropy is not measured.
- B-07: cross patterns other than 55 cm-1 also depart from the model (unequal lobes).
- C-04: the 100 cm-1 jump is about 1 cm-1 and the 115 cm-1 cooling jump about 1.2, not 1.5-2.
- C-05: heating and cooling frequencies differ by up to about 1.2 cm-1 within the alpha phase, so "fully reversible" needs a qualifier.
- C-12: the beta assignment of the 633 nm data rests on S7; Fig. 2 is suggestive only.
- C-08: the 47 cm-1 explanation does not match where the large error bars are.
- A-02: EDS values are only in S4. A-05: the [001] TEM images do not separate the phases.
- D-02: agreement is to several per cent. D-05: the ac-plane eigenvectors follow from symmetry. D-07 (cosmetic): "chain direction" should refer to the stacking direction.
- D-08, D-09: cleavage energies rest on S8, and equal values do not exclude changed force constants.
- E-03: zone folding adds Raman-active modes in alpha, although the selection rules are the same. E-04: priority was not testable.
- Table 1 calls the in-plane tensor element along a "c", which is easily confused with the crystal c axis.

## 6. References

The ARPES gaps [20], the symmetry-breaking mechanism [60], the earlier Bg label [31], the hysteresis [24] and the saturable-absorber figure [5] are supported by what was read. Ref. [28], cited for a Raman geometry and protocol, reports diffraction and resistivity with no Raman data. The abstract of [47] does not settle its mode assignment, and that of [57] gives no graphite value (both unverified). Ref. [24] has a publisher correction; [7], [18] and [36], background citations, have corrections. Refs. [20] and [24] differ on whether alpha is a higher-order or a trivial insulator [C-001, C-008]; the paper states the former.

## 7. Methods

DSC and diffraction are sound. The temperature series is well designed but lacks frequency calibration and repeat cycles. Polarimetry separates symmetries but reports no fit parameters or leakage. The excitation-power dependence was not tested. DFT settings are well described, but the comparison with experiment has the problems in I-1. Data are available only on request.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Replot Fig. 7 with measured frequencies and give a table of eigenvector-matched modes (I-1).
2. A 633 nm power series, and S7 with calibration (I-3).
3. Joint tensor fits with parameters and a measured leakage background (I-2).
4. Repeated thermal cycles with a calibration line (C-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: angle dependence establishes mode symmetries | established |
| B-04: complex tensor required for absorption phase | established in part |
| C-01: Raman resolves the transition | established |
| C-06: reversible shifts in frequency, width, intensity | established |
| D-03: DFT reproduces shift directions | established in part |
| D-04: sensitivity to stacking-dependent force constants | established |
| E-05: Raman detects stacking rearrangement without space-group change | established |

## Appendix A: Verdict for every claim

Counts: 19 Supported, 9 Partially Supported, 4 Unsupported, 3 Contradicted, 5 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CVT growth of beta crystals | 1 | Supported |  | Medium |
| A-02 | EDS stoichiometry | 1 | Cannot Evaluate | Minor | High |
| A-03 | DSC transition temperatures | 1 | Supported |  | High |
| A-04 | SCXRD of both phases | 1 | Supported |  | Medium |
| A-05 | HRTEM as independent confirmation | 2 | Partially Supported | Minor | Medium |
| B-01 | Mode symmetries from angle dependence | 2 | Supported |  | Medium |
| B-02 | 100 cm-1 mode is Ag | 2 | Supported |  | High |
| B-03 | Deviation from the real-tensor model | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | Complex tensor is required | 2 | Partially Supported | Major | Medium |
| B-05 | Phase term absent in cross geometry | 1 | Contradicted | Minor | High |
| B-06 | Origin in optical anisotropy and absorption | 2 | Unsupported | Minor | High |
| B-07 | 55 cm-1 anomaly not from global factors | 1 | Partially Supported | Minor | Medium |
| B-08 | Cross-geometry angular shape unchanged | 1 | Supported |  | High |
| C-01 | Raman resolves the transition | 2 | Supported |  | High |
| C-02 | Raman transition temperatures | 1 | Supported |  | High |
| C-03 | 45 cm-1 redshift | 2 | Supported |  | High |
| C-04 | Size of the 55, 100, 115 blueshifts | 2 | Partially Supported | Minor | High |
| C-05 | Full reversibility | 2 | Partially Supported | Minor | High |
| C-06 | Reversible shifts, linewidth, intensity | 2 | Supported |  | Medium |
| C-07 | Intensity ratio step | 1 | Supported |  | High |
| C-08 | Error bars due to the 47 cm-1 mode | 1 | Unsupported | Minor | Medium |
| C-09 | Linewidth narrows in beta | 2 | Supported |  | Medium |
| C-10 | First-order character from hysteresis | 1 | Supported |  | High |
| C-11 | 488 nm angle data are alpha | 1 | Supported |  | Medium |
| C-12 | 633 nm angle data are beta | 2 | Cannot Evaluate | Minor | Medium |
| C-13 | Laser heating induces the transition | 2 | Unsupported | Major | Medium |
| D-01 | Marked experimental modes in Fig. 7 | 2 | Contradicted | Major | High |
| D-02 | Frequencies and symmetries match | 2 | Partially Supported | Minor | Medium |
| D-03 | DFT reproduces shift directions | 2 | Partially Supported | Major | Medium |
| D-04 | Sensitivity to stacking-dependent forces | 2 | Supported |  | Medium |
| D-05 | Eigenvectors in the ac plane | 1 | Partially Supported | Minor | High |
| D-06 | Dynamical stability | 1 | Supported |  | Medium |
| D-07 | k-mesh and periodicity | 1 | Contradicted | Cosmetic | High |
| D-08 | Cleavage energy value | 1 | Cannot Evaluate | Minor | High |
| D-09 | Cleavage energy excludes a binding change | 2 | Unsupported | Minor | Medium |
| E-01 | ARPES gaps of the two phases | 1 | Supported |  | High |
| E-02 | In-plane inversion broken, inter-layer preserved | 2 | Supported |  | Medium |
| E-03 | Anomalies without mode activation | 2 | Partially Supported | Minor | Medium |
| E-04 | First such detection in quasi-1D | 2 | Cannot Evaluate | Minor | Low |
| E-05 | Raman detects stacking rearrangement | 2 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huang et al. 2021 [20] | full_text | confirmed |
| C-002 | Yang et al. 2024 [60] | full_text | confirmed |
| C-003 | Hinostroza et al. 2024 [28] | full_text | confirmed |
| C-004 | Allison et al. 2024 [31] | full_text | confirmed |
| C-005 | Wang et al. 2018 [47] | abstract | unverified |
| C-006 | Xing et al. 2025 [5] | abstract | confirmed |
| C-007 | Vorobeva et al. 2021 [57] | abstract | unverified |
| C-008 | Noguchi et al. 2019 [24] | full_text | confirmed |
| C-009 | Ribeiro et al. 2015 [42] | abstract | confirmed |
| C-010 | Pimenta et al. 2021 [45] | abstract | confirmed |
| C-011 | Zhao et al. 2024 [21] | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (S1-S8, growth details) not obtained: not in the arXiv listing; publisher and DOI links returned HTTP 403.
- The published version was not opened.
- Refs. [20], [21], [24], [60] and [28] were read as arXiv preprints. Refs. [42], [45], [47], [57], [5] were read as abstracts only.
- Numbers read from figures carry the stated reading uncertainties; the tensor fits use digitized points without error bars.
- Raw data were not available.
