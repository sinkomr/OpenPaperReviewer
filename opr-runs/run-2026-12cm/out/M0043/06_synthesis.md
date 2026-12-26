# Review of "Valley- and layer-coherent excitonic complexes in natural MoTe2 bilayer"

| | |
|---|---|
| Paper | arXiv:2612.37866v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gate- and field-dependent reflectance and PL of a natural MoTe2 bilayer and finds two resonances, HB and HT, that appear only when electrons populate both layers. It assigns them to layer- and valley-coherent six-body hexcitons, made possible by interlayer hybridization of the photoexcited electron. The observation is well supported: it shows up in reflectance and PL, responds to the displacement and magnetic fields, and has no counterpart in an 8 degree twisted bilayer. The assignment is a plausible hypothesis that has not been tested quantitatively: no calculation of the complexes is presented, the coupling strength is cited to unpublished work, and the valleys occupied by the resident electrons are inferred from optical data that cannot locate them.

**In plain language.** Shining light on a two-atom-layer-thick crystal filled with electrons produces two new colour features when both layers hold electrons. That part is convincing. The explanation, that one light-created particle grabs one electron from each layer at once, fits but has not yet been calculated or directly tested. Some supporting numbers depend on assumptions the paper does not check.

## 2. What the paper establishes

- HB and HT exist on the electron side at low displacement field and need electrons in both layers (C-01), in reflectance and PL (A-03).
- The bilayer has a bright, narrow lowest optical transition (A-02), and at large field behaves like a monolayer on both sides (B-01).
- The hole side is consistent with intralayer physics and negligible valence hybridization (B-02, B-03, B-04).
- At 4 T the low-density singlet and triplet lines separate by helicity (D-02), and HB is seen in one helicity only (D-01), which indicates a strongly spin-polarized electron sea within the paper's assignment (D-04).
- The gate calibration recomputes correctly (A-05).
- The hole-side comparison and the twisted-bilayer device are good controls (Topic 3).

## 3. Main problems

### 3.1 Critical

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The six-body, two-layer assignment is not tested (C-03, E-02, E-06, E-05)

The data show that the second layer is required. They do not count the electrons bound to one exciton. No energy, wavefunction or oscillator-strength calculation for HB or HT is given, although the author contributions mention a theoretical model. A competing account, in which one bound electron does the dressing and the other layer acts through interlayer interaction (an effect the paper itself invokes for the spectator exciton), and dressing by electrons in other valleys are not tested. A shift alone would explain HB but not the second branch, HT. The field selection rules (Fig. 4) agree with the hexciton picture but fix spin character, not the number of electrons. Control of "which layer and spin flavors participate" (E-05) and the priority claim (E-06) inherit this. Sources: hexcitons are established for monolayers, not bilayers [C-009]; a concurrent study models bilayer polarons differently, mainly on the hole side [C-001].

What would resolve it: a few-body calculation of the two-layer complex that gives the HB and HT energies, field dependence and g-factors, compared with the alternatives.

#### I-2: The dependence on the minority-layer density is not isolated (C-02)

Fig. 3a is a displacement-field sweep at one total density, about 3.2e12 cm^-2. At fixed total density, nmin, |nB - nT| and |D| are tied together, and layer symmetry alone makes the spectrum even in D. The change in density dependence once the second layer fills (Figs. 1f, 3a) shows that this layer matters, not that nmin alone sets the shifts. A map over (n, D), replotted against nmin, would settle it.

#### I-3: Carrier valleys and layer character are inferred from optics (A-01, A-04, E-01)

Narrow lines and matching reflectance and PL show a direct optical gap. They do not show a direct electronic gap or locate the doped electrons. The cited Robert et al. compute an indirect electronic gap for the bilayer [C-003]; Froehlicher et al. lean towards a slightly lower indirect optical gap at room temperature [C-004]; Lezama et al. conclude it is direct [C-002]. The concurrent study states that the electrons mainly occupy Q valleys [C-001], which is its interpretation and is also unmeasured. Q-valley states are strongly layer-hybridized, so this bears directly on "electrons retain a well-defined layer index". The paper's DFT figure shows only the neighbourhood of K.

What would resolve it: the degeneracy of the electron Fermi sea from magneto-oscillations or compressibility, or a full-zone band calculation.

#### I-4: The two-electron composition of HT is only partly tested (D-05)

The paper reads the absence of an average blueshift of the two HT branches at 4 T as evidence that only two electrons are bound, "even when the electrons are fully spin-polarized". HB appearing in one helicity only does indicate a strong polarization (D-04), and no blueshift is seen at any density, which disfavours a strongly bound second pair. But the blueshift expected in the four-electron case is not estimated, the polarization is not measured, and the test says nothing about one electron sitting in each layer.

What would resolve it: the computed six- versus ten-body energy difference and the measured polarization.

#### I-5: The spin-orbit splitting estimate does not follow (D-08)

Delta_c = 6 to 8 meV is read from the HB to HT,+ separation. That separation depends on density, and it grows by 2.0 to 2.7 meV from 0 to 8 T, whereas single-particle Zeeman shifts would reduce it by about 1.2 meV (taking the HB g-factor equal to the neutral exciton's). The unexplained shift is comparable to the quoted range or larger, and the HB and HT binding energies need not be equal. The paper calls the estimate rough, which does not cover this.

![HB to HT,+ separation against electron density at five magnetic fields](figures/supp_fig2_hb_ht_splitting.png)

*What to look at: the separation changes with both density and field, so no single value of it is the band splitting. From Supplemental Fig. 2 of Krastilevskiy et al., arXiv:2612.37866v1; CC BY 4.0; cropped, horizontal axis labels omitted (electron density, about 4 to 7.4e12 cm^-2).*

#### I-6: The coupling strength and the origin of the effect (E-03, E-04)

The statement that interlayer coupling far exceeds Delta_c at q ~ 1/aB rests only on unpublished work [50] and cannot be evaluated. The twisted bilayer shows that HB and HT depend on stacking, but twisting changes every interlayer coupling and the valley energies, so it does not isolate conduction-band hybridization. The existing DFT could supply layer weights against momentum.

## 4. Minor and cosmetic points

- B-05: Fig. 2a draws Dc near 0.25 V/nm while the text says about 0.2; Dc depends on density.
- C-04: HB and HT shifts differ by roughly 30% between 4 and 7.4e12 cm^-2.
- C-05: coincidence of PL and reflectance does not prove the absence of phase-space filling.
- C-06: the pinned electron solid is a proposal, not a measurement.
- D-03: HT branches are symmetric at 6-7e12, with the mean 0.25-0.5 meV low at 2.9-5e12 cm^-2.
- D-04: "fully spin-polarized" is not measured. With g = 2.62 the splitting at 4 T is 1.21 meV against about 19 meV needed without interactions (mass 0.62 [C-006]), so the strong polarization that HB helicity indicates relies on a large enhancement, as seen in monolayer MoSe2 [C-005].
- D-06: Supp. Fig. 3 gives g of about -7 to -7.7 at 6-7e12 cm^-2; Fig. 4e shows about -9.4. State the analysis behind Fig. 4e.
- D-07: the g-factor match holds for pure K-point bands. -9.04 uses the upper conduction band alone; if g mixes with band weight (this review's assumption), an evenly hybridized HT electron would give about -6.4, and polaron g-factors can differ from band values [C-005]. The match is suggestive, not a test of hybridization.
- D-09: similar redshifts do not show that filling is absent.
- No data or code availability statement; reference [59] still has a placeholder URL.

## 6. References

[46] supports an optically direct bilayer gap; [47] computes an indirect electronic gap and [48] leans indirect, so the group does not support a settled direct gap. [63] also reports electron-side data and a different view of the electron valleys, beyond the "hole-doped regime" summary in the note added. [17], [40], [43], [54] and [61] support their uses; [45] and [60] support theirs in part, being monolayer frameworks. [50] could not be read. All sources were read as arXiv versions.

## 7. Methods

Optics, calibration and controls are largely sound (Topics 1-3). Gaps: one natural-bilayer device; no uncertainties on energies or densities; undescribed analysis behind the g-factor plots; unmeasured polarization; no calculation of the proposed complexes and no bands away from K; no data statement.

## 8. What would settle the open questions

Smallest set for the main Major findings (there is no Critical one): items 1 to 3.

1. A few-body calculation of HB and HT with interlayer coupling, against the one-bound-electron alternative (I-1, I-4).
2. Valley degeneracy of the electron Fermi sea, or full-zone layer-resolved bands (I-3, I-6).
3. An (n, D) map of HB and HT energies replotted against nmin (I-2).
4. Spin polarization against field and density (I-4).
5. An independent measurement of Delta_c (I-5).
6. A second device and release of spectra and fits.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: direct gap at K | established in part |
| C-01: new resonances with both layers doped | established |
| C-03: concurrent dressing by both layers | established in part |
| E-01: resident electrons keep their layer index | established in part |
| E-02: hybridized electron binds two layers | established in part |
| E-05: field control of layer and spin flavours | established in part |
| E-06: first demonstration | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Direct gap at K | 2 | Partially Supported | Major | High |
| A-02 | Linewidths | 1 | Supported |  | High |
| A-03 | PL matches reflectance | 1 | Supported |  | High |
| A-04 | Only K and K' valleys | 2 | Unsupported | Major | Medium |
| A-05 | Density calibration | 1 | Supported |  | High |
| B-01 | Layer-polarized regime | 1 | Supported |  | High |
| B-02 | No hole hybridization | 2 | Supported |  | Medium |
| B-03 | No interlayer hole trions | 2 | Supported |  | Medium |
| B-04 | Zeeman splitting of the spectator exciton | 1 | Supported |  | Medium |
| B-05 | Critical field value | 1 | Partially Supported | Minor | Medium |
| C-01 | Distinct electron-side resonances | 2 | Supported |  | High |
| C-02 | Shifts set by the minority layer | 2 | Unsupported | Major | Medium |
| C-03 | Concurrent dressing by both layers | 3 | Partially Supported | Major | Medium |
| C-04 | Equal shifts of HB and HT | 2 | Partially Supported | Minor | Medium |
| C-05 | No phase-space filling | 2 | Unsupported | Minor | Medium |
| C-06 | Electron solid at low density | 2 | Unsupported | Minor | Medium |
| D-01 | HB helicity | 2 | Supported |  | Medium |
| D-02 | Singlet and triplet helicities | 2 | Supported |  | High |
| D-03 | Symmetric Zeeman branches | 2 | Partially Supported | Minor | Medium |
| D-04 | Full spin polarization at 4 T | 2 | Partially Supported | Minor | Medium |
| D-05 | Only two electrons in HT | 3 | Partially Supported | Major | Medium |
| D-06 | HT g-factor | 2 | Partially Supported | Minor | Medium |
| D-07 | g-factors match band values | 2 | Partially Supported | Minor | Medium |
| D-08 | Conduction spin-orbit splitting | 2 | Unsupported | Major | High |
| D-09 | Similar redshifts at high field | 2 | Partially Supported | Minor | Medium |
| E-01 | Resident electrons stay in layers | 2 | Partially Supported | Major | Medium |
| E-02 | Hybridized electron binds two layers | 3 | Partially Supported | Major | Medium |
| E-03 | Strength of the coupling at finite momentum | 2 | Cannot Evaluate | Major | High |
| E-04 | Twisted control and origin | 2 | Partially Supported | Major | Medium |
| E-05 | Control of flavours | 2 | Partially Supported | Major | Medium |
| E-06 | Priority | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Ni, E. Dizer, M. Wolf et al., Interlayer Fermi Polarons in Bilayer MoTe2, arXiv:2609.38045 (2026) | full_text | confirmed |
| C-002 | I. G. Lezama, A. Arora, A. Ubaldini et al., Indirect-to-Direct Band Gap Crossover in Few-Layer MoTe2, Nano Letters 15, 2336 (2015) | full_text | confirmed |
| C-003 | C. Robert, R. Picard, D. Lagarde et al., Excitonic properties of semiconducting monolayer and bilayer MoTe2, Physical Review B 94, 155425 (2016) | full_text | confirmed |
| C-004 | G. Froehlicher, E. Lorchat, S. Berciaud, Direct versus indirect band gap emission and exciton-exciton annihilation in atomically thin molybdenum ditelluride (MoTe2), Physical Review B 94, 085429 (2016) | full_text | confirmed |
| C-005 | P. Back, M. Sidler, O. Cotlet et al., Giant Paramagnetism-Induced Valley Polarization of Electrons in Charge-Tunable Monolayer MoSe2, Physical Review Letters 118, 237404 (2017) | full_text | confirmed |
| C-006 | A. Kormányos, G. Burkard, M. Gmitra et al., k·p theory for two-dimensional transition metal dichalcogenide semiconductors, 2D Materials 2, 022001 (2015) | full_text | confirmed |
| C-007 | C. Jiang, F. Liu, J. Cuadra et al., Zeeman splitting via spin-valley-layer coupling in bilayer MoTe2, Nature Communications 8, 802 (2017) | full_text | confirmed |
| C-008 | H. Dery, C. Robert, S. A. Crooker et al., Energy shifts and broadening of excitonic resonances in electrostatically doped semiconductors, Physical Review X 15, 031049 (2025) | full_text | confirmed |
| C-009 | D. Van Tuan, S.-F. Shi, X. Xu et al., Six-Body and Eight-Body Exciton States in Monolayer WSe2, Physical Review Letters 129, 076801 (2022) | full_text | confirmed |
| C-010 | D. Van Tuan and H. Dery, Excitons and trions in monolayer semiconductors with correlated electrons, Physical Review B 108, 085303 (2023) | full_text | confirmed |
| C-011 | P. Kapuściński, A. Delhomme, D. Vaclavkova et al., Rydberg series of dark excitons and the conduction band spin-orbit splitting in monolayer WSe2, Communications Physics 4, 186 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Reference [50] is unpublished and was not read.
- Outside sources were read as arXiv preprints, including those that bear on Major findings; published versions were not opened.
- Values read from plots carry the stated reading uncertainties; peak positions of dispersive lines may differ from fitted energies.
- No raw data are available. No exhaustive search for prior work was made.
- The g-factor mixing estimate, the non-interacting polarization estimate and the refits of the Supp. Fig. 3 curves are this review's calculations with stated assumptions.
