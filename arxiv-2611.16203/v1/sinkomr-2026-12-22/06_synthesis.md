# Review of "Controlled Growth and Disorder Mitigation of GaAs1-xSbx/InAs Core-Shell Quantum Wires"

| | |
|---|---|
| Paper | arXiv:2611.16203v1 |
| Notices on the paper | none found on arXiv; publisher pages not reachable (403) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows InAs shells on GaAsSb cores and reports that raising Sb from x = 0.15 to 0.35 halves the stacking-fault density, raises field-effect mobility from 3850 to 4800 cm2/Vs, eases pinch-off, and gives Aharonov-Bohm-like oscillations. The growth, the ordering of the four device mobilities and the threshold shift are shown. The causal reading (lattice mismatch as the disorder source), the comparisons with GaAs/InAs and the tubular-interference interpretation are established only in narrower form. The main reason: there is no GaAs-core sample, only two compositions were measured electrically with two devices each, and other variables change along with x. No finding is rated Critical. The published journal version was not read.

**In plain language.** The authors changed the recipe of the inner core of a tiny wire so that it fits the outer layer better. The wires with the better fit had fewer flaws and let electrons move more easily in the few devices tested. That the better fit is the reason, and how much better this is than the usual recipe, has not been shown. The wave-interference pattern they report could also come from random scattering.

## 2. What the paper establishes

- Core-shell wires with smooth shells were grown at three Sb fluxes, with zinc-blende shells (A-01, B-01, B-03).
- All four devices pinch off; both x = 0.35 devices have higher mobility than both x = 0.15 devices in both sweep directions under the paper's capacitance model (C-02, C-04).
- Threshold voltages are far less negative at x = 0.35 (C-08); I-V curves are linear (C-01).
- Vegard lattice constants and the mismatch reduction are right (C-07, E-01).
- Conductance shows reproducible structure with field (D-01); transverse-field periods differ from the cross-section, as hedged (D-07).
- Methods done well: per-wire dimensions are plotted (S1-S3), every defect region of a representative wire is shown (S5, S6), Table S1 gives geometry, C and both sweeps, and raw magnetoconductance traces are given (S10a).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Cause and comparison are not isolated (C-05, C-09, E-02, E-04, E-05)

Only x = 0.15 and 0.35 devices were measured, two each. Threshold voltages differ by about 39 V, so carrier densities differ (of order 9×10^17 cm^-3, a calculation from C and ΔVth), and band alignment changes with x. The measured devices have similar outer radii (Table S1), but their core sizes are reported only for device A, and the grown samples differ in mean core diameter (81 against 114 nm, Figs. S1, S3). None of these is separated from lattice mismatch. A threshold shift is a change of offset and does not by itself show better gate tunability. All comparisons with GaAs cores have no control sample. E-05 (practical route to low-disorder devices) follows E-04. Resolution: an x = 0 sample and density-matched devices with per-device geometry.

#### I-2: GaAs/InAs baseline and fewer defects than on GaAs cores (C-06, E-03)

The mobility baseline "below 500 cm2/Vs" is a single master's thesis that could not be opened [C-008]. No GaAs-core shell was grown and no misfit dislocations were counted at any x. Rieger et al. report misfit dislocations in GaAs/InAs [C-005], which makes the expectation reasonable but is not this paper's test. Resolution: matched x = 0 growth and published mobility values with their extraction method.

#### I-3: Headline defect and mobility numbers lack their basis (B-02, C-03)

The factor of two in stacking faults is visible on one wire per composition (16 and 8 faults); the stated average over more than 30 wires has no spread. The abstract's 3850 and 4800 cm2/Vs are up-sweep means of two devices; down-sweeps give 3430 and 4195. The capacitance model is not described. My estimate: a lead-free calculation for a hexagonal wire on SiO2 gives about 40 aF after the 20% reduction against 26.3 aF tabulated (device A); including assumed leads gives about 31 aF. Absolute mobilities could therefore be lower by roughly 15-35%; the ratio between compositions is much less affected [C-001]. Resolution: per-wire counts, the capacitance model, both sweeps in the text.

#### I-4: "No significant defects" leaves out an interface ring in Fig. 3a (B-06)

A beaded dark ring follows the core-shell interface of the x = 0.35 section, and the SI says interface defects become "noticeably less frequent" with x, not absent. The high-resolution fields of core and shell interiors do support the sentence there. The ring could be strain or preparation contrast; nothing shown decides. Resolution: interface dislocation analysis.

#### I-5: Aharonov-Bohm reading is not separated from conductance fluctuations (D-02, D-03, D-04, D-08)

The area arithmetic is correct, but in a reanalysis of the raw traces (digitized from Fig. S10a) the prominence of the peak depends on the background subtraction: short windows make 3.95 T^-1 the largest, and with polynomial detrending the maximum sits at 2.25 T^-1 with 1.5 T^-1 nearly as high. Single traces peak between 1.2 and 4.0 T^-1. Perpendicular-field fluctuations are about twice as large as axial ones. Device C's gate-averaged peak is near 1.7 T^-1, not the captioned 2. No angle series separates h/e orbits from fluctuations [C-004]. Phase coherence in some form is evident; a tubular-orbit origin is compatible with the data but not shown. Resolution: field-angle series, dense gate map, unfiltered spectra.

## 4. Minor and cosmetic points

- A-02: no Sb EDS data shown. A-06: no test of intermixing.
- A-03: core quality shown only in small fields.
- A-04: core diameter rises with x, but shell thickness is not monotonic (17.5, 24.6, 19.0 nm).
- A-05: the 82 nm core and 22 nm shell match the EDS maps, but Fig. 3a reads about 10% larger, the Fig. 3h distance axis is about 1.5-1.8 times too long, and this core is smaller than all ten in Fig. S3.
- B-04: x = 0.30 density has no counts shown. B-05: FFT splitting not quantified.
- B-07: In signal inside the core in the line scan. B-08: S7-S8 show x = 0.15 and 0.30, not the measured 0.35 devices.
- C-10: the general pinch-off difficulty in GaAs/InAs rests on an unread thesis [C-008]; one accessible device supports it in part [C-003].
- C-11: 20% factor borrowed from InSb wires.
- D-05: second peak assignment to h/2e is tentative. D-06: outer-surface location relies on a GaAs-core band picture.
- Fig. 4e: broken y axis without a mark. Error bars are "standard deviations" in text, "differences" in the caption.
- No data availability statement. The "have also been observed" supercurrent sentence (p.3) has no citation of its own.

## 6. References

Ref. 25 supports the 20% procedure for InSb wires (in part); refs 13, 11 and 18 support their background use; ref 23 supports core quality in general. Refs 21 and 24 could not be read; ref 16 was read only as an abstract, which does not settle the surface-accumulation point.

## 7. Methods

Sound: per-wire dimensions, display of all defect regions on one wire, device sectioning, both sweeps tabulated, raw traces supplied. Gaps: no composition data, no defect spread, undescribed capacitance model, n = 2 with confounders, filter-dependent spectra, no data deposit.

## 8. What would settle the open questions

No Critical findings. In order of weight:
1. An x = 0 (GaAs core) sample grown, counted and measured identically.
2. Density-matched and geometry-matched mobility on more devices, with the capacitance model stated.
3. Field-angle series and dense gate-field map; unfiltered spectra.
4. Per-wire defect tables and interface dislocation analysis.
5. Quantified Sb EDS.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: stacking faults halve | established in part |
| C-03: mobility 3850 to 4800 | established in part |
| C-05: attributed to mismatch | established in part |
| C-09: easier pinch-off and tunability | established in part |
| D-03: AB-like, tubular phase-coherent shell | established in part |
| E-02: quality and performance improved | established in part |
| E-04: mismatch a critical disorder source | established in part |
| E-05: practical route to low disorder | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Continuous smooth shells | 1 | Supported | — | Medium |
| A-02 | Sb contents from EDS | 1 | Unsupported | Minor | High |
| A-03 | Core quality precludes shell degradation | 1 | Partially Supported | Minor | Medium |
| A-04 | Core diameter and shell thickness trend | 1 | Partially Supported | Minor | High |
| A-05 | Dimensions of the cross-sectioned wire | 1 | Partially Supported | Minor | Medium |
| A-06 | No segregation or intermixing | 1 | Unsupported | Minor | Medium |
| B-01 | Zinc-blende shell at x=0.15 | 1 | Supported | — | Medium |
| B-02 | Stacking-fault density halves | 2 | Partially Supported | Major | Medium |
| B-03 | Few faults, no twins at x=0.35 | 1 | Supported | — | Medium |
| B-04 | Defect density at x=0.30 | 1 | Unsupported | Minor | High |
| B-05 | Overlapping FFT spots | 1 | Partially Supported | Minor | Medium |
| B-06 | No significant defects in cross-section | 2 | Partially Supported | Major | Medium |
| B-07 | Sharp interface, separated elements | 1 | Partially Supported | Minor | Medium |
| B-08 | Post-transport cross-sections confirm trend | 1 | Unsupported | Minor | High |
| C-01 | Linear I-V | 1 | Supported | — | High |
| C-02 | Devices pinch off | 1 | Supported | — | High |
| C-03 | Mobility 3850 to 4800 | 2 | Partially Supported | Major | Medium |
| C-04 | Higher mobility in both sweeps | 1 | Supported | — | High |
| C-05 | Enhancement attributed to mismatch | 2 | Partially Supported | Major | High |
| C-06 | GaAs/InAs mobility baseline | 1 | Cannot Evaluate | Major | Low |
| C-07 | Lattice constants and mismatch | 1 | Supported | — | High |
| C-08 | More negative thresholds at x=0.15 | 1 | Supported | — | High |
| C-09 | Sb eases pinch-off and tunability | 2 | Partially Supported | Major | Medium |
| C-10 | GaAs/InAs hard to pinch off | 1 | Partially Supported | Minor | Medium |
| C-11 | Capacitance model | 1 | Partially Supported | Minor | Medium |
| D-01 | Quasi-periodic oscillations | 1 | Supported | — | High |
| D-02 | Dominant 2.5 per tesla peak and area | 2 | Partially Supported | Major | High |
| D-03 | AB-like, phase-coherent tubular shell | 2 | Partially Supported | Major | Medium |
| D-04 | Robust against gate voltage | 2 | Partially Supported | Major | Medium |
| D-05 | Second peak read as h/2e | 2 | Unsupported | Minor | Medium |
| D-06 | Carriers near the outer surface | 2 | Unsupported | Minor | Medium |
| D-07 | Perpendicular-field loops | 1 | Supported | — | Medium |
| D-08 | Device C oscillations | 2 | Partially Supported | Major | High |
| E-01 | Sb reduces mismatch | 1 | Supported | — | High |
| E-02 | Quality and performance improved | 2 | Partially Supported | Major | High |
| E-03 | Fewer defects than on GaAs cores | 2 | Unsupported | Major | High |
| E-04 | Mismatch is a critical disorder source | 2 | Partially Supported | Major | Medium |
| E-05 | Practical route to low-disorder devices | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wunnicke 2006, arXiv:cond-mat/0607379 | full_text | confirmed |
| C-002 | Gul et al. 2015 | full_text | confirmed |
| C-003 | Zellekens et al., arXiv:2402.13880 | full_text | confirmed |
| C-004 | Haas et al. 2016 | full_text | confirmed |
| C-005 | Rieger et al. 2012 | abstract | confirmed |
| C-006 | Li et al. 2017, Nano Lett. | abstract | confirmed |
| C-007 | Li et al. 2017, J. Alloys Compd. | metadata | unverified |
| C-008 | Gul thesis 2012 | none | unverified |
| C-009 | Blomers et al. 2013 | abstract | confirmed |
| C-010 | Gul et al. 2014 | abstract | confirmed |

## Appendix C: Limits of this review

- The published J. Phys. Chem. Lett. version and its SI were not read (403).
- Refs 21 and 24 were not read; refs 11, 16, 23 and Blomers only as abstracts.
- Values from figures were read or digitized from embedded images; the FFT reanalysis assumes a moving-average background and carries digitization error.
- The capacitance estimate assumes lead dimensions that the paper does not give.
- No raw data were available. No pixel-level image-duplication search was made.
