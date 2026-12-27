# Review of "Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions"

| | |
|---|---|
| Paper | arXiv:2611.21593, version v1 (main text pp. 1-5, End Matter pp. 6-8, Supplemental Material pp. 9-14, one PDF) |
| Notices on the paper | none found (arXiv landing page opened; no ancillary files, no published version) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6); Phase 7 by the same model at effort high, in a separate context |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (13 sources opened and confirmed, plus the erratum notice on [17]; the correction notice on [48], a background citation on which no claim rests, could not be opened) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an InAs/EuS/Al nanowire junction in an asymmetric SQUID in which sweeping an axial magnetic field shifts the interference pattern continuously and hysteretically by about 2 to 2.65 pi, leaves a remanent offset at zero field, depends strongly on a back gate and weakly on a plunger gate, and is accompanied by a zero-field diode effect of -21%. It attributes the shift to an anomalous Josephson phase whose gate dependence is controlled by the Rashba spin-orbit coupling, supported by electrostatic simulations and an effective model. What holds: a reproducible, history-dependent, gate-dependent shift of the interference pattern in one device, a measured gap and superconducting window, a field-free diode asymmetry, and the standard theory of how spin-orbit coupling and exchange give an anomalous phase. What does not: no control shows that the shift is the phase of the target junction and not a flux in the loop or a response of the reference junction, a large undocumented axis correction and two disagreements between figures at the same gate settings put 0.3 to 0.5 pi of uncertainty on the headline numbers, and the simulated and modelled Rashba coupling agrees with the measurement in sign only (the model gives a phase 10 to 90 times too small). The most important single reason is that the identification of the interference shift with an anomalous phase of the target junction, on which every headline claim rests, is not tested against the ordinary alternatives that comparable work excluded.

**In plain language.** The authors measure how a small superconducting loop containing a magnetic nanowire junction responds to a magnetic field, and find that the loop's interference pattern moves smoothly and keeps a memory of the field's history. They read this as a new kind of phase control that can be tuned with electric gates. The measurements do show a reproducible, gate-dependent shift in one device. They do not yet show that the shift comes from the junction itself rather than from stray flux or the neighbouring reference junction, and the computer simulations explain only the direction of the gate trend and not its size.

## 2. What the paper establishes

Twenty of the 40 claims are supported as stated (Appendix A). In summary:

- **Measurement design and basic characterisation (A-01, A-02, B-01, B-02, C-01).** The asymmetric-SQUID design, the use of a difference between two saturated states to remove an arbitrary common offset, the flux period of 460 uT (consistent between text, panels and a plausible loop area of about 4.5 um^2), the superconducting window of about +-110 mT and the gap of 110 +- 3 ueV from the multiple-Andreev-reflection peaks (Fig. S3) agree with the figures.
- **A continuous, hysteretic interference shift (C-02, C-06, C-03, D-02, D-03, D-04).** In device 1 the pattern shifts continuously between opposite saturated values; device 2 shows the same qualitative behaviour; the remanent difference grows with the size of the field excursion and persists after the field is removed; the contrast with the abrupt 0-pi switching of [41] is accurately drawn. These are statements about what the interferometer shows. Their interpretation is addressed in Section 3.
- **Diode effect (F-01, F-04).** The switching-current asymmetry at zero field recomputes from the histograms (about -22% against the stated (-21 +- 2)%), and the paper's statement that the anomalous phase with higher harmonics is needed for a diode effect matches [21] and [46].
- **Mechanism and model (G-01, G-02, G-03, G-04, G-08, G-09, G-11).** The mechanism statement matches [14]; the calculated Rashba trends are as stated for the scaled geometry; the need for an exchange component along the spin-orbit axis is consistent with symmetry and with [14]; EuS noncollinearity is a reasonable possibility supported by [43, 44]; the model's phase grows with spin-orbit coupling and width.

Done well: the paper discloses that the simulated geometry is scaled and that the gate ranges are not meant to match experiment; it shows interference maps at the saturated states and at the gate extremes; the error bars of Fig. 3 include both the fit and the threshold variation; the requirement for a transverse exchange component in the model is stated; and the quoted numbers that could be recomputed (flux period, diode efficiency, MAR sequence) agree.

## 3. Main problems

### 3.1 Critical

None. No headline claim is judged Unsupported or Contradicted. One non-headline claim (E-05) is Unsupported at Major severity.

### 3.2 Major

All ten headline claims are Partially Supported and therefore Major (a headline claim judged Partially Supported must be Major). Three further Major verdicts (E-05, E-07, G-06) are not headline claims; they are Major because a headline conclusion (G-05, E-06 or G-07) depends on them, even where the paper itself acknowledges the limitation. (E-02, E-03 and E-04 were first rated Major and were lowered to Minor in Phase 7: see 07_verification.md and Section 4.) The Major findings group as follows.

**3.2.1 The interference shift is not shown to be the anomalous phase of the target junction (C-04, C-05, D-01, H-01).** The shift of the interference pattern is attributed to phi_0 of the target junction. No loop with two nonmagnetic junctions is measured under the same polarisation protocol, the reference junction's own response to the axial field and to the global back gate is not measured, trapped flux is not excluded (a +-200 mT polarisation with 1 degree of tilt leaves about 3.5 mT perpendicular, similar to the roughly 3 mT above which [20] saw fluxon jumps), and the EuS stray flux through a loop of about 4.5 um^2 is not estimated. Benchmark papers excluded these ([20], [41]). A gate-independent loop flux would add the same amount at every gate setting and so cannot produce the 1.6 pi gate-driven change of delta phi_0, which leaves the reference junction's response to the global back gate and axial field as the main open alternative for the gate dependence, and loop flux as an open alternative for part of the absolute size and of the remanent difference. Evidence: Fig. 2a-c, SM p. 9, [C-002], [C-010], [C-012]. Resolution: a nonmagnetic control interferometer with the same protocol, the reference junction measured alone, and a perpendicular-field and screening estimate.

**3.2.2 The axis correction is large, undocumented, and the figures disagree (C-04, C-05, D-01, E-01).** A 1 degree misalignment corresponds to about 19 rad of spurious flux phase over the 80 mT sweep, against a signal of about 8.5 rad; a 0.1 degree error shifts delta phi_0 by about 0.6 pi (0.1 x 80 mT x sin 1 degree = 0.14 mT = 0.30 flux periods = 1.9 rad). The angle, how it was determined and its uncertainty are not given. Consistent with this, delta phi_0 is 2.5-2.65 pi in Fig. 2c but 2.13-2.14 pi in Fig. 3a,b at the same nominal gate settings, and the zero-field branch separation is 0.78 pi in Fig. 2c but 0.42 pi in Fig. 5b; the second disagreement cannot come from the correction, which cancels at zero field. Resolution: report the angle and its uncertainty, propagate it, and reconcile the figures.

**3.2.3 The gate dependence is shown cleanly in one device only, and is not separated from the reference junction (E-01, E-05, E-06, E-07, H-02; E-02, E-03 and E-04 at Minor).** The back-gate trend of device 1 is clear and monotone (0.52 to 2.14 pi), but the back gate is global, so it also acts on the reference junction; the compensation of the target gate is not documented. The plunger-gate effect in device 1 is 0.21 pi. Device 2 has two points per dependence with only small error bars, an effect about one eighth the size, and the opposite plunger trend (E-03, E-04, Minor); the orientation argument that explains the sign is qualitative and not calculated (E-05, Unsupported). The inference to the transverse electronic structure (E-06, E-07) does not separate density and gate location. Resolution: the reference junction versus back gate, a full device 2 dependence with error bars, and the Fig. 4 calculation for device 2's orientation.

**3.2.4 The mechanism is supported in sign, not in size (G-05, G-06, G-07).** The calculated Rashba coupling rises with the same gate changes as the measured excursion in device 1, but by 45% (20% along the back-gate direction alone) against a fourfold measured change; the calculated exchange field moves opposite to the measured trend and the gap is non-monotonic; the simulated gate ranges are about 10 times narrower than those measured. The effective model (Fig. 7c) gives |phi_0| of at most 0.12 pi at alpha = 25 meV nm, so the excursion between reversed magnetisations at the alpha of Fig. 4 is about 0.05 pi against the measured 2.1 to 2.65 pi; this mismatch is not discussed. The model needs a transverse exchange component which is not shown for the saturated state in which the large phase is measured, and [44] and [43] tie such a component to the multidomain state near coercivity. Spin-orbit coupling is necessary for phi_0 [14], so the claim that it plays a role is not in doubt; that its gate dependence is the central driver is not shown. Resolution: a calculation of phi_0 itself, with all the gate-dependent inputs, reproducing size and trend.

**3.2.5 The diode effect is not shown to be intrinsic (F-02).** The isolated junction is measured, which excludes an interferometric origin. The offset, the zero-field preparation, a polarity test against reversing the magnetisation and a nonmagnetic control are not given; [44] found the polarity unchanged under global magnetisation reversal and a suppressed diode in a nonmagnetic junction. Resolution: the reference junction's I-V under the same preparation, and the diode after magnetisation reversal.

**3.2.6 Novelty and platform wording (H-01, H-02).** "Beyond discrete 0-pi switching" is accurate relative to [41] in the same material system, but [20] reported a continuous, hysteretic phase battery of about pi in an InAs nanowire SQUID and is cited by the paper only as a general phi_0 observation; the platform statement (H-02) rests on a programmable remanent difference shown at one gate setting and a gate dependence of the excursion, not of the zero-field bias. Resolution: the remanent bias versus gate in more than one device, with retention data, and a placement relative to [20].

**Effect of the severity rule.** The rule that a finding on which a headline conclusion depends is at least Major determines the severity of the three non-headline Major verdicts named above. No claim is Critical.

## 4. Minor and cosmetic points

- E-02, E-03, E-04 (Minor): the plunger-gate trend of device 1 (0.21 pi) is a five-point series from one run; device 2 has only two points per gate dependence (0.22 pi and 0.26 pi) and the opposite plunger trend. Lowered from Major in Phase 7 because no headline claim needs the exact size of these effects; the consequences are carried by E-01, E-05, E-06, G-05 and H-02.
- B-03 (Minor): the reduced gap and hysteretic subgap structure are attributed to magnetic proximity without a same-batch device without EuS; the Fig. S4 tunnelling device legend has no EuS entry.
- F-03 (Minor): the statement that the diode follows from broken inversion and time-reversal symmetry is general and not tested.
- G-10 (Minor): the sensitivity to lead electronic structure rests on one pair of chemical-potential values, linked to Fig. 4 by analogy.
- G-12 (Minor): the main text says "coupled Schrodinger-Poisson"; the SM describes Poisson with Thomas-Fermi charge, a coarser approximation also used in [30].
- Fig. 4: the colour map shows banded structure and a horizontal discontinuity near V_PG = -0.6 V that are not discussed.
- Ref. [44] is cited with the title of arXiv v1 ("Voltage-tunable field-free Josephson diode"); the current v2 is retitled "Voltage-tunable Josephson diode at zero applied field". Not an error, only a title that has since changed.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Thirteen sources were opened and the erratum notice on [17] was opened in Phase 7 (Appendix B). [14], [41], [44], [21], [46], [47], [37], [33], [35] support the paper's use of them; [30] supports in part (it describes a Thomas-Fermi calculation rather than a full Schrodinger-Poisson one); [43] supports the possibility of multidomain texture but reports no superconductivity in the saturated state of its device; [20] is cited accurately but is also a prior continuous, hysteretic phase-battery experiment with trapped-flux controls that the paper does not discuss. [19] was read at abstract level in the review and its abstract was re-read in Phase 7. The erratum notice on [17] (a background citation) was opened in Phase 7. The correction notice on [48] (a background citation, no claim rests on it) could not be opened (publisher page blocked; only the Crossref record was seen), and the remaining references were not opened.

## 7. Methods

Nine topics are assessed in `05_methods.md`. Sound: the superconducting characterisation (window, MAR gap), the flux-period arithmetic, the diode efficiency arithmetic and the disclosure of scaling in the simulations. Gaps: the field-axis correction and phase extraction (Topic 1), the controls and alternative explanations (Topic 2), the figure-to-figure consistency (Topic 3), replication and uncertainty (Topic 4), the gate-dependence protocol and the reference junction (Topic 5), the diode controls (Topic 6), the simulation-to-measurement comparison (Topic 7) and availability of data and code (Topic 9). The checklist of 34 items closes with 5 complies, 4 not enough detail to tell (field axes, processing steps, scatter, diode offset) and 25 departs. No verdict changed in Phase 5; Phase 7 lowered three severities (E-02, E-03, E-04) and left every verdict unchanged.

## 8. What would settle the open questions

Smallest set that would resolve the Major headline findings (1 to 4):

1. A nonmagnetic control interferometer measured with the same polarisation and sweep protocol, and the reference junction measured alone versus H_par and V_BG (3.2.1, 3.2.3).
2. The cross-coupling angle with its uncertainty, propagated into delta phi_0, together with a reconciliation of Fig. 2c, Fig. 3 and Fig. 5b (3.2.2).
3. A perpendicular-field and screening-parameter estimate with a test of vortex entry (3.2.1).
4. A calculation of phi_0 itself with all gate-dependent inputs, for both devices and at the experimental gate ranges, and an account of the transverse exchange component (3.2.4).

Further:

5. A full back-gate and plunger-gate dependence of device 2 with error bars (3.2.3).
6. The remanent zero-field bias versus gate and retention data (3.2.6).
7. The diode after magnetisation reversal and in the nonmagnetic reference junction, with the offset and the zero-field preparation stated (3.2.5).
8. A same-batch device without EuS for the gap comparison, and a statement of the composition of the Fig. S4 device (4).
9. Deposit of the raw interference maps and the analysis and simulation code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: continuous, hysteretic anomalous phase shift under axial sweeps | established in part |
| C-05: remanent phase bias at zero field | established in part |
| D-01: programmable remanent bias; Josephson phase battery | established in part |
| E-01: delta phi_0 falls from about 2 pi to below pi/2 over the back-gate range | established in part |
| E-06: sensitivity to the transverse electronic structure | established in part |
| F-02: independent evidence for intrinsic symmetry breaking (diode, -21%) | established in part |
| G-05: simulated Rashba coupling follows the measured gate response | established in part |
| G-07: electrostatically controlled spin-orbit coupling plays a central role | established in part |
| H-01: beyond discrete 0-pi switching | established in part |
| H-02: platform for programmable, electrostatically tunable phase biases | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Asymmetric interferometer regime | 1 | Supported |  | Medium |
| A-02 | The difference removes the common offset | 1 | Supported |  | High |
| B-01 | Superconducting window of about +-110 mT | 1 | Supported |  | High |
| B-02 | Gap of about 110 ueV from multiple Andreev reflections | 1 | Supported |  | Medium |
| B-03 | Reduced gap and hysteretic subgap structure show magnetic proximity | 2 | Partially Supported | Minor | Medium |
| C-01 | Flux period of 460 uT | 1 | Supported |  | Medium |
| C-02 | The phase offset evolves continuously between opposite saturated values | 2 | Supported |  | High |
| C-03 | Contrast with abrupt 0-pi transitions in [41] | 1 | Supported |  | High |
| C-04 | A continuous, hysteretic anomalous phase shift under axial-field sweeps (headline) | 2 | Partially Supported | Major | Medium |
| C-05 | Remanent phase bias at zero field (headline) | 2 | Partially Supported | Major | Medium |
| C-06 | Device 2 shows a continuous, hysteretic evolution | 1 | Supported |  | Medium |
| D-01 | The remanent phase bias can be programmed; operation as a Josephson phase battery (headline) | 2 | Partially Supported | Major | Medium |
| D-02 | Phase difference evolves continuously with excursion magnitude | 1 | Supported |  | Medium |
| D-03 | Consistent with a gradual reconfiguration of the EuS magnetisation | 2 | Supported |  | Medium |
| D-04 | Write operation, remanent bias persists after removal of the field | 2 | Supported |  | Medium |
| E-01 | delta phi_0 falls from about 2 pi at V_BG = 10 V to <~ pi/2 at -7 V (headline) | 2 | Partially Supported | Major | Medium |
| E-02 | Weaker but systematic enhancement with plunger gate | 2 | Partially Supported | Minor | Medium |
| E-03 | Device 2 shows the same back-gate response | 1 | Partially Supported | Minor | Medium |
| E-04 | Both devices show electrostatic control, though plunger responses differ | 2 | Partially Supported | Minor | Medium |
| E-05 | Plunger-gate difference explained by shell orientation | 2 | Unsupported | Major | Medium |
| E-06 | Gating reveals sensitivity to the transverse electronic structure (headline) | 2 | Partially Supported | Major | Medium |
| E-07 | Depends on spatial distribution, not only on carrier density | 2 | Partially Supported | Major | Medium |
| F-01 | Nonreciprocal switching currents, eta = -21% | 2 | Supported |  | Medium |
| F-02 | Independent evidence for intrinsic symmetry breaking (headline) | 2 | Partially Supported | Major | Medium |
| F-03 | Supports an intrinsic diode effect from broken inversion and time-reversal symmetry (EuS remanence) | 2 | Partially Supported | Minor | Medium |
| F-04 | Diode effect linked to phi_0, with higher harmonics | 1 | Supported |  | High |
| G-01 | Mechanism of phi_0 (spin-dependent Fermi velocity, exchange along the spin-orbit axis) | 1 | Supported |  | High |
| G-02 | Calculated alpha: back gate and plunger gate act oppositely | 1 | Supported |  | Medium |
| G-03 | Back gate pushes states into the semiconductor, reducing hybridisation and raising alpha | 1 | Supported |  | Medium |
| G-04 | Plunger gate concentrates states at the InAs/EuS/Al corner | 1 | Supported |  | Medium |
| G-05 | Simulations show alpha follows the measured gate-dependent phase response (headline) | 2 | Partially Supported | Major | Medium |
| G-06 | In the SM, alpha increases with V_BG, supporting its central role | 2 | Partially Supported | Major | Medium |
| G-07 | Electrostatically controlled spin-orbit coupling plays a central role (headline) | 2 | Partially Supported | Major | Medium |
| G-08 | The model needs an exchange component along y | 1 | Supported |  | Medium |
| G-09 | The transverse component could arise from EuS noncollinearity | 2 | Supported |  | Medium |
| G-10 | The anomalous phase is sensitive to the electronic structure of the leads | 2 | Partially Supported | Minor | Medium |
| G-11 | phi_0 grows with alpha and width in the effective model | 1 | Supported |  | Medium |
| G-12 | Schrodinger-Poisson versus Poisson with Thomas-Fermi | 1 | Partially Supported | Minor | High |
| H-01 | Going beyond discrete 0-pi switching (headline) | 2 | Partially Supported | Major | Medium |
| H-02 | Ferromagnetic hybrid nanowires as a platform for magnetically programmable, electrostatically tunable phase biases (headline) | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [14] Yokoyama, Eto, Nazarov, Phys. Rev. B 89, 195407 (2014), arXiv:1402.0305 | full text (read in part) | confirmed in Phase 7 |
| C-002 | [41] Razmadze et al., Phys. Rev. B 107, L081301 (2023), arXiv:2204.03202 | full text (read in part) | confirmed in Phase 7 |
| C-003 | [44] Telkamp et al., arXiv:2508.12056 (cited title is that of v1) | full text (read in part) | confirmed in Phase 7 |
| C-004 | [21] Reinhardt et al., Nat. Commun. 15, 4413 (2024), arXiv:2308.01061 | full text (abstract, introduction and discussion read) | confirmed in Phase 7 |
| C-005 | [46] Maiani et al., Phys. Rev. B 107, 245415 (2023), arXiv:2302.04267 | full text opened; abstract and introduction read | confirmed in Phase 7 |
| C-006 | [47] Seoane Souto, Leijnse, Schrade, Phys. Rev. Lett. 129, 267702 (2022), arXiv:2205.04469 | full text opened; abstract and first pages read | confirmed in Phase 7 |
| C-007 | [37] Escribano et al., Phys. Rev. B 104, L041404 (2021), arXiv:2011.06566 | full text (read in part) | confirmed in Phase 7 |
| C-008 | [30] Escribano et al., Phys. Rev. B 100, 045301 (2019), arXiv:1904.10289 | full text (method read) | confirmed in Phase 7 (supports in part: Thomas-Fermi) |
| C-009 | [33] Escribano, Levy Yeyati, Prada, Phys. Rev. Res. 2, 033264 (2020), arXiv:2001.04375 | full text (read in part) | confirmed in Phase 7 |
| C-010 | [35] Liu et al., Nano Lett. 20, 456 (2020), arXiv:1910.03364 | full text (read in part) | confirmed in Phase 7 |
| C-011 | [43] Nandi et al., arXiv:2601.22051 | full text opened; abstract, introduction and searched passages read | confirmed in Phase 7 (supports in part) |
| C-012 | [20] Strambini et al., Nat. Nanotechnol. 15, 656 (2020), arXiv:2001.03393 | full text (main text and trapped-flux discussion read) | confirmed in Phase 7 (relevant prior work) |
| C-013 | [19] Mayer et al., arXiv:1905.12670 | abstract and introduction only | confirmed at abstract level in Phase 7 |
| C-014 | [17] Szombati et al., Nat. Phys. 12, 568 (2016); erratum notice doi:10.1038/nphys3898 | publisher page of the erratum opened in Phase 7 (abstract level) | confirmed (the notice exists; no claim rests on it) |
| C-015 | [48] Davydova, Prembabu, Fu, Sci. Adv. 8, eabo0309 (2022); erratum notice doi:10.1126/sciadv.adk3281 | bibliographic record only (Crossref); publisher page blocked | unverified (no claim rests on it) |

## Appendix C: Limits of this review

- No raw data or code are available; the cross-coupling correction, unwrapping and simulation settings cannot be reproduced, and all values from figures were read from rendered plots (typical reading error +-0.03 to 0.07 pi). The simulations and the effective model were not rerun.
- Several references were read in part (Appendix B); [19] was confirmed at abstract level only. The correction notice on [48] was not opened, and neither were the references not on the reading list ([36], [38]-[40], [42]). Records of the paper's own reference list were checked by script; those of the supplementary references only partly (some lookups were rate limited).
- Whether the paper's quotations from [14] and [44] are supported in every detail was not checked beyond the passages named. Phase 7 (citation verification, numbers, quotations, defence pass) was done in a separate context and is logged in 07_verification.md.
- The reviewer did not look up the authors or other reviews of the paper.
