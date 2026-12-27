# Review of "Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions"

| | |
|---|---|
| Paper | arXiv:2611.21593, version v1 (16 Nov 2026), including its Supplemental Material |
| Notices on the paper | none found (arXiv listing opened 2026-12-17: one version, no correction, withdrawal or retraction notice) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 (commit 539be44), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | all (set in Phase 7; sources and access levels are in Appendix B) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phases 0 to 6 were done in one context; Phase 7 (verification, `07_verification.md`) was done afterwards by a separate agent that had not seen the reasoning behind the review.

## 1. Summary

The paper reports phase-sensitive measurements of an InAs nanowire Josephson junction with an epitaxial EuS/Al shell, placed in an asymmetric interferometer against a nonmagnetic reference junction. The fitted offset of the interference pattern varies smoothly and hysteretically by about 2.5 pi as an axial field is swept through the EuS coercive region (Fig. 2(c)), leaves two different remanent offsets at zero field, and falls from about 2.15 pi to about 0.5 pi when the back-gate voltage is lowered from 10 V to -7 V (Fig. 3(a)). A single-junction diode efficiency of -21% at zero field supports broken inversion and time-reversal symmetry in the junction. Simulations of an effective Rashba coupling are said to follow the gate dependence, "suggesting its central role". The experimental observations are well supported; what does not follow from the evidence is the attribution of the gate dependence to the cross-sectional redistribution of states and to spin-orbit coupling (the simulated coupling agrees in sign in one device, disagrees in magnitude by about two orders in the toy model, and is not tested in the second device, whose plunger-gate trend is opposite), and the conclusion that the results establish a platform for programmable and tunable phase biases (gate tunability of the zero-field bias, retention and reproducibility are not shown). No finding is Critical.

**In plain language.** The authors built a tiny superconducting loop in which one arm contains a magnetic layer, and measured how the quantum phase across that arm depends on a magnetic field and on gate voltages. The phase changes smoothly and remembers the field's history, and gate voltages change its size a lot. These measurements look solid. What is less certain is the explanation: the authors suggest that electric-field-controlled spin-orbit coupling is behind the gate effect, but their calculations match only the direction of the trend in one device, not the size, and the second device behaves differently in one case.

## 2. What the paper establishes

- **Device and transport** (A-01 to A-05): the shell layout, a superconducting window of about +-100 to 110 mT with sweep-dependent subgap structure, and a gap of about 110 ueV (MAR fit, cross-checked by tunnelling in another device), consistent with exchange effects.
- **Interferometry** (B-02 to B-08, B-06, F-01): the interference period matches one flux quantum through a loop of about 4.5 um^2; the offset shifts continuously with the axial field, unlike the abrupt 0-pi switch reported earlier in the same material class [41]; two distinct remanent states persist at zero field and depend on history; the shift is attributable to the magnetic target junction on the evidence of its hysteresis and, decisively, its large gate dependence, which no ungated artefact (tilt, magnet remanence, stray flux) can produce. Device 2 reproduces the hysteretic loop (C-06). The data are shown as raw maps beside the fits (Fig. 2(a,b)).
- **Gating** (C-02, C-04): in device 1 the excursion between saturated states falls by about 1.6 pi with decreasing back-gate voltage and rises by about 0.2 pi with decreasing plunger-gate voltage, both against error bars of about 0.05 pi.
- **Diode effect** (D-01 to D-03): eta = -21% recomputes from the histograms; with the reference depleted a diode effect cannot come from interference of reciprocal junctions, so inversion and time reversal are broken in the target junction.
- **Models** (E-02, E-03, E-05 to E-08): the simulated trends of the effective Rashba coupling for the assumed geometry, the toy-model growth of the anomalous phase with coupling and width, the model's need for an exchange component along the spin-orbit axis, and the mechanism citation [14], all hold as stated.
- **Literature** (F-03, F-04): the cited prior works report what the sentences say; [39] and [40] were read at abstract level only.

## 3. Main problems

No finding is Critical.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The gate dependence is not shown to reflect transverse electronic structure or spin-orbit coupling (C-05, E-04)

The abstract states that gating "reveal[s] its sensitivity to the transverse electronic structure" and that the simulated Rashba coupling "follows the measured gate-dependent phase response". The evidence is sign agreement in device 1 between the simulated effective alpha (7.1, 8.5, 10.3 meV nm at three marked points; Fig. 4(a), Fig. S5(c)) and the measured dphi_0 for both gates (Fig. 3). Against it:

- the simulated gate scales (V_BG -1.6 to 0 V; V_PG -1 to 0 V) have no mapping to the measured ones (-7 to 10 V; -5 to 5 V), as the paper says;
- the sizes differ: alpha changes by a factor of 1.45 along the marked path while dphi_0 changes by 4.1 (back gate) and 1.1 (plunger gate);
- in the same simulations h_ex falls with V_BG (97 to 79 ueV), opposite to the measured trend, and Delta is non-monotonic (190, 140, 170 ueV) and larger than the measured 110 ueV (SM p. 5, Fig. S5);
- the toy model (End Matter C, Fig. 7(c)) gives |phi_0| of about 3e-3 pi at alpha = 10 meV nm and W = 100 nm, so an excursion of about 0.02 rad against the measured 2.15 pi (6.8 rad), a factor of about 300 too small (my reading, +-30%), and requires an exchange component along the spin-orbit axis that an axial field does not provide; [14] (C-002, full text) finds only 0 and pi states for a field perpendicular to that axis; the paper attributes the needed component to local noncollinearity [43, 44] and does not estimate it or its gate dependence;
- device 2's plunger-gate trend has the opposite sign and is explained only qualitatively (SM p. 2, C-08), with no calculation;
- junction transparency, channel number and density in the 100 nm junction, where the simulation does not apply, and the harmonic content of the CPR are not separated from the claimed effect; no independent measurement of spin-orbit strength is given.

What stands: in device 1 the signs of the simulated and measured gate dependences agree for both gates, and gating changes dphi_0 strongly. The claim "suggesting its central role" is a hypothesis. It would be resolved by a device-2 simulation predicting both gate signs and an independent measurement of spin-orbit strength versus gate on the same wire (Section 8).

#### I-2: The platform conclusion outruns what is shown (F-02)

"These results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases." Programming (Fig. 5) is shown as a difference between two history-prepared remanent offsets of up to about 0.4 pi in one device; gate dependence (Fig. 3) is shown for the excursion between saturated +-40 mT states, not for the zero-field remanent bias that a phase battery supplies. Retention, cycling and absolute bias are not reported (Q-14); the programmed range in Fig. 5(b) is about half of the zero-field branch separation in Fig. 2(c) (about 0.8 pi, Q-9); and device 2 shows about half the excursion of device 1, two-point gate data without error bars and the opposite plunger-gate trend (C-07). The narrower statement that stands: in one device a history-dependent remanent offset can be set up to about 0.4 pi, and the excursion between saturated states is gate dependent, in both devices qualitatively. Evidence that would settle it: the remanent zero-field offset versus gate voltage, with retention and cycling, in at least two devices.

## 4. Minor and cosmetic points

- B-01: the interferometer asymmetry ratio, read from Fig. 2, is about 2 (not much above 1), the values are not shown, and the harmonic content of the same junction (eta = -21%) can bias a first-harmonic offset ([21] defines the phase through the zero-current crossing).
- C-03 and Q-2: dphi_0 at V_BG = 10 V, V_PG = 5 V is 2.1 pi in Fig. 3 and about 2.5 to 2.6 pi in Fig. 2(c), read at 300 dpi; the text says "about 2 pi".
- B-09 and B-08: programmability is shown for a difference up to about 0.4 pi; retention, cycling and an absolute bias are not; Fig. 5(b) and Fig. 2(c) differ by a factor of about 2 for nominally equivalent states.
- C-01: junction-gate voltages and the switching-current ratio are not given; the I_SW scale at V_BG = 10 V differs between Fig. 2 (3 to 12.5 nA) and Fig. 3 (10 to 40 nA).
- C-07: device 2's gate data are two points per panel without error bars (changes of about 0.2 pi against a factor of 4 in device 1); the Fig. S2(c) caption gives V_BG = 5 V while panel (a) is at 10 V.
- C-08: the orientation explanation of device 2's plunger-gate trend is not computed (Unsupported, Minor, since the paper calls it qualitative).
- E-01: the shell orientation inferred from SEM has no stated uncertainty, and the paper says the sign of the plunger-gate trend depends on it.
- Fig. 1 caption states V_PG = -5 V while Figs. 2, 3, 5, 6 state +5 V (Q-1); it is not clear whether Fig. 2(a,b) are drawn on the tilt-corrected H_perp axis (Q-4).
- The tilt correction (about 1 degree) is three times the 0.33 degree that equals a 2 pi excursion over 80 mT; its method and uncertainty are not given (Q-3). The nearly flat plateaus of Fig. 2(c) bound the residual to below about 0.1 degree.
- The magnetic history before the zero-field diode measurement and the size of the offset correction are not stated (Q-11).
- Ref. [44] is cited under its v1 title (cosmetic: v2 is retitled "Voltage-tunable Josephson diode at zero applied field").
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

Full texts of [14], [21], [41], [43], [44], [46] and [47] were read (the arXiv versions). All support the sentences they are cited for ([43] in part: it shows a position-dependent, reconfigurable EuS texture in full-shell wires, not a transverse component in the present geometry). [14] adds a condition the paper acknowledges only in the End Matter: phi_0 needs a field component along the spin-orbit axis. [21] and [41] provide calibration precedents (microtesla B_z control, nonmagnetic loop) that bear on the tilt correction. [19], [20], [39] and [40] were read at abstract level only; [35] and [48] were read in full in Phase 7: [35] reports that only a minor stray field penetrates the wire and [48] an orbital finite-momentum mechanism from an applied in-plane field, so neither shows a stray-field contribution to the phase shift (F-04 stays a hedged possibility); [48] carries a correction notice on its journal record that was not opened and bears on no statement used. The Crossref/arXiv records of 46 of the 47 identified references matched in Phase 1; [44] was checked by hand on arXiv, and in Phase 7 the records of all 16 cited sources matched. Records for [17] (erratum) and [48] (correction) carry notices; neither is leaned on for a headline claim. The supplementary-material references were not individually checked.

## 7. Methods

Sound: raw interference maps are displayed beside their fits; the flux period, diode efficiency and MAR gap recompute from the figures; the single-junction diode logic correctly removes the interferometer route; the gap is cross-checked by tunnelling in another device; the gate dependence is large against its error bars. Gaps: the tilt calibration and its uncertainty (Topic 2), the asymmetry ratio and harmonic content (Topic 1), junction-gate compensation settings (Topic 3), the stability and repeatability of the remanent states (Topic 4), the offset value and history of the diode run (Topic 5), parameter sensitivity of the simulation (Topic 7), the number of devices and selection (Topic 8), and the lack of a data and code statement (Topic 10). Details are in `05_methods.md`.

## 8. What would settle the open questions

Most decisive first; the first four are the smallest set that would resolve both Major findings.

1. A simulation of device 2 with its own inferred orientation, predicting the signs of both gate trends, and an independent gate-dependent measurement of spin-orbit strength (for example weak antilocalisation or a g-factor measurement) on the same wire (I-1).
2. The remanent zero-field offset measured versus gate voltage, with retention over hours and repeated write cycles, in at least two devices (I-2).
3. A toy-model calculation with a transverse exchange component sized from the observed noncollinearity, and a comparison of its magnitude with the measured excursion (I-1).
4. The full gate series of device 2 with error bars, and a table of junction-gate voltages and asymmetry ratios for all points of Fig. 3 (I-1, I-2, C-01, C-07).
5. The tilt calibration and its uncertainty, dphi_0 with and without it, and a nonmagnetic control loop under the same field protocol (B-06 and the methods gaps).
6. A, I_0, I_R and I_T versus H_par, and the offset recomputed with the zero-current-crossing definition of [21] (B-01).
7. The offset size and the magnetic history of the zero-field diode run, repeated for both magnetisation signs (D-01).
8. Reconciliation of the 0.8 pi and 0.4 pi remanent separations and of the 2.1 pi and 2.5 to 2.6 pi excursions (B-08, B-09, C-03).
9. A data and code availability statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: the phase offset "evolves continuously between opposite saturated values", unlike the abrupt 0-pi transitions of [41] | established |
| B-05: "A remanent phase bias persists at zero applied field and depends on magnetic history." | established |
| B-06: "we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps" | established |
| C-02: the phase excursion is "strongly suppressed" from 10 V to -7 V | established |
| C-05: gating reveals "sensitivity to the transverse electronic structure of the nanowire" | established in part |
| D-02: the single-junction diode effect "provid[es] independent evidence ... for intrinsic symmetry breaking" | established |
| E-04: simulated Rashba coupling "follows the measured gate-dependent phase response, suggesting its central role" | established in part |
| F-01: "we go beyond discrete 0-pi switching by demonstrating a continuously evolving anomalous Josephson phase" | established |
| F-02: "these results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device structure | 1 | Supported | none | Medium |
| A-02 | Superconducting window of about +-110 mT | 1 | Supported | none | High |
| A-03 | Hysteretic features with abrupt changes near +-25 mT | 1 | Supported | none | High |
| A-04 | Gap of about 110 ueV from multiple Andreev reflections | 1 | Supported | none | Medium |
| A-05 | Reduced gap and hysteretic subgap structure show magnetic proximity | 2 | Supported | none | Medium |
| B-01 | Asymmetric regime, sensitive to the target junction | 1 | Partially Supported | Minor | Medium |
| B-02 | Flux period of 460 uT | 1 | Supported | none | High |
| B-03 | Pattern shifts with H_par | 1 | Supported | none | High |
| B-04 | Continuous, hysteretic evolution, in contrast to abrupt 0-pi switching [41] | 2 | Supported | none | Medium |
| B-05 | Remanent phase bias at zero field depending on history | 2 | Supported | none | Medium |
| B-06 | The offset is an anomalous phase shift of the target junction | 2 | Supported | none | Medium |
| B-07 | Differencing removes the common offset | 1 | Supported | none | Medium |
| B-08 | Remanent phase difference grows continuously with excursion amplitude | 2 | Supported | none | Medium |
| B-09 | Programmed remanent bias, operation as a phase battery | 2 | Partially Supported | Minor | Medium |
| C-01 | Compensation of the target junction gate | 1 | Partially Supported | Minor | Medium |
| C-02 | Strong suppression of dphi_0 with decreasing V_BG | 2 | Supported | none | Medium |
| C-03 | dphi_0 of about 2 pi at V_BG = 10 V | 1 | Partially Supported | Minor | Medium |
| C-04 | Weaker enhancement with decreasing V_PG | 2 | Supported | none | Medium |
| C-05 | Gating reveals sensitivity to the transverse electronic structure | 2 | Partially Supported | Major | Medium |
| C-06 | Device 2 shows continuous, hysteretic phi_0 | 2 | Supported | none | Medium |
| C-07 | Both devices exhibit electrostatic control | 2 | Partially Supported | Minor | Medium |
| C-08 | Orientation explains the contrasting plunger-gate responses | 2 | Unsupported | Minor | Medium |
| D-01 | Diode efficiency of -21% at zero field | 2 | Supported | none | Medium |
| D-02 | Single-junction nonreciprocity is evidence of intrinsic symmetry breaking | 2 | Supported | none | Medium |
| D-03 | Diode effect linked to phi_0 through higher harmonics | 1 | Supported | none | High |
| E-01 | Shell orientation inferred from SEM | 1 | Partially Supported | Minor | Medium |
| E-02 | Calculated alpha rises with V_BG and with decreasing V_PG | 1 | Supported | none | Medium |
| E-03 | Origin of the trends in the LDOS | 2 | Supported | none | Medium |
| E-04 | Simulated alpha follows the measured response, suggesting its central role | 2 | Partially Supported | Major | Medium |
| E-05 | Toy model: |phi_0| grows with alpha and width | 1 | Supported | none | Medium |
| E-06 | The model needs a y exchange component, possibly from noncollinearity | 2 | Supported | none | Medium |
| E-07 | Sensitivity to the leads' electronic structure | 1 | Supported | none | Medium |
| E-08 | SOC plus an exchange component along the spin-orbit axis gives phi_0 [14] | 1 | Supported | none | Medium |
| F-01 | Going beyond discrete 0-pi switching with a continuously evolving phase | 2 | Supported | none | Medium |
| F-02 | These results establish a platform for magnetically programmable and electrostatically tunable phase biases | 2 | Partially Supported | Major | Medium |
| F-03 | Prior experiments in the same material class | 1 | Supported | none | Medium |
| F-04 | Orbital effects of stray fields may contribute | 1 | Supported | none | Medium |

## Appendix B: Sources

Statuses are final after Phase 7. Access is the level reached in this run; sources were read from their arXiv versions. `citations.json` holds the quotations and notes.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Razmadze et al., Supercurrent reversal in ferromagnetic hybrid nanowire Josephson junctions, Phys. Rev. B 107, L081301 (2023); arXiv:2204.03202 | full_text | confirmed |
| C-002 | Yokoyama, Eto, Nazarov, Anomalous Josephson effect induced by spin-orbit interaction and Zeeman effect in semiconductor nanowires, Phys. Rev. B 89, 195407 (2014); arXiv:1402.0305 | full_text | confirmed |
| C-003 | Reinhardt et al., Link between supercurrent diode and anomalous Josephson effect revealed by gate-controlled interferometry, Nat. Commun. 15, 4413 (2024); arXiv:2308.01061 | full_text | confirmed |
| C-004 | Telkamp, Zhao, Vaitiekenas, Voltage-tunable field-free Josephson diode (v1 title), arXiv:2508.12056 | full_text | confirmed |
| C-005 | Seoane Souto, Leijnse, Schrade, Josephson diode effect in supercurrent interferometers, Phys. Rev. Lett. 129, 267702 (2022); arXiv:2205.04469 | full_text | confirmed |
| C-006 | Maiani et al., Nonsinusoidal current-phase relations in semiconductor-superconductor-ferromagnetic insulator devices, Phys. Rev. B 107, 245415 (2023); arXiv:2302.04267 | full_text | confirmed |
| C-007 | Nandi et al., Magnetic texture modulated superconductivity in superconductor/ferromagnet shells of semiconductor nanowires, arXiv:2601.22051 | full_text | confirmed (supports in part) |
| C-008 | Mayer et al., Gate controlled anomalous phase shift in Al/InAs Josephson junctions, Nat. Commun. 11, 212 (2020); arXiv:1905.12670 | abstract | confirmed (supports in part) |
| C-009 | Strambini et al., A Josephson phase battery, Nat. Nanotechnol. 15, 656 (2020); arXiv:2001.03393 | abstract | confirmed (supports in part) |
| C-010 | Liu et al., Semiconductor-ferromagnetic insulator-superconductor nanowires: Stray field and exchange field, Nano Lett. 20, 456 (2020); arXiv:1910.03364 | full_text | confirmed (supports in part: stray field exists, small inside the wire) |
| C-011 | Davydova, Prembabu, Fu, Universal Josephson diode effect, Sci. Adv. 8, eabo0309 (2022); arXiv:2201.00831 | full_text | confirmed (supports in part: orbital mechanism of a diode effect, not stray fields) |
| C-012 | Vaitiekenas et al., Zero-bias peaks at zero magnetic field in ferromagnetic hybrid nanowires, Nat. Phys. 17, 43 (2021); arXiv:2004.02226 | abstract | confirmed |
| C-013 | Vaitiekenas et al., Evidence for spin-polarized bound states in semiconductor-superconductor-ferromagnetic-insulator islands, Phys. Rev. B 105, L041304 (2022); arXiv:2104.01463 | abstract | confirmed |
| C-014 | Matters Arising on Vaitiekenas et al. (Nat. Phys. 2021), arXiv:2501.03986 | abstract | confirmed (used only as a note, not for a verdict) |
| C-015 | Abay et al., Charge transport in InAs nanowire Josephson junctions, Phys. Rev. B 89, 214508 (2014); arXiv:1311.1745 (benchmark for P-30) | full_text | confirmed |
| C-016 | Escribano et al., Effects of the electrostatic environment on superlattice Majorana nanowires, Phys. Rev. B 100, 045301 (2019); arXiv:1904.10289 (method basis, P-32) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material: the Supplemental Material is in the PDF and was read; raw data, fit scripts, simulation input files and the cross-talk calibration were not available.
- References: [19], [20], [39], [40] and the Matters Arising [C-014] were read at abstract level only (their statements are marked as such); [48] carries a correction notice on its journal record that was not opened; published (journal) versions of the full-text sources were not opened, only their arXiv versions; supplementary-material references [1]-[22] of the SM were not checked, except the four duplicated in the main list and one found in Crossref.
- Figure values were read from rendered panels (300 to 500 dpi, +-0.05 to 0.1 pi); a few values (Fig. S2, Fig. 1 step positions) were read at 130 dpi and are marked.
- The estimates in this review (EuS stray flux, loop screening parameter, tilt bound, toy-model magnitude) are order-of-magnitude calculations of mine, not results from the paper or from a source.
- No measurement or simulation was repeated; the review judges the paper's evidence as shown.
- Phases 0 to 6 ran in one agent and context; Phase 7 was done separately afterwards (`07_verification.md`). The review is an AI-assisted draft for a qualified person to check.
