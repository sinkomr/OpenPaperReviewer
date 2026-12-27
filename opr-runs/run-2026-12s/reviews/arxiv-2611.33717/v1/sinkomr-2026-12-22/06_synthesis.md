# Review of "Crystal-Symmetry-Dependent Field-Free Superconducting Diode Effect in CoPt/Nb Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.33717v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a superconducting diode effect (unequal critical currents for the two current directions) in CoPt/Nb Hall bars with no applied field, present along some crystal directions, absent along mirror axes, and reversed by a 60° rotation or by reversing the CoPt magnetization. The angular sign pattern (B-02, C-05, C-06) is the strongest result: no uniform stray field or gradient produces it. Current-written magnetization states are read out through the diode (E-05, F-03) and show that the zero-field diode of the 0° device follows the CoPt state (G-01). The main point needing work is the mechanism: the second-harmonic data, taken at one orientation and at much larger fields, do not show an orientation-dependent edge landscape (D-04, D-05). Smaller corrections concern the field axis (C-04) and the edge-barrier formula (E-01). The supplement was not available.

**In plain language.** The device lets current flow without resistance more easily one way than the other, and which way depends on how it is cut relative to the crystal below, and on which way the magnetic layer points. Those results are convincing. The explanation in terms of tiny magnetic whirlpools (vortices) entering from the edges is plausible but only partly tested.

## 2. What the paper establishes

- Square perpendicular hysteresis in the CoPt film (A-03) and Tc = 7.65 K (C-01).
- Field-free spin-orbit-torque switching with a 3m angular pattern (B-01, B-02).
- Unequal critical currents at zero applied field, with equal retrapping currents (C-02, C-03).
- Diode sign and suppression following the crystal directions (C-05, C-06, C-07), consistent with the point-group rule, which this review re-derived (E-03, G-02, G-03, G-04).
- Current-written states set the diode sign and can be read at 11 mA (E-05, F-02, F-03, F-04).
- Control of the diode with no applied field (G-01): in Fig. 5e the part of ΔIc that does not reverse with the written state is about 0.07 mA, against 1.12 mA that does.
- The mirror-axis devices are a built-in null shown in the main text.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The vortex and edge-landscape interpretation outruns the harmonic data (D-04, D-05)

The second harmonic at 0° is compatible with vortex motion, but is taken at kOe fields (the diode data are at 0-40 Oe), and thermal or paraconductive contributions are not excluded. With one orientation, it cannot show an orientation-dependent edge landscape. The abstract says only "consistent with", but the conclusions say the data support the mechanism. V2ω at 30° (expected zero) and 60° (expected reversed), and at low field, would test it.

## 4. Minor and cosmetic points

- ΔIc is not antisymmetric about zero applied field, as p. 6 says (C-04, Contradicted). ΔIc at H = 0 is near its extreme, and the curves are roughly odd about H ≈ -4 Oe. The offset may be CoPt stray field, magnet remanence (history dependent [C-007]) or trapped flux; a calibrated field axis would tell. The reversal in Fig. 5e shows that a fixed offset does not produce the 0° zero-field diode; current writing is not shown at other angles.
- The edge-barrier result ΔIc = δjc holds only if the screening current j from the local field satisfies 2j ≥ δjc (E-01). Checking both edges gives ΔIc = min(2j, δjc), zero at j = 0, as the cited source's two regimes imply [C-001]. The paper invokes the CoPt stray field, so its sign arguments survive; an estimate of j against δjc is missing.
- XRD, the 8 nm replicate, the Nb control and the -M field data are only in the unavailable supplement (A-01, A-02, C-08, C-09, C-10, E-04).
- γ values at different currents are taken at fields differing by up to about eightfold (D-01); the heating explanation is untested (D-02).
- The GL boundary-condition mechanism is proposed without calculation (E-02).
- Current pulses reverse about 40 % of the saturated Hall signal (F-01).
- The on/off ratio of 10⁶ is noise limited, from four cycles with about 2 % read margin (F-05).
- CMOS and scaling statements are not demonstrated (G-05).
- Fitted curves in Figs. 2i,j carry an offset that cos 3θ does not allow; Fig. 5c -M values differ from Fig. 5e and its arrows point the retrapping way.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[29] supports the edge model only with its field condition [C-001]. [32] supports the CoPt symmetry, and also invokes a composition gradient that the paper does not mention [C-002]. [31] (abstract) concerns L11 CuPt/CoPt [C-003]. [10] is earlier superconducting-diode memory [C-004]. [17] (abstract) concerns geometric asymmetry [C-005]. [30] uses in-plane magnetized EuS [C-009]. Background records checked by identifier match; refs. 15 and 18 carry corrections [C-011, C-012], seen as bibliographic records only (unverified).

## 7. Methods

Sound: mirror-axis nulls, sign alternation, point-group analysis, direct demonstration of current-written readout. Gaps: field calibration near zero, critical-current criterion and replication, harmonic analysis, two-edge model, switched fraction, data and supplement availability. In Josephson junctions a self-field with sample remanence can mimic a zero-field diode [C-006], a further reason to report the field calibration.

## 8. What would settle the open questions

1. Zero-field Ic at 0°, 30°, 60° with the magnet degaussed or removed, states set by current pulses only, with stated field history.
2. Ic(H) with a calibrated field axis, showing where each device's antisymmetry centre lies for both magnetization states.
3. Stray-field screening current estimate against δjc.
4. V2ω versus orientation at low field, with thermal checks.
5. Supplement, raw I-V data, device counts, switching-current histograms.

Item 4 would resolve the Major issue; items 1 to 3 the field and model caveats.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: angular selection and 60° reversal | established |
| C-07: CoPt symmetry governs the diode | established |
| D-05: vortex mechanism from orientation-dependent edges | established in part |
| E-05: reversal with magnetization | established |
| F-03: readout of written states | established |
| G-01: precise field-free control | established |
| G-02: point-group relation | established |
| G-03: common origin with SOT switching | established |
| G-04: symmetry as design degree of freedom | established |

The "established" entries for C-05, C-07 and G-01 to G-04 rest on one device per angle as far as stated.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD peak | 1 | Cannot Evaluate | Minor | High |
| A-02 | XRD phi scan | 1 | Cannot Evaluate | Minor | High |
| A-03 | Perpendicular anisotropy | 1 | Supported | none | High |
| B-01 | Field-free switching along low-symmetry axes | 2 | Supported | none | High |
| B-02 | Threefold switching efficiency | 2 | Supported | none | High |
| C-01 | Transition temperature | 1 | Supported | none | High |
| C-02 | Zero-applied-field asymmetry at 0° | 2 | Supported | none | Medium |
| C-03 | Origin in switching, not retrapping | 2 | Supported | none | Medium |
| C-04 | Antisymmetry in applied field | 2 | Contradicted | Minor | High |
| C-05 | Angular selection and 60° reversal | 2 | Supported | none | Medium |
| C-06 | Threefold dependence of ΔIc and η | 2 | Supported | none | Medium |
| C-07 | Symmetry of CoPt governs the SDE | 2 | Supported | none | Medium |
| C-08 | 8 nm CoPt replicate | 2 | Cannot Evaluate | Minor | High |
| C-09 | Nb control | 2 | Cannot Evaluate | Minor | High |
| C-10 | Geometry excluded by the control | 2 | Cannot Evaluate | Minor | High |
| D-01 | γ versus current | 2 | Partially Supported | Minor | Medium |
| D-02 | Heating at high current | 2 | Unsupported | Minor | Medium |
| D-03 | γ maximum near 0.9 Tc | 2 | Supported | none | Medium |
| D-04 | Vortex-dominated origin | 2 | Partially Supported | Major | Medium |
| D-05 | Orientation-dependent edge landscape | 2 | Partially Supported | Major | High |
| E-01 | Edge-barrier result ΔIc = δjc | 2 | Partially Supported | Minor | High |
| E-02 | Interface boundary condition makes side-edge barriers differ | 2 | Unsupported | Minor | Medium |
| E-03 | Magnetic point group selection rule | 2 | Supported | none | High |
| E-04 | Antisymmetry over the whole field range after -1 T | 2 | Cannot Evaluate | Minor | High |
| E-05 | Reversal with magnetization | 2 | Supported | none | Medium |
| F-01 | Electrical writing after Nb | 2 | Partially Supported | Minor | High |
| F-02 | States retained on cooling | 2 | Supported | none | Medium |
| F-03 | Proof-of-concept readout | 2 | Supported | none | Medium |
| F-04 | Read current below write threshold | 1 | Supported | none | High |
| F-05 | On/off ratio and stability | 2 | Partially Supported | Minor | High |
| G-01 | Control of the field-free SDE | 2 | Supported | none | Medium |
| G-02 | Magnetic point group relation | 2 | Supported | none | Medium |
| G-03 | Common crystallographic origin with SOT switching | 2 | Supported | none | Medium |
| G-04 | Symmetry as a design degree of freedom | 2 | Supported | none | Medium |
| G-05 | Scalability and CMOS compatibility | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al., Ubiquitous Superconducting Diode Effect in Superconductor Thin Films, Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-002 | L. Liu et al., Current-induced self-switching of perpendicular magnetization in CoPt single layer, Nat. Commun. 13, 3539 (2022) | full_text | confirmed |
| C-003 | L. Liu et al., Symmetry-dependent field-free switching of perpendicular magnetization, Nat. Nanotechnol. 16, 277 (2021) | abstract | confirmed |
| C-004 | Y. Cheng et al., Current-Driven Magnetization Switching for Superconducting Diode Memory, Adv. Mater. 37, 2415480 (2025) | abstract | confirmed |
| C-005 | Y. He et al., Geometric Asymmetry-Enhanced Nonreciprocal Supercurrent Transport Revealed by Second-Harmonic Response, Adv. Funct. Mater. 35, 2505766 (2025) | abstract | confirmed |
| C-006 | N. Satchell et al., Mimicking the zero-field Josephson diode effect with remanent magnetization and self-field, arXiv:2611.13157 (2026) | full_text | corrected |
| C-007 | R. Kealhofer et al., Anomalous superconducting diode effect in a polar superconductor, arXiv:2303.16238 (2023) | full_text | confirmed |
| C-008 | A. Samoilenka and E. Babaev, Microscopic derivation of superconductor-insulator boundary conditions for Ginzburg-Landau theory revisited, Phys. Rev. B 103, 224516 (2021) | abstract | confirmed |
| C-009 | A. Gutfreund et al., Direct observation of a superconducting vortex diode, Nat. Commun. 14, 1630 (2023) | full_text | confirmed |
| C-010 | J. Li et al., Field-Free Superconducting Diode Enabled by Geometric Asymmetry and Perpendicular Magnetization, Adv. Mater. 38, e11414 (2026) | full_text | confirmed |
| C-011 | H. Narita et al., Magnetization Control of Zero-Field Intrinsic Superconducting Diode Effect (correction record), Adv. Mater. 36, 2312070 (2023) | metadata | unverified |
| C-012 | K.-R. Jeon et al., Author Correction: Zero-field polarity-reversible Josephson supercurrent diodes enabled by a proximity-magnetized Pt barrier, Nat. Mater. 21, 1211 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information (Figs. S1-S12, Note 6) was not available.
- No raw data; values from plots carry the reading uncertainties given in the extraction.
- Refs. 17, 31, 10 were read only as abstracts; most background references were checked only as records; refs. 11 and 38 were not checked.
- Magnet-remanence literature was read for general behaviour; the actual remanence of the instruments used here is unknown.
- Core-checklist benchmark sources were not opened; no finding rests on them.
