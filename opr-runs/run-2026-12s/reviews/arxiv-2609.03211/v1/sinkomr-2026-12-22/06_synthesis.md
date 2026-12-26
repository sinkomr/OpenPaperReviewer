# Review of "Thermal history controls the optoelectronic response of lead halide perovskites through structure and dynamics"

| | |
|---|---|
| Paper | arXiv:2609.03211v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a broad diffuse-scattering survey of lead halide perovskite single crystals, with simulations, and argues that thermal ramp rate, alongside composition, selects phases, local order and photoluminescence. The survey of where diffuse intensity appears is substantial and mostly holds. The thermal-history and optoelectronic claims are much weaker than stated. The single most important reason: the heating-rate effect on photoluminescence quantum efficiency rests on one intensity curve per rate, with no quantum-efficiency measurement and a 5 % offset between the curves already far from the transition. In addition, several panels and numbers conflict with the text: rate labels in Fig. 4a, the temperature of the MAPbI3 slow-ramp pattern, calorimetric areas in Fig. 4f against Fig. 4h, and, less consequentially, the composition trend in Fig. 3a.

**In plain language.** The authors mapped tiny, fluctuating distortions inside a family of solar-cell crystals, and that map looks useful. They also say that how fast a crystal is heated or cooled changes its structure and how well it emits light. The evidence shown for that second point is thin and in places contradicts itself. It may still be true, but it has not been shown here.

## 2. What the paper establishes

- Diffuse scattering at R and/or M points in most measured compositions, sorted by A cation (A-01, A-02), over an unusually wide set of single crystals and, for two compounds, neutrons as a second probe.
- Halide content changes transition temperatures and low-temperature phases in the MA series (B-02), and R-point rods in all four compositions fit anti-phase pancake correlations (B-04).
- In CsPbBr3 simulations, the rod features are quasi-elastic and the flower-shaped pattern comes from Pb–Pb and Cs–Pb correlations in a 2–3 meV window (C-06). The energy-window decomposition is a clear and well-presented piece of analysis.
- The MAPbI3 DSC peak is narrower and higher in temperature at 0.1 K/min than at 3 K/min as plotted (D-07).
- A quench can leave FAPbI3 in a different, kinetically arrested state, as reported in the companion study (D-06), and earlier bromide results linking local structure to Urbach energy and efficiency are cited correctly (F-06).
- Low excitation fluence and focus correction in the PL measurement are sound.

## 3. Main problems

### 3.1 Critical

#### I-1: Heating-rate control of PLQY is not shown (E-01, E-03)

Fig. 4g gives integrated PL intensity, not PLQY, for one run at 2 K/min and one at 0.1 K/min. The curves already differ by about 5 % at 320 K (0.897 against 0.852). The step near 330 K is larger in the slow run (about 0.046 against 0.025), but each measurement used a freshly cleaved surface (Methods) and with no repeat there is no way to separate rate from surface, spot, alignment, drift or exposure time (the slow run lasts about 20 times longer). *Resolve with* repeated, alternating-order runs on one spot, reversibility, and absolute PLQY.

### 3.2 Major

#### I-2: The evidence that ramp rate selects different phases is internally inconsistent (D-01, D-02, D-03)

In Fig. 4a the panel with satellite reflections is labelled 0.2 K/min and the one without 3 K/min, while the text and caption call them fast- and slow-cooled, respectively. The two are also at different temperatures (100 and 130 K). Methods list the 102 K quench data as FAPbI3, not FAPbBr3, so the compound in each panel should be confirmed [C-003]. For MAPbI3 the two patterns are at 300 and 335 K, and the "tetragonal" 335 K pattern lies above the transition the paper's own DSC and PL place near 329–330 K, where neutron work finds the crystal cubic [C-007]. What survives is that an extreme quench differs from an ordinary ramp. *Resolve with* one crystal, one temperature, a calibrated thermometer and repeated cycles at both rates, with the rate-to-panel assignment stated.

#### I-3: Suppression of the FAPbI3 transition rests on one trace with no stated processing (D-05)

No peak is visible at 0.05 K/min, and a peak of the 3 K/min shape scaled by rate (about 0.0017 mW/mg) should have shown in the trace as plotted. But there is one run, no stated baseline or smoothing, no detection limit, no heating scan and no diffraction after slow cooling. "No peak seen" stands; "transition suppressed" does not yet. *Resolve with* raw and rate-normalised curves, repeats and diffraction after 0.05 K/min cooling.

#### I-4: MAPbI3 calorimetric values and mechanism do not follow from the data shown (D-08, D-09)

Digitising Fig. 4f gives about 5.4 J/g for the 3 K/min peak (about 3.1 J/g even from 327 K) and at most 0.07 J/g for the 0.1 K/min peak after dividing by 8. Fig. 4h lists 0.62 and 0.18 J/g. Scan windows also differ by rate (353–123, 338–313 and 333–323 K). The kinetic reading does not exclude instrumental thermal lag, baseline choice, or the equilibrium tail expected for a weakly first-order, near-tricritical transition [C-007]. *Resolve with* raw curves at all rates, one baseline and window, rate-wise temperature calibration and heating scans.

#### I-5: Device and stability implications outrun the data (E-04, E-05, E-06, F-01)

Taking the PL curves at face value, ΔVoc = (kT/q) ln(ratio) is about 3 mV at most and about 1 mV for the transition step, not "highly sensitive". No film, device or cycling experiment is reported, the structural effects use a quench or a 0.02 K/min ramp, and no instability or degradation is measured. History-dependent low-temperature structure is a reasonable, narrower statement. *Resolve with* controlled-ramp measurements on films or devices.

#### I-6: The halide trend in dynamic disorder is mainly a simulation result (B-01)

The increase of dynamic disorder from Cl to I is shown by MD; the experimental support is an intensity argument without absolute scaling or matched temperatures. *Resolve with* absolutely scaled diffuse intensity at matched reduced temperature.

#### I-7: Domain shapes and sizes are not shown experimentally across compositions (A-03)

Experimental lengths are reported here for two compositions only. In MAPbBr1.5Cl1.5 the ratio ξ∥/ξ⊥ is 1.1–1.4 (intervals overlapping at 300 K), close to isotropic, against about 21 and 6 Å reported for MAPbBr3 [C-002]. *Resolve with* a table of ξ∥, ξ⊥ and uncertainties for every composition.

#### I-8: The powder-artefact explanation of earlier phase coexistence is asserted (B-05)

No simulated powder pattern is shown to reproduce the reflections that the cited study assigned to extra phases [C-008]. *Resolve with* a powder average of the measured volume compared with the earlier pattern.

## 4. Minor and cosmetic points

- The I2Br and IBr2 compositions are said to have higher cubic–tetragonal temperatures than either end member. Fig. 3a shows the opposite: about 200, 240, 260 and 320 K for Br3, IBr2, I2Br and I3 (B-03).
- Comparable correlation lengths within each A-cation family rest on the missing supplement; MA values here and earlier differ several-fold [C-002] (A-06).
- Fig. 1g bands put MAPbCl3 with the FA systems and CsPbI3 with MA (A-04); CsPbI3 is the least anisotropic Cs compound (A-05).
- Direct Pm-3m → Im-3 for FA compounds omits the reported intermediate tetragonal FAPbI3 phase (A-07) [C-004].
- Rods remain in the 355 K orthorhombic CsPbBr3 panel of Fig. 2f (C-04).
- CsPbI3 is simulated, not measured (C-05).
- Correlation lengths 6.5 and 35.1 Å have no uncertainty; MD anisotropy is half the fitted value (C-01).
- The PL transition shift is about 0.5 K, not about 1 K (E-02).
- The rate range is wider than "0.02 to 3 K/min" (E-07).
- Ref. [49] describes −80 to +80 °C cycling; its main text does not give −180 to 120 °C or 6,500 cycles (E-08) [C-006]; ref. [30] concerns a chloride-free series (B-06) [C-005].
- "Every feature" is said to be identified; the MAPbCl3 curvature is not identified in the main text (F-02).
- Universality (F-03) and "more fundamental origin" (F-04) are extrapolations.
- For FAPbI3, "only resolved between 1.6 and 3 K/min" and "absent at every intermediate rate" should be reconciled.
- Fig. 4f legend colour for 3 K/min (green) does not match the red trace.
- Data DOI and code link are placeholders.

## 6. References

[13] and [14] support the nanodomain background for the bromides and MAPbI3. [37] supports a quench-versus-ramp difference in FAPbI3, not differences among ordinary ramp rates. [38] supports kinetic trapping and also reports the intermediate tetragonal phase. [29] supports phase coexistence in part (abstract only). [30] and [49] do not support the statements attached to them. The supplement-dependent and background references were not read.

## 7. Methods

The diffuse-scattering coverage is broad and the reconstruction procedure is described in useful detail. Gaps: no crystal, beamline and protocol per panel; thermal comparisons at unmatched temperatures without stated thermometry or repeats; DSC without mass, baseline, limits or rate-wise calibration; PL without PLQY or replicates; MD without error metrics or per-point temperatures; data, code link and supplement unavailable.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) repeated, alternating-order PL runs at both heating rates on one spot with absolute PLQY.

Then, most decisive first:
2. Same-crystal, same-temperature diffraction after each ramp rate, repeated, with calibrated specimen temperature.
3. Raw DSC curves with common baselines; FAPbI3 heat flow normalised by rate with a detection limit.
4. A table of correlation lengths with uncertainties.
5. Deposit data and post the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: nanodomains in nearly every composition | established |
| A-02: A-site sets local symmetry | established |
| A-03: A-site sets shape and anisotropy | established in part |
| B-01: halide controls dynamic disorder | established in part |
| B-02: halide controls transition sequence | established |
| D-01: ramp rate drives distinct phases | established in part |
| E-01: heating rate alone changes PLQY | not established |
| E-05: thermal history as design variable | established in part |
| F-01: further source of intrinsic instability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | nanodomains in nearly every composition | 2 | Supported | none | Medium |
| A-02 | A-site sets local symmetry | 2 | Supported | none | Medium |
| A-03 | A-site sets shape and anisotropy | 2 | Partially Supported | Major | Medium |
| A-04 | three regimes in Fig. 1g | 2 | Partially Supported | Minor | Medium |
| A-05 | Cs and iodide most disordered and anisotropic | 2 | Contradicted | Minor | High |
| A-06 | comparable ξ within each family | 2 | Cannot Evaluate | Minor | Medium |
| A-07 | FA cubic–cubic transition removes nanodomains | 2 | Partially Supported | Minor | Medium |
| B-01 | halide controls dynamic disorder | 2 | Partially Supported | Major | Medium |
| B-02 | halide controls transition sequence | 1 | Supported | none | Medium |
| B-03 | non-monotonic cubic–tetragonal temperature | 2 | Contradicted | Minor | High |
| B-04 | pancake a0a0c− nanodomains across the series | 2 | Supported | none | Medium |
| B-05 | single average phase, no phase coexistence | 2 | Unsupported | Major | Medium |
| B-06 | MAPbBr1.5Cl1.5 cubic to 50 K | 1 | Partially Supported | Minor | Medium |
| B-07 | ξ and dynamic disorder grow on cooling | 2 | Partially Supported | Minor | Medium |
| B-08 | curvature indicates further correlations | 1 | Supported | none | Low |
| C-01 | two-length Pnma model | 2 | Partially Supported | Minor | Medium |
| C-02 | alternative models rejected | 1 | Cannot Evaluate | Minor | High |
| C-03 | room-temperature Pnma | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | diffuse signatures absent in Pnma | 1 | Contradicted | Minor | Medium |
| C-05 | flower pattern in all Cs compounds | 1 | Partially Supported | Minor | High |
| C-06 | Cs–Pb and Pb–Pb origin | 2 | Supported | none | Medium |
| C-07 | no soft symmetry-defining off-centering | 2 | Partially Supported | Minor | Medium |
| D-01 | ramp rate drives distinct phases | 3 | Partially Supported | Major | Medium |
| D-02 | fast cooling gives incommensurate, slow gives Im-3 | 2 | Contradicted | Major | High |
| D-03 | MAPbI3 adopts P4/mbm at 0.02 K/min | 3 | Contradicted | Major | Medium |
| D-04 | rate tunes modulation wavevector | 2 | Unsupported | Minor | Medium |
| D-05 | transition suppressed at 0.05 K/min | 3 | Partially Supported | Major | Medium |
| D-06 | kinetic arrest (cited) | 1 | Supported | none | High |
| D-07 | broadening and ~1 K shift in DSC | 1 | Supported | none | High |
| D-08 | ΔH grows several-fold | 2 | Unsupported | Major | High |
| D-09 | ferroelastic kinetics signature | 2 | Unsupported | Major | Medium |
| E-01 | heating rate alone changes PLQY | 3 | Unsupported | Critical | Medium |
| E-02 | ~1 K rate-dependent PL shift | 1 | Contradicted | Minor | High |
| E-03 | deeper PL dip for slow heating | 2 | Partially Supported | Major | Medium |
| E-04 | Voc highly sensitive to ramp rates | 2 | Contradicted | Major | Medium |
| E-05 | thermal history as design variable | 2 | Partially Supported | Major | Medium |
| E-06 | devices see the same transitions and rates | 2 | Unsupported | Major | Medium |
| E-07 | rate range 0.02–3 K/min | 1 | Contradicted | Minor | High |
| E-08 | space cycling −180 to 120 °C, 6,500 cycles | 1 | Unsupported | Minor | Medium |
| F-01 | further source of intrinsic instability | 2 | Partially Supported | Major | Medium |
| F-02 | every feature identified | 2 | Partially Supported | Minor | Medium |
| F-03 | universal across LHPs | 2 | Unsupported | Minor | High |
| F-04 | disorder is the more fundamental origin | 3 | Unsupported | Minor | Medium |
| F-05 | FA family least disordered and performance | 2 | Partially Supported | Minor | Medium |
| F-06 | previous link in two bromides | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Weadock et al., Joule 7, 1051 (2023), arXiv:2302.01559 | full_text | confirmed |
| C-002 | Dubajic et al., Nat. Nanotechnol. 20, 755 (2025) | full_text | confirmed |
| C-003 | Liang et al., arXiv:2605.00427 | full_text | confirmed |
| C-004 | Dutta et al., arXiv:2503.23974 (JACS 2025) | full_text | confirmed |
| C-005 | Bari et al., Can. J. Chem. 102, 366 (2024) | abstract | confirmed |
| C-006 | Yilmaz et al., Nat. Commun. 17, 3669 (2026) | full_text | confirmed |
| C-007 | Whitfield et al., Sci. Rep. 6, 35685 (2016) | full_text | confirmed |
| C-008 | Shahrokhi et al., Small 18, 2200847 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement was not available; A-06, C-02, C-03 and parts of others rest on it.
- The main text of [49] was read, not its supplementary tables.
- Raw data and code were not available. Values read from figures were digitised from the embedded images; areas in Fig. 4f carry roughly 10 % reading error for the broad peak and more for the narrow one.
- Many references were not opened, including [4], [42] and [48], so the device-limit percentages and IEC rates were not checked. Several sources were read as abstracts only.
- The thermal-lag and DSC-practice points are the reviewer's judgement; no benchmark standard could be opened (two hosts were refused by the network policy).
