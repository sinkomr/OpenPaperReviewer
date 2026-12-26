# Review of "Period-Engineered HfO2/ZrO2 Nanolaminates for BEOL-Compatible WOx-Integrated Ferroelectric Capacitors"

| | |
|---|---|
| Paper | arXiv:2612.12871v1 |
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

The paper compares a ≈10 nm Hf0.5Zr0.5O2 solid solution (SS) with a 0.5 nm (NL1) and a 1.7 nm (NL2) HfO2/ZrO2 laminate on a WOx-based capacitor stack. The central electrical result holds: PUND on five capacitors per film gives 2Pr of 29.0, 36.1 and 24.5 µC/cm2, with separated distributions. The two laminates differ clearly, so the period matters. What is weaker is reading the NL1 gain over SS as a layering effect alone: the deposition table suggests the SS film may be about 1 nm thicker (the STEM images cannot resolve this), and it starts with the other oxide. The 66% capacitive-window gain rests on one capacitor of each type, and the endurance comparison uses a stress that switches only part of the polarization on one side with an unstated number of devices. The single most important missing item is a measured thickness for the three films.

**In plain language.** The researchers built three kinds of memory capacitor that differ in how two oxides are layered. The finely layered one clearly stored more switchable charge than the mixed one, and the two layered ones clearly differ from each other. It is less certain how much of the gain over the mixed film comes from layering, because the mixed film may have been made a little thicker. Some other comparisons rest on very few devices.

## 2. What the paper establishes

- Polarization and coercive fields of the three films (C-01, C-02, C-05) and a common positive loop offset (C-03). PUND is used to remove leakage and capacitive charge, and spreads and distributions are shown.
- The laminate period affects 2Pr and Ec: NL1 and NL2, with matched start layer and near-equal cycle counts, give 36.1 and 24.5 µC/cm2 (F-01).
- All films keep a polarization window after 1e8 cycles at ±3 V (D-01), with NL2 the steadiest under that protocol (D-03).
- The NL1 film has a main diffraction peak about 10% narrower and a weaker monoclinic shoulder than the SS film (E-01, E-02, E-03).
- The NL1 modulation was not resolved, and grain size could not be ranked consistently; both are reported as such (E-08, E-09).
- Pristine remanence is small (B-06).
- The background statements hold (A-02 to A-06; sources read as abstracts or preprints).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Equal thickness is not shown, so the SS comparison does not isolate layering (A-01)

Table 1 gives SS 55×(1 HfO2 + 2 ZrO2), 165 cycles; NL1 10×(5 + 10), 150; NL2 3×(17 + 34), 153. Its sublayer values imply 0.10 nm per HfO2 cycle and 0.05 nm per ZrO2 cycle, so SS ≈ 55×(0.10 + 0.10) = 11.0 nm, NL1 = 10.0 nm, NL2 = 10.2 nm (assuming the same growth per cycle in the alternating solid solution). No thickness is reported as measured. The STEM images of Fig. 3e, read against their scale bars, give about 11–12 nm for all three (±1 nm): they show no SS excess, and cannot exclude one of 1 nm. SS also begins with HfO2 and the laminates with ZrO2; the starting layer is reported to matter [C-006]. The measured 2Pr differences stand, as does the NL1–NL2 period contrast. Resolve with XRR or calibrated STEM thickness of all three, and a thickness-matched SS repeat.

#### I-2: The 66% capacitive-window gain rests on one device of each type (D-05)

Fig. 5 is one 40 µm capacitor per configuration, as its caption says; the Abstract and Conclusion state the gain without that limit. The values recompute (2.31/1.39 = 1.66). The gain is 25% at 0 V and about 1.6–2 at biases away from the window minimum near −0.3 to −0.4 V, but no device spread, wake-up state, AC amplitude or read-disturb test is given. The narrower statement that holds: these two capacitors differ by 66% at +0.72 V. The ratio does not depend on the thickness assumed in εr. Resolve with several woken devices of each type and repeated reads.

## 4. Minor and cosmetic points

- F-02: the films do behave differently under the stated ±3 V, 100 kHz protocol, but in the 1 kHz PUND loops of Fig. 3a +3 V reaches only about 60–75% of the positive-going switching, and the number of endurance devices is not stated. For NL1 and NL2 the plotted means sit midway between minimum and maximum, as two devices would give (my inference); NL1 ends between about 62% and 134%.
- B-01 (Contradicted): pristine loops in Fig. 2b,f are not pinched; double peaks appear after 3.5 V.
- B-04 (Contradicted, medium confidence): after 4.5 V the DHM mean for NL2 lies above SS (Fig. 2a,e), not below as the text says; the NL2 spread is large.
- B-02: the wake-up step comparison changes read amplitude too.
- B-05: larger peaks are shown; narrower ones are not.
- D-02: state the device number; the NL1 98% mean hides a 62–134% range.
- E-04: about half of the 60% shoulder excess is the broader SS main peak (Gaussian estimate).
- E-05: monoclinic 4% → 3% changes the non-monoclinic fraction by about 1%, against a 25% change in 2Pr.
- E-10, E-11: mechanisms offered as possibilities, untested.
- F-04: storage outlook has no retention, disturb or variability data; a published CMWε of about 20 on another stack [C-008] sets a scale.
- F-03, B-03, C-04, D-04, E-06, E-07: cannot be evaluated (untested, or evidence in the unsupplied SI or not clear in the image).
- Citation form: refs [6] and [12], cited for capacitive readout, concern conductance-read devices; [28] shows the capacitive read (A-03).
- A 2Pr ratio is quoted at 4.6 V (p.7) although the stated PUND amplitude is 4.5 V.
- Fig. 6a: the plotted o(111) and t(011) reference positions both sit below the measured maximum; give their source.

## 6. References

Refs [17] and [25] support their use (abstracts); [28] (preprint) supports capacitance states. [6] supports the platform but not capacitive readout (preprint); [12] is silent on it in its abstract. [14], [33], [34] support their use (abstracts). [35] supports the mechanism as a proposal only. [21] could not be read. The 34 records checked by identifier matched; [10] carries a publisher correction on its record (C-021, unverified: only the record was checked); no claim takes a number from [10].

## 7. Methods

Sound: one common process flow with a solid-solution control, PUND with five devices and visible distributions, overlaid raw diffraction with fits, plain reporting of null results. Gaps: measured thickness and composition not reported (Topic 1); endurance device number and switched fraction (Topic 3); single-device C–V (Topic 4); m(111) omitted and background not described (Topic 5); EDS not shown (Topic 6); no deposition replicates or data statement (Topic 7).

## 8. What would settle the open questions

Smallest set for the Major findings: items 1 and 2.

1. XRR or calibrated STEM thickness (and composition) of SS, NL1, NL2; a thickness-matched SS repeat with PUND.
2. C–V on several woken capacitors per film, with spread and repeated reads at +0.72 V.
3. Endurance with stated n at a saturating voltage, individual traces.
4. Supporting Information figures S1–S4.
5. Three-component GIXRD fit with stated background; EDS profiles for NL2.
6. Repeat depositions and one or two intermediate periods.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: same thickness, stack, anneal | established in part |
| C-01: NL1 2Pr 36.1, 25% above SS | established |
| C-02: NL2 15% below SS | established |
| C-05: nonmonotonic response | established |
| D-01: windows retained to 1e8 | established |
| D-05: capacitive window 66% larger | established in part |
| E-01: 10% narrower peak | established |
| E-02: weaker monoclinic shoulder | established |
| F-01: period is an effective parameter | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Equal thickness, stack and anneal | 1 | Partially Supported | Major | Medium |
| A-02 | Low thermal budget process | 1 | Supported | — | High |
| A-03 | Platform gives capacitive readout | 1 | Supported | — | Medium |
| A-04 | ms-FLA matches RTA | 1 | Supported | — | Medium |
| A-05 | Laminate benefit depends on details | 1 | Supported | — | Medium |
| A-06 | Earlier capacitor gains | 1 | Supported | — | Medium |
| B-01 | Pristine loops pinched | 1 | Contradicted | Minor | High |
| B-02 | Largest change at 4.5 V step | 1 | Partially Supported | Minor | Medium |
| B-03 | Two wake-up methods agree | 1 | Cannot Evaluate | Minor | High |
| B-04 | DHM loops give the PUND ranking | 1 | Contradicted | Minor | Medium |
| B-05 | Sharper peaks, more uniform switching | 2 | Partially Supported | Minor | Medium |
| B-06 | Little pristine remanence | 1 | Supported | — | High |
| C-01 | NL1 2Pr 36.1, 25% above SS | 2 | Supported | — | High |
| C-02 | NL2 15% below SS, lower Ec | 2 | Supported | — | High |
| C-03 | Offsets common to the stack | 1 | Supported | — | High |
| C-04 | Low-voltage advantage 1.6× | 2 | Cannot Evaluate | Minor | High |
| C-05 | Nonmonotonic with period | 2 | Supported | — | High |
| D-01 | Windows retained to 1e8 | 1 | Supported | — | High |
| D-02 | Final windows 70, 98, 105% | 2 | Partially Supported | Minor | Medium |
| D-03 | NL2 most stable window | 2 | Supported | — | Medium |
| D-04 | NL1 late rise is non-switching | 2 | Cannot Evaluate | Minor | High |
| D-05 | Capacitive window 66% larger | 2 | Partially Supported | Major | High |
| D-06 | Zero-bias windows | 1 | Supported | — | High |
| E-01 | Narrower main peak | 2 | Supported | — | Medium |
| E-02 | Weaker monoclinic shoulder | 2 | Supported | — | Medium |
| E-03 | Modified microstructure | 2 | Supported | — | Medium |
| E-04 | Shoulder intensity 60% higher | 2 | Partially Supported | Minor | Medium |
| E-05 | Less monoclinic explains higher 2Pr | 2 | Unsupported | Minor | Medium |
| E-06 | Columnar polycrystalline films | 1 | Cannot Evaluate | Minor | Medium |
| E-07 | NL2 layering persists | 1 | Cannot Evaluate | Minor | Low |
| E-08 | NL1 layering not resolved | 1 | Supported | — | Medium |
| E-09 | Grain size ordering not established | 1 | Supported | — | Medium |
| E-10 | Retained layers may stabilize NL2 | 2 | Unsupported | Minor | Medium |
| E-11 | Initial interfaces steer crystallization | 2 | Unsupported | Minor | Medium |
| F-01 | Period is an effective parameter | 2 | Supported | — | Medium |
| F-02 | Tunes cycling behaviour | 2 | Partially Supported | Minor | Medium |
| F-03 | Milder flash may be possible | 2 | Cannot Evaluate | Minor | High |
| F-04 | Promising for embedded storage | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | O'Connor, É. et al., Stabilization of ferroelectric HfxZr1−xO2 films using a millisecond flash lamp annealing technique, APL Materials 6, 121103 (2018) | abstract | confirmed |
| C-002 | Hamming-Green, R. et al., Multi-Level, Low-Voltage Programming of Ferroelectric HfO2/ZrO2 Nanolaminates Integrated in the Back-End-Of-Line, 2024 8th IEEE EDTM (2024) | abstract | confirmed |
| C-003 | Halter, M. et al., Back-End, CMOS-Compatible Ferroelectric Field-Effect Transistor for Synaptic Weights, ACS Appl. Mater. Interfaces 12, 17725 (2020) | full_text | confirmed |
| C-004 | Bégon-Lours, L. et al., Back-End-of-Line Integration of Synaptic Weights using HfO2/ZrO2 Nanolaminates, Advanced Electronic Materials 10, 2300649 (2024) | abstract | confirmed |
| C-005 | Baigol, A. et al., 20 ps Non-Destructive Read and 1 ns Write Operations at <5 V in Ferroelectric HfO2/ZrO2 Non-Volatile Memories, 2026 IEEE IMW (2026) | full_text | confirmed |
| C-006 | Park, M. H. et al., A comprehensive study on the mechanism of ferroelectric phase formation in hafnia-zirconia nanolaminates and superlattices, Applied Physics Reviews 6, 041403 (2019) | abstract | confirmed |
| C-007 | Weeks, S. L. et al., Engineering of Ferroelectric HfO2–ZrO2 Nanolaminates, ACS Appl. Mater. Interfaces 9, 13440 (2017) | abstract | confirmed |
| C-008 | Mukherjee, S. et al., Enhanced Capacitive Memory Window by Improving Remnant Polarization in Ferroelectric Capacitors for Non-Destructive Read, IEEE Electron Device Letters 46, 576 (2025) | abstract | confirmed |
| C-009 | Mukherjee, S. et al., Capacitive Memory Window With Non-Destructive Read in Ferroelectric Capacitors, IEEE Electron Device Letters 44, 1092 (2023) | abstract | confirmed |
| C-010 | Lehninger, D. et al., Ferroelectric [HfO2/ZrO2] Superlattices with Enhanced Polarization, Tailored Coercive Field, and Improved High Temperature Reliability, Advanced Physics Research 2, 2200108 (2023) | abstract | confirmed |
| C-011 | Wu, M. et al., Insights into oxygen vacancy dynamics in HfO2–ZrO2 superlattice ferroelectric films: Implications for device reliability, J. Appl. Phys. 136, 144101 (2024) | abstract | confirmed |
| C-013 | Ke, X. et al., Switching Dynamics of HfO2–ZrO2 Nanolaminates With Different Laminate Thicknesses, IEEE Trans. Electron Devices 71, 3651 (2024) | abstract | confirmed |
| C-017 | J. F. Scott, Ferroelectrics go bananas, J. Phys.: Condens. Matter 20, 021001 (2008) | abstract | confirmed |
| C-018 | Yang, Z. et al., Structural characteristics and polarization switching behaviors in HfO2-ZrO2 ferroelectric nanolaminates, J. Alloys Compd. 1004, 175909 (2024) | metadata | unverified |
| C-020 | Peng, Y. et al., HfO2-ZrO2 Superlattice Ferroelectric Capacitor With Improved Endurance Performance and Higher Fatigue Recovery Capability, IEEE Electron Device Letters 43, 216 (2022) | abstract | confirmed |
| C-021 | Schroeder, U. et al., The fundamentals and applications of ferroelectric HfO2, Nature Reviews Materials 7, 653 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Supporting Information (Figures S1–S4) was not supplied; no arXiv ancillary files or published version found.
- Most sources were read as abstracts only; several publisher hosts refused automated access or are outside the network policy. [6] and [28] were read as preprints. [21] was not read, and of [10] only the record.
- No raw data. Values read from plots carry the reading uncertainties stated in 00_extraction.md.
- The growth-per-cycle thickness estimate, the thickness read from Fig. 3e, the switched fraction at 3 V, the shoulder decomposition and the two-device reading of Fig. 4 are this review's calculations or inferences.
