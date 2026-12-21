# Review of "Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions"

| | |
|---|---|
| Paper | arXiv:2611.21593, v1 (16 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-17; one version, no comment, correction or retraction). Notices on two cited records: erratum on ref. [17] (doi:10.1038/nphys3898) and a correction on ref. [48] (doi:10.1126/sciadv.adk3281), neither used as evidence for a claim. |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | all: every outside source the review relies on (C-001 to C-013, Appendix B) was opened in this run and is confirmed; five of them (C-009 to C-013) were read at abstract level plus searched full-text passages, as Appendix B records |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent that had not seen the reasoning behind the review; its log is `07_verification.md`.

## 1. Summary

The paper reports hysteretic, gate-tunable shifts of the interference pattern of a superconducting interferometer that contains an InAs/EuS/Al nanowire junction, reads them as a continuously evolving anomalous Josephson phase (phi_0) with a remanent, magnetically programmable part, adds a zero-field diode effect (eta = -21 percent) in the isolated junction, and relates the gate dependence to a calculated effective Rashba coupling. The observations hold: the offset evolves smoothly and hysteretically between plateaus about 2.1-2.6 pi apart (B-03, B-05), the zero-field offset can be set by field excursions (B-07, B-08), the back gate changes the excursion by about a factor of four (C-02, C-04), and the isolated junction is nonreciprocal (D-01, D-02). What does not follow from the evidence shown is the attribution of all of the shift to an anomalous phase of the junction, because no control loop without EuS, no both-polarity analysis and no bound on the reference junction's own response are given and the cross-talk correction, about three flux quanta over the sweep if left uncorrected, is not documented (B-06, B-10; the plateau slopes of Fig. 2(c) limit what remains to about a seventh of the excursion), and the claim that spin-orbit coupling plays a central role, which rests on the signs of a simulated alpha agreeing with two gate trends in one device (E-04, a qualitative agreement the paper limits to trends) while the simulated exchange field, the second device and the paper's own toy model (about 1e-3 pi against about 1-2 pi measured) do not support it (E-05). The most important single reason: the central interpretive claims rest on correlation, with no control that separates a junction phase from artefacts of the interferometer.

**In plain language.** The authors built a small loop that works like a very sensitive compass for the quantum "phase" across a tiny superconducting link made with a magnetic insulator. When they swept a magnetic field along the wire, the compass needle moved smoothly rather than jumping, remembered where it had been, and its swing could be reduced several-fold with a gate voltage. Those observations look sound. What is not yet shown is that the movement is really a property of the link and not partly a trick of the loop and the magnet, and that the spin-orbit effect their simulations point to is the cause.

## 2. What the paper establishes

- The fitted offset of the interference pattern changes continuously and hysteretically with the axial field between plateaus about 2.1-2.6 pi apart, with two branches about 0.8 pi apart at nominal zero field (B-03, B-05; Fig. 2c). The hysteresis is tied to the EuS by Fig. 1(b,c); a second device shows the same type of loop (B-09).
- Field excursions set zero-field offsets that differ by up to about 0.4 pi and saturate near 30 mT (B-07, B-08; Fig. 5).
- The back gate changes the excursion from about 2.1 pi to about 0.5 pi (C-02, C-04; Fig. 3a); the plunger gate changes it by about 0.2 pi with a monotone trend (C-03). This gate dependence at fixed magnet and geometry is the strongest evidence in the paper that the shift is not merely a magnet artefact.
- The isolated target junction is nonreciprocal at zero applied field, eta about -21 percent, with a 3 nA asymmetry, so the interferometer mechanism of [47] is not involved (D-01, D-02, D-03).
- The simulation and toy-model results stand as calculations: the simulated alpha has the stated gate dependences and changes in the same direction as the measured excursion for both gates in device 1, qualitatively as the paper says (E-01, E-02, E-04), and the toy-model phi_0 grows with alpha and width (E-07), as does the theoretical statement from [14] (E-06).
- Basic transport characterisation (Fig. 1; the gap, A-01 to A-03), the flux period (B-02) and the comparison to the earlier abrupt switching in [41] (B-04) are as stated. Methods done well: the delta-phi_0 definition avoids the absolute phase; raw I_SW maps are shown beside the fits; the fabrication, measurement and simulation parameters are given in full in the Supplemental Material.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

**M-1. The shift is not shown to be an anomalous phase of the junction (B-06, F-01, F-02; also B-10).** The interferometer measures phi_T - phi_R plus a flux offset. One degree of out-of-plane tilt turns an 80 mT axial sweep into about 1.4 mT, which is 3.0 flux quanta (about 6 pi), 2.3-2.9 times the observed excursion; the correction is described only as "small" and "approximately 1 degree" (SM p. 9). The plateau slopes of Fig. 2(c) (about 0.004 pi per mT) bound what remains to about 0.05 degree, about 0.35 pi of the excursion, so the tilt does not by itself produce the signal, but its uncertainty is not given. Stray flux of the EuS through the loop, the reference junction (which the back gate also tunes, p. 1), CPR shape and loop inductance are argued against but not measured; the phase is fitted on one current polarity although the junction is nonreciprocal (Fig. 6). Evidence for a junction origin is real: the EuS-linked hysteresis (Fig. 1), the factor-four back-gate dependence, and the same type of loop in a second device. A gate-independent part of up to about 0.5 pi (the value at V_BG = -7.5 V) is where such artefacts could sit. Resolution: a control loop of two non-magnetic junctions run with the same protocol (the practice in [41], C-002), phase from both polarities (as in [19], C-006), and a field-angle scan.

**M-2. The role of spin-orbit coupling is not established (E-05, C-05).** The simulated alpha moves in the same direction as the measured excursion for the back gate and the plunger gate in device 1 (Fig. 3 against Fig. 4a), two sign agreements, and the paper says that the comparison is of qualitative trends (E-04, supported as such). Against a central role: the simulated exchange field changes opposite to the data (Fig. S5a), which the paper states (SM p. 12) and sets aside without a calculation; device 2's plunger-gate trend is opposite and is explained by orientation without a calculation (C-06, C-07); the toy model gives |phi_0| of about 0.001-0.004 pi at the alpha of Fig. 4 against 0.5-2.1 pi measured (Fig. 7c) and needs a transverse exchange component that is not measured, which the cited source places near coercivity (C-003) rather than at saturation where the phase is largest. "Sensitivity to the transverse electronic structure" (C-05) is likewise inferred from the contrast between gates without a test. Resolution: a phi_0 calculation for each device's geometry compared in magnitude with Figs. 3 and S2, and a test of the field-direction dependence.

**M-3. "Establish a platform" and the phase-battery framing outrun the data (F-02, B-08).** One device carries the full dataset; the second has one hysteresis loop and two points per gate with about a seventh of the back-gate effect and an opposite plunger-gate trend; no retention, device-to-device repeatability or use of the bias is shown. Programmability is shown as a zero-field difference of up to about 0.4 pi. Resolution: several devices with uncertainties and a retention measurement.

## 4. Minor and cosmetic points

- delta-phi_0 at V_BG = 10 V, V_PG = 5 V is about 2.4-2.6 pi in Fig. 2(c) and about 2.1 pi in Fig. 3, against "about 2 pi" in the text (B-03, C-02).
- Fig. 1 states V_PG = -5 V while Figs. 2, 3, 5, 6 use +5 V; Fig. S2(c) is at V_BG = 5 V, not 10 V; the text says V_BG = -7 V where the lowest plotted point is at about -7.5 V.
- The compensating gate voltages and ratios I_SW^R/I_SW^T are not given (C-01); the cross-talk correction has no stated uncertainty (B-10).
- "Roughly half the bulk Al gap" cites the Supplemental Material, which gives an Al gap only as a simulation parameter (0.23 meV, Table I), not a bulk value (A-03); the gap reduction is not shown to be a magnetic-proximity effect without an EuS-free comparison (A-04). Survival of the EuS in the etched gap is stated, not imaged (A-05).
- The plunger-gate explanation in the electrostatic model is not supported by a plot of the local field (E-03); a dark horizontal band near V_PG = -0.55 V in Fig. 4(a) is unexplained (E-02).
- The simulated gate windows (V_BG from -1.5 to 0 V) do not overlap the measured ones and no voltage mapping is given, so the simulation-to-experiment correspondence is directional only; the paper says so (E-04).
- The orbital/stray-field statement cites [35], which finds the stray field minor inside the wire (E-10).
- The diode measurement does not state the magnetic history and does not show eta reversing with the magnetisation (D-01, D-04).
- The device 2 data have no error bars and two points per gate (C-06).
- Ref. [44] is cited under an earlier title than arXiv v2 carries (cosmetic).
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review; no concerns were given).

## 6. References

Read in full or in the relevant parts (arXiv versions): [14] supports the mechanism as cited, and also shows that a field along the wire gives no phi_0 in the single-channel case (C-001); [41] supports the description of abrupt 0-pi switching and shows the magnet zero-flux calibration with a non-magnetic loop (C-002); [44] supports the offset procedure but places the transverse component near coercivity (C-003); [47] supports the inference of D-02 (C-005); [21] and [46] support D-03 (C-004, C-010); [43] supports the existence of noncollinear EuS textures in different wires (C-009); [35] supports in part: it finds stray fields minor (C-008); [48] supports in part (C-007); [19] is used as a benchmark of practice (C-006); [20] is the source of the "phase battery" sense used (C-011). Refs. [30] and [33], the source of the simulation method and Rashba formula, were read in part (C-012, C-013). No reference was found to be misattributed, nonexistent or contradicted. The other references were checked for record only; the 50 records checked all match, with an erratum on [17] and a correction on [48]. In Phase 7 all thirteen sources above were re-opened and each is confirmed; the arXiv record of [44] now lists a journal reference (Phys. Rev. B 114, 305305 (2026)).

## 7. Methods

Sound: the delta-phi_0 definition, raw maps next to fits, full fabrication and measurement detail, an unusually complete simulation parameter table, and a separately measured diode efficiency. Gaps: cross-talk calibration and uncertainty (Topic 1), no control loop (Topic 3), compensation values (Topic 4), a simulation that matches signs but not magnitudes (Topic 6), thin replication (Topic 7), small cross-figure inconsistencies (Topic 8), no data statement (Topic 9). Details are in `05_methods.md`.

## 8. What would settle the open questions

1. A control interferometer of two non-magnetic junctions (or the reference loop measured without the target) run on the same chip with the same field protocol, with phase extracted from both current polarities and an angle scan of the field. This is the smallest set that would resolve M-1.
2. The cross-talk calibration procedure and its uncertainty, carried into delta-phi_0 and its error bars.
3. A phi_0 calculation for each device's orientation, mapped to the experimental gate voltages and compared in magnitude with Fig. 3 and Fig. S2; the field-direction dependence of the shift (resolves M-2).
4. Device 2 with full gate sweeps and uncertainties, a third device if possible, a retention measurement of the remanent state (resolves M-3).
5. The history and magnetisation reversal for the diode measurement; ratios and compensation voltages for Fig. 3; data and analysis code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: continuous hysteretic phase offset under axial sweeps | established |
| B-05: hysteresis, remanent phase bias at zero field | established |
| B-06: the shift is an anomalous Josephson phase of the target junction | established in part |
| B-07: zero-field offset evolves continuously with excursion size | established |
| B-08: programmable remanent bias, phase battery | established (retention and use not shown) |
| C-04: gating strongly modifies the phase response | established (back gate in the main device) |
| C-05: reveals sensitivity to the transverse electronic structure | established in part |
| D-02: isolated-junction diode is independent evidence for intrinsic symmetry breaking | established |
| E-04: simulated alpha follows the measured gate dependence | established (direction of change for both gates in the main device; qualitative, as the paper says) |
| E-05: spin-orbit coupling plays a central role | established in part |
| F-01: beyond 0-pi switching with a continuous anomalous phase | established in part |
| F-02: platform for programmable, tunable phase biases | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Superconducting window | 1 | Supported | none | High |
| A-02 | Hysteretic features and abrupt changes near +-25 mT | 1 | Supported | none | High |
| A-03 | Gap of 110 ueV, roughly half the bulk Al gap | 1 | Supported | none | Medium |
| A-04 | Reduced gap and hysteretic subgap structure highlight magnetic proximity | 1 | Partially Supported | Minor | Medium |
| A-05 | Junctions defined by Al etch leaving EuS intact | 1 | Supported | none | Medium |
| B-01 | Asymmetric regime, sensitive to the target junction | 1 | Supported | none | Medium |
| B-02 | Period 460 uT is one flux quantum | 1 | Supported | none | Medium |
| B-03 | Phase offset evolves continuously between saturated values | 2 | Supported | none | Medium |
| B-04 | Contrast with abrupt 0-pi transitions of [41] | 2 | Supported | none | High |
| B-05 | Hysteresis and a remanent phase bias at zero field | 2 | Supported | none | Medium |
| B-06 | The shift is an anomalous Josephson phase of the target junction | 2 | Partially Supported | Major | Medium |
| B-07 | Phase difference evolves continuously with excursion size | 2 | Supported | none | Medium |
| B-08 | Programmable remanent bias, operation as a Josephson phase battery | 2 | Supported | none | Medium |
| B-09 | Device 2 reproduces the hysteretic continuous evolution | 2 | Supported | none | Medium |
| B-10 | Cross-coupling is small and corrected | 1 | Partially Supported | Minor | Medium |
| C-01 | Gate compensation keeps the asymmetry constant | 1 | Partially Supported | Minor | Medium |
| C-02 | delta-phi_0 from about 2 pi at 10 V to at most about pi/2 at -7 V | 2 | Supported | none | Medium |
| C-03 | Weaker but systematic enhancement with decreasing V_PG | 2 | Supported | none | Medium |
| C-04 | Gating strongly modifies the magnitude of the phase response | 2 | Supported | none | Medium |
| C-05 | The gate dependence reveals sensitivity to the transverse electronic structure | 2 | Partially Supported | Major | Medium |
| C-06 | Both devices show electrostatic control | 2 | Partially Supported | Minor | Medium |
| C-07 | Opposite plunger-gate response explained by shell orientation | 2 | Unsupported | Minor | Medium |
| D-01 | Zero-field diode efficiency of -21 percent | 1 | Supported | none | Medium |
| D-02 | Nonreciprocity in the isolated junction is independent evidence for intrinsic symmetry breaking | 2 | Supported | none | Medium |
| D-03 | Diode effect linked to anomalous phase shifts, with higher harmonics | 1 | Supported | none | High |
| D-04 | Persistent nonreciprocity supports an intrinsic diode effect consistent with remanent EuS magnetisation | 1 | Supported | none | Medium |
| E-01 | Schrodinger-Poisson simulation including semiconductor, ferromagnetic insulator and superconductor | 1 | Supported | none | Medium |
| E-02 | Calculated alpha: contrasting responses to the two gates | 1 | Supported | none | Medium |
| E-03 | Hybridization explains alpha versus V_BG | 1 | Partially Supported | Minor | Medium |
| E-04 | Simulated alpha follows the measured gate-dependent phase response | 2 | Supported | none | Medium |
| E-05 | Electrostatically controlled spin-orbit coupling plays a central role | 2 | Partially Supported | Major | Medium |
| E-06 | Exchange component along the spin-orbit axis gives an anomalous phase [14] | 1 | Supported | none | High |
| E-07 | Anomalous phase increases with spin-orbit coupling and width | 1 | Supported | none | High |
| E-08 | Sensitivity to the electronic structure of the leads | 1 | Supported | none | Medium |
| E-09 | A transverse exchange component could arise from noncollinear EuS magnetisation | 2 | Supported | none | Medium |
| E-10 | Orbital effects of stray fields may contribute | 1 | Partially Supported | Minor | Medium |
| F-01 | Going beyond discrete 0-pi switching with a continuously evolving anomalous phase | 2 | Partially Supported | Major | Medium |
| F-02 | Establishing a platform for programmable and tunable phase biases | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

All sources were opened as arXiv preprint versions, which may differ from the published versions. Statuses were set in Phase 7.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Yokoyama, M. Eto, Y. V. Nazarov, Phys. Rev. B 89, 195407 (2014), arXiv:1402.0305 | full_text | confirmed |
| C-002 | D. Razmadze et al., Phys. Rev. B 107, L081301 (2023), arXiv:2204.03202 | full_text | confirmed |
| C-003 | S. Telkamp, J. Zhao, S. Vaitiekenas, arXiv:2508.12056 (v2) | full_text | confirmed |
| C-004 | S. Reinhardt et al., Nat. Commun. 15, 4413 (2024), arXiv:2308.01061 | full_text | confirmed |
| C-005 | R. Seoane Souto, M. Leijnse, C. Schrade, Phys. Rev. Lett. 129, 267702 (2022), arXiv:2205.04469 | full_text | confirmed |
| C-006 | W. Mayer et al., Nat. Commun. 11, 212 (2020), arXiv:1905.12670 | full_text | confirmed |
| C-007 | M. Davydova, S. Prembabu, L. Fu, Sci. Adv. 8, eabo0309 (2022), arXiv:2201.00831 | full_text | confirmed |
| C-008 | Y. Liu et al., Nano Lett. 20, 456 (2020), arXiv:1910.03364 | full_text | confirmed |
| C-009 | N. Nandi et al., arXiv:2601.22051 | abstract (with searched full-text passages) | confirmed |
| C-010 | A. Maiani et al., Phys. Rev. B 107, 245415 (2023), arXiv:2302.04267 | abstract (with searched full-text passages) | confirmed |
| C-011 | E. Strambini et al., Nat. Nanotechnol. 15, 656 (2020), arXiv:2001.03393 | abstract (with first-page and searched passages) | confirmed |
| C-012 | S. D. Escribano et al., Phys. Rev. B 100, 045301 (2019), arXiv:1904.10289 | abstract (with searched full-text passages) | confirmed |
| C-013 | S. D. Escribano, A. Levy Yeyati, E. Prada, Phys. Rev. Res. 2, 033264 (2020), arXiv:2001.04375 | abstract (with searched full-text passages) | confirmed |

## Appendix C: Limits of this review

- Phase 7 (verification of the review's own citations, numbers and quotations, a defence pass and consistency checks) was done by a separate agent; its changes are logged in `07_verification.md`. Sources C-009 to C-013 were opened at abstract level plus searched full-text passages, not read in full.
- Sources were read as arXiv preprints, not the journal versions. Ref. [37] (the other source cited for the simulation method) and the supplement of [35] were not read; the correction notice on [48] was not opened; refs. [43], [46], [20], [30] and [33] were read in part.
- Values read from plots have a reading uncertainty of about 0.05-0.1 pi (stated where used). The estimates of flux from the magnet tilt (arithmetic from the paper's figures) and of the EuS stray flux (an order-of-magnitude estimate from material constants recalled, not looked up) are the reviewer's, not the paper's; the stray-flux estimate is unverified.
- General knowledge used but not checked in this run: typical magnet remanence (B-05, used only to say that about 200 mT of hysteresis is not credible). The bulk Al gap in A-03 is taken from the paper's own Table I (0.23 meV).
- No raw data or code were available; no supplementary item was missing. The 'Fig. S2' data carry no uncertainties.
- No author information was sought, as the method requires.
