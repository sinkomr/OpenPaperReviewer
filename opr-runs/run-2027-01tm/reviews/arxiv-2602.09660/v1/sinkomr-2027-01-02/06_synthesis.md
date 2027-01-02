# Review of "Direct Visualization of Room-temperature Stair-stepped Quantum Spin Hall States in Bi4Br4"

| | |
|---|---|
| Paper | arXiv:2602.09660v1 |
| Notices on the paper | none found. A published version exists (doi:10.1093/nsr/nwag644) with a changed title and abstract; this review is of v1 |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images α-Bi4Br4 nanowires by microwave impedance microscopy and reports room-temperature quantum spin Hall states on stair-stepped side facets. It does show an enhanced microwave response along the sidewalls, from 4.2 K to 300 K, which weakens where the wire is lower. It does not show that these are topological or that they are separate, decoupled edge channels. The most important reason is that the field and temperature changes are small, partly shared by the top face and untested against any trivial conductor, while, if the facets are monolayer steps, their angles imply spacings of only about 2 nm, comparable to the reported size of one edge state.

**In plain language.** The microscope sees that the sloping sides of these tiny wires respond more strongly than their flat tops, even at room temperature. That suggests the sides conduct better. The measurements cannot tell whether this is the special, protected kind of conduction the title describes. An ordinary conducting surface could look much the same.

## 2. What the paper establishes

- Bright sidewall response on several wires, at 4.2 K, 77-270 K and 300 K (C-01, C-02, C-03; B-07 relies on the later supplement).
- The sidewall signal decreases modestly with temperature (C-03) and falls along a tapering wire (E-02); this height dependence argues against a lone hinge-mode pair as the whole signal (part of E-05).
- The response curve has the usual MIM shape (A-09), and the background statements about Bi4Br4 are mostly supported (A-01, A-02, A-03, A-05, A-07, C-07, A-10).
- A lone pair of hinge modes cannot be the whole signal (E-09).
- Good practice: single and averaged profiles, up and down field sweeps, and measured topography in the FEA model.

## 3. Main problems

### 3.1 Critical

#### I-1: No measurement identifies the channels as topological (D-07, D-02, D-05)

The temperature and field runs are offered as confirmation of topology. The channel signal falls about 12% from 77 to 270 K (Fig. 3d). From 0 to 10 T it falls 3-5%, and so does the top face (Fig. 4d). Up and down sweeps differ by up to 0.06 V, about the size of the field effect. The text says the Im signals decrease and the Re signals increase monotonically (D-01, Minor: the net change has that sign); Fig. 4d,e show a rise from 0 to 2.5 T in several Im traces and a fall in Re dips from 7.5 to 10 T. No transport, quantization, spin or field-angle data are given, and the proposed gap opening and spin imbalance are not tested. A non-topological conducting sidewall would look the same. Resolution: a trivial-conductor control of the same shape, field-angle dependence, or non-local or quantized transport.

#### I-2: Spatial decoupling of the step-edge states is assumed, not shown (E-01, A-06)

**Calculation, assuming evenly spaced single-layer steps.** With a monolayer height h ≈ 0.96 nm [C-003], the terrace width is w = h/tan θ: 2.1 nm at 25.0° and 1.8 nm at 28.4° (Fig. 2d). The cited theory showed decoupling at about 5 nm [C-001]. The measured crystal-side decay length of the step-edge state is about 2.1 nm [C-002], so at these spacings the overlap is not obviously small. The (102) plane of this crystal is inclined 30.8° (computed from lattice constants in [C-006]), close to the measured angle on one side (the other side would need a different plane), and coupled step-edge states forming surface states on (102) nanowire surfaces are reported [C-011, abstract only]. No step or individual channel is resolved; the MIM tip is about 50 nm [C-007].

The conclusion is sensitive to the step arrangement: bunched steps would give wider terraces, but with risers of aligned layers, which the paper says hybridize. The AFM angle itself may be flattened by the tip. Resolution: cross-sectional TEM and STM/STS of a measured facet. It would be falsified as stated if the facet showed a smooth surface band rather than separate edge states.

### 3.2 Major

#### I-3: The height dependence does not single out decoupled stair steps (E-05, E-03, E-04)

In Fig. 5c the sidewall peaks fall by half or more as height falls from 80 to about 28 nm on one wire. This argues against a lone, height-independent pair of hinge modes, which is the part of E-05 that stands. Any conducting side facet whose width grows with height, including coupled edge states forming a surface band [C-011], would do the same, and so might geometric contrast. The peaks are not proportional to height and the top-face signal rises by about 20%, as the paper reports, so "scale with" holds only as "vary with". The further argument that sparse step states raise the top-face signal (E-06, Minor) is untested: 52 nm over 10.3 µm is on average one step per about 190 nm, and no lines are resolved. Resolution: FEA against height for stepped, uniform-skin and topography-only models, and a measurement that distinguishes separate channels from a surface band.

#### I-4: The resistivities assigned from the response curves are not established (C-05, D-03, D-06, E-07)

![Fig. 4f of the paper: the five field markers in each shaded band are equally spaced](figures/fig4f.png)

*The five dashed markers in each band are equally spaced on the log axis. From Fig. 4f of Hu et al., arXiv:2602.09660v1; cropped.*

v1 gives no gain, offset or zero linking the measured volts to the response curves, which the later supplement says were computed with the tip over the wire centre [C-007]. With free gain and offset the top-face values can be fitted; with the curve's zero at the substrate level, the Fig. 3f markers predict a 3.7-fold change where about 1.1-fold is seen. The channel markers sit where the curve is almost flat, so Im cannot fix their values. The Fig. 4f markers are equally spaced although the data are not, and imply a 3.3-fold rise of top-face resistivity at 10 T (crystals: 20-30% at 14 T, 2 K [C-004]). In Fig. 4c SiO2 reads highest in MIM-Re, although on Fig. 2b an insulator is the Re minimum. The assigned top-face values (0.12-1.4 Ω·m) are far above crystal transport at 77-300 K (4e-4 to 2e-3 Ω·m) [C-004]; nanowires may differ from crystals. The FEA fits one profile with free resistivities and no competing model. Its v1 channel value, 1e-3 Ω·m, appears as 1e-2 or 3.3e-2 Ω·m in the later supplement [C-007] (E-08, Minor). The ordering, channel more conductive than top face, is not affected by this. Resolution: inversion at the actual tip positions with calibrated offsets and stated uncertainties, and null-model fits.

#### I-5: Enhanced sidewall response is shown; QSH conduction is not (B-01, B-03, A-08, F-01, F-02)

The images establish a locally enhanced 3 GHz response along the side facets, to 300 K. MIM does not measure dissipation-free or helical transport [C-010], nor continuity of conduction over micrometres. One technique is used, with no control wire. The later constant-height scan [C-007] argues against pure topography and is the strongest support for real sidewall conduction; it is not in v1. "Platform" holds as "candidate". Resolution: transport on the side facets and an identical measurement on a trivial wire.

## 4. Minor and cosmetic points

- A-04: One cited study cleaved a bulk single crystal, not a few-layer sample.
- B-02: Shallow facets are consistent with steps but could also be crystal facets; no step is resolved.
- B-04: No test relates intensity to angle; left-right differences also vary between single and averaged profiles.
- B-05: The before and after images are of different wires, as the paper says, so robustness to contaminant removal is not tested.
- B-06: Persistence at 300 K is seen; its attribution to the gap is not tested.
- B-08: In the later supplement [C-007] two of the three facets of the 450 nm wire show a peak; the long 14.8° facet shows only a smooth rise toward its foot, with no distinct channel feature.
- C-04: The modest change is shown; the cause is a hedged suggestion.
- C-06: The 8% variation is near the calibration spread and has no error bars.
- C-08: Offered as a possible explanation with no calculation or measurement of backscattering.
- D-01: Several field traces are not monotonic, though the net change at 10 T has the stated sign.
- D-04: Positive magnetoresistance is reported in crystals; that it explains this few-percent signal change is assumed.
- E-06: The sparse step states invoked for the top-face rise are not seen; offered as additional support only.
- E-08: The v1 channel resistivity differs by 10 to 33 times from the later supplement's.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Shumiya [32], Chen [31] and Zhou [24] support their uses. Zhou [25] supports decoupling for a wider step than the facets imply. Peng [30] (abstract only) reports step-edge states that couple into surface states, which cuts against its use for a decoupled facet. Among the four studies cited for "only a few layers", at least one used a bulk crystal (A-04). Background references [1]-[23] and others not listed in the reading list were not checked.

## 7. Methods

Main gaps: no control for topography-coupled contrast in v1; tip far larger than the claimed channel spacing; no stated phase calibration for field data; response curves applied outside their geometry and without a stated zero or gain; no null model in the FEA; one wire per experiment without error bars; no data or supplement with v1. Sound: measured topography in the FEA, a reference-sample calibration for temperature runs (later supplement), and repeated profiles.

## 8. What would settle the open questions

1. STM/STS and cross-sectional TEM of a measured side facet (resolves I-2; part of the smallest set).
2. Transport of side-facet conduction, non-local or quantized, or field-angle dependence with a trivial-conductor control (resolves I-1; part of the smallest set).
3. FEA against wire height for stepped, uniform-skin and topography-only models (I-3; part of the smallest set).
4. Phase-calibrated field data and a resistivity inversion at the real tip positions with uncertainties (I-4).
5. The same MIM protocol on a non-topological wire of the same shape (I-5).
6. Deposit raw images and simulation files; include the supplement with the preprint.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: QSH states seen up to 300 K | established in part |
| D-07: Field and temperature confirm topology | not established |
| E-01: Stability from decoupled stair steps | not established |
| E-04: Signals scale with height | established in part |
| E-05: Height dependence verifies origin | established in part |
| E-07: FEA reproduces the results | established in part |
| F-01: Conduction in large structures | established in part |
| F-02: Platform and general strategy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Band gap above 200 meV | 1 | Supported | none | High |
| A-02 | Step-edge states expected | 1 | Supported | none | High |
| A-03 | STM edge density of states | 1 | Supported | none | High |
| A-04 | HOTI studies used few layers | 1 | Contradicted | Minor | High |
| A-05 | Hinge-state parity | 1 | Supported | none | High |
| A-06 | Step edges are decoupled | 2 | Partially Supported | Major | Medium |
| A-07 | Room-temperature step-edge states | 2 | Supported | none | High |
| A-08 | MIM images dissipationless edges | 3 | Unsupported | Major | High |
| A-09 | Response-curve shape | 1 | Supported | none | High |
| A-10 | PVD-grown alpha-phase nanowires | 1 | Supported | none | Medium |
| B-01 | QSH states seen up to 300 K | 3 | Partially Supported | Major | Medium |
| B-02 | Shallow facets agree with stair steps | 2 | Partially Supported | Minor | Medium |
| B-03 | Side-facet channels are SS-QSH | 3 | Partially Supported | Major | Medium |
| B-04 | Intensity difference from facet angle | 1 | Unsupported | Minor | Medium |
| B-05 | Contaminants do not affect channels | 2 | Unsupported | Minor | High |
| B-06 | 300 K stability from the gap | 2 | Partially Supported | Minor | Medium |
| B-07 | Channels encircle a nanosheet | 2 | Supported | none | Medium |
| B-08 | Channels on all three facets | 2 | Partially Supported | Minor | Medium |
| C-01 | Edge peaks exceed bulk in Im | 1 | Supported | none | High |
| C-02 | Re dips at facets | 1 | Supported | none | High |
| C-03 | Peak Im decreases with temperature | 2 | Supported | none | Medium |
| C-04 | Only moderate suppression from the gap | 2 | Partially Supported | Minor | Medium |
| C-05 | Assigned resistivities (temperature) | 2 | Unsupported | Major | Medium |
| C-06 | Bulk conductivity rises then falls | 2 | Partially Supported | Minor | Medium |
| C-07 | Resistivity maximum from Lifshitz transition | 1 | Supported | none | Medium |
| C-08 | Spin-flip explanation | 2 | Unsupported | Minor | Medium |
| D-01 | Monotonic field dependence | 2 | Contradicted | Minor | High |
| D-02 | Both conductivities suppressed | 2 | Partially Supported | Major | Medium |
| D-03 | Assigned resistivities (field) | 2 | Unsupported | Major | Medium |
| D-04 | Bulk change is magnetoresistance | 2 | Partially Supported | Minor | Medium |
| D-05 | Gap opening and spin imbalance | 3 | Unsupported | Major | Medium |
| D-06 | Re below substrate explained by resistivity | 2 | Unsupported | Major | Medium |
| D-07 | Field and temperature confirm topology | 3 | Unsupported | Critical | Medium |
| E-01 | Stability from decoupled stair steps | 3 | Unsupported | Critical | Medium |
| E-02 | Edge peaks fall with height | 1 | Supported | none | High |
| E-03 | Attenuation from fewer layers | 3 | Unsupported | Major | Medium |
| E-04 | Signals scale with height | 2 | Partially Supported | Major | High |
| E-05 | Height dependence verifies origin | 3 | Partially Supported | Major | Medium |
| E-06 | Bulk rise from sparse step states | 2 | Unsupported | Minor | Medium |
| E-07 | FEA reproduces the results | 2 | Partially Supported | Major | Medium |
| E-08 | Fitted resistivities | 2 | Contradicted | Minor | Medium |
| E-09 | Hinge states excluded | 2 | Supported | none | Medium |
| F-01 | Conduction in large structures | 2 | Partially Supported | Major | Medium |
| F-02 | Platform and general strategy | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J.-J. Zhou (doi:10.1088/1367-2630/17/1/015004) | full_text | confirmed |
| C-002 | N. Shumiya et al. (doi:10.1038/s41563-022-01304-3) | full_text | confirmed |
| C-003 | M. Yang et al. (doi:10.1021/acsnano.1c10539) | full_text | confirmed |
| C-004 | D.-Y. Chen et al. (doi:10.1103/PhysRevB.106.075206) | full_text | confirmed |
| C-005 | J.-J. Zhou et al. (doi:10.1021/nl501907g) | full_text | confirmed |
| C-006 | M. S. Hossain et al. (doi:10.1038/s41567-024-02388-1) | full_text | confirmed |
| C-007 | Z. Hu et al. (doi:10.1093/nsr/nwag644) | full_text | confirmed |
| C-008 | J. Han et al. (doi:10.1016/j.scib.2023.01.038) | full_text | confirmed |
| C-009 | J. Zhong et al. (doi:10.1103/PhysRevApplied.17.064017) | full_text | confirmed |
| C-010 | M. E. Barber (doi:10.1038/s42254-021-00386-3) | full_text | confirmed |
| C-011 | X. Peng et al. (doi:10.1021/acs.jpclett.1c02586) | abstract | confirmed |

## Appendix C: Limits of this review

- v1 has no supplement. The published version's supplement, a later document with different numbering, was used as an outside source; findings that rest on it (B-08, E-08, part of I-4) may not apply to what v1's authors had at the time.
- Most sources were read as preprints or submitted versions; Peng [30] only as an abstract (re-read through OpenAlex at verification).
- Values read from figures carry reading uncertainties of a few percent; curve values were read at 350 dpi.
- Terrace widths assume evenly spaced monolayer steps and an undistorted AFM angle.
- No raw data or simulation files were available; no simulation was rerun.
- Background references were not checked.
