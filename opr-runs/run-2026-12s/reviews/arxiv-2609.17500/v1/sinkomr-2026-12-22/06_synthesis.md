# Review of "Visualizing Berry curvature in a Floquet-Chern insulator"

| | |
|---|---|
| Paper | arXiv:2609.17500v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper reports circular-dichroism Tr-ARPES on Bi2Se3 under circularly polarized mid-infrared pumping and takes the difference between pump helicities (D) as a map of light-induced Berry curvature. The measurement of a pump-helicity-odd dichroism, absent with linear pumping, is a real and interesting result. Three things do not hold as written: the strong-drive calculation (Fig. 3D) does not follow from the stated model parameters; the response does not disappear after time zero as the text says, but weakens mainly away from the Dirac point; and the step from D to Berry curvature and topology is assumed more than shown. The most important reason for caution on the "agreement with calculations" is the first of these.

**In plain language.** The authors shine twisted infrared light on a crystal and look for a "twist" in how its electrons respond. They do see a signal that depends on the direction of the light's rotation. Whether it measures the specific quantum-geometric quantity they name is not yet established, and one of the computer predictions they compare with appears to use a stronger light field than the one they state.

## 2. What the paper establishes
- Floquet/photon-assisted replicas at the pump photon energy (A-01).
- A double difference that correctly isolates the pump-helicity-odd, probe-helicity-odd intensity (A-03), with a linear-pump null on the same colour scale (A-08), a well-chosen control.
- A symmetry argument that pure Volkov dressing cancels on the measured cut (A-05), and correct two-band algebra relating orbital moment and Berry curvature (A-06).
- Sign-alternating D features from the lower cone up to about E_F, repeating with a spacing near the photon energy (B-01, B-02, narrowed).
- A change of the D pattern with fluence (C-01, C-02, narrowed) and with delay (D-04).
- Replica intensity nearly symmetric in time (D-05) and a fitted electron temperature that rises after time zero (D-06).

## 3. Main problems
### 3.1 Critical
None.

### 3.2 Major
#### I-1: The calculated maps and the stated parameters disagree (C-04, C-05)
Fig. 3D is captioned beta about 0.26. Rebuilding Eqs. 15-26 with the stated vF, E_D, D, field and photon energy gives an 18 meV Dirac gap and a map dominated by the Dirac point at -0.23 and -0.26 eV, unlike Fig. 3D. Fig. 3D is closely reproduced at beta about 0.55-0.6 (cosine similarity 0.87-0.93 against 0.54-0.56 in two implementations; gap about 80 meV). Calculation by this review, described in the methods section; broadening was scanned. The claim of agreement with experiment therefore rests on a calculation whose inputs are not what the text states, and the comparison is visual only. The gap reported by Wang et al. (53 meV) corresponds to a velocity near 3 eV A [C-001], not 1.7. Resolution: the code, or the actual parameters, and a simulated D analysed like the data.

#### I-2: D is not shown to be Berry curvature, and hence not a direct probe of topology (A-04, E-02)
Eq. 14 makes D proportional to occupation, an unknown matrix element, the band separation and Berry curvature. Circular dichroism in this material family depends on photon and final-state energy [C-008], [C-004]; Floquet-Volkov interference is helicity-odd and not quantified [C-006]. D is one-signed well above E_F, unexplained. The measurement is one symmetrized momentum cut. Resolution: photoemission modelling of D including interference, or a second probe energy.

#### I-3: The reported redistribution with fluence may be largely gap widening (C-02)
Fixed boxes cannot tell transfer of curvature from a gap that moves features out of the box. In the paper's own model, the Dirac-box signal falls by a factor of ten or more as the gap widens while the other box changes by less than a factor of two. Resolution: integrals that follow the features.

#### I-4: "Alternating and periodic" is shown only up to about E_F (B-01, B-02)
Above about +0.01 eV, Fig. 2F is essentially one-signed. No noise level is given. Resolution: unsmoothed, unsymmetrized D with uncertainties at positive energy.

#### I-5: The decay after time zero is overstated (D-02, D-03, D-09, E-01)
Fig. 4B, on a shared colour scale, shows a Dirac-point feature at +0.2 ps as intense as any at -0.2 ps. The rms of D at +0.2 ps is 0.74-0.93 of its -0.2 ps value over wide energy windows (replica intensity 0.94), so the overall fall is modest; the clear loss is away from the Dirac point, including the avoided-crossing part (D-03). The sentence that the response disappears is contradicted by the figure (D-09). For the gap, a single-peak fit replaces the two-peak fit at +0.1 ps, which shows loss of resolution, not a measured decay (D-02), so the inference of weakened hybridization with persisting replicas is indirect (E-01). Resolution: integrated |D| against delay to later times, and upper limits on the splitting.

## 4. Minor and cosmetic points
- Gaps other than at the Dirac point rest on curvature maps (A-02).
- Symmetrization is applied to everything shown; no raw D (A-07).
- Replicated-point features do not by themselves exclude photon-assisted copies (B-03).
- Fig. 3E rises slightly before falling and has no error bars (C-01); the replica-weight explanation is untested (C-06).
- Two-peak splittings (34-61 meV) lie below the single-peak width and exceed the 18-23 meV implied by the stated parameters; Fig. 4 fluence is unstated (D-01).
- The time asymmetry rests on one data set (D-04); heating is a hedged hypothesis (D-07); the coupling inference inherits C-02 (D-08).
- Data deposit has no DOI (E-04).
- Fig. 2F guide lines are spaced about 137 meV, not 145 meV.
- n = 5.5-6 is attributed to [12] and [45]; [12] reports 4.93 [C-001]; effect on the field is under 15% (C-03).
- Dirac-point energies differ between data sets (-0.21 to -0.37 eV) without explanation.
- E_F lies about 0.2 eV above the Dirac point, so "insulator" describes the Floquet bands, not the measured state.

## 6. References
Cited sources checked support their general use [C-002] to [C-006], [C-009]; [12] supports the Floquet observations but not the quoted index; [21] was read as its first preprint and its specific dephasing use was not confirmed [C-007]. Scholz et al. [C-008] is relevant and not cited. References without printed identifiers, other than those looked up, were not checked.

## 7. Methods
Instrumentation, the helicity decomposition and the linear-pump control are sound. Gaps: photoemission modelling, stated normalization and noise for D, box and fit sensitivity, reproducible model inputs, data-set bookkeeping and code.

## 8. What would settle the open questions
1. Code or true parameters for Fig. 3C, D (I-1).
2. Simulated D, with occupation, dE weighting and Floquet-Volkov interference, analysed with the same boxes (I-2, I-3).
3. Unsymmetrized D with noise, including negative delay (I-4).
4. Integrated |D| and splitting upper limits to later delays (I-5).
5. A second probe photon energy.
There are no Critical findings; items 1 to 4 address the Major ones.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| A-04: D isolates Berry curvature | established in part |
| B-01: alternating-sign features | established in part |
| B-02: repeat at the photon energy | established in part |
| C-02: redistribution with drive | established in part |
| C-05: agreement with calculation | established in part |
| D-02: gap decays faster than replicas | established in part |
| D-03: Berry curvature decays faster | established in part |
| E-01: replicas outlast hybridization | established in part |
| E-02: direct probe of topology | established in part |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Replicas appear at the photon energy | 1 | Supported | none | High |
| A-02 | Gaps at Dirac point, avoided crossings, replicated point | 2 | Partially Supported | Minor | Medium |
| A-03 | Double difference selects the odd-odd component | 1 | Supported | none | High |
| A-04 | D isolates Berry curvature | 3 | Partially Supported | Major | Medium |
| A-05 | Pure Volkov term cancels | 2 | Supported | none | Medium |
| A-06 | Two-band OAM and Berry curvature | 1 | Supported | none | High |
| A-07 | Symmetrization removes in-plane OAM | 2 | Partially Supported | Minor | Medium |
| A-08 | Linear pump gives no sizable signal | 2 | Supported | none | Medium |
| B-01 | Alternating-sign features across the gaps | 2 | Partially Supported | Major | Medium |
| B-02 | Repetition at the photon energy | 2 | Partially Supported | Major | Medium |
| B-03 | Replica features distinguish a driven state | 2 | Partially Supported | Minor | Medium |
| C-01 | Box ratio falls with fluence | 2 | Partially Supported | Minor | Medium |
| C-02 | Drive redistributes the geometric response | 2 | Partially Supported | Major | Medium |
| C-03 | Field estimate | 1 | Supported | none | Medium |
| C-04 | Stated parameters of the calculated maps | 2 | Contradicted | Major | High |
| C-05 | Calculation reproduces the experiment | 2 | Partially Supported | Major | Medium |
| C-06 | Redistribution due to replica weight | 2 | Unsupported | Minor | Medium |
| D-01 | Two-peak structure and resolved gap | 2 | Partially Supported | Minor | Medium |
| D-02 | Gap decays faster than replicas | 2 | Partially Supported | Major | Medium |
| D-03 | Berry curvature decays faster than replicas | 2 | Partially Supported | Major | Medium |
| D-09 | Berry-curvature response disappears | 2 | Contradicted | Major | High |
| D-04 | Asymmetry in time of the D distribution | 2 | Partially Supported | Minor | Medium |
| D-05 | Replica intensity nearly symmetric | 1 | Supported | none | Medium |
| D-06 | Electron temperature rises after t0 | 1 | Supported | none | High |
| D-07 | Heating causes the asymmetry | 2 | Unsupported | Minor | Medium |
| D-08 | Coherent coupling reduced at later delays | 2 | Partially Supported | Minor | Low |
| E-01 | Replicas outlast coherent hybridization | 2 | Partially Supported | Major | Medium |
| E-02 | Direct probe of light-induced topology | 3 | Partially Supported | Major | Medium |
| E-03 | Not directly resolved before | 2 | Supported | none | Low |
| E-04 | Data availability | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. H. Wang, H. Steinberg, P. Jarillo-Herrero, N. Gedik, Observation of Floquet-Bloch states on the surface of a topological insulator, Science 342, 453 (2013) | full_text | confirmed |
| C-002 | M. Schüler et al., How circular dichroism in time- and angle-resolved photoemission can be used to spectroscopically detect transient topological states in graphene, Phys. Rev. X 10, 041013 (2020) | full_text | confirmed |
| C-003 | M. Schüler et al., Local Berry curvature signatures in dichroic angle-resolved photoelectron spectroscopy from two-dimensional materials, Science Advances 6, eaay2730 (2020) | full_text | confirmed |
| C-004 | I. Sidilkover et al., Reexamining circular dichroism in photoemission from a topological insulator, Phys. Rev. Research 7, 033027 (2025) | full_text | confirmed |
| C-005 | S. Fragkos et al., Floquet-Bloch valleytronics, Nature Communications 16, 5799 (2025) | full_text | confirmed |
| C-006 | F. Mahmood et al., Selective scattering between Floquet-Bloch and Volkov states in a topological insulator, Nature Physics 12, 306 (2016) | full_text | confirmed |
| C-007 | M. Merboldt et al., Observation of Floquet states in graphene, Nature Physics 21, 1093 (2025) | full_text | confirmed |
| C-008 | M. R. Scholz et al., Reversal of the circular dichroism in the angle-resolved photoemission from Bi2Te3, Phys. Rev. Lett. 110, 216801 (2013) | full_text | confirmed |
| C-009 | G. Martinez et al., Determination of the energy band gap of Bi2Se3, Scientific Reports 7, 6891 (2017) | full_text | confirmed |

## Appendix C: Limits of this review
No raw data or code. Pixel-based reads of colour maps are approximate (colour scales are unlabelled, D is in arbitrary units). The calculation check assumes the equations as printed; truncation and broadening are not stated. The literature search was limited. Sources were read as arXiv versions where so noted, and most of the paper's references without identifiers, none of which this review relies on, were not checked.
