# Review of "Design Method of Quasi-Lumped Element Bandpass Filters Using Superconducting Coplanar Waveguide for Millimeter-Wave Multichroic Imaging"

| | |
|---|---|
| Paper | arXiv:2606.29790v2 |
| Notices on the paper | none found (arXiv listing and Crossref record; publisher page not opened) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper gives a workflow for 8th-order quasi-lumped CPW bandpass filters, simulated designs at 150, 220 and 270 GHz with a triplexer, and one measured 7.5 GHz scaled filter. The circuit values, line parameters and dimensions recompute, the simulated filters meet their bands under the stated lossless model, and the measured chip has passband edges where its simulation puts them. Two things are narrower than written. The measured filter is a Nb, 50 Ω design that differs from the NbTiN, 90 Ω designs, so it does not test them. The triplexer and the ease of array integration rest on a circuit model with ideal junctions and do not address CPW ground crossovers.

**In plain language.** The authors design tiny superconducting filters that would sort millimetre-wave light into three colours for astronomy cameras. The computer designs look consistent. The one device built and measured is a larger, lower-frequency relative that behaves as its own simulation predicts, but it is not the same design as the proposed filters. Whether the three-filter combination works as a real chip has not been shown.

## 2. What the paper establishes

- The ideal ladder of Table I gives the stated 0.2 dB Chebyshev response and bandwidths (B-01), checked here by recomputation; line parameters and element limits recompute (B-02, B-05).
- Lumped elements cannot supply the values needed under the stated topology, film and process constraints (B-04, B-06).
- The workflow yields simulated designs at three bands with elements up to about λg/4 (C-01, D-01, D-02, D-04, D-05).
- In the stated circuit model the triplexer has leakage below −30 dB and the quoted footprint (D-06, D-08).
- A 7.5 GHz chip shows a steep bandpass whose edges match its HFSS simulation (E-02, F-01). The lossy ground, backside metal and the stated thickness mismatch are careful features of that test.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured device does not test the reported designs (E-01)

The abstract and Sec. I say the scaled measurement demonstrates the validity of the proposed design. The chip's original was a Nb, 50 Ω, BW 40 GHz filter (Sec. IV-A). The reported designs assume NbTiN with Ls = 1 pH/□, 90 Ω ports and, at 150 GHz, BW 45 GHz (Sec. III-A, Table IV). The dimensions of the tested filter are not given.

Calculation, with its assumption: in the 2 µm inductor line, Ls/w = 0.5 pH/µm, at least 35% of the 1.44 pH/µm of Table II. In a line 20 times wider (assumed, since the dimensions are not given) with Nb at about 0.11 pH/□ [C-002], it is about 0.003 pH/µm, below 1%. The conclusion survives a wider or narrower line by several times. The test therefore covers geometry, permittivity and EM modelling, and not the kinetic-inductance part of the mm-wave designs (which can be significant in superconducting CPW [C-001]), their losses or the multiplexer.

What does stand: a CPW quasi-lumped 8th-order filter at 7.5 GHz behaves at its edges as simulated. What would resolve it: the tested dimensions, and a measurement of a Table IV design or an analogue with a matched kinetic fraction.

#### I-2: CPW junctions and ground ties are not addressed (A-04, D-07)

The abstract says the filters can be easily integrated into large arrays, and Sec. V says the triplexer's feasibility was shown. The triplexer evidence is a cascade of filter matrices with ideal junctions (Sec. III-B, Fig. 6). CPW asymmetries and discontinuities excite a slot-line mode that is suppressed by ties between ground planes [C-005]; a submillimetre CPW filter-bank design reports that air bridges are required [C-006]. Neither crossovers nor junction EM appear in the paper.

This does not show the triplexer would fail. It shows that a single-layer, ready-to-integrate multiplexer has not been demonstrated on paper. A full-wave simulation of the whole manifold, with and without bridges, would decide it.

## 4. Minor and cosmetic points

- C-02: the size of the frequency and bandwidth shifts is not given.
- C-04: "better" performance and "reduced" crosstalk have no baseline.
- D-03: in-band S11 maxima range from about −9 to −22 dB, so "nearly equal-ripple" is loose.
- D-09: the Table V sizes for [7] and [9] could not be checked (Cannot Evaluate).
- E-03, E-04: the supporting simulation and the lossless-ground control are not shown (Cannot Evaluate).
- E-05: relative transmittance reaches about +2 dB, so the normalization error is at least that; fine for edges, not for insertion loss.
- E-06: above 9 GHz the measured level is mostly above simulation, by up to nearly 50 dB.
- E-07: the cause of the ripple is untested.
- D-04 (Supported) note: the 150 GHz response turns upward in the last GHz before 350 GHz; extending the plot would show what lies above.

## 6. References

[10] supports its use (abstract). [6] and [17] support theirs in part (abstracts). [7], [9] and [12] could not be read: network restrictions or no open copy. The nine DOI records match. A related CPW filter-bank design that requires air bridges [C-006] is not cited.

## 7. Methods

Circuit synthesis and line models are sound and recompute. The fitted-cascade model is not compared with full EM and the optimizer is not specified. No loss or tolerance analysis is given (a 10% error in Ls could move the 150 GHz band by roughly 3 GHz, a rough calculated estimate). The cryogenic normalization locates edges but not absolute level. No data or design files are offered.

## 8. What would settle the open questions

1. (Smallest set for the Major findings) State the scaled filter's dimensions, and measure a structure with representative kinetic inductance.
2. (Same set) Full-wave EM of the complete triplexer with ground crossovers.
3. Loss-inclusive simulation and an Ls and line-width tolerance sweep.
4. Overlay of cascaded-matrix and full-EM responses.
5. Lossless-ground trace, raw reference and device traces, and a swapped-path repeat.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: easy integration into large arrays | established in part |
| B-06: lumped-element requirements cannot be met | established |
| C-01: quasi-lumped design method | established |
| D-01: designs at three bands | established |
| D-06: triplexer leakage below −30 dB (simulated) | established |
| D-07: triplexer design feasibility | established in part |
| E-01: scaled model validates the design | established in part |
| F-01: 8th-order filter demonstrated at 7.5 GHz | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lumped designs are compact and reject harmonics | 1 | Supported | none | High |
| A-02 | Limits of microstrip filters | 1 | Supported | none | Medium |
| A-03 | CPW 350 GHz filters were demonstrated | 1 | Supported | none | Medium |
| A-04 | Easy integration into large arrays | 2 | Partially Supported | Major | Medium |
| B-01 | Ideal lumped values of Table I | 1 | Supported | none | High |
| B-02 | CPW line parameters of Table II | 1 | Supported | none | High |
| B-03 | IDC capacitance of 35 µm structures | 1 | Supported | none | Low |
| B-04 | Shunt capacitance shortfall | 1 | Supported | none | Medium |
| B-05 | 150 GHz series capacitance too large | 1 | Supported | none | High |
| B-06 | CPW cannot meet lumped-element requirements | 1 | Supported | none | Medium |
| C-01 | A quasi-lumped design method is established | 2 | Supported | none | Medium |
| C-02 | Systematic frequency and bandwidth shifts | 1 | Unsupported | Minor | High |
| C-03 | Cascaded matrices cost less than full EM | 1 | Supported | none | Medium |
| C-04 | Better bandpass performance and lower crosstalk | 2 | Unsupported | Minor | High |
| D-01 | Design solutions at three bands | 2 | Supported | none | High |
| D-02 | In-band return loss above 9 dB | 1 | Supported | none | High |
| D-03 | Nearly equal-ripple Chebyshev response | 1 | Partially Supported | Minor | High |
| D-04 | No higher-order harmonics up to 350 GHz | 1 | Supported | none | High |
| D-05 | Elements no longer than about λg/4 | 1 | Supported | none | High |
| D-06 | Triplexer crosstalk below −30 dB | 2 | Supported | none | Medium |
| D-07 | Feasibility of the triplexer design | 2 | Partially Supported | Major | Medium |
| D-08 | Triplexer footprint | 1 | Supported | none | High |
| D-09 | Size comparison with earlier triplexers | 1 | Cannot Evaluate | Minor | Medium |
| D-10 | Why the triplexer is large | 1 | Supported | none | Medium |
| E-01 | Scaled model demonstrates the validity of the design | 2 | Partially Supported | Major | High |
| E-02 | Passband and cutoff agree with simulation | 1 | Supported | none | High |
| E-03 | Narrower passband from substrate thickness | 1 | Cannot Evaluate | Minor | High |
| E-04 | Lossless ground gave spurious resonances | 1 | Cannot Evaluate | Minor | High |
| E-05 | Reference-line normalization | 1 | Partially Supported | Minor | High |
| E-06 | No significant substrate-mode resonances | 1 | Partially Supported | Minor | Medium |
| E-07 | Cause of the passband ripple | 1 | Unsupported | Minor | High |
| E-08 | Cutoff frequencies unaffected | 1 | Supported | none | Medium |
| E-09 | Over-etch has little effect | 1 | Supported | none | Medium |
| F-01 | Demonstration of an 8th-order filter at 7.5 GHz | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Göppl et al. | abstract | corrected |
| C-002 | Suzuki et al. | abstract | confirmed |
| C-003 | Ranzani et al. | abstract | confirmed |
| C-004 | Yeh and Anlage | abstract | confirmed |
| C-005 | Chen et al. | abstract | confirmed |
| C-006 | Endo et al. | abstract | corrected |
| C-007 | Ding | abstract | confirmed |
| C-008 | Kumar et al. | abstract | confirmed |
| C-009 | Cameron and Yu | abstract | confirmed |
| C-010 | Suzuki et al. | metadata | unverified |
| C-011 | A. Suzuki | none | unverified |
| C-012 | Nomura and Kobayashi | none | unverified |
| C-013 | Closed-form interdigital-capacitor expression (attributed from memory to I. Bahl) | none | unverified |

## Appendix C: Limits of this review

- [7], [9], [12] not read; [6], [10], [17] read as abstracts only; a separate paper by the authors of [7] read in part. Several hosts were refused by the network settings.
- The published IEEE version was not compared with arXiv v2.
- No data, layouts or HFSS/Sonnet models were available; no EM simulation was run here. The recomputations are ideal-circuit and closed-form only.
- Values read from plots carry the uncertainties stated in the extraction.
- The interdigital-capacitor closed form used for B-03 was recalled, not opened.
