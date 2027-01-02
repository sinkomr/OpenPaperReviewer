# Review of "Magnetic contacts on freestanding superconducting LaAlO3/SrTiO3 micromembranes"

| | |
|---|---|
| Paper | arXiv:2608.29771v1 |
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
The paper reports three freestanding LaAlO3/SrTiO3 membrane devices with side electrodes topped by nickel, whose superconducting response depends strongly on magnetic-field history. That central observation holds: an out-of-plane hysteretic shift of about ±45 mT in all three devices, tunable by the turning field. What does not hold as written is the reading built on it. The Methods place a Ti layer between the Ni and the 2DEG; the contact "magnetization" is a compensation field divided by a simulated constant, about half of nickel's moment and not independently checked; the in-plane explanation is not tested and rests on a 2D geometry that does not represent thin films. The most important reason for caution is that the effective-field model is never tested against anything independent.

**In plain language.** The authors put magnetic electrodes on a tiny flake that superconducts at very low temperature. They show clearly that the flake "remembers" how the magnet was last magnetized. They have not shown that they can read the magnet's actual strength from this, or that electron spins could pass from the nickel into the superconductor.

## 2. What the paper establishes
- All three devices show a superconducting response below a few hundred mK while carrying Ni-topped electrodes (B-01, B-02).
- The out-of-plane response depends on magnetic history, with minima at ±45 mT and mirror-image behaviour between sweep directions (C-01, C-02, C-04).
- The position of the minimum moves continuously with the turning field in all three devices (D-06). This set-field series is a well-designed internal test of history dependence.
- In upward in-plane sweeps, the By response is shifted to positive field while Bx stays near zero (E-03).
- A stray field from the electrodes is a reasonable account of the out-of-plane shift, with a z coefficient of plausible size (D-01, D-02).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: The contact to the 2DEG is through Ti, and a spin-capable ferromagnetic contact is not shown (A-01, A-02, F-06)
The abstract, Fig. 1b and Results describe nickel contacting the 2DEG. The Methods (pp. 7-8) say the contacts were Ar-milled and coated with angled Ti in one chamber, after which the sample was moved to another system for Ni at normal incidence. The Ti thickness and interface state are not given, and no contact measurement is shown. The Ni then certainly acts as a nearby magnet; whether it is electrically and spin-transparently coupled to the 2DEG is open, which is what the spin-injection platform claim needs. A cross-section, the Ti thickness, a contact-resistance measurement and a spin-dependent signal would resolve it.

#### I-2: The inferred magnetization is about half that of nickel, and the "saturation" agreement is not established (D-04)
45 mT / 1.69e-7 H/m = 2.66e5 A/m. Measured bulk nickel is 58.57 emu/g at low temperature [C-001], about 5.2e5 A/m, and 55.1 emu/g at room temperature [C-002]. The two film references quoted for 2.3-3e5 A/m could not be read [C-011], [C-012]. Separately, a flat 120 nm film is not expected to stay saturated out of plane at remanence. Out-of-plane loops of a witness film would settle it.

#### I-3: The effective-field model is used but not tested (D-05, D-07)
α comes from simulation and M is defined from the data as Bcomp/α, so agreement is automatic. One branch is mirrored to draw the loop. The body says the result is not the true magnetization (p. 5) and the Conclusion calls the loop "effective"; the abstract and the Introduction ("internal magnetometer") do not. The paper itself reads the lower out-of-plane switching current as a remaining non-uniform field (p. 5), which a single effective field does not describe. What is established is an effective, semi-quantitative compensation field versus history.

#### I-4: The in-plane interpretation is not tested (E-04, E-08)
The By explanation invokes a regime with three compensation fields of which one is seen; the paper attributes the absence of the others to inhomogeneity (p. 6) without a test. The offsets of +0.02 to +0.09 T also need a y-direction stray field at least that large, which long thin electrodes are unlikely to give (order-of-magnitude estimate, I-5). No electrode geometry was varied, so "engineerable" anisotropy is a proposal. Magnetization data or micromagnetics, and devices with different electrode aspect ratios, would settle it.

#### I-5: The in-plane simulation geometry does not represent thin films (E-05)
A top-view 2D model assumes infinitely thick bars. For thin edges, the gap field per unit magnetization is the same for x and z magnetization, (2µ0/π)·arctan(t/g); more generally, in a cross-section uniform along y the two are equal in size everywhere outside the magnets. So αx should be close to αz ≈ 0.13 µ0, but Fig. 5e gives about 0.45 µ0. For y, long electrodes carry magnetic charge only at distant ends, so the coefficient should be far smaller still (order-of-magnitude estimate). The paper uses Fig. 5e only for signs, which may stand; but the in-plane offsets need the magnitudes, and these do not. A 3D simulation with stated dimensions is needed.

## 4. Minor and cosmetic points
- A-03: Results say Ni was angle-evaporated; Methods say normal incidence; the cited method uses Ti/Al [C-003].
- B-03: "about 100 mT" suppression is about 50 to 200 mT depending on device.
- C-03: the thermal drop is not smaller than the field variation in device 1, and device 2's mismatch is unexplained.
- C-05: Fig. 2d's black and blue legend entries appear swapped; the caption mentions an orange curve that is not there.
- C-06: the caption symmetry needs the sweep directions exchanged.
- C-07: the Ic modulation is attributed without test; [35] is a placeholder.
- D-03: 2.5e5 A/m should be about 2.7e5; "4(b)" should be 3(b).
- E-03: the in-plane offsets are shown for upward sweeps only; the mirrored downward result is expected by symmetry but not shown.
- E-01: in-plane maximum is about 130 nA and the ratio about 3-4, not 100 nA and 5.
- E-02: the multidomain inference from the Ic difference mixes field axis and history.
- E-07: the Fig. 5e legend is opposite to the text.
- F-01: z-field Ic is not monotonic in gate voltage.
- F-02: the plotted IcRn does not equal the plotted Ic times Rn.
- F-03: one spin-diffusion reference concerns bare SrTiO3.
- F-04: the dominance of Rashba precession is asserted without an estimate.
- Also: Fig. S3 x axes are labelled Bz^set; the supplement spells one author name differently; no data statement.

## 6. References
[34] supports side contacting but not Ni evaporation. [36] supports domain-wall suppression. [31] supports membrane superconductivity; its critical-field and inhomogeneity uses could not be checked from the abstract. [45] concerns SrTiO3, not LAO-STO; [43], [44] could not be checked for a length. [39], [40] could not be read. Intrinsic magnetic hysteresis of LAO-STO [C-005], [C-006] is not discussed and is the main competing source of history dependence, although at the smaller field scales reported in [C-005] it is unlikely to explain 45 mT.

## 7. Methods
Sound: the reverse out-of-plane sweeps and the set-field protocol; detection of superconductivity by temperature, field, bias and gate. Gaps: contact characterization, a non-magnetic control, magnet remanence, uncertainties, in-plane reverse sweeps, a thin-film simulation and data availability.

## 8. What would settle the open questions
Smallest decisive set (there are no Critical findings; these address the Major ones):
1. Cross-section and Ti thickness of a contact, with a contact-resistance measurement.
2. Magnetometry (out of plane and in plane) of a witness electrode film or array, compared with Bcomp/α.
3. A 3D simulation with the real geometry, with uncertainty on α.
4. Electrodes of varied aspect ratio, with magnetization data or micromagnetics for the in-plane regime.

Further: a device with non-magnetic electrodes in the same magnet; downward in-plane sweeps.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| A-01: devices with Ni side contacts | established in part |
| B-01: superconductivity preserved | established |
| C-01: state depends on magnetic history | established |
| D-06: effective field tunable | established |
| D-05: magnetization can be inferred | established in part |
| D-07: quantitative effective-field description | established in part |
| F-06: platform for spin injection | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ni side-contacted devices | 2 | Partially Supported | Major | High |
| A-02 | Ni-2DEG ohmic side contact | 2 | Partially Supported | Major | High |
| A-03 | Angled Ni evaporation | 1 | Contradicted | Minor | High |
| A-04 | Orientation STO up | 1 | Supported | none | Medium |
| B-01 | Superconductivity preserved | 2 | Supported | none | Medium |
| B-02 | Transition 100-200 mK | 1 | Supported | none | Medium |
| B-03 | Critical field about 100 mT | 1 | Partially Supported | Minor | High |
| B-04 | Coexistence | 2 | Supported | none | Medium |
| C-01 | Magnetic history controls state | 2 | Supported | none | Medium |
| C-02 | Minima at ±45 mT | 2 | Supported | none | High |
| C-03 | Why the T drop is smaller | 1 | Partially Supported | Minor | Medium |
| C-04 | Same field, two states | 2 | Supported | none | High |
| C-05 | Fig. 2d legend and caption | 1 | Contradicted | Minor | High |
| C-06 | Map symmetry as written | 1 | Contradicted | Cosmetic | High |
| C-07 | Ic modulation from inhomogeneity | 2 | Unsupported | Minor | Medium |
| C-08 | Irregular switching from domains | 2 | Supported | none | Low |
| D-01 | Linear stray field and alpha | 1 | Supported | none | Medium |
| D-02 | Hysteresis from external plus contact field | 2 | Supported | none | Medium |
| D-03 | Value for 45 mT | 1 | Partially Supported | Minor | High |
| D-04 | Saturation agreement | 2 | Unsupported | Major | Medium |
| D-05 | Magnetization can be inferred | 2 | Partially Supported | Major | Medium |
| D-06 | Tunable effective field | 2 | Supported | none | High |
| D-07 | Quantitative description | 2 | Partially Supported | Major | Medium |
| E-01 | Five times larger in-plane | 1 | Partially Supported | Minor | Medium |
| E-02 | Evidence for multidomain remanence | 2 | Unsupported | Minor | Medium |
| E-03 | Sign of in-plane shifts | 2 | Partially Supported | Minor | Medium |
| E-04 | By regime with slope above 1/alpha | 2 | Unsupported | Major | Medium |
| E-05 | 2D top view for thin films | 2 | Contradicted | Major | High |
| E-06 | Signs confirmed by simulation | 1 | Supported | none | Medium |
| E-07 | Fig. 5e confirms behaviour | 1 | Contradicted | Minor | High |
| E-08 | Engineerable anisotropy | 2 | Unsupported | Major | Medium |
| F-01 | Gate dependence linear | 1 | Partially Supported | Minor | High |
| F-02 | Constant IcRn | 2 | Contradicted | Minor | High |
| F-03 | Spin diffusion length | 1 | Partially Supported | Minor | Medium |
| F-04 | Rashba precession dominant | 2 | Unsupported | Minor | High |
| F-05 | Unexplored area | 2 | Supported | none | Low |
| F-06 | Platform for spin injection | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Danan (doi:10.1063/1.2163571) | abstract | confirmed |
| C-002 | Crangle and Goodman (doi:10.1098/rspa.1971.0044) | abstract | confirmed |
| C-003 | Meucci et al. (arXiv:2601.13366) | full_text | confirmed |
| C-004 | Erlandsen et al. (doi:10.1021/acs.nanolett.2c00992) | abstract | confirmed |
| C-005 | Ron et al. (doi:10.1103/PhysRevLett.113.216801) | full_text | confirmed |
| C-006 | Dikin et al. (doi:10.1103/PhysRevLett.107.056802) | full_text | confirmed |
| C-007 | Bhatia et al. (doi:10.1063/1.5087925) | abstract | confirmed |
| C-008 | Jin et al. (doi:10.1021/acs.nanolett.6b03050) | abstract | confirmed |
| C-009 | Trier et al. (doi:10.1021/acs.nanolett.9b04079) | abstract | confirmed |
| C-010 | Jin et al. (doi:10.1021/acs.nanolett.1c01607) | abstract | confirmed |
| C-011 | Potočnik et al. (doi:10.1016/j.vacuum.2024.113619) | metadata | unverified |
| C-012 | Poddar et al. (doi:10.1007/s10948-024-06722-9) | metadata | unverified |
| C-013 | Ohtomo and Hwang, erratum to the paper's ref. [14] (doi:10.1038/nature04773) | metadata | unverified |

## Appendix C: Limits of this review
- [39] and [40] were not read; D-04 therefore rests on the bulk nickel values, read as abstracts.
- [31], [C-001], [C-002] and the spin-transport papers were read as abstracts only.
- [C-005] and [C-006] were read as arXiv versions.
- No raw data are available; plot values are read by eye with the stated uncertainties.
- Magnet remanence size, bulk Ti Tc and nickel's density (8.9 g/cm3) are recalled, not checked.
- The electrode gap (0.6-0.8 µm) is estimated from a tilted SEM image.
- The paper's other references were checked only as records or not at all, as listed in Phase 1. The erratum to [14] [C-013] was confirmed as a record only; no finding rests on it.
