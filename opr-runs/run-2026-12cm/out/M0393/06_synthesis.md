# Review of "Structural and electronic transport investigation of in situ grown InAs-ZnTe core-shell nanowires"

| | |
|---|---|
| Paper | arXiv:2611.36679v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE growth of ZnTe shells on InAs nanowires and compares field-effect transistors made from core-shell and bare wires. The growth of coherent shells of a few nanometres and more, and working transistors after etching the contacts, are well supported. The transport conclusions are stronger than the data: the example core and core-shell traces in Fig. 4b cover different gate ranges, the core-shell mobility in one matched pair is 28 % lower by a margin well outside its statistical uncertainty, and the ex situ sample does not match the flux-matched in situ sample in hysteresis. The single most important reason is that the shell's effect on transport is not separated from measurement conditions and sample-to-sample variation. No finding is Critical: each headline claim survives in some form.

**In plain language.** The authors coat very thin semiconductor wires with a second material and test them as tiny transistors. The coating clearly grows well. Whether it improves the transistor is less certain, because the coated and uncoated wires were not shown to be tested the same way, and two uncoated batches differ from each other more than one coated and uncoated pair does.

## 2. What the paper establishes

- Lattice-coherent ZnTe shells on InAs, seen in cross-section (A-01, A-07), continuous for in situ and ex situ routes (B-07), with a shell lattice consistent with bulk ZnTe (A-10).
- Uniformity along the axis for defect-free cores, resting mainly on the cited growth study (A-04).
- The Table I model thicknesses reproduce from the cited growth law to 0.1 nm, and the CS2x and CS3 measurements are consistent with it (A-08, A-11).
- Core-shell wires work as transistors once the contacts are etched (E-01), with plotted mobility averages of 3.7-8.8 thousand cm²/Vs (D-07) and contact resistances as stated (D-08).
- In the two matched pairs the measured hysteresis of the core-shell devices is 82 % and 89 % lower (D-01); the cause is open.
- The ex situ sample's mobility is within the in situ range (D-10).
- Methods done well: same-day matched cores, per-device values plotted with sample means, the two CS6 chips kept apart, and a clear statement that the fitted mobility is only a relative metric.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The hysteresis reduction is not yet attributable to the shell (D-02, D-03)

In Fig. 4b the CS1 (core-shell) traces end at +15 or +18 V, while the C1 (core) traces run to +30 V. Trap-related hysteresis can grow with the sweep window and depends on sweep rate [C-006, shown there for graphene transistors]. Rate, and the windows for the other samples, are not given in the main text. The bare samples C1 and C6 differ sevenfold (0.71 and 4.9 V), and in situ CS3 (2.0±1.4 V) is above bare C1. The reductions stand as measurements; that the shell causes them and lowers trap density needs equal-protocol sweeps.

![Fig. 4 of the paper](figures/fig4_transport.png)

*Compare the positive end of the sweeps in the two panels of b (top CS1, bottom C1; the top panel has its own unlabelled voltage scale), and C1 with C6 in c. From Fig. 4 of Mosiiets et al., arXiv:2611.36679v1; CC BY 4.0; cropped.*

#### I-2: Core-shell mobility is lower in the matched pairs (D-05)

Device values read from the figure give CS1 8.6±1.8 (n=14) and C1 11.8±3.4 (n=23), in 10³ cm²/Vs. The difference is just inside the device-to-device SD of C1, but the standard error of the difference is about 0.9, so it is about 3.7 standard errors (nominal p < 0.001; devices of one growth are not independent, so this is optimistic). The CS6/C6 pair also goes down, by 20 %, which is not resolved. "Comparable" holds as "same order, 20-30 % lower".

#### I-3: Ex situ and in situ do not agree in hysteresis or threshold for the matched sample (D-11, D-12, D-15)

CS7x has the same nominal flux as CS1. Its hysteresis is 0.79±0.18 V against 0.13±0.06 V, and its threshold is -4.4 V against +0.8 V. It does match CS6 chip 1 in threshold, and its hysteresis lies within the wide in situ range (0.13-2.0 V), so the abstract's wording survives only in that loose sense. The conclusion that residual oxygen has no measurable effect is not shown: oxygen was reported for CS2x, transport was measured on CS7x.

#### I-4: The interface-oxygen comparison is only partly shown (E-02, B-04, B-05)

The ex situ oxygen trace is only in supplementary material that was not available. On the in situ side, Fig. 3 is informative for the 15 nm shell (CS4); for the 2 nm shell (CS5) surface oxide and interface cannot be separated, and no detection limit is given.

#### I-5: The thin end of the 1-15 nm range is not measured (A-03)

The thinnest shell measured here is 2±2 nm, which includes zero (the growth study gives about 1 nm for its thinnest wire, as an order of magnitude only [C-001]); 0.4 nm and the thicknesses of the CS1 and CS6 device samples are model values. The paper notes 1-2 nm of surface oxide, and the growth study finds the thinnest shells oxidized over much of their depth [C-001]. This matters for the tunnel-barrier outlook and for what covers the CS1 devices.

#### I-6: "Insulating" is reported without data (C-01, C-02)

No trace, resistance bound or device count is given for unetched contacts. Surface oxide or residue would also give an open circuit. DFT makes a ZnTe barrier plausible [C-003], but the measurement that would show it is absent.

## 4. Minor and cosmetic points

- D-06: the text gives 5400±1700 cm²/Vs for C6; Fig. 4f shows about 5100±1600.
- D-13: Fig. 4 plots fewer devices than the caption counts (CS6 chip 2: 9, or 8 for hysteresis, of 12; C6: 8 of 9; CS7x: 7 of 8).
- D-09: "more positive V_th" uses CS6 chip 2; chip 1 shows the opposite.
- A-09: Fig. 2g's position axis (39 nm) does not match the arrow in Fig. 2f (about 27 nm); the 0.8 % step sits at the map edge.
- A-02: abrupt and defect-free interfaces are not shown; the growth study leaves interface sharpness open [C-001].
- A-06: core shape along the whole length is not shown.
- B-01, B-02: the CS5 value cannot test the 0.4 nm model.
- B-06: the branching on ex situ wires is documented only in the unavailable SI.
- C-03: ref. 15 is metal/ZnTe pinning, not an InAs-ZnTe offset [C-004].
- Citation form: ref. 12, as read in preprint, does not mention ZnTe [C-002]; the p. 3 proposal rests on ref. 13 [C-003].
- D-14: the 100 nm mean free path needs a carrier density.
- E-04: passivation for qubits awaits noise data.
- Cosmetic: "nnowires" (p. 4); the fit is Eq. 1 in the text and Eq. S2 in the Fig. 4 caption.

## 6. References

Refs. 14 [C-001], 13 [C-003] and 26 [C-005] support their uses. Ref. 12 [C-002] supports the hysteresis contrast and the formula, not the ZnTe proposal, which ref. 13 carries. Ref. 15 [C-004], read as an abstract only, supports metal pinning in the ZnTe gap, not an InAs-ZnTe offset. Records of the other references looked up by identifier match; some without identifiers were not checked.

## 7. Methods

Electron microscopy is sound for facet shape, coherence and thick shells; resolution and detection limits are missing. The single GPA profile is weak. The device design with same-day cores is sound, but sweep protocol, capacitances and device radii are not in the main text. Device-level SD is used where the uncertainty of a difference is needed, and some devices are not plotted. Data are promised on Zenodo without an identifier.

## 8. What would settle the open questions

The first two would resolve most of the Major findings.

1. Matched core and core-shell (and ex situ) devices swept with the same window and rate, over more than one growth, with radii and capacitances (I-1, I-2, I-3).
2. The SI, including CS2x oxygen profiles, and quantified in situ profiles with a detection limit (I-4).
3. I-V data for unetched contacts against etch depth (I-6).
4. Thickness of capped thin shells on the device samples (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxial interfaces | established |
| A-03: thickness 1 to 15 nm | established in part |
| A-04: homogeneous along the axis | established |
| C-01: ZnTe shell insulating | established in part |
| D-02: shell reduces hysteresis | established in part |
| D-05: mobility comparable to cores | established in part |
| D-15: ex situ comparable to in situ | established in part |
| E-01: compatible with FETs | established |
| E-02: in situ avoids interfacial oxygen | established in part |
| E-03: opens way to tunnel barriers | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial interfaces | 2 | Supported | none | High |
| A-02 | Abrupt and defect-free interfaces | 2 | Partially Supported | Minor | Medium |
| A-03 | Thickness tunable from 1 to 15 nm | 2 | Partially Supported | Major | Medium |
| A-04 | Homogeneous along the axis | 2 | Supported | none | Medium |
| A-05 | Wurtzite cores | 1 | Supported | none | Medium |
| A-06 | Dodecagonal cores | 1 | Partially Supported | Minor | Medium |
| A-07 | CS3 shell 8 and 14 nm | 1 | Supported | none | Medium |
| A-08 | CS2x 8±2 nm vs model 5.9 nm | 1 | Supported | none | Medium |
| A-09 | GPA step of 0.8 % | 2 | Partially Supported | Minor | Medium |
| A-10 | Shell lattice slightly larger | 1 | Supported | none | Medium |
| A-11 | Thickness set by flux and time; Table I | 1 | Supported | none | High |
| B-01 | CS5 shell 2±2 nm | 2 | Partially Supported | Minor | High |
| B-02 | CS5 agrees with 0.4 nm model | 1 | Unsupported | Minor | High |
| B-03 | Sublinear growth explained | 1 | Supported | none | Medium |
| B-04 | No oxygen at in situ interfaces | 2 | Partially Supported | Major | High |
| B-05 | Oxygen trace in CS2x | 1 | Cannot Evaluate | Major | High |
| B-06 | Branches after decapping | 1 | Cannot Evaluate | Minor | High |
| B-07 | Continuous shells, both routes | 1 | Supported | none | Medium |
| C-01 | ZnTe shell is insulating | 1 | Partially Supported | Major | Medium |
| C-02 | Fermi level in ZnTe gap | 1 | Unsupported | Major | High |
| C-03 | "Band-offset measurements" [15] | 1 | Partially Supported | Minor | Medium |
| C-04 | Proposed uses of ZnTe [12, 13] | 1 | Supported | none | Medium |
| D-01 | Hysteresis lower by 80 % and 90 % | 2 | Supported | none | High |
| D-02 | Shell reduces hysteresis | 2 | Partially Supported | Major | High |
| D-03 | Lower trap density | 2 | Unsupported | Major | Medium |
| D-04 | Contrast with CdTe on InSb | 1 | Supported | none | High |
| D-05 | Mobility comparable to cores | 2 | Partially Supported | Major | Medium |
| D-06 | CS6 4100, C6 5400 | 1 | Contradicted | Minor | High |
| D-07 | Core-shell averages 4000-9000 | 1 | Supported | none | High |
| D-08 | Contact resistance about 10 kΩ | 1 | Supported | none | High |
| D-09 | V_th more positive in matched pairs | 1 | Partially Supported | Minor | High |
| D-10 | Ex situ mobility comparable | 2 | Supported | none | Medium |
| D-11 | Ex situ hysteresis and V_th comparable | 2 | Partially Supported | Major | Medium |
| D-12 | Interfacial oxygen has no effect | 2 | Unsupported | Major | Medium |
| D-13 | Pinched-off device counts | 1 | Partially Supported | Minor | High |
| D-14 | Mean free path about 100 nm | 1 | Partially Supported | Minor | Medium |
| D-15 | Abstract: ex situ comparable to in situ | 2 | Partially Supported | Major | Medium |
| E-01 | Compatible with FETs | 1 | Supported | none | High |
| E-02 | In situ avoids interfacial oxygen | 2 | Partially Supported | Major | Medium |
| E-03 | Opens the way to tunnel barriers | 2 | Supported | none | Medium |
| E-04 | Candidate for passivation in qubits | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mosiiets et al., arXiv:2610.39770 | full_text | confirmed |
| C-002 | Badawy et al., Adv. Sci. 9, 2105722 (2022) | full_text | confirmed |
| C-003 | Jardine et al., ACS AMI 17, 5462 (2025) | full_text | confirmed |
| C-004 | Wahi et al., JVST A 7, 494 (1989) | abstract | confirmed |
| C-005 | Gül et al., Nanotechnology 26, 215202 (2015) | full_text | confirmed |
| C-006 | Wang et al., arXiv:1011.0579 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not available (none in the arXiv v1 PDF or ancillary files); claims resting on it were not judged.
- No raw data: device values were extracted from the vector markers of Fig. 4; hysteresis current levels and sweep rates are unknown.
- Sweep windows were read from the traces in Fig. 4b (one example panel per sample) and may not apply to all devices. The top (CS1) panel has no voltage labels; its values assume the same tick values as the bottom panel, which gives round end points (−15 or −7.5 V; +15 or +18 V).
- Ref. 15 was read as an abstract only. Refs. 12 and 26 were read as arXiv versions. The supplement of ref. 14 was not available.
- Refs. 19, 21, 22, 25, 27, 28 and other background items were not opened.
- Ad hoc item P-21 (GPA) is unverified judgement; the benchmark of P-19 concerns graphene, not InAs.
