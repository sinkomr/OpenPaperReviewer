# Review of "High-Temperature Detection of Environmentally Hazardous Sulfur Dioxide (SO2) Using MgMoO4 and NiWO4 Chemiresistive Microsensors: Surface Chemical States and Microstructural Reconstruction"

| | |
|---|---|
| Paper | arXiv:2612.02998v1 |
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

The paper integrates MgMoO4 and NiWO4 powders onto ceramic microsensors, exposes them to 500–2000 ppm SO2 at 600 °C, and explains the responses by oxygen exchange and, for NiWO4, by Ni migration that builds a reconstructed, catalytically active surface. The device fabrication and the basic observation hold: both sensors lower their resistance by a few percent in SO2 and recover, with slower, smoother transients for MgMoO4 and spiked ones for NiWO4. The mechanism does not hold. Nothing in the study varies or measures the proposed causes, the XPS was taken only after argon-ion sputtering that itself reduces oxides, and the metallic Ni and W it reports cannot be stable at 600 °C in 1 % O2. Several figures also disagree with the text or with each other (NiWO4 XRD, and less consequentially the Mo 3d energies, the first sensing time intervals and Fig. 16b against Fig. 12b).

**In plain language.** The authors built two tiny gas sensors and showed that both react to sulfur dioxide when very hot. Their explanation of why one reacts faster rests on surface chemistry measured after the test with a method that can itself change that chemistry. A few plots and images do not agree with one another and need checking against the original data.

## 2. What the paper establishes

- A common microfabricated electrode platform carrying either oxide (A-01).
- Both sensors respond to SO2 with a resistance decrease of up to about 6 % (MgMoO4) and 8 % (NiWO4) and recover (B-01, B-05), with different transient shapes (B-03).
- Peak response follows SO2 concentration in both materials; MgMoO4 also follows duration, NiWO4 only for second-long pulses (B-02).
- In the plotted 2000 ppm cycles, t90 is about 1 min for NiWO4 and 12 min for MgMoO4, with recovery in 12 and 15 min (B-04).
- Short pulses produce visible signals in the plotted traces (B-06).
- The tested MgMoO4 layer is coarser than its starting powder (C-01).
- The tested NiWO4 layer carries small faceted crystallites on larger grains (D-01).
- The exposure design, with ascending and descending concentrations and several durations, is informative and exposes the history effects discussed below.

## 3. Main problems

### 3.1 Critical

#### I-1: The reconstruction mechanism is asserted, not shown (E-03, E-06)

The paper concludes that the reconstructed NiWO4 surface explains its fast response and that performance is "strongly influenced by surface reconstruction". No device without reconstruction was measured, oxygen exchange was not measured, the time at which the crystallites formed is unknown, and the proposed active sites include metallic Ni, which 1 % O2 at 600 °C would oxidise [C-005]. Two different oxides were compared once each. What would resolve it: kinetics of the same NiWO4 device before and after the particles form, with as-fired and SO2-free controls, plus a direct oxygen-exchange measurement.

### 3.2 Major

#### I-2: XPS states reflect the sputtered surface, not the sensing surface (C-04, D-04, D-06, D-07, E-02)

Every spectrum followed 30 s of 2 kV Ar+ sputtering (§2.4). Argon sputtering reduces NiO to Ni metal [C-003] and tungsten oxides to sub-oxides [C-004]. No unsputtered or unused-material spectrum is shown. At 873 K the Ni/NiO equilibrium oxygen pressure is about 6 × 10⁻²⁰ bar [C-005], against 10⁻² bar in the test gas, so the 35 % "Ni⁰" cannot be a state of the operating sensor, and the same applies more strongly to "W⁰" (general thermochemistry; no source opened for W). The N2 cooling step does not repair this. The Mo⁵⁺ share is exposed to the same sputtering problem. Resolution: repeat without sputtering, with unused powders as references.

#### I-3: The Ni³⁺ assignment ignores NiWO4's own Ni²⁺ position (D-05)

Unused NiWO4 has its Ni 2p₃/₂ maximum at 855.34 eV (C 1s 285.0 eV; about 854.8 eV on the paper's scale) with strong multiplet structure [C-002]. The 856.17 eV component assigned to Ni³⁺ may therefore be largely ordinary Ni²⁺.

#### I-4: NiWO4 diffraction plot does not match NiWO4 (A-04)

The text places the strongest line near 31°; the plot puts it at 33.7°. From the NiWO4 cell [C-001] the labelled lines should lie 1–4° lower (d-spacings in the plot are mostly 5–9 % too small). The supplier's powder may well be NiWO4; this figure does not show it.

![NiWO4 XRD with calculated positions](figures/fig7b_with_calc.png)

*Blue ticks are calculated positions for labelled reflections. From Fig. 7b of Ciftyürek and Sabolsky, arXiv:2612.02998v1, CC BY 4.0; cropped, enlarged, ticks added.*

#### I-5: Short pulses do not show rapid activation of reactive sites (B-07)

Pulses of 7.5–30 s give 72–97 % of the long-exposure NiWO4 peak. The paper shows no SO2-free switching run and gives no chamber volume, so a flow-switching transient or saturation at low dose is not excluded. MgMoO4's small pulse signals argue against a pure artefact if both ran together, which is not stated. Resolution: the same pulse sequence without SO2 and a measured concentration profile.

#### I-6: Ex situ data do not date or fully identify the NiWO4 changes (D-03, E-01)

The tested layer is compared with the starting powder, not with a fired, untested layer, so particle growth may come from device firing. The Ni enrichment rests on two unquantified point spectra. The 1.8 keV peak is labelled W (and Au) in one and only Au in the other; at that energy it is tungsten, so the "Ni-rich" spot also contains much W.

#### I-7: Conduction type and the defect model point opposite ways (E-05)

NiWO4 has been reported p-type from Hall measurements under pressure, attributed to Ni-vacancy acceptors [C-001] (no elevated temperature is stated there). The paper invokes the same vacancies and holes, yet observes the response sign of an n-type oxide under a reducing gas. This needs a carrier-type measurement at 600 °C.

#### I-8: Scope of the framework and outlook (E-04, F-03)

The Kröger–Vink equations are plausible but untested; no sulfur spectrum, product analysis or pO2 dependence selects among them. Selectivity, detection limit, reproducibility and durability are not measured, so a "design basis" for monitoring is shown only as a response of single devices in O2/N2.

## 4. Minor and cosmetic points

- D-02: Fig. 16b does not reproduce Fig. 12b, although both show the same field: Fig. 16b has surface pitting and facet detail that Fig. 12b lacks, and one crystallite on the upper-right grain appears as a cluster. No processing is described. The facets stand on Fig. 12; the original files of Fig. 16 are needed (image below).
- C-03: the Mo 3d maxima drawn in Fig. 10 are about 233.7/236.9 and 232.6/235.8 eV, 0.4–0.6 eV above the labels and Table 1 (233.25/236.38 and 232.06/235.19 eV). The area shares are unaffected.
- B-08: in the first sequence Figs. 8a and 11a show about 50 min per cycle, not the 40 min of Fig. 1; the later sequences match.
- B-04: the times come from one cycle per device, with no uncertainty.
- A-02: no data identify the hydrothermal product as MgMoO4·H2O.
- C-02: the 27 % void fraction has no segmentation details.
- C-05, C-06: Mg state and MgMoO4 EDS are stated without data.
- F-01: ref. [68] is about CaWO4 and SrWO4 under pressure, not NiWO4 defects.
- Gold is used as a binding-energy reference at 84.5 eV; metallic Au 4f7/2 is about 84.0 eV ([C-003] calibrates to 84.1 eV).
- The sensor firing temperature, time and atmosphere are not given.
- Fig. 8b: the t90 arrow spans about 16 min for a stated 12 min.
- Fig. 14: legend colours of the two W 5p peaks are swapped relative to the plot labels.
- Ref. [75] has a published corrigendum (doi:10.3389/fenrg.2022.861982) [C-010], whose text was not read.

![Fig. 12b against Fig. 16b](figures/fig12b_vs_fig16b.png)

*Compare the pitting on the large grains, the ridges on the large foreground crystallite and the upper-right grain. From Figs. 12b and 16b of Ciftyürek and Sabolsky, arXiv:2612.02998v1, CC BY 4.0; cropped, resized, placed side by side, titles added.*

## 6. References

[94] supports the Ni-vacancy statement as a hypothesis. [68] does not support the sentence it is cited for. Other references cited for mechanistic analogies (including [76] [C-009], not opened) were not judged. [74] [C-007] and [95] [C-008] were not opened either. Records of 98 references were looked up by DOI; all exist.

## 7. Methods

Sensing: sensible exposure design, but single devices, no blank, no R0, no gas-exchange time. XRD: MgMoO4 lines agree with a reference digitised from an image; NiWO4 plot inconsistent. XPS: constrained fits, but uncontrolled sputtering and no unused references. SEM-EDS: clear morphology, no fired reference, unquantified EDS. No data deposit.

## 8. What would settle the open questions

Smallest set for the Critical issue: items 1 and 2.

1. NiWO4 devices as fired, annealed in O2/N2 without SO2, and SO2-tested: SEM-EDS and response kinetics for each.
2. A measurement that isolates the proposed cause (oxygen exchange or conductivity relaxation) for the two states.
3. XPS without sputtering, with unused references and an S 2p region.
4. Original XRD, XPS fit, image and resistance log files.
5. Measured gas-exchange time and SO2-free switching run.
6. Replicate devices, humidity and H2/CO cross-tests.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Common microsensor platform built | established |
| B-01: Both sensors lower resistance in SO2 and recover | established |
| B-02: Concentration and duration dependence in both | established |
| B-03: Different transient shapes | established |
| B-04: Response and recovery times | established |
| B-05: NiWO4 overshoot magnitude | established |
| C-01: Tested MgMoO4 layer is coarsened relative to the powder | established |
| C-04: Mo5+ fraction after sensing | established in part |
| D-01: Faceted secondary crystallites on larger grains | established |
| D-03: Crystallites are Ni-enriched | established in part |
| D-04: Ni fractions from XPS | established in part |
| E-01: Outward Ni migration during sensing | established in part |
| E-03: Reconstruction explains the fast NiWO4 response | not established |
| E-04: Kröger–Vink framework accounts for the data | established in part |
| E-06: Sensing performance strongly influenced by reconstruction | not established |
| F-03: Design basis for monitoring | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Common microsensor platform built | 1 | Supported | none | High |
| A-02 | Hydrothermal product identified as the monohydrate | 1 | Unsupported | Minor | High |
| A-03 | MgMoO4 XRD assignment | 1 | Supported | none | Medium |
| A-04 | NiWO4 XRD assignment | 1 | Contradicted | Major | High |
| B-01 | Both sensors lower resistance in SO2 and recover | 2 | Supported | none | High |
| B-02 | Concentration and duration dependence in both | 2 | Supported | none | High |
| B-03 | Different transient shapes | 2 | Supported | none | High |
| B-04 | Response and recovery times | 2 | Supported | none | Medium |
| B-05 | NiWO4 overshoot magnitude | 1 | Supported | none | High |
| B-06 | Signals in seconds-long pulses | 2 | Supported | none | Medium |
| B-07 | Short pulses show rapid activation of reactive sites | 3 | Unsupported | Major | Medium |
| B-08 | Exposure protocol as described | 1 | Partially Supported | Minor | High |
| C-01 | Tested MgMoO4 layer is coarsened relative to the powder | 2 | Supported | none | High |
| C-02 | 27 % void area | 1 | Cannot Evaluate | Minor | High |
| C-03 | Mo 3d component positions | 1 | Contradicted | Minor | High |
| C-04 | Mo5+ fraction after sensing | 2 | Partially Supported | Major | Medium |
| C-05 | Mg stays Mg2+ | 1 | Unsupported | Minor | High |
| C-06 | EDS shows Mg, Mo and O | 1 | Cannot Evaluate | Minor | High |
| D-01 | Faceted secondary crystallites on larger grains | 2 | Supported | none | High |
| D-02 | Fig. 16 shows the facet detail | 1 | Partially Supported | Minor | High |
| D-03 | Crystallites are Ni-enriched | 2 | Partially Supported | Major | Medium |
| D-04 | Ni fractions from XPS | 3 | Partially Supported | Major | Medium |
| D-05 | 856 eV component is Ni3+ | 2 | Unsupported | Major | Medium |
| D-06 | Reduced W fractions | 3 | Partially Supported | Major | Medium |
| D-07 | N2 cooling preserved the sensing state | 3 | Unsupported | Major | Medium |
| E-01 | Outward Ni migration during sensing | 3 | Partially Supported | Major | Medium |
| E-02 | Reduced Ni sites activate O2 | 3 | Contradicted | Major | Medium |
| E-03 | Reconstruction explains the fast NiWO4 response | 3 | Unsupported | Critical | Medium |
| E-04 | Kröger–Vink framework accounts for the data | 2 | Partially Supported | Major | Medium |
| E-05 | n-type-like response fits the NiWO4 picture | 2 | Unsupported | Major | Medium |
| E-06 | Sensing performance strongly influenced by reconstruction | 3 | Unsupported | Critical | Medium |
| F-01 | Citation for defect-engineered NiWO4 | 1 | Unsupported | Minor | High |
| F-02 | Ni-vacancy acceptor states reported | 1 | Supported | none | Medium |
| F-03 | Design basis for monitoring | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Errandonea et al. 2023, J. Phys. Chem. C | full_text | confirmed |
| C-002 | Bakradze et al. 2021, arXiv:2111.04162 | full_text | confirmed |
| C-003 | Moore et al. 2024, Appl. Surf. Sci. | full_text | confirmed |
| C-004 | Kalha et al. 2021, arXiv:2102.09845 | full_text | confirmed |
| C-005 | Kale and Fray, Metall. Trans. B | abstract | confirmed |
| C-006 | Errandonea et al. 2005, Phys. Rev. B | full_text | confirmed |
| C-007 | Ref. [74] of the paper | metadata | unverified |
| C-008 | Ref. [95], Dubey et al. 2018 | metadata | unverified |
| C-009 | Ref. [76], Rodriguez 2000 | metadata | unverified |
| C-010 | Corrigendum to ref. [75] | metadata | unverified |

## Appendix C: Limits of this review

- Raw data, the PDF 01-084-1686 card and the MgMoO4 EDS were not available.
- Values read from figure images carry the stated reading errors.
- X-ray line energies (EDS) and the relative stability of metallic W rest on recall and are marked so.
- C-007 to C-010 were checked as records only; no finding of Critical or Major severity rests on them. The corrigendum's site was not reachable from this session.
- No opened source was found for Ar+ reduction of Mo; the Mo argument relies on the general preferential-oxygen-sputtering effect [C-003], shown there for Ni.
- Ref. [76] and the other mechanism references of the paper were not opened.
- C-005 was read as an abstract only.
