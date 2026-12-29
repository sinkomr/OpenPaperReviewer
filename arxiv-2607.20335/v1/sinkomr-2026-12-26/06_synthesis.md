# Review of "Stacking-tuned superconductivity and competing charge-density-wave states in NbSe2"

| | |
|---|---|
| Paper | arXiv:2607.20335v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares STM/STS on 4Ha and 2H crystals of NbSe2. The central observation holds: on the 4Ha surfaces shown, unidirectional and triangular charge modulations with different wave vectors coexist on flat terraces, and the tunneling gap differs in shape from the 2H one, with two visible energy scales. The interpretation goes further than the evidence. The strain test cannot resolve strains of the size previously linked to stripe order; stacking is not separated from growth and disorder differences; and the Ginzburg-Landau analysis does not derive where either material sits. The printed trial-state equations also contain errors, and the cited µSR work does not agree with the fitted gaps; both call for correction. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The authors looked at two ways of stacking the same layered material with a very sharp microscope. One stacking shows two different electron ripple patterns side by side, which is well documented in the images. Why this happens, and whether the stacking alone is responsible, is not yet shown.

## 2. What the paper establishes

- Two charge-order patterns coexist in the 4Ha areas shown, with wave vectors near 2/7 and 0.307 of the Bragg vector (B-01, B-02), merging gradually on flat terraces (B-05, B-07). The two peaks of the local wave-vector histogram agree with the Fourier analysis (D-06).
- 4Ha tunneling spectra show two energy scales (A-03), and both polytypes are consistent with multiband pairing when read with bulk probes (A-02). The field dependence and vortex lattice are mutually consistent with Bc2 of a few tesla (A-10).
- The printed free energy, Eq. (1), evaluated with the trial states the paper defines, does have a first-order 1Q/3Q transition (C-01).
- The phase-gradient maps are a sound idea and come with a useful internal control: the Bragg-vector phase gradient of the same field has no vortices (D-01, D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The strain test is not sensitive enough to exclude strain (B-04)

The Bragg-vector map of 4Ha has a spread of 0.02 and 0.06 nm⁻¹, about 0.1-0.3 % of |G| (Fig. 3c). The 1Q ribbons in 2H were tied to in-plane strain of at most 0.06 % [C-001], and applied strain of order 0.1 % changes the CDW [C-009]. Only one Bragg vector is used, a uniform strain is removed, and no noise floor is given. The paper says "within the sensitivity of our method" but does not state that sensitivity, and goes on to call the coexistence intrinsic. The data show that the 4Ha field lacks the percent-level variation mapped in the 2H field, not that strain plays no part. A single-phase control field and the full strain tensor would help.

#### I-2: Stacking is not isolated as the cause (E-01, E-02, A-01, A-07)

The two crystals differ in more than stacking: 4Ha was grown at 950/850 °C and quenched in ice water, 2H near 750/700 °C and cooled naturally; no 4Ha composition is given; the stacking at the imaged surface is not checked (p. 7). Bulk 4H-NbSe2 grown at high temperature has been reported to be heavily stacking-disordered [C-006], and the paper's 4Ha spectra need about 3.5 times more broadening (Γ1) than 2H. XRD confirms the bulk 4Ha structure (p. 7), and the lower Tc (6.2 against 7.2 K) supports a lower energy scale in these samples; neither shows that stacking alone is the cause. The fitted main gaps differ by only 0.09 meV, with no uncertainty on the 2H value. Matched crystals with measured disorder, and spectra statistics from many places, would settle it. The CDW contrast is nonetheless large, including a 3Q wave vector (0.307) unlike the 0.328 of 2H [C-001, C-008]; the paper could use this.

#### I-3: The model does not place either material in its phase diagram (C-02, C-06)

The diagram's δ/|Gn| runs from 0.65 to 1.05, while the measured δ is 0.021 G, at which this model favors the commensurate state. 2H-NbSe2 orders near 0.328, not 2/7 [C-001, C-008]. The positions marked "4Ha" and "2H" are therefore not derived, and the model does not yet explain the coexistence. A stated mapping from measurement to parameters would settle it. Eq. (1) itself does have the first-order transition (C-01). Separately, Eqs. (3)-(5) as printed give a single phase over the whole of Fig. 3e; evaluating Eq. (1) with the trial states defined on p. 7 recovers the three phases, with the commensurate boundary at 0.945 rather than the plotted 0.89 (C-07, Minor).

#### I-4: The vortex mechanism is shown only in part (D-02, D-03)

Four swirls appear near the drawn boundaries in one field, with no winding numbers, amplitude map, boundary definition or window-size test. Their number is of the right order for wave-vector matching (one slip per about 14 nm). Abruptness is not measured, and dislocations required by two different wavelengths do not explain why the two states coexist. Loop integrals and slip-width measurements on several fields would settle it.

## 4. Minor and cosmetic points

- A-04: the only 4Ha fit shown is to a spectrum without the ±0.3 mV shoulder (figure below), and the second band carries 1.9±2.3 % of the signal. The paper states the ±0.130 meV spread and the two scales show in Figs. 1c and S1, so this is a caveat on Δ2. Show the fit to a spectrum with the shoulder.

![4Ha McMillan fit and data](figures/figS2a_4Ha_fit.png)

*The plotted data between -0.6 and +0.6 mV are smooth, without the shoulder of Fig. 1c. From Fig. S2a of Sajan et al., arXiv:2607.20335v1; cropped.*

- A-05 (verdict Contradicted): the stated agreement with earlier work holds for the specific-heat and Hc1 study [27], with 1.1 and 0.3 meV [C-002]. It does not hold for µSR: [29] gives about 1.6 and 0.6 meV for 4H with weight near 0.54 [C-003], and [28] studies only 2H [C-004]. The paper's reference [24] reports 1.75 and 1.05 meV from specific heat [C-005]. State the disagreement.
- C-07 (verdict Contradicted): correct the labels of Eqs. (3)-(4), Eq. (5) and the parameters, and release the code.
- A-06: 2H gaps lack uncertainties; fit visibly offset.
- A-08: 2Δ1/kBTc for 2H is 3.48 from the paper's numbers, below 3.70 for 4Ha, not "larger".
- A-09: suppression on one Fermi-surface sheet is not shown by tunneling weight.
- B-03: the 1Q peak sits about 0.004 above 2/7; give uncertainties.
- B-06: mark 1Q and 3Q regions on Fig. 3b,d; [30] reports elevated ribbons, the paper dark contrast.
- C-03: (ηn*)³φn does not conserve momentum; a conjugate on φn is probably missing.
- C-04: 4/7 harmonics do not require the lock-in coupling. C-05: asserted.
- D-05: tangent convention unstated. D-07: avoiding the FFT does not remove the window tradeoff.
- Cosmetic: "2H-NbS2" on p. 8; SI Note 4 cites Fig. 3g for the vortices of Fig. 3h; Tc given as about 6.4 K and 6.2 K; [22] concerns LaTe1.95 and CeTe2 [C-011]; [38] is McMillan's Tc paper [C-014], the tunneling model being [C-013]; [15] is Advanced Materials Letters (2019), not Applied Materials Letters (2018) [C-012].

## 6. References

[27] supports the gap comparison; [29] contradicts it (preprint version read); [28] has no 4H data; [30] and [31] support strain-induced stripes in 2H, at small strain; [17] is cited as background although its disorder finding bears on the comparison; [38] and [22] are miscited. [19] and [27] were read as abstracts only. References [1]-[16], [18], [20], [21], [23], [25], [26], [32]-[37], [39] and [41] were not read.

## 7. Methods

Low-temperature spectroscopy and atomic imaging are of good quality, and the Bragg-vector control for the vortices is a strength. Gaps: no counts of crystals, areas or spectra; no parameters or noise floor for the wave-vector algorithm; unmatched growth; no data or code statement. A later preprint on the same data (arXiv:2610.10255) adds synthetic benchmarks and strain maps [C-007]; it is not independent evidence.

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. Characterize stacking order and disorder of the crystals measured; compare matched growths (I-2).
2. Give the wave-vector noise floor and the full strain tensor on the 1Q/3Q field (I-1).
3. Derive the two material points of the GL diagram from measured quantities (I-3).
4. Winding numbers, amplitude maps and slip widths on several fields (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: stacking alone transforms both orders | established in part |
| E-02: clean, intrinsic tuning route | established in part |
| A-01: superconductivity reshaped by stacking | established in part |
| A-02: multiband pairing in both | established |
| B-01: two CDW states in 4Ha | established |
| B-04: no measurable strain correlation | established in part |
| D-01: phase-resolved analysis | established |
| D-02: vortices bound to boundaries | established in part |
| D-03: 2π slips as coexistence mechanism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Superconductivity differs between the two samples | 2 | Partially Supported | Major | Medium |
| A-02 | Multiband pairing in both | 1 | Supported | none | Medium |
| A-03 | Two-step gap in 4Ha | 1 | Supported | none | High |
| A-04 | 4Ha gap values | 2 | Partially Supported | Minor | High |
| A-05 | Agreement with bulk probes | 1 | Contradicted | Minor | High |
| A-06 | 2H gap values | 1 | Partially Supported | Minor | Medium |
| A-07 | Reduced energy scales in 4Ha | 2 | Partially Supported | Major | Medium |
| A-08 | 2H gap ratio | 1 | Contradicted | Minor | High |
| A-09 | Selective suppression on one sheet | 2 | Unsupported | Minor | Medium |
| A-10 | Field suppression near 4 T | 1 | Supported | none | Medium |
| B-01 | Two CDW patterns coexist | 2 | Supported | none | High |
| B-02 | Incommensuration 0.021 | 1 | Supported | none | Medium |
| B-03 | 1Q peak at 2/7 | 1 | Partially Supported | Minor | Medium |
| B-04 | No measurable strain correlation | 2 | Partially Supported | Major | High |
| B-05 | Flat terraces | 1 | Supported | none | High |
| B-06 | Bragg variations follow 2H domains | 1 | Partially Supported | Minor | Medium |
| B-07 | Gradual 3Q to 1Q crossover | 1 | Supported | none | Medium |
| C-01 | First-order 1Q-3Q transition | 2 | Supported | none | Medium |
| C-02 | 2H deeper in 3Q region | 2 | Unsupported | Major | Medium |
| C-03 | Coupling term allowed | 1 | Contradicted | Minor | High |
| C-04 | Origin of 4/7 peaks | 2 | Partially Supported | Minor | Medium |
| C-05 | Im terms do not matter | 1 | Unsupported | Minor | Medium |
| C-06 | Model explains observed coexistence | 2 | Unsupported | Major | Medium |
| C-07 | Diagram obtained from these energies | 1 | Contradicted | Minor | High |
| D-01 | Phase-gradient mapping | 2 | Supported | none | Medium |
| D-02 | Vortices at boundaries | 2 | Partially Supported | Major | Medium |
| D-03 | 2π slips as coexistence mechanism | 2 | Partially Supported | Major | Medium |
| D-04 | Not lattice dislocations | 1 | Supported | none | Medium |
| D-05 | Chirality rule | 2 | Partially Supported | Minor | Low |
| D-06 | Histogram shows 3Q incommensurability | 1 | Supported | none | Medium |
| D-07 | No q-resolution limit | 2 | Unsupported | Minor | Medium |
| E-01 | Stacking alone transforms both orders | 3 | Partially Supported | Major | Medium |
| E-02 | Clean intrinsic tuning route | 2 | Partially Supported | Major | Medium |
| E-03 | General strategy | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Soumyanarayanan et al., Quantum phase transition from triangular to stripe charge order in NbSe2, PNAS 110, 1623 (2013) | full_text | corrected |
| C-002 | Zhou et al., Nodeless two-gap superconductivity revealed by low-temperature specific heat and lower critical field in 4Ha-NbSe2, Phys. Rev. B 111, 024513 (2025) | abstract | confirmed |
| C-003 | Islam et al., Pressure-induced enhancement of superfluid density in transition metal dichalcogenides with and without charge density wave, Phys. Rev. Research 7, 013324 (2025) | full_text | confirmed |
| C-004 | von Rohr et al., Unconventional scaling of the superfluid density with the critical temperature in transition metal dichalcogenides, Sci. Adv. 5, eaav8465 (2019) | full_text | confirmed |
| C-005 | Patra et al., Ising superconductivity in bulk layered noncentrosymmetric 4H-NbSe2, Phys. Rev. Lett. 135, 216002 (2025) | full_text | confirmed |
| C-006 | Martino et al., Towards atomically-thin regime in bulk 4H-NbSe2 with interlayer disorder, npj 2D Mater. Appl. 10, 23 (2026) | full_text | confirmed |
| C-007 | Yang, Sajan et al., Mapping strain and spatial-modulation phase from local wave vectors in scanning tunneling microscopy, arXiv:2610.10255 (2026) | full_text | confirmed |
| C-008 | Moncton, Axe, DiSalvo, Study of superlattice formation in 2H-NbSe2 and 2H-TaSe2 by neutron scattering, Phys. Rev. Lett. 34, 734 (1975) | abstract | confirmed |
| C-009 | Gao et al., Atomic-scale strain manipulation of a charge density wave, PNAS 115, 6986 (2018) | full_text | confirmed |
| C-010 | Zhou et al., Structures, charge density wave, and superconductivity of noncentrosymmetric 4Ha-NbSe2, Phys. Rev. B 108, 224518 (2023) | abstract | confirmed |
| C-011 | Shin et al., Electronic structure and charge-density wave formation in LaTe1.95 and CeTe2.00, Phys. Rev. B 72, 085132 (2005) | abstract | confirmed |
| C-012 | He et al., Review of nanoscale layered transition metal chalcogenide superconductors, Advanced Materials Letters (2019) | abstract | confirmed |
| C-013 | McMillan, Tunneling model of the superconducting proximity effect, Phys. Rev. 175, 537 (1968) | abstract | confirmed |
| C-014 | McMillan, Transition temperature of strong-coupled superconductors, Phys. Rev. 167, 331 (1968) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data or code; values from figures were read by eye.
- [29], [28], [30], [31] and [24] were read as arXiv versions; [19], [27], [40], [22], [15] and McMillan's two papers as abstracts.
- The GL check reimplements the printed equations; the authors' code was not available.
- Every source the review relies on was opened at the level shown in Appendix B; some only as abstracts.
- References not listed in section 6 were not read ([2], [4], [34] and [35] had their records looked up; no finding rests on them); the space-group description and Fig. 1 structures were not checked against a source.
- The novelty of the wave-vector method was not tested against the literature.
