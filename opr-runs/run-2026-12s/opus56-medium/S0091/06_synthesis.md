# Review of "Operando Surface Probe Microscopy Reveals Electrochemical Origins of Reliability Variability in Hafnia Ferroelectrics"

| | |
|---|---|
| Paper | arXiv:2609.37516v1 (29 September 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper scans yttrium-doped hafnia (YHO) films on a manganite electrode (LSMO) with a biased microscope tip. It reports that good films rise smoothly by about 2 nm while leaky films roughen and blister. These observations hold, and electron microscopy confirms them. The explanation does not yet hold. The paper says the rise comes from oxidation of the LSMO, the blisters from oxygen gas, and the leakage current from the electrons that reaction releases. The most important problem is that LSMO shrinks when it gains oxygen, by at most about 0.5 nm for this film, whereas the surface rises by 2.8 nm. The rise sits in a new interfacial layer that the paper does not identify. No oxygen gas is detected, and the oxygen in the film could supply the measured tip current only for microseconds at each spot. The claim of reproducible 100 % yield rests on ten devices on one film.

**In plain language.** The authors found a simple way to tell good films from bad ones: run a charged needle over them and watch whether the surface stays smooth or bubbles up. That part is convincing for the films shown. Their account of the chemistry underneath is a proposal, and some simple estimates go against it. The improved recipe looks promising but has been shown on only one film.

## 2. What the paper establishes

- **The leaky and ferroelectric regions respond very differently.** Roughness rises from 1.3 to 22.5 Å in the leaky region and stays below 4 Å in the ferroelectric one, even after six scans at ±10 V (B-02, C-01, C-02).
- **The height step is real.** AFM gives 2–2.9 nm and cross-sectional STEM gives 2.8 nm, two methods that fail in different ways (C-03, D-02). STEM places the added thickness at a dark layer on top of the LSMO.
- **Blisters form at the interface of the leaky film** (D-03).
- **Current is concentrated where the film is deforming.** The test with a band left unscanned (Fig. 2I–K) is well designed (B-03).
- **The leaky sample's LSMO is less uniform.** The pristine Mn ratio scatters three times as much as in the ferroelectric sample (D-10).
- **The Mn ratio falls on scanning in eight of nine regions of the ferroelectric sample**, the direction expected for oxidation (D-07).
- **Films that look the same by XRD behave differently** (A-01, A-07), and device counts are stated openly (A-05, F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Oxidation of LSMO does not explain the surface rise (E-01)

The abstract says the rise arises "from homogeneous oxidation of the LSMO electrode". LSMO expands when it loses oxygen and contracts when it gains it. On SrTiO3 the out-of-plane spacing is 3.853 Å as prepared and 3.934 Å after oxygen removal [C-002]. The preprint of the paper's own ref. 25 shows the same direction [C-001]. For the 25 nm electrode in Fig. S6, oxidation across that range would lower the surface by about 0.5 nm, and by less if the film began nearly full of oxygen (I-6). The surface rises by 2.8 nm. Fig. S6 shows the rise in a new dark layer between YHO and LSMO, with the YHO thickness unchanged. A new compound, a porous layer or partial delamination would each fit. **What would resolve it:** composition and valence across the dark layer, and calibrated lattice maps before and after scanning.

#### I-2: Oxygen evolution is not shown, and cannot supply the leakage current (E-05, E-06)

No oxygen is detected; the evidence is the shape of a blister in Fig. 5C. The polarity evidence is mixed. Oxygen evolution at the LSMO needs positive sample bias. The largest single step, 12 Å, does come at +9 V (scan 6). But roughening starts at −9 V (scan 5), and the four scans at −9 V add 9 Å between them (Fig. 2A, 2H). The Mn ratio rises after scanning in five of six leaky regions (Fig. 5G), as loss of oxygen from the LSMO would predict, but the mean change (0.14) is half the scatter, and heating could do the same.

The tip current is far too large for the reaction. If all the oxygen in 25 nm of LSMO and 10 nm of YHO left as gas, it would release 6 × 10⁻¹⁶ C per nm². Under an assumed 20 nm × 20 nm contact, that sustains 40 nA for 6 µs, against about 2 ms of dwell at a typical one line per second. The scan rate and contact size are not stated. A contact ten times wider would still leave a gap of about 30. Oxygen drawn from the surrounding air could extend the supply, but the paper does not propose this, and the gas released would be tens of thousands of times the volume of a blister. Ordinary conduction through a breakdown path, with damage and heating, fits the observations and is not excluded. **What would resolve it:** oxygen detection under bias, blistering against polarity on fresh areas, and charge passed against oxygen lost.

### 3.2 Major

#### I-3: The EELS numbers in the text are not those in the figure (D-06)

The text gives a Mn L3/L2 ratio falling from 3.45 ± 0.22 to 2.91 ± 0.07. Fig. 5D shows means of 2.78 and 2.39, and no pristine point above 2.92. The direction agrees; the values do not. The gap between the two sets (0.5–0.7) is larger than the effect. **What would resolve it:** the spectra, one fitting procedure and reference manganites.

#### I-4: "Homogeneous" oxidation leaves out one region (D-08)

Region R2 of the scanned ferroelectric sample reads 3.08, above its pristine value. With it, the scatter (0.27) equals that of the leaky sample the paper calls inhomogeneous. Without it, the scatter is 0.09. The paper does not mention R2. **What would resolve it:** the R2 spectrum, more regions and a stated exclusion rule.

#### I-5: The link from vacancy inhomogeneity to leakage rests on one pair of samples (D-12, E-04, G-02)

One leaky and one ferroelectric sample were compared by EELS. They also differ in the mean ratio, and the moderate sample was not measured. The mapped patches are a few nanometres wide, whereas electrodes are 30–150 µm across. Every device would average over millions of patches, so the patches do not explain why neighbouring devices differ. **What would resolve it:** EELS on several films, and under failed and working devices of one film.

#### I-6: How oxygen deficient the starting LSMO is has not been established (E-02)

The mechanism needs oxygen-deficient LSMO. The fall in the Mn ratio on scanning suggests some deficiency, but not how much. The paper's XRD gives a spacing of 3.857 Å, which matches as-prepared LSMO in [C-002]; its STEM maps centre near 3.94 Å, which matches reduced LSMO. The paper does not note the difference. **What would resolve it:** Curie temperature or resistivity, and STEM calibrated on the substrate.

#### I-7: The optimized film is not shown to confirm the mechanism (F-02, F-03, F-05)

"Reproducibly" rests on 10 of 10 devices on one film, for which the exact 95 % interval is 69–100 %. Compared with the earlier best films (6 of 8, left out of Fig. 6F), the difference could be chance (one-sided p = 0.18). The text says the Mn oxidation state became more homogeneous and the abstract says the competing pathways were suppressed. No EELS, biased scan or cross-section of the optimized film is shown. **What would resolve it:** several films per recipe, with Figs. 2 and 5G repeated on the new ones.

#### I-8: Results from a tip on bare film are stated for devices (B-04, C-04, C-08)

The abstract describes "devices exhibiting wake-up" and "leakage which is transient". The height was measured on bare film beside an electrode. The leaky capacitor in Fig. S2A gives the same leakage in two successive loops, so no decay is seen there. Local switching was compared only between an unscanned region and one that had the full scan series, so its link to the height change is not timed. **What would resolve it:** leakage against time in capacitors, cross-sections of cycled devices, and PFM after each scan.

#### I-9: What the method senses, and what it improves, is stated too broadly (D-04, G-01, G-03)

Biased scanning separates a leaky film from a ferroelectric one. That it senses specific electrochemical processes depends on I-1 and I-2, and a HAADF image cannot identify gas. What improved is initial yield in one epitaxial oxide stack; endurance and retention were not measured. **What would resolve it:** blind prediction of device behaviour from scans, and endurance and retention tests.

## 4. Minor and cosmetic points

- The dominant phase could be the distorted orthorhombic one. Ref. 8 finds the same {111} split in the same material and assigns Pca21 [C-003] (A-03). A specular scan does not prove phase purity (A-02).
- Roughness already doubles at scan 5, not scan 6 (B-01). Some current spots lie outside the marked band (B-03).
- The height keeps growing after scan 4, by a further 37 % (C-05).
- Fig. 4C's caption says switching; the text says none (C-06). A 180° PFM loop does not by itself exclude ion motion [C-006] (C-07).
- The dark layer measures nearer 3 nm than 2 nm and is uneven (D-01). Joule heating as the cause of Mn transport is asserted (D-05).
- The histogram in Fig. 5F peaks at 3.94 Å, not 3.92 Å (D-09). The maps are not labelled pristine or scanned (D-11).
- The polarization axis of Fig. S3 is misprinted, and its current scale is about 1000 times that of the other loops (A-06).
- Oxygen exchange in switching was shown for Hf0.5Zr0.5O2; ref. 8 finds mostly intrinsic polarization in YHO (E-03).
- No XRD is shown for the optimized film (F-04). The starting recipe is not given, and the Conclusion calls the cooling step an anneal (F-06).
- The ferroelectric curve in Fig. 3I matches Fig. 3H only if two early scans are left out and the rest renumbered; the paper does not say so (C-02).
- Cosmetic: Fig. 1G plots two breakdowns as leakage; Fig. 6 has no panel E; d(111) should be 3.00 Å, not 2.98 Å; refs. 1/7, 16/32 and 28/29 are duplicates; refs. 2 and 25 are incomplete.

## 6. References

- **Ref. 25** supports the statement that oxygen exchange accompanies switching, in a related stack. Its lattice data go against I-1's mechanism (read as the preprint).
- **Ref. 8** does not discuss wake-up in its own text, though it is cited for wake-up-free films. **Refs. 10 and 11** do support that statement.
- **Refs. 34 and 37 could not be read.** Ref. 37 is the basis of the EELS method, so whether its procedure would give the ratios in the text or in the figure is unknown.
- Relevant and not cited: oxygen pressure during LSMO growth affects the ferroelectricity of hafnia on it [C-012]; the surface electrochemical state controls hafnia's ferroic behaviour [C-007].

## 7. Methods

- **Sound:** the unscanned-band test, the AFM–STEM agreement on height, the full pole figure, multiple EELS regions with error bars, and openly stated device counts.
- **Gaps:** scan rate, ambient and current-map bias are missing; there is no valence reference for EELS and no stated STEM calibration; the number of films per class is missing; there is no data statement.

## 8. What would settle the open questions

1. **EELS or EDS line scans across the dark layer and the blister, including oxygen** (I-1, I-2).
2. **Charge passed during blistering against oxygen lost, with polarity-resolved scans on fresh areas** (I-2).
3. **Substrate-calibrated c-axis maps of pristine and scanned LSMO** (I-1, I-6).
4. Several films of each recipe, with yield, EELS and biased scans on each (I-5, I-7).
5. The spectra behind Fig. 5D and the text, with reference compounds (I-3, I-4).
6. Leakage against time, and cross-sections, for real capacitors (I-8).
7. Endurance and retention (I-9).

Items 1 to 3 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: sharp roughening at 9 V | established |
| B-04: leakage is transient | established in part |
| C-02: leaky against ferroelectric | established |
| C-04: uniform rise in devices with wake-up | established in part |
| C-08: height change is wake-up | established in part |
| D-03: blisters in the leaky region | established |
| D-08: homogeneous oxidation | established in part |
| D-10: leaky LSMO is inhomogeneous | established |
| D-12: leakage caused by vacancy inhomogeneity | established in part |
| E-01: uplift arises from LSMO oxidation | not established |
| E-05: competing oxygen evolution reaction | not established |
| E-06: reaction electrons are the leakage current | not established |
| F-02: reproducible 100 % yield | established in part |
| G-01: surface measurements probe the electrochemistry | established in part |
| G-03: practical route to reliability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | oriented growth | 1 | Supported | – | High |
| A-02 | phase purity from one scan | 1 | Partially Supported | Minor | Medium |
| A-03 | rhombohedral phase | 2 | Partially Supported | Minor | High |
| A-04 | smooth surface | 1 | Supported | – | High |
| A-05 | device counts | 2 | Supported | – | Medium |
| A-06 | remanent polarization | 2 | Partially Supported | Minor | Medium |
| A-07 | identical structure, different behaviour | 2 | Supported | – | High |
| B-01 | no change before scan 6 | 2 | Partially Supported | Minor | High |
| B-02 | sharp roughening at 9 V | 2 | Supported | – | High |
| B-03 | current only where deforming | 2 | Partially Supported | Minor | High |
| B-04 | leakage is transient | 2 | Partially Supported | Major | High |
| C-01 | weak bias dependence | 2 | Supported | – | High |
| C-02 | leaky against ferroelectric | 2 | Supported | – | High |
| C-03 | height step in the scanned area | 2 | Supported | – | High |
| C-04 | uniform rise in devices with wake-up | 2 | Partially Supported | Major | High |
| C-05 | height saturates | 2 | Partially Supported | Minor | High |
| C-06 | pristine area does not switch | 2 | Partially Supported | Minor | High |
| C-07 | PFM confirms switching after cycling | 2 | Partially Supported | Minor | Medium |
| C-08 | height change is wake-up | 2 | Partially Supported | Major | Medium |
| C-09 | no current in the ferroelectric region | 1 | Supported | – | Medium |
| D-01 | dark interfacial layer | 2 | Partially Supported | Minor | Medium |
| D-02 | layer matches the height rise | 2 | Supported | – | Medium |
| D-03 | blisters in the leaky region | 2 | Supported | – | High |
| D-04 | blister means gas evolution | 3 | Unsupported | Major | High |
| D-05 | cation transport from Joule heating | 2 | Partially Supported | Minor | Medium |
| D-06 | L3/L2 values | 2 | Contradicted | Major | High |
| D-07 | ratio drop means oxidation | 2 | Supported | – | Medium |
| D-08 | homogeneous oxidation | 2 | Partially Supported | Major | High |
| D-09 | c-axis of 3.92 Å | 2 | Partially Supported | Minor | High |
| D-10 | leaky LSMO is inhomogeneous | 2 | Supported | – | Medium |
| D-11 | wider lattice spread | 2 | Partially Supported | Minor | Medium |
| D-12 | leakage caused by vacancy inhomogeneity | 3 | Partially Supported | Major | High |
| E-01 | uplift arises from LSMO oxidation | 3 | Unsupported | Critical | High |
| E-02 | as-grown LSMO is oxygen deficient | 2 | Partially Supported | Major | Medium |
| E-03 | switching mediated by oxygen exchange | 2 | Partially Supported | Minor | High |
| E-04 | inhomogeneity explains device variability | 3 | Unsupported | Major | High |
| E-05 | competing oxygen evolution reaction | 3 | Unsupported | Critical | High |
| E-06 | reaction electrons are the leakage current | 3 | Unsupported | Critical | High |
| F-01 | 10 of 10 devices work | 2 | Supported | – | Medium |
| F-02 | reproducible 100 % yield | 2 | Partially Supported | Major | High |
| F-03 | more homogeneous Mn after optimization | 2 | Unsupported | Major | High |
| F-04 | phase unaltered | 2 | Unsupported | Minor | High |
| F-05 | competing pathways suppressed | 2 | Unsupported | Major | High |
| F-06 | systematic optimization | 2 | Partially Supported | Minor | High |
| G-01 | surface measurements probe the electrochemistry | 3 | Partially Supported | Major | High |
| G-02 | direct correlation established | 3 | Partially Supported | Major | High |
| G-03 | practical route to reliability | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Nukala et al., Operando observation of reversible oxygen migration and phase transitions in ferroelectric devices, arXiv:2010.10849v1 (2020); preprint of the paper's ref. 25 | full_text | confirmed |
| C-002 | C. Yin et al., Topotactic phase transition in epitaxial La0.7Sr0.3MnO3-δ films induced by oxygen getter assisted thermal annealing, arXiv:2508.21023v1 (2025) | full_text | confirmed |
| C-003 | Y. Yun et al., Intrinsic ferroelectricity in Y-doped HfO2 thin films, Nature Materials 21, 903-909 (2022) | full_text | confirmed |
| C-004 | Y. Wei et al., A rhombohedral ferroelectric phase in epitaxially strained Hf0.5Zr0.5O2 thin films, Nature Materials 17, 1095-1100 (2018) | full_text | confirmed |
| C-005 | P. Nukala et al., Guidelines for the stabilization of a polar rhombohedral phase in epitaxial Hf0.5Zr0.5O2 thin films, Ferroelectrics 569, 148-163 (2020) | full_text | confirmed |
| C-006 | R. K. Vasudevan et al., Ferroelectric or non-ferroelectric: why so many materials exhibit ferroelectricity on the nanoscale, arXiv:1701.01128 (2017) | full_text | confirmed |
| C-007 | K. P. Kelley et al., Ferroelectricity in Hafnia Controlled via Surface Electrochemical State, arXiv:2207.12525 (2022) | full_text | confirmed |
| C-008 | M. Varela et al., Atomic-resolution imaging of oxidation states in manganites, Physical Review B 79, 085117 (2009) | metadata | unverified |
| C-009 | M. Shao et al., Programmable Ferroelectricity in Hf0.5Zr0.5O2 Enabled by Oxygen Defect Engineering, Nano Letters 24, 1231-1237 (2024) | metadata | unverified |
| C-010 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | none | unverified |
| C-011 | N. Percie du Sert et al., The ARRIVE guidelines 2.0: Updated guidelines for reporting animal research, PLoS Biology 18(7), e3000410 (2020) | none | unverified |
| C-012 | B. N. Rao, S. Yasui, H. Yokota, Impact of Oxygen Pressure on Ferroelectric Stability of La-doped Hafnia Grown by PLD, arXiv:2308.07600 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Not read: refs. 34 and 37 (publisher and repository sites were not reachable), and the two checklist benchmarks C-010 and C-011. No verdict rests on them.
- Ref. 25 was read as its 2020 preprint, not the journal version.
- Values were read from figures at the resolution of the PDF; reading uncertainties are in `00_extraction.md`.
- The charge estimate assumes a 20 nm contact and about one line per second, because neither is stated. It applies to the tip current, not to the capacitors.
- No raw data were available.
