# Review of "Termination-selective Kondo hybridization of topological surface states in CeCuAs2"

| | |
|---|---|
| Paper | arXiv:2611.15022v1 (11 Nov 2026) |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2611.15022v1), fetched 2026-12-19 |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6); phase 7: effort 10 (numeric reasoning_effort), the value the environment showed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplemental Material [37] (Figs. S2–S4, sample characterisation, calculation details and the minimal hybridization model) was not available; the references [23], [24], [36] could not be opened (publisher pages blocked) and are unverified. Claims whose evidence is only in those items are Cannot Evaluate (A-06, E-01, E-02); Phase 7 was done in a separate context, and the sources it opened are listed in Appendix B.

## 1. Summary

The paper reports ARPES on cleaved CeCuAs2 that shows two classes of low-energy spectra, assigns them to As1 and CeAs2 terminations by comparison with core-4f DFT, finds a Dirac-like branch and an enhanced near-E_F Ce 4f signal (identified by Ce 4d→4f resonance at 121 eV) on one class, and reports that the 4f and an adjacent "Dirac" ROI grow on cooling from 180 to 10 K, while a reference ROI does not. From this it concludes spectroscopic evidence for termination-selective f–Dirac hybridization. What stands: two distinct surface classes, the resonant identification of near-E_F 4f weight, the absence of a Dirac-like crossing on the other class, and the plotted growth of the ROI intensities on cooling (a bound on Fermi-edge broadening, about 1.1–1.2× against the observed 3.2×, shows the f-ROI growth is not an edge artefact). What does not: the As1/CeAs2 labels rest on a qualitative match with free energy offsets and no independent termination probe; the topological origin of the branch is not shown (no spin texture, no E_F crossing count, topology computed without 4f); no hybridization signature (gap, kink, renormalisation) is measured; the "Dirac region" growth can be accounted for by 4f tail weight in a neighbouring ROI; and no temperature series on the other termination tests selectivity. The most important single reason: the paper infers hybridization of the 4f states with a topological branch from intensity growth in two adjacent regions, without a hybridization signature or a control on the other surface.

**In plain language.** The authors cleaved a crystal and found two kinds of surface with different electronic spectra. On one kind they saw a cone-like band and a localised-electron (4f) signal, and both grew stronger as the sample cooled. They conclude the localised electrons mix with the cone-like band, and that the surface layer decides this. The spectra and the growth on cooling look real, but the labels of the two surfaces, the topological nature of the band, and the mixing itself are not shown directly, and the other surface was not followed with temperature.

## 2. What the paper establishes

- Two distinct low-energy FS patterns were measured on cleaved crystals (A-02, with the caveat of different photon energies) and a Dirac-like branch is not seen on one of them (B-06).
- The calculated bulk bands, with 4f in the core, carry a strong Z₂ index (B-01, consistent with [23], which was not opened).
- A near-E_F peak at about −0.03 eV is Ce 4f-derived by its resonant enhancement at 121 eV against 114 eV, standard 4d→4f practice (C-01), and the near-E_F 4f weight differs sharply between the two surface classes while the Ce band near −0.25 eV is strong in both (C-04, C-05).
- The weakly dispersive near-E_F feature and the momentum modulation of the 4f weight are visible (B-04, C-06).
- On cooling, the f-ROI, the Dirac ROI and a reference ROI change by about 3.2×, 1.6× and 1.1× (Fig. 4d, read ±0.05) (D-01). The f-ROI growth is not an edge-broadening artefact (bound 1.1–1.2×; D-03). The methods are standard for a Ce resonance study: 4d–4f resonance, high-vacuum cleave at low temperature, and a stated reference region (Topic 5, Topic 6).

## 3. Main problems

### 3.1 Critical

None. No headline claim is judged to fail in every narrower form.

### 3.2 Major

#### I-1: The As1/CeAs2 labels are not independently established (A-03)

The termination assignment is a two-way choice between a pair of qualitatively matched FS images. Measured As1 is a small pocket (about 0.1 Å⁻¹) where the calculated As1 map has a larger pocket and arcs to the zone boundary; the measured CeAs2 ring (radius about 0.45 ± 0.05 Å⁻¹) has no evident counterpart in the calculated CeAs2 map (Fig. 1, p. 2). The calculations use Ce 4f in the core and termination-specific rigid offsets whose values and reference bands are not given; the two measured maps use different photon energies (85 and 88 eV) on different cleaves; no independent probe of the surface layer is shown, and the photon-energy data (Figs. S2–S3) were not supplied. The contrast in near-E_F Ce 4f weight between the two classes (Fig. 3b, d) does not select the labels either: the paper says that on As1 resonance still "enhances the Ce-derived emission at higher binding energy" (p. 4), so Ce emission is present on both classes. The paper itself calls the match "self-consistent". What stands is that two distinct surface classes exist. Resolution: an independent termination probe and a quantitative FS comparison with stated offsets.

#### I-2: The topological Dirac character of the branch is not shown (B-03)

The branch is identified by overlay with a surface calculation. No spin texture, no E_F crossing count, no demonstration that the band lies outside the projected bulk continuum (Fig. 2e,f are dense; the Γ–X bulk bands cross E_F, Fig. 2a), and no k_z evidence in the main text. The bulk index was computed with 4f in the core, while the paper's conclusion is that 4f hybridizes with this branch; a hybridizing 4f can change the topology [9, 22]. Square-net structures also support Dirac features without Z₂ topology. Resolution: spin-resolved ARPES and a calculation including the 4f states.

#### I-3: No hybridization signature is measured, and the Dirac-ROI growth has an ordinary explanation (C-07, D-03)

Fig. 3(f) shows an energy–momentum overlap of the branch with the 4f weight and a schematic; no gap, kink, flattening or fit is shown and the energy resolution is not stated. In Fig. 4, the Dirac ROI (about −0.05 to −0.21 eV, |k| ≲ 0.08 Å⁻¹) touches the 4f ROI in the same k window; a 4f-tail fraction of about 27% of its 180 K intensity reproduces the observed 1.6× growth (1 + 2.2x; x = 0.1 gives 1.2, x = 0.4 gives 1.9). The plotted Dirac-ROI growth is a fixed fraction of the f-ROI growth ((D−1)/(f−1) = 0.26–0.29 at every temperature from 110 to 10 K), which tail leakage and shared 4f character both predict, so Fig. 4(d) cannot separate them. The control ROI sits at k ≈ 0.55 Å⁻¹ and different energy, so it does not constrain this. The argument that a hybridized state "naturally contains a 4f contribution" assumes the hybridization it is meant to show. Resolution: peak-area and width of the Dirac band from MDC fits versus temperature, spectra divided by the resolution-convoluted Fermi function, varied ROI size, and a hybridization gap or kink with a size.

#### I-4: Termination selectivity and "control" are not tested (D-04, D-05)

The temperature series exists only for the CeAs2-class surface; the other class has one temperature (10 K) and no Dirac-like branch, so selectivity of the temperature evolution cannot be established and no experiment tunes the termination. What stands in a narrower form: a termination-dependent near-E_F 4f weight at 10 K and its growth on cooling on one surface class. Resolution: the same series on the As1 class and a deliberate termination preparation.

## 4. Minor and cosmetic points

- A-01, A-04, B-05, C-02, C-08: the supporting evidence is in the unsupplied Supplemental Material (crystal quality, offset values, k_z data, CEF assignment, minimal model).
- A-02: "reproducibly" without a cleave count; the two classes are shown at different photon energies.
- A-05: the cleavage plane is asserted, without a cleavage-energy calculation.
- A-06, E-01, E-02: the cited sources [24], [36], [23] could not be opened (Cannot Evaluate); the titles of the records agree with the statements.
- B-02: E_D ≈ 0.1 eV is read from a second-derivative image with no uncertainty or fit.
- C-03: "quasiparticle band" is an interpretation; the near-E_F 4f peak is shown, its dispersion hardly.
- D-02: the f-ROI rises most steeply between about 110 and 70 K; a crossover "at 90 K" is not located; [44] reports a gradual growth from 190 K rather than a slope-change crossover.
- D-06: the outlook sentence has no support.
- Fig. 4(b) shows a larger ΔI change at about −0.25 eV than near E_F; it is not discussed.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run is automated.

## 6. References

- [44] (full text, C-003): supports tracking T-dependent 4f weight and shows the Fermi-function division the paper does not state; it reports a gradual onset, not a slope-change crossover (Supports in part for D-02).
- [23] (C-004), [24] (C-005), [36] (C-006): records match; contents not opened (publisher pages returned 403). A-06, E-01, E-02 are marked accordingly.
- [16] (C-007) was used only as an unverified benchmark in the checklist.
- [20] (C-008, opened in Phase 7; the earlier description of it as a Ce/Yb system was wrong and is corrected; the source studies EuRh2Si2) identifies hybridization of Dirac-like bands with 4f states by measured gaps and 4f admixture; [9] (C-009) and [22] (C-010, abstract) show that in model Kondo insulators the topology arises from the f–d hybridization (supports in part, I-2). [17] (C-011) and [43] (C-012) are record-only.

## 7. Methods

Sound: cleave at low temperature in high vacuum, the 4d→4f resonance pair, three ROIs including a reference ROI, ΔI map and raw spectra beside the derivative image. Gaps: resolution, polarisation, cleave counts, ROI boundaries, error-bar origin, Fermi-function treatment, offsets, independent termination probe, spin-resolved data, a temperature series on the control surface (Topics 1–9).

## 8. What would settle the open questions

Most decisive first; the first three are the smallest set that would resolve the Major findings:

1. The temperature series on the As1-class surface, with ROI boundaries, resolution and Fermi-function division stated (I-3, I-4).
2. An MDC-based analysis of the Dirac branch (position, width and area) against temperature, and a measured hybridization gap or kink with a size compared to a model including 4f (I-3).
3. An independent identification of the surface layer and the offsets used (I-1).
4. Spin-resolved ARPES and an E_F crossing count for the branch; a surface calculation with 4f included (I-2).
5. The Supplemental Material (Figs. S2–S4, the model) for the Cannot Evaluate claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: assignment to As1 and CeAs2 terminations | established in part |
| B-03: Dirac surface state associated with the nontrivial bulk topology | established in part |
| C-01: resonant photoemission identifies the 4f character | established |
| D-01: 4f and Dirac regions gain weight on cooling, reference region changes less | established |
| D-04: spectroscopic evidence for termination-selective f–Dirac hybridization | established in part |
| D-05: surface termination as a means of controlling Kondo–topology interplay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-quality single crystals of CeCuAs2 were grown using a Bi-flux met… | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | we reproducibly observed two distinct classes of Fermi-surface (FS) pa… | 1 | Partially Supported | Minor | Medium |
| A-03 | Two distinct surface electronic structures are assigned to the As1 and… | 2 | Partially Supported | Major | Medium |
| A-04 | For each termination, the same offset was used in the Fermi-surface an… | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | The relatively weak bonding between the Ce-containing block and the As… | 1 | Unsupported | Minor | Medium |
| A-06 | Previous hard x-ray photoelectron spectroscopy (HAXPES) measurements h… | 1 | Cannot Evaluate | Minor | Low |
| B-01 | The SOC-induced global gap and the strong topological indices (ν1, ν2,… | 1 | Supported | none | Medium |
| B-02 | a Dirac-like branch is resolved together with additional surface state… | 2 | Partially Supported | Minor | Medium |
| B-03 | On CeAs2, a Dirac surface state associated with the calculated nontriv… | 2 | Partially Supported | Major | Medium |
| B-04 | A weakly dispersive feature, highlighted by the green dashed line, is … | 1 | Supported | none | Medium |
| B-05 | Several CeAs2-derived features retain approximately fixed in-plane mom… | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | No corresponding Dirac-like crossing is resolved near EF in the measur… | 1 | Supported | none | Medium |
| C-01 | Resonant photoemission identifies the low-energy 4 f character | 1 | Supported | none | Medium |
| C-02 | reveals crystal-field-related fine structure in the energy range trave… | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | The combined momentum-resolved and resonant evidence identifies a 4 f … | 2 | Partially Supported | Minor | Medium |
| C-04 | On As1, resonance enhances the Ce-derived emission at higher binding e… | 1 | Supported | none | Medium |
| C-05 | demonstrates the sensitivity of the 4 f spectral function to the termi… | 2 | Supported | none | Medium |
| C-06 | The low-energy 4 f weight is strongly modulated in momentum in the reg… | 1 | Supported | none | Medium |
| C-07 | this spectral structure supports hybridization between the topological… | 2 | Partially Supported | Major | Medium |
| C-08 | the Dirac-derived branch acquires 4 f character, accompanied by moment… | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | On cooling, the 4 f and Dirac regions both gain spectral weight, where… | 1 | Supported | none | Medium |
| D-02 | The change in slope of the 4 f -region intensity around 90 K identifie… | 2 | Partially Supported | Minor | Medium |
| D-03 | Its cooling-induced enhancement is therefore a spectroscopic signature… | 2 | Partially Supported | Major | Medium |
| D-04 | these observations provide spectroscopic evidence for termination-sele… | 3 | Partially Supported | Major | Medium |
| D-05 | Our results identify surface termination as a microscopic means of con… | 2 | Partially Supported | Major | Medium |
| D-06 | opening a route to engineer correlated surface quasiparticles in Ce-ba… | 1 | Unsupported | Minor | Medium |
| E-01 | Transport measurements and electronic structure calculations have moti… | 1 | Cannot Evaluate | Minor | Low |
| E-02 | large negative magnetoresistance and spin-glass-like behavior below T … | 1 | Cannot Evaluate | Minor | Low |

Counts: 8 Supported, 10 Partially Supported, 2 Unsupported, 0 Contradicted, 8 Cannot Evaluate (28 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hasan and Kane, Rev. Mod. Phys. 82, 3045 (2010) | full_text | confirmed |
| C-002 | Damascelli, Hussain and Shen, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |
| C-003 | Q. Y. Chen et al., Phys. Rev. B 96, 045107 (2017) (paper's ref. [44]) | full_text | confirmed |
| C-004 | L. Chen et al., The Innovation Materials 1, 100011 (2023) (ref. [23]) | metadata | unverified |
| C-005 | S. Datta et al., Appl. Phys. Lett. 123, 201902 (2023) (ref. [24]) | metadata | unverified |
| C-006 | S. Datta et al., J. Phys.: Conf. Ser. 2164, 012044 (2022) (ref. [36]) | metadata | unverified |
| C-007 | J. Kim et al., Phys. Rev. B 90, 075131 (2014) (ref. [16]) | metadata | unverified |
| C-008 | M. Höppner et al., Nat. Commun. 4, 1646 (2013) (ref. [20]) | full_text | corrected |
| C-009 | M. Dzero et al., Phys. Rev. Lett. 104, 106408 (2010) (ref. [9]) | full_text | confirmed |
| C-010 | M. Dzero et al., Phys. Rev. B 85, 045130 (2012) (ref. [22]) | abstract | confirmed |
| C-011 | S. Patil et al., Nat. Commun. 7, 11029 (2016) (ref. [17]) | metadata | unverified |
| C-012 | S. Danzenbächer et al., Phys. Rev. Lett. 107, 267601 (2011) (ref. [43]) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material [37] was not supplied (no ancillary files on arXiv). Fig. S2–S4, the sample characterisation, the offsets, the calculation inputs and the minimal hybridization model could not be assessed (A-01, A-04, B-05, C-02, C-08 are Cannot Evaluate).
- Refs. [23], [24], [36] and [16] could not be opened; publisher hosts returned HTTP 403 in this run. Refs. [17] and [43] were record-checked only. A-06, E-01 and E-02 are Cannot Evaluate, and B-01 rests on the paper's own Fig. 2(a) at Medium confidence.
- Values read off figures are read from 300–400 dpi crops with reading uncertainties of about ±0.05 (Fig. 4d) and ±0.03 Å⁻¹ (Fig. 1); ROI boundaries were read from Fig. 4(a) and are not stated by the paper.
- The Fermi-edge bound (D-03) assumes a flat spectral function in the ROI; the 4f-tail estimate treats the tail fraction x as unknown (a sweep is given) because the energy resolution is unstated.
- The photoelectron mean free path at 121 eV used in D-04 is general knowledge not checked in this run.
- No raw data are available, so the ROI analysis could not be repeated; the review works from the plotted values.
