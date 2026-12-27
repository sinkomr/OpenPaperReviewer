# Review of "Controlling Switching Evolution in Lead-Free Perovskite-Inspired Chalcogenide Memristors for Neuromorphic Computing"

| | |
|---|---|
| Paper | arXiv:2609.40300v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports solution-processed AgBiS2 memristors (ITO/AgBiS2/PMMA/Ag, with an SnO2 variant and several thicknesses), with defect calculations, impedance spectra, pulse tests and cross-section images. The core observation holds: the PMMA-coated devices show bipolar resistive switching over many cycles. Many of the stronger statements do not follow from what is shown. The abstract's 0.08 V and ON/OFF above 10^4 are not the typical values of the main devices; SnO2 is said to reduce variation while the paper's own standard deviations are larger; the mechanism, synaptic and structural claims lack the controls that would separate them from ordinary alternatives. The single most important reason is that the conclusions rest on single devices or single comparisons, with the methods and Figs. S1-S7 unavailable.

**In plain language.** The authors built small electronic switches from a lead-free material, and the switches do work. Some of the headline numbers are the best cases rather than the usual ones. The explanations of why they work, and the claim that they behave like brain synapses, need more tests.

## 2. What the paper establishes

- The film shows the reflections of cubic AgBiS2 (A-01).
- In this model cell, many Ag hops have barriers of a few tenths of an eV, lower than the three Bi-vacancy paths computed (A-07); Ag_i levels lie above the conduction band (A-05). Sampling many local environments is a strength of the calculation.
- PMMA-coated devices switch abruptly (B-03); thick devices show positive-side hysteresis first (D-01) and abrupt bipolar switching after further cycling (D-03).
- Low-voltage conduction is close to ohmic (E-01); inductive loops appear at higher bias (E-04); current accumulates under pulses (E-07).
- Cycle statistics with more than 1000 events per condition are a useful dataset, and prior AgBiS2 memristors are correctly noted as few (G-02).
- Narrower versions of most headline claims hold; see section 9.

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The abstract's two device metrics are not established as stated (B-10, B-11)

The abstract gives a SET voltage of about 0.08 V and ON/OFF above 10^4. The 137 nm PMMA devices, which carry the main-text statistics, give about 0.10 V (p.6), 0.21 V (Fig. 2c) and 0.176 V (Fig. 2f). The 0.08-0.10 V range is reported for 71 nm devices with larger noise and variation (p.11), shown only in Fig. S6, which is not available. No ON/OFF value is extracted and no read voltage is given. Reading the figures (about a factor of 2 uncertainty): about 1.6e3 at 0.1 V (Fig. 5), about 1e3 at -0.5 V (Fig. 2a), about 5e4 at -0.5 V (Fig. 2e), about 1e3 rising to 7e4 during retention (Fig. 6c), and from about 1e2 in cycle 1 to above 1e4 in many later cycles at -0.5 V (Fig. 6b). So above 1e4 is reached, but not typically shown per device or at a stated read voltage. The two headline numbers also appear to come from different conditions. Resolution: state both as distributions, per device geometry, at a stated read voltage.

#### I-2: SnO2 comparison: variation is not reduced and 'analog' is not shown (B-06, B-07, B-09)

With SnO2 the standard deviations in Fig. 2c,d rise from 0.019 to 0.041 V (SET) and from 0.081 to 0.090 V (RESET), against 'significantly reduced cycle-to-cycle variation'. In relative terms the fitted SET spread improves slightly (9.0% to 7.0%) and RESET gets worse (7.8% to 13.9%). The fits are poor; estimates from the bars leave absolute spreads about equal, with a clearly smaller relative SET spread (the best reply available) but not a smaller RESET spread. Fig. 2b shows a window of under about a decade with step-like transitions; no intermediate states are programmed or retained. So the data do not show that switching can be 'systematically tuned' from digital to analog. Resolution: multilevel programming on several SnO2 devices and a series-resistor control.

#### I-3: No device-to-device statistics (B-05)

Consistency across 'multiple devices' is stated without a number of devices or any data. All distributions shown are cycle-to-cycle. Resolution: per-device distributions and yield.

#### I-4: Mechanism: the species, the reservoir and the filament geometry are untested (C-05, C-06, C-07, C-08)

Abrupt switching and compliance dependence are consistent with filaments, and the DFT shows Ag can move cheaply. But the top electrode is Ag in every stack, so Ag from the electrode is not excluded; the PMMA-free device did not switch at all, so there is no switching that 'persists' through PMMA; no area or temperature dependence separates filament from interface; and no R_LRS versus compliance is reported (in Fig. 2e the 100 and 50 mA low-resistance branches nearly coincide). In Fig. 2a the current stays below the 100 mA compliance line, and in Fig. 2e the 100 mA trace seems to exceed it (reading uncertainty about 20 mA), so it is unclear that compliance set the filament there. Resolution: inert top electrode, area series, R_LRS and I_RESET with series resistance measured.

#### I-5: Defect calculations: ranking is incomplete and the sign of the formation energies is unexplained (A-03, A-04)

Only V_Ag and Ag_i have formation energies, so Ag_i cannot be called the most favourable native defect; it is lower than V_Ag. Both are reported negative. For a Frenkel pair the chemical potential and Fermi level cancel, so a negative sum means the reference cell would gain energy by disordering. That contradicts nothing measured by itself, but it needs an explanation before 'intrinsic reservoir' can be concluded (calculation from the paper's statements; C-014 for the formalism). The 1.1-1.6 eV offset itself cannot be checked without the SI (A-02, Minor). Resolution: full defect set, stated chemical potentials, explicit Frenkel energy and a structural search.

#### I-6: Thick-film evolution: one confounded sequence (D-04)

Fig. 4 shows a 235 nm device going from gradual positive-side hysteresis to abrupt bipolar switching. Voltage window and cycle number increase together, device number is not given, and intermediate states are not tested for persistence, so neither 'controllable' nor 'metastable' is shown. The origin of the intermediate bump is also untested (D-02, Minor). Resolution: separate window and cycle series on several devices, sweep-rate and open-circuit tests.

#### I-7: Impedance taken where the device state may be changing (E-05)

Negative capacitance appears from 0.2 V, while V_SET is about 0.13-0.21 V, so a biased low-frequency sweep can run during SET. No Kramers-Kronig or drift check is given (C-007). The arc sizes (up to about 2 kohm, far above the low-resistance state) could mean the device never SET, but no state or DC-current record shows which. Resolution: stationarity tests, bias below V_SET, DC-current logging.

#### I-8: Synaptic emulation rests on one potentiation train (E-08)

A single train of 200 mV pulses, comparable to or above V_SET, raises the current from about 1.8 to 9 mA. That is cumulative potentiation. No depression, relaxation, pulse-timing dependence or repeat is shown. Resolution: LTP/LTD cycles with sub-threshold reading.

#### I-9: Morphology change is not tied to filaments (F-04)

Two cross-sections differ, but there is no unswitched aged control, composition map or matched location; the body says 'likely', the abstract says 'driven by'. Resolution: switched and unswitched electrodes on one substrate.

#### I-10: Platform and design-strategy conclusion (G-05)

The devices do switch, retain and cycle. The design strategies rest on single comparisons without device statistics, and follow from the issues above. Resolution: replicate each comparison on several devices.

## 4. Minor and cosmetic points

- A-02: chemical potentials, Fermi level and corrections are not given in the main text; SI not available.
- D-02: the growing bump near -0.1 V could be a stored emf or slow charge release (C-006) rather than a forming pathway (hypothesis; not tested either way).
- E-02: the m = 2.15 power law occurs only on the forward branch just after SET; the return branch is ohmic, so it is not a static SCLC law.
- E-06: the 'exceptionally low' transition voltage is only a lower bound without a benchmark, and the defects named are not tested.
- F-01: switching continues for about 2540 cycles (Fig. 6a,b), with a high-resistance current that drifts by orders of magnitude, as the paper partly says; no resistance-versus-cycle plot (C-008).
- A-06: no experiment or citation supports "experimental assignment of Ag+". A-08: only Bi, not S, migration was computed.
- B-04: the SET Gaussian in Fig. 2c leaves out a bar of about 420 cycles near 0.12 V.
- B-08, C-04, D-05, F-05: proposed explanations without tests.
- B-12: forming-free holds for the thin devices, not the 235 nm ones.
- C-01, C-03: only two compliance levels in the main text; no V_RESET-versus-cycle plot.
- F-02: HRS drifts about 70-fold in retention; read voltage not stated; LRS may be at compliance.
- F-03: fresh and aged images are not evidently matched. G-01, G-03, G-04: toxicity, "unexplored" and stability statements are broader than the evidence.
- B-01, B-02, C-02, D-06, E-03: evidence only in unavailable supplementary figures.
- Values differ between text and figures for SnO2 devices (V_SET 0.54 vs 0.588 V; V_RESET -0.76 vs -0.649 V).
- "Figure 5F" should be 5d; Fig. 6 caption names a panel (e) that does not exist; "LHS" for LRS; "chrematistics"; misformatted ticks in Fig. 5c; refs [38] and [44] are one work; "unipolar" is used for single-polarity hysteresis.

## 6. References

[12] and [37], cited in the introduction, are chalcogenide memory devices (abstracts), which narrows the 'largely unexplored' statement (G-03). [20] supports the negative-capacitance mechanism for its own Sb-based solar-cell materials, in part (abstract only). [35] could not be checked for the PMMA statement (abstract only). [38]/[44] and [45] support that AgBiS2 memristors exist; [38] reports a switching ratio above 1e5, which the paper does not compare with. [54], cited for the power-law analysis, concerns a non-filamentary halide memory and its abstract does not mention that analysis (could not access). No retraction or correction notice was found on the records checked.

## 7. Methods

Sound: many local environments sampled in the DFT; large cycle counts. Gaps: methods and SI not provided; no device statistics, read voltage, area or series resistance; no inert electrode, area series or unswitched control; impedance stationarity untested; DFT chemical potentials not stated in the main text; V_SET values not consistent across sections.

## 8. What would settle the open questions

1. Release the SI, per-cycle data and device counts (smallest set for I-1 to I-3).
2. Au or Pt top electrode, electrode-area series, and measured series resistance (I-4).
3. Full defect set and Frenkel-pair energy (I-5).
4. Kramers-Kronig and drift tests for impedance, bias below V_SET (I-7).
5. Separate window and cycle series; open-circuit voltage after poling (I-6).
6. LTP/LTD with sub-threshold reads (I-8); aged unswitched control with EDS (I-9).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Ag_i most favourable native defect | established in part |
| A-07: low Ag migration barriers | established |
| B-09: digital-to-analog tuning | established in part |
| B-10: SET voltage about 0.08 V | established in part |
| B-11: ON/OFF above 10^4 | established in part |
| C-08: Ag+ migration and filaments govern switching | established in part |
| D-04: controllable filament evolution | established in part |
| E-05: negative capacitance from coupled dynamics | established in part |
| E-08: synaptic emulation | established in part |
| F-04: morphology driven by filaments | established in part |
| G-05: promising platform, design strategies | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD phase | 1 | Supported | none | High |
| A-02 | Formation energies and offset | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | Frenkel disorder favourable | 2 | Unsupported | Major | Medium |
| A-04 | Ag_i most favourable native defect | 2 | Partially Supported | Major | High |
| A-05 | Charge states | 1 | Supported | none | Medium |
| A-06 | Experimental assignment of Ag+ | 1 | Unsupported | Minor | High |
| A-07 | Low Ag barriers | 2 | Supported | none | Medium |
| A-08 | Ag sublattice dominates | 2 | Partially Supported | Minor | High |
| B-01 | No switching without PMMA | 1 | Cannot Evaluate | Minor | High |
| B-02 | Pinholes as cause | 1 | Cannot Evaluate | Minor | High |
| B-03 | Digital switching with PMMA | 1 | Supported | none | High |
| B-04 | SET/RESET distributions | 2 | Partially Supported | Minor | High |
| B-05 | Reproducible across devices | 2 | Unsupported | Major | High |
| B-06 | Analog switching with SnO2 | 2 | Partially Supported | Major | High |
| B-07 | SnO2 reduces variation | 2 | Contradicted | Major | Medium |
| B-08 | SnO2 slows ions | 2 | Unsupported | Minor | High |
| B-09 | Tunable digital to analog | 2 | Partially Supported | Major | High |
| B-10 | Ultra-low SET voltage | 2 | Partially Supported | Major | High |
| B-11 | ON/OFF above 10^4 | 2 | Partially Supported | Major | Medium |
| B-12 | Forming-free | 1 | Partially Supported | Minor | High |
| C-01 | Compliance dependence | 2 | Partially Supported | Minor | Medium |
| C-02 | No switching below 10 mA | 1 | Cannot Evaluate | Minor | High |
| C-03 | Two RESET regimes at 50 mA | 2 | Partially Supported | Minor | Medium |
| C-04 | Secondary filament or accumulation | 2 | Unsupported | Minor | High |
| C-05 | Intrinsic Ag reservoir | 2 | Unsupported | Major | High |
| C-06 | Filament thickness sets RESET | 2 | Unsupported | Major | Medium |
| C-07 | Filamentary not interfacial | 2 | Partially Supported | Major | Medium |
| C-08 | Ag+ migration and filaments govern | 2 | Partially Supported | Major | High |
| D-01 | Initial gradual hysteresis in thick devices | 1 | Supported | none | High |
| D-02 | Peak means pathway forming | 2 | Unsupported | Minor | Medium |
| D-03 | Developed bipolar switching | 1 | Supported | none | Medium |
| D-04 | Controllable evolution through metastable states | 2 | Partially Supported | Major | High |
| D-05 | Distributed defect cluster pre-forming | 2 | Unsupported | Minor | High |
| D-06 | Thin-film behaviour | 2 | Cannot Evaluate | Minor | High |
| E-01 | Log-log slopes | 1 | Supported | none | Medium |
| E-02 | SCLC filament | 2 | Unsupported | Minor | Medium |
| E-03 | Thin-film slope after rupture | 1 | Cannot Evaluate | Minor | High |
| E-04 | Inductive loop with bias | 2 | Supported | none | Medium |
| E-05 | NC from coupled dynamics | 2 | Partially Supported | Major | Medium |
| E-06 | Low transition voltage meaning | 2 | Unsupported | Minor | Medium |
| E-07 | Cumulative pulse response | 1 | Supported | none | High |
| E-08 | Synaptic emulation | 2 | Partially Supported | Major | High |
| F-01 | Endurance over 2500 cycles | 2 | Partially Supported | Minor | High |
| F-02 | Retention to 4e4 s | 2 | Partially Supported | Minor | Medium |
| F-03 | Morphology of aged device | 2 | Partially Supported | Minor | Medium |
| F-04 | Morphology driven by filaments | 2 | Partially Supported | Major | High |
| F-05 | Cause of variability | 2 | Unsupported | Minor | High |
| G-01 | Environmentally friendly and low toxicity | 1 | Partially Supported | Minor | Medium |
| G-02 | Few prior AgBiS2 memristors | 1 | Supported | none | Medium |
| G-03 | Chalcogenides unexplored | 1 | Partially Supported | Minor | Medium |
| G-04 | Improved intrinsic stability | 2 | Unsupported | Minor | High |
| G-05 | Promising platform and design strategies | 1 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Kumar et al., doi:10.1002/aenm.202503331 | abstract | confirmed |
| C-002 | R. Kumar et al., doi:10.1002/sstr.202500842 | abstract | confirmed |
| C-003 | H. Sun et al., doi:10.1002/adfm.75808 | abstract | confirmed |
| C-004 | H. Sharma et al., doi:10.1039/d3tc01050c | abstract | corrected |
| C-005 | S. Y. Kim et al., doi:10.1002/adfm.75888 | abstract | corrected |
| C-006 | I. Valov et al., doi:10.1038/ncomms2784 | full_text | confirmed |
| C-007 | N. Hallemans et al., arXiv:2304.08126 | full_text | confirmed |
| C-008 | M. Lanza et al., doi:10.1021/acsnano.1c06980 | abstract | confirmed |
| C-009 | M. Lanza et al., doi:10.1002/aelm.201800143 | abstract | corrected |
| C-010 | C. Freysoldt et al., doi:10.1103/RevModPhys.86.253 | abstract | corrected |
| C-011 | W. Yang et al., doi:10.1038/s41467-026-72272-4 | abstract | confirmed |
| C-012 | J. Zheng et al., doi:10.1038/s41467-025-60644-1 | abstract | confirmed |
| C-013 | Y. Zhu et al., doi:10.1021/acsami.2c02264 | abstract | confirmed |
| C-014 | D. Broberg et al., arXiv:1611.07481 | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Information (experimental section, Figs. S1-S7) was not available; no data or code were accessible.
- Full texts of [20], [35], [38], [45], [54] were not reachable (publisher or network refusal); only abstracts were read. Some Lanza et al. recommendations are applied as reviewer judgement beyond what their abstracts state.
- Citation verification 'all' covers the outside sources this review relies on; most were read at abstract level only. The paper's other references were checked only by record or bibliographic search ([6], [18], [25] not confirmed) and no finding rests on their content.
- Values read from plots carry about a factor of 2 (ratios) or 20 mA / 0.05 V uncertainty.
