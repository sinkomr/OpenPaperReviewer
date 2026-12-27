# Review of "Moiré-Induced Interlayer Electron-Phonon Coupling in Graphene/hBN Superlattices"

| | |
|---|---|
| Paper | arXiv:2611.31896, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a sharp Fano-like photocurrent peak near 102 meV, the energy of the hBN out-of-plane optical phonon, in a gated ABC trilayer graphene/hBN moiré device and in a twisted bilayer device, and models its width and energy as coupling to moiré electron-hole pairs. The peak, its gate-dependent width and energy, and its absence in one moiré-free comparison are shown. The claim to be the first observation does not stand: a 2022 study of the same kind of device (C-001) reported a sharp 102 meV peak and attributed it to interlayer electron-phonon coupling. The mechanism claims hold in narrower form: the dependence on displacement field shows coupling to electrons, but the model's overall scale is fitted and not reported, the hBN branch that absorbs out-of-plane infrared light at this energy is not addressed, and the monolayer data are in a supplement that was not available.

**In plain language.** The researchers shone infrared light on stacked sheets of carbon and boron nitride and saw a narrow signal from a vibration of the boron nitride. The signal is real and changes with applied voltage. It is not the first time it has been seen. The explanation offered is plausible, but other explanations have not yet been ruled out.

## 2. What the paper establishes

- A clear photocurrent peak at the hBN out-of-plane optical phonon energy in the moiré TLG device and a tBLG device (B-01).
- A sharp, asymmetric feature near 102 meV in the moiré TLG/hBN device, fitted with a Fano form (C-01), with width and energy that vary with D beyond the plotted error bars (C-03, C-04).
- The feature is absent in the one moiré-free spectrum shown (B-03) and is the largest feature in one tBLG device with the Fermi level in either moiré gap (F-06).
- A moiré continuum calculation in which width and energy vary with D and λM (F-01, F-02), with a momentum selection rule for the moiré-only transitions (D-04).
- The bare phonon energy used agrees with earlier values (D-06), and the extra width is of the same order as intralayer phonon broadening in graphene (E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The observation is not the first (G-01)

Yang, Chen, Han et al. (Science 2022, preprint read, C-001) show FTIR photocurrent spectra of an ABC TLG/hBN moiré device with a sharp peak near 102 meV at several displacement fields, including −0.38 and −0.71 V/nm, and state that it is caused by interlayer electron-phonon coupling between hBN and graphene. The paper does not cite it. The word "first" is contradicted. What stands is the report of the resonance without that word (p. 2), with the line-shape analysis, the D dependence of the fitted width and energy, the model and the tBLG device. It is rated Major, not Critical, because that narrower statement survives; it does not by itself weaken the physics. The paper should remove "first", cite the earlier work and say whether any spectra are shared with it.

#### I-2: The mode's optical activity and its attribution to the moiré are not isolated (B-04, E-01)

Bulk hBN has an out-of-plane branch (A2u) that absorbs infrared light polarized along the c-axis (C-002), with c-axis TO and LO near 760 and 825 cm⁻¹ (94 and 102.3 meV; C-003). The paper states in-plane polarization but not the incidence geometry, numerical aperture or hBN thicknesses. The moiré-free comparison argues against direct absorption only if it matches in these respects. D dependence shows the mode is coupled to gate-tunable electrons; it does not show whether zone folding, moiré hybridization or a direct field gives it optical weight. Matched controls and polarization- and angle-resolved spectra would decide it.

#### I-3: The continuum in the Fano resonance is not shown to be flat-band (C-02)

In the paper's own Fig. 2(b) the flat-band transition I1 and the transitions I2 and I3 carry almost no dipole strength at 102 meV; page 5 places the dominant resonances below the phonon energy. I3 does keep coupling strength at 102 meV (Fig. 2(c)), but starts from a dispersive band and has almost no dipole there. A decomposition of the computed response at 102 meV is needed.

#### I-4: The model comparison does not fix the size of the coupling (D-01, E-03)

The fitted scale η is not reported, and γ0, E0 and a D to Δ conversion also enter. The reviewer's rough golden-rule estimate (claim D-01; assumed moiré potential 10–30 meV and decay length 0.045 nm, neither verified here) gives an extra half width of 6×10⁻⁵ to 6×10⁻³ meV against 0.4–0.9 meV measured. This is a flag for an expert, not a proof: it would change if the effective gradient or the density of states is far larger than assumed, or if a long-range field coupling dominates. No non-moiré coupling value is given against which to call the coupling enhanced. Reporting η in physical units would settle the first point.

#### I-5: Generality across stacks (F-04, F-05)

The MLG/hBN spectra and λM trend are only in the unavailable supplement. The tBLG evidence is one device with unknown hBN alignment and no control.

## 4. Minor and cosmetic points

- The Fig. 1(b) caption calls the ZO mode silent in infrared without the in-plane condition the text gives (A-03).
- The energy-shift panel of Fig. 3(a) shows shifts at 10–11 nm as large as at 14.5 nm, against the sentence that the shift reduces at small λM (F-03).
- The calculation misses the fitted values at the ends of the D range (D-07).
- "One unknown parameter" understates the inputs to the data comparison (D-05).
- Dominance of the moiré-only transitions is plotted for I1–I4 at one Δ only, and I1 and I2 have similar peak heights (D-02, D-03).
- A wider tBLG line (1.8 and 1.2 meV) is not by itself stronger coupling, since disorder, joint density of states and bare width can differ between devices (F-08).
- "2–3 times" uses the 1.8 meV value and not the 1.2 meV one (F-07).
- The explanation of the peak-like shape depends on a missing figure (C-05); the bilayer null of ref. [41] could not be checked (B-05).
- The outlook on quantum phenomena and phonon lasers has no estimate (G-02, G-03).

## 5. Concerns raised at intake

None: standard review.

## 6. References

[51], cited for silence, supports it only under in-plane polarization and reports an infrared-active out-of-plane mode. [59]–[61] support the phonon energy, [54] and [62] the intralayer comparison, [11] a period of 15 nm. [52] and [41] could not be settled from abstracts; [33] and [63] support their use in part. Refs. [39], [40] and [64] support theirs at abstract level.

## 7. Methods

Sound: a moiré-free comparison was measured, the line is clear, fits are overlaid on data, and width and energy are computed from one model. Gaps: resolution, geometry, normalization and temperature are not in the main text; background removal is only in the supplement; device counts are not given; no data or code statement.

## 8. What would settle the open questions

1. Cite the 2022 observation, drop "first" and state what is new (resolves I-1).
2. Polarization- and incidence-angle-resolved spectra, and moiré-free controls with matched hBN, contacts, D and doping.
3. Report η with units and compare it with a first-principles gradient of the interlayer potential.
4. Decompose the computed response near 102 meV by transition, and compute a direct-absorption or zone-folding alternative.
5. Supply the supplement with MLG/hBN data, raw spectra, background procedure and resolution.
6. For tBLG, measure with the Fermi level outside the gaps and model the coupling.

There is no Critical finding; items 2–4 are the most decisive for the Major ones on mechanism.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: hBN ZO phonon detected as a peak | established |
| C-02: Fano interference with flat-band excitations | established in part |
| D-01: model shows the moiré role quantitatively | established in part |
| E-01: D dependence shows continuum coupling, not zone folding | established in part |
| E-03: substantial moiré enhancement | established in part |
| F-05: similar resonances in other stacks | established in part |
| G-01: first direct observation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Out-of-plane motion modulates moiré potential | 1 | Supported | none | Medium |
| A-02 | Earlier moiré phonon-coupling results | 1 | Supported | none | Medium |
| A-03 | ZO silent in IR and Raman (caption) | 1 | Contradicted | Minor | High |
| A-04 | Silent under in-plane polarization | 1 | Supported | none | Medium |
| B-01 | ZO phonon seen as photocurrent peak | 2 | Supported | none | Medium |
| B-02 | 14.5 nm aligned device | 1 | Supported | none | Medium |
| B-03 | Peak absent without moiré | 2 | Supported | none | Medium |
| B-04 | Moiré-enabled activation | 2 | Partially Supported | Major | Medium |
| B-05 | No feature in AB bilayer [41] | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Fano line shape | 2 | Supported | none | Medium |
| C-02 | Interference with flat-band excitations | 2 | Partially Supported | Major | Medium |
| C-03 | Width and energy tune with D | 2 | Supported | none | Medium |
| C-04 | Trend for D < 0 | 2 | Supported | none | Medium |
| C-05 | Why line stays peak-like | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Model shows moiré role quantitatively | 2 | Partially Supported | Major | Medium |
| D-02 | Moiré-only transitions dominate | 2 | Partially Supported | Minor | Medium |
| D-03 | Group contrast I1–I4 | 1 | Partially Supported | Minor | Medium |
| D-04 | Momentum selection rule | 1 | Supported | none | High |
| D-05 | One unknown parameter | 1 | Partially Supported | Minor | Medium |
| D-06 | Bare energy matches literature | 1 | Supported | none | High |
| D-07 | Good fit-model agreement | 2 | Partially Supported | Minor | High |
| E-01 | Continuum coupling, not zone folding | 2 | Partially Supported | Major | Medium |
| E-02 | Width comparable to intralayer | 2 | Supported | none | Medium |
| E-03 | Substantial moiré enhancement | 2 | Partially Supported | Major | Medium |
| F-01 | λM tunes coupling (calc.) | 2 | Supported | none | High |
| F-02 | Broadening falls at small λM | 2 | Supported | none | Medium |
| F-03 | Energy shift falls at small λM | 2 | Contradicted | Minor | Medium |
| F-04 | MLG/hBN λM trend | 2 | Cannot Evaluate | Major | High |
| F-05 | Similar resonances in other stacks | 2 | Partially Supported | Major | Medium |
| F-06 | tBLG gap spectra phonon-dominated | 2 | Supported | none | Medium |
| F-07 | tBLG width 2–3 times larger | 2 | Partially Supported | Minor | High |
| F-08 | Stronger coupling in tBLG | 2 | Unsupported | Minor | Medium |
| G-01 | First observation | 3 | Partially Supported | Major | High |
| G-02 | Pathway to phenomena and devices | 2 | Unsupported | Minor | High |
| G-03 | Easier phonon lasing | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Yang, G. Chen, T. Han et al., Spectroscopy signatures of electron correlations in a trilayer graphene/hBN moiré superlattice, Science 375, 1295 (2022); arXiv:2202.12330 | full_text | confirmed |
| C-002 | R. Geick, C. H. Perry, G. Rupprecht, Normal modes in hexagonal boron nitride, Physical Review 146, 543 (1966) | abstract | confirmed |
| C-003 | J. D. Caldwell, A. V. Kretinin, Y. Chen et al., Sub-diffractional volume-confined polaritons in the natural hyperbolic material hexagonal boron nitride, Nature Communications 5, 5221 (2014); arXiv:1404.0494 | full_text | confirmed |
| C-004 | T.-T. Tang, Y. Zhang, C.-H. Park et al., A tunable phonon-exciton Fano system in bilayer graphene, Nature Nanotechnology 5, 32 (2010); arXiv:0907.0419 | full_text | confirmed |
| C-005 | A. B. Kuzmenko, L. Benfatto, E. Cappelluti et al., Gate tunable infrared phonon anomalies in bilayer graphene, Physical Review Letters 103, 116804 (2009); arXiv:0906.2203 | full_text | confirmed |
| C-006 | Z. Li, C. H. Lui, E. Cappelluti et al., Structure-dependent Fano resonances in the infrared spectra of phonons in few-layer graphene, Physical Review Letters 108, 156801 (2012); arXiv:1109.6367 | full_text | confirmed |
| C-007 | J. Serrano, A. Bosak, R. Arenal et al., Vibrational properties of hexagonal boron nitride: inelastic X-ray scattering and ab initio calculations, Physical Review Letters 98, 095503 (2007) | abstract | confirmed |
| C-008 | C. Jin, J. Kim, J. Suh et al., Interlayer electron-phonon coupling in WSe2/hBN heterostructures, Nature Physics 13, 127 (2017) | abstract | confirmed |
| C-009 | H. Hu, X. Yang, F. Zhai et al., Far-field nanoscale infrared spectroscopy of vibrational fingerprints of molecules with graphene plasmons, Nature Communications 7, 12334 (2016) | full_text | confirmed |
| C-010 | S. Jung, M. Park, J. Park et al., Vibrational properties of h-BN and h-BN-graphene heterostructures probed by inelastic electron tunneling spectroscopy, Scientific Reports 5, 16642 (2015) | full_text | confirmed |
| C-011 | N. Li, R. Shi, Y. Li et al., Phonon transition across an isotopic interface, Nature Communications 14, 2382 (2023) | full_text | confirmed |
| C-012 | L. Ju, L. Wang, T. Cao et al., Tunable excitons in bilayer graphene, Science 358, 907 (2017) | abstract | confirmed |
| C-013 | C. Chen et al., Strong electron-phonon coupling in magic-angle twisted bilayer graphene, Nature 636, 342 (2024) | abstract | confirmed |
| C-014 | J. Birkbeck, J. Xiao, A. Inbar et al., Quantum twisting microscopy of phonons in twisted bilayer graphene, Nature 641, 345 (2025) | abstract | confirmed |
| C-015 | Y. Cao, J. Luo, V. Fatemi et al., Superlattice-induced insulating states and valley-protected orbits in twisted bilayer graphene, Physical Review Letters 117, 116804 (2016) | abstract | confirmed |
| C-016 | G. Chen, A. L. Sharpe, P. Gallagher et al., Signatures of tunable superconductivity in a trilayer graphene moiré superlattice, Nature 572, 215 (2019); arXiv:1901.04621 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material (URL placeholder, no arXiv ancillary files) was not available.
- [52], [41], [33], [39], [40], [64] and Geick (C-002) were read as abstracts only; the 2022 study was read as a preprint. Citation verification "all" covers the sources the review relies on, several at abstract level.
- References on the background list were not record-checked.
- The order-of-magnitude estimate in I-4 rests on recalled parameter values.
- No raw data or code were available.
