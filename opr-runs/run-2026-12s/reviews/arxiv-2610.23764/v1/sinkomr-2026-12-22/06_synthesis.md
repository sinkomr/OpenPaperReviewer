# Review of "Temperature and Thickness Dependent Spin Current Transmission through Epitaxial Antiferromagnetic α-Fe2O3"

| | |
|---|---|
| Paper | arXiv:2610.23764v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a resonant dc voltage in Pt under ferromagnetic resonance of a permalloy layer, with 0, 30, 40 or 100 nm of sputtered iron oxide between them, from 1.6 to about 300 K. It reads the symmetric part as spin current transmitted through α-Fe2O3 and a change in its temperature dependence as a signature of the Morin transition. The voltage is measured, and it falls more steeply at low temperature in all three spacer samples. Its origin is not established: no measurement separates transmitted spin current from rectification, thermal or leakage voltages. The link to the Morin transition rests on one magnetometry sample that does not locate a transition. The 100 nm row of Table 1 does not match the figure it summarizes.

**In plain language.** The authors see a small electrical signal that survives when an insulating magnetic layer is put between two metals. They say this shows magnetic information passing through the layer. The signal could have other causes that were not ruled out. The explanation for how it changes with temperature is not yet supported.

## 2. What the paper establishes

- A symmetric resonant voltage appears across Pt in all four stacks (C-01).
- The Kittel fit of the permalloy resonance reproduces (C-02).
- In the three spacer samples the fitted slope of Ks is steeper at low temperature than at high (D-03).
- Pt morphology depends on the oxygen in the sputter gas, and the oxide surface is granular (A-02, A-03).
- The background statements on Pt epitaxy, thin-film Morin sensitivity and hematite spin structure hold (A-01, B-03, B-04, F-01, F-08). No earlier study of the same kind turned up in a limited search (F-04).

Digitized Ks values reproduce the slopes in Table 1 for the 30 and 40 nm samples.

## 3. Main problems

### 3.1 Critical

#### I-1: The symmetric voltage is not shown to be transmitted spin current (C-07, C-05)

The conclusion says the voltage "demonstrates" transmission, while p. 6 allows rectification and thermoelectric contributions. No field reversal, angle or power dependence, drive frequency, detector control or spacer control is reported, and no resistance shows the spacer is insulating. The established ways to separate these use angle and field symmetry [C-015] and a barrier or single-layer control [C-005]. At 260 K the 30 and 40 nm samples keep 75% and 67% of the reference voltage, and 100 nm keeps 50–77% over the range. A rough estimate, with recalled and unchecked magnon velocity and gap, suggests that coherent transmission at about 10 GHz would fall far faster with thickness; incoherent magnons are not covered by it. In bulk hematite, electrically injected magnon signals vanished below 75 K [C-001], a different excitation and geometry. This would be resolved by angle and field-reversal data, a low spin-orbit detector, a non-magnetic insulating spacer and Py-to-Pt resistance.

#### I-2: The link to the Morin transition and to the magnetic state is not established (F-06, F-07, B-02, F-05)

One Pt/Fe2O3 (100 nm) sample without Py was measured. Its field-cooled moment falls gradually to near zero around 75–80 K at the edge of the data, while the zero-field-cooled branch reaches zero near 200 K (Fig. 2a). No transition temperature is located, and the 30 and 40 nm films have no magnetometry, so their change in TM is inferred from the voltage itself. The cited thin-film study, on compressively strained films on a Cr2O3 buffer, finds TM rising in thinner films [C-002]. The 100 nm breakpoint is itself confined only to about 50–130 K. Magnetometry of every thickness at the FMR field, compared with fitted breakpoints, would resolve this.

### 3.2 Major

#### I-3: The two-regime, thickness-dependent picture is overstated (D-02, D-05, D-06)

For 30 and 40 nm the voltage drops by about a quarter between 40 and 60 K, which two straight lines with a "T*" do not describe and the text does not discuss. For 100 nm there is no step and the break position is weakly constrained. Only the low-temperature slope is ordered in thickness. There is one device per thickness, no error bars, and no normalization by resistance or drive. Dense, repeated temperature points and fitted breakpoints would settle it.

#### I-4: The damping and mixing-conductance analysis does not carry its conclusions (E-01, E-02, E-03)

No linewidth data or uncertainties are shown. The reference is Py/Pt, which already has a spin sink, whereas the formula takes the difference against a layer without one [C-005]. The claimed reduction with thickness (E-04, minor) is a 3% difference between two numbers from α values differing by 0.01e-3.

#### I-5: Epitaxial α-Fe2O3 is not demonstrated (A-04, A-05)

The single broad XRD peak (FWHM about 1.4°, centre 39.7°) can be Pt(111) alone: hematite (006) would lie near 39.3° (calculated from recalled lattice constants), and a coherent 30–100 nm film would give a far narrower line. M(T) of the 100 nm film is compatible with hematite, so the claim holds only in part. An off-axis reflection with in-plane scans for each film would settle it.

## 4. Minor and cosmetic points

- B-01: the minimum near 80 K holds only for the field-cooled branch, at the data edge.
- C-03: g = 2.03 lies below the 2.109 ± 0.003 of the cited work.
- C-04: contacts on Pt do not remove rectification when Py touches Pt.
- C-06: the plotted fits need an offset that Eq. 2 lacks.
- D-01: the reference slope reproduces only without the 280 K point; 0.17 and 0.18 are both given.
- D-04: Table 1 prints -8.40e-10 V/K as the 100 nm slope above T* and -1.13e-9 below it; fits to Fig. 5d give -2.7e-10 above and -8.4e-10 below. The row needs correcting; the text's statement that the magnitude is larger below T* still holds (ratio near 3, not 1.3).
- D-07: 0.21 µV (Fig. 4b) against 0.24 µV (Fig. 5d).
- E-04: a 3% difference in g↑↓, without uncertainties, shows no thickness trend.
- E-05: γ should be gμB/ħ (cosmetic).
- F-02: none of refs 5–9 concerns Fe2O3.
- F-03: ref 17 is not a spin pumping experiment.
- Fig. 3 has no voltage scale, and Ks is not plotted at 300 K.

## 6. References

[17] supports transport and spin-structure statements but not its use as a pumping study. [13] supports a thickness dependence of TM but with the opposite trend to the one inferred. [20] supports the sensitivity of TM. [33] agrees on Meff, not closely on g. [34] supports Eq. 4 but not the reference chosen. [46] supports the general statement it is cited for. [19] was read as an abstract only. Refs 5–9 concern NiO and Cr2O3.

## 7. Methods

Voltage detection gives clear resonances but lacks symmetry analysis and controls. Phase identification of the oxide and its insulation are missing. Fits are mostly reproducible, with an unstated baseline, an unstated exclusion and one wrong table row. The damping analysis lacks data and a suitable reference. Magnetometry covers one sample. No data or code statement is given.

## 8. What would settle the open questions

1. Field-reversal, angle and power dependence on all stacks, plus low spin-orbit detector and non-magnetic spacer controls, and Py-to-Pt resistance. These would resolve I-1.
2. M(T) or XMLD for all three thicknesses at the measurement field, with dense Ks(T) and fitted breakpoints. These would resolve I-2 and I-3.
3. Corrected Table 1 and released Ks data.
4. ΔH(f) data with a sink-free Py reference.
5. In-plane and off-axis diffraction of the oxide.

The smallest set for the Critical findings is items 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: epitaxial α-Fe2O3 films | established in part |
| C-01: symmetric voltage for 0–100 nm | established |
| C-07: spin-current transmission through hematite | not established |
| D-02: two linear regimes, thickness-dependent T* | established in part |
| D-03: steeper slope below T* | established |
| D-06: systematic thickness dependence | established in part |
| F-06: T* correlated with Morin transition | not established |
| F-07: sensitivity to the magnetic state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pt epitaxy on sapphire | 1 | Supported | – | Medium |
| A-02 | Pt morphology and oxygen | 1 | Supported | – | Medium |
| A-03 | Fe2O3 morphology | 1 | Supported | – | Low |
| A-04 | Composite XRD peak | 2 | Unsupported | Major | Medium |
| A-05 | Epitaxial α-Fe2O3 spacer | 2 | Partially Supported | Major | Medium |
| B-01 | Magnetization minimum near 80 K | 1 | Partially Supported | Minor | High |
| B-02 | Morin transition near 80 K | 2 | Unsupported | Major | Medium |
| B-03 | Thickness and strain dependence of TM | 1 | Supported | – | High |
| B-04 | Low-temperature spin structure | 1 | Supported | – | Medium |
| C-01 | Symmetric voltage with and without spacer | 1 | Supported | – | High |
| C-02 | Kittel fit parameters | 1 | Supported | – | High |
| C-03 | Agreement with permalloy | 1 | Partially Supported | Minor | High |
| C-04 | Contacts on Pt to limit rectification | 2 | Unsupported | Minor | High |
| C-05 | No charge path through the hematite | 2 | Unsupported | Major | Medium |
| C-06 | Fit of Eq. 2 | 1 | Partially Supported | Minor | High |
| C-07 | Symmetric voltage as proof of spin transmission | 3 | Unsupported | Critical | Medium |
| D-01 | Reference slope | 1 | Partially Supported | Minor | High |
| D-02 | Two linear regimes and thickness-dependent T* | 2 | Partially Supported | Major | High |
| D-03 | Steeper slope below T* | 2 | Supported | – | Medium |
| D-04 | Table 1, 100 nm row | 1 | Contradicted | Minor | High |
| D-05 | Modified by presence and thickness | 2 | Partially Supported | Major | Medium |
| D-06 | Systematic thickness dependence | 2 | Partially Supported | Major | Medium |
| D-07 | 100 nm symmetric amplitude | 1 | Contradicted | Minor | High |
| E-01 | Gilbert damping values | 2 | Unsupported | Major | High |
| E-02 | Damping enhancement from the spacer | 2 | Unsupported | Major | Medium |
| E-03 | Effective spin mixing conductance | 2 | Unsupported | Major | Medium |
| E-04 | Reduced transfer with thickness | 2 | Unsupported | Minor | High |
| E-05 | Definition of γ | 1 | Contradicted | Cosmetic | High |
| F-01 | Hematite as a spin-wave medium | 1 | Supported | – | Medium |
| F-02 | Transmission in NiO, Cr2O3 and Fe2O3 | 1 | Partially Supported | Minor | High |
| F-03 | Earlier hematite experiments probe its own pumping | 1 | Partially Supported | Minor | High |
| F-04 | Novelty | 2 | Supported | – | Low |
| F-05 | Lower TM in the thinner films | 2 | Unsupported | Major | High |
| F-06 | T* correlated with the Morin transition | 2 | Unsupported | Critical | Medium |
| F-07 | Sensitivity to the magnetic state | 2 | Unsupported | Critical | Medium |
| F-08 | Consistency with earlier work | 1 | Supported | – | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lebrun et al. (doi:10.1038/s41467-020-20155-7) | full_text | confirmed |
| C-002 | Park et al. (doi:10.1209/0295-5075/103/27007) | abstract | confirmed |
| C-003 | Kozioł-Rachwał et al. (doi:10.1103/physrevb.106.104419) | full_text | corrected |
| C-004 | Shaw et al. (doi:10.1063/1.4852415) | full_text | confirmed |
| C-005 | Mosendz et al. (doi:10.1103/physrevb.82.214403) | full_text | confirmed |
| C-006 | Wang et al. (doi:10.1103/physrevb.91.220410) | abstract | confirmed |
| C-007 | Song et al. (doi:10.1088/1674-1056/ae48c1) | abstract | confirmed |
| C-008 | Fritjofson et al. (doi:10.1103/zsd7-vbwg) | abstract | confirmed |
| C-009 | Torres-Castanedo et al. (doi:10.1021/acsami.3c16065) | abstract | confirmed |
| C-010 | Pu et al. (doi:10.1002/adma.202501989) | abstract | confirmed |
| C-011 | Zou et al. (doi:10.1103/physrevb.105.014427) | abstract | confirmed |
| C-012 | Wang et al. (doi:10.1103/physrevlett.113.097202) | abstract | confirmed |
| C-013 | Hoogeboom et al. (doi:10.1103/physrevb.103.144406) | abstract | confirmed |
| C-014 | Qiu et al. (doi:10.1038/s41563-018-0087-4) | abstract | confirmed |
| C-015 | Bai et al. (doi:10.1103/physrevlett.111.217602) | abstract | confirmed |
| C-016 | Nibarger et al. (doi:10.1063/1.1564866) | abstract | confirmed |

## Appendix C: Limits of this review

- [13], [19], [46] and several minor sources were read as abstracts only; references without printed identifiers and not on the reading list were not checked. Refs [38], [44] and [45] had records checked only and nothing in the review rests on them.
- No raw data exist to check; values were digitized from 400 dpi crops of the figures.
- The magnon velocity and gap in the I-1 estimate, and the lattice constants behind the I-5 peak positions, are recalled, not verified; "all" above refers to the sources in Appendix B, several of them read as abstracts only.
- Literature search for prior work was brief.
- Phase 7 results are in 07_verification.md.
