# Review of "Multimodal Autonomous Exploration of the Time-Temperature Parameter Space for Thin-Film Solid-State Metal Dealloying"

| | |
|---|---|
| Paper | arXiv:2612.37614v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps laser-gradient-annealed Sc/V-Mn/Sc and Cr/Cu-Ni/Cr trilayers in time and temperature with autonomously sampled GISAXS/GIWAXS, XANES on pre-treated twin films and electron microscopy. The central qualitative result for the Cr system stands: Ni moves into the Cr layers and a fine two-phase structure forms at the interfaces. A tri-signal loop across two beamlines is described and its data are shown. Several quantitative and mechanistic statements are stronger than the evidence, and no finding reaches Critical because a narrower form of each headline claim survives. The most consequential problems are that the morphological onset is placed above 700 °C although the paper's own data show reorganization near 490 °C, that the Cr-system maps do not reproduce in size between runs, and that the Sc layers appear to have become a face-centred cubic phase (most simply a hydride) that the paper labels body-centred β-Sc.

**In plain language.** The authors heated thin metal sandwiches and watched with X-rays how their internal structure changes with temperature and time, letting software choose where to look next. The broad picture for the chromium sample holds: nickel leaves the middle layer and enters the chromium. The exact temperatures, times and sizes are less secure than stated, and one material in the other sample looks misidentified. The claim that the software approach is efficient was not tested against a simple alternative.

## 2. What the paper establishes

- A working workflow: in-situ scattering at autonomously chosen (t, T) points, XANES on twin films at corresponding positions, and follow-up microscopy (A-01, B-01, B-02). The sampling rule, kernel, post-hoc reanalysis and the weakness of the real-time fits are disclosed openly (B-03, D-01).
- A sharp change in the Cr-system GISAXS length above 700 °C, seen in three data sets, though with different sizes (D-02; Figs. 2d, 3c, 7c).
- Ni diffuses from Cu-Ni into both Cr layers at 689 °C (E-07, E-08), with a driving force consistent with the quoted mixing enthalpies (G-01).
- Cr system end state: coarsening, loss of the as-deposited length near 465 °C and a new, finer one from 490 °C, with correlations several spacings long only near its formation, as the paper says (C-01, C-02); Cr2O3 at high temperature (C-05).
- Sc system: Sc2O3 forms (C-04), Mn is unchanged by XANES below 600 °C (E-01), and the favourable Mn-Sc enthalpy did not produce dealloying (G-05).
- In the tri-signal run the GIWAXS and GISAXS 50 % boundaries are nearly flat (F-03). The temperature-gradient method is documented (A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The timing of further growth, and the size reached, are not secured (D-03)

A sharp change in GISAXS length above 700 °C is seen in three data sets (D-02). What follows it is less firm. The post-hoc map of run 3 reaches about 140 nm, with some measurements above the colour-bar range (Fig. 3c). The end-state scan reaches 69 nm (Fig. 2d). The tri-signal run on the same system stays at or below about 31 nm (Figs. 7a, S8b). The measured points of run 3 are higher at later times, but "after 2000 s" is read from the derivative of a smoothed map that already shows growth near 760 °C at t = 0, with no uncertainty. The X-rays at 0.2° are estimated to sample mainly the top ~70 nm of the Cr-terminated stack (A-04, reviewer's estimate), where Cr2O3 grows in the same temperature range. Established: something in the probed layer coarsens sharply above about 700–750 °C and tends to grow with time at the top of the range. Resolution: measured d(t) with errors on a repeat film, and size statistics from images.

#### I-2: The morphological onset is not above 700 °C, and structure does not precede all morphological change (G-02, D-06)

Fig. 2c, d shows the as-deposited GISAXS peak vanishing at 465 °C and a new, finer one appearing at 490 °C, which then coarsens. Fig. 6e shows developed interfacial features at 689 °C. Both lie below the 700 °C step. Structural changes at 500–600 °C do precede the pronounced coarsening above 700 °C, which is what Sec. 3.4 compares them with, but the morphology is already changing while they occur. The offered "processing window" should be restated on that basis, and "onset" replaced by the pronounced coarsening step. Resolution: one onset criterion for both signals on the same film.

#### I-3: An interconnected Ni(Cr) network is not yet shown (E-09)

Connectivity is read from 2D SEM sections and the STEM-EDS map does not resolve the features; the paper itself says higher-resolution EDS is needed. A Ni-bearing two-phase zone in Cr is established. Resolution: tomography and nanoscale EDS.

#### I-4: The phase labelled β-Sc is face-centred cubic (C-03)

![Sc/V-Mn/Sc GIWAXS end state with phase markers](figures/fig2e_sc_phases.png)

*What to look at: the three grey markers near 450 °C, at q ≈ 2.28, 2.63 and 3.72 Å⁻¹. From Fig. 2e of Chung et al., arXiv:2612.37614v1; cropped.*

Their spacing ratios, 1 : 1.155 : 1.63, are those of a face-centred cubic lattice, not a body-centred one (1 : 1.41 : 1.73). A lattice constant of 4.78 Å predicts 2.275, 2.627 and 3.716 Å⁻¹, matching scandium dihydride (a = 4.77 Å in films [C-004]). β-Sc is body-centred and is the high-temperature form [C-005]. The samples were heated in 2.92 % H2. This changes the discussion of the Sc system: the Sc layer seems to have reacted with the gas before it could react with Mn. Resolution: refit against ScH2 and repeat in Ar.

#### I-5: Oxidation as the driver, and the absence of Mn-Sc exchange, are only partly shown (E-10, E-11)

![V, Mn and Sc maps and depth profiles at 753 °C](figures/fig6g_eds.png)

*What to look at: the blue Mn line and profile peak near 1010 nm, at the substrate-side edge of the lower Sc layer. From Fig. 6g of Chung et al., arXiv:2612.37614v1; cropped.*

V-rich domains, Sc2O3, MnO lines and one partly oxidized Mn spectrum are shown. No oxygen map is shown, so the route "from the exposed surface" through Sc is inferred. The cited precedent is a Nb-Al/Sc couple [C-002]. The profile has a Mn peak at the substrate-side edge of the lower Sc layer that the text does not mention; it may be transport, contamination or an artefact. Resolution: O and Mn EELS/EDS through the stack, with pristine-film maps.

#### I-6: The 10 nm spacing does not describe the V-rich domains (E-12)

![SEM cross-section of Sc/V-Mn/Sc after 796 °C](figures/fig6c_domains.png)

*What to look at: the dark regions in the middle layer, against the 200 nm bar. From Fig. 6c of Chung et al., arXiv:2612.37614v1; cropped and enlarged.*

Typical regions are 40–90 nm across (±10 nm), so their spacing cannot be about 10 nm. The GISAXS length may describe a finer structure elsewhere in the stack. The conclusion should quote an image-based spacing or say what the 10 nm refers to.

#### I-7: The autonomy claims lack a test (F-01, B-04)

Gradient heating with in-situ measurement does cover time and temperature on one film quickly; the open question is what autonomous selection adds. Points were chosen by posterior variance, so measured values affect the choice only through fitted hyperparameters. The real-time models were striped (Figs. S3, S6). No run log or replay shows that XANES changed any selection, and no fixed design is compared for efficiency. What is shown is that three signals from two beamlines were collected and modelled in one loop, and that about 70 well-spread points per run could be refitted afterwards. An earlier two-beamline autonomous study using BMM [C-007] would be worth citing. Resolution: a replay without XANES, and a comparison with a space-filling design.

#### I-8: The time dependence of the Cr chemical boundary is carried by separate films (F-02)

Each duration is one twin, with no repeat, and the white-line energy moves in steps of about 0.5 eV over a 2.5 eV range. One spectrum in Fig. S8d is labelled 7200 s although the twins were 300–5400 s. The trend is plausible; its slope is not secured.

## 4. Minor and cosmetic points

- The growth of the fitted Cu (200) intensity overlaps Cr2O3 (024) at 3.46 Å⁻¹; Cu enrichment itself is shown by the (111) reflection and EDS (D-05).
- The downward Ni K-edge shift fits Cr uptake, as the cited simulation [32] allows through a longer Ni neighbour distance [C-001], but does not single out Cr; Cr entry is also seen by EDS (E-04).
- Stated Mn:Sc = 2:1 and Ni:Cr = 1:1 do not follow from the thicknesses; with two solvent layers they give about 1:1 and 1:2 (A-03). This is a definite arithmetic error and should be corrected.
- Probe depth is not stated; the Cr-stack maps are surface-weighted (A-04).
- V (110) position is reached only above about 755–790 °C (D-04).
- Time dependence at the Ni edge cannot be judged from mixed-temperature spectra (E-02).
- MnO rests on one partly converted spectrum (E-03).
- Bicontinuity cannot be read from 2D sections (E-05); SEM and GISAXS agree in trend, not in scale (E-06).
- Intermediate Cr states are not separated from oxidation (G-03); intermetallic kinetics is untested (G-04).
- SI S2 contains "Error! Reference source not found."; no data or code availability statement.

## 6. References

[19] supports the calibration method (read as preprint). [31] supports lattice expansion with Cr in Ni. [28] supports the existence of a Mn-Sc compound (abstract). [32] supports the Ni K-edge reading in part: it links Cr content to Ni neighbour distance but does not treat Cu-containing environments. [33] concerns Nb-Al/Sc, not V-Mn, and supports by analogy (abstract). [27], [29] and [30] could not be judged.

## 7. Methods

Sound: salt-based gradient calibration, foil energy calibration, disclosed kernel and acquisition rule, disclosed post-hoc reanalysis, model-free peak finding in place of Guinier analysis. Gaps: nominal stoichiometry, unstated probe depth, unmeasured oxygen and unconsidered hydrogen, one film per condition, no uncertainties on derived maps or boundaries, noise scaling sometimes by eye, no data or code.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Refit the Sc patterns against ScH2 and anneal a control without H2 (I-3, I-4).
2. Repeat one Cr film; report measured d(t) with errors and image-based sizes from 450 to 800 °C (I-1, I-2).
3. Oxygen and pristine-film EDS/EELS maps; tomography and nanoscale EDS of the Cr-system interface (I-4, I-5, I-6).
4. Release run logs; replay without XANES and against a space-filling design (I-7).
5. Fixed-position XANES for all durations with a repeat film (I-8).
6. Fit the 3.46 Å⁻¹ region with Cr2O3 included, and do Ni EXAFS (D-05, E-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: multimodal workflow | established |
| E-10: oxidation-driven V-rich domains | established in part |
| E-11: no Mn-Sc interdiffusion | established in part |
| E-08: mainly Ni diffusion into Cr | established |
| E-09: interconnected Ni(Cr) | established in part |
| D-02: transition above 700 °C | established |
| D-03: further growth after 2000 s | established in part |
| F-01: tri-signal decision-making | established in part |
| B-04: efficient exploration, ML-ready data | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Workflow | 1 | Supported |  | Medium |
| A-02 | Temperature calibration | 1 | Supported |  | Medium |
| A-03 | Layer stoichiometry | 1 | Contradicted | Minor | High |
| A-04 | Probe depth | 2 | Partially Supported | Minor | Medium |
| B-01 | Acquisition function | 1 | Supported |  | High |
| B-02 | Reuse of sampled points | 1 | Supported |  | High |
| B-03 | Real-time model quality | 1 | Supported |  | High |
| B-04 | Efficiency of exploration | 2 | Partially Supported | Major | Medium |
| C-01 | Cr regime I | 1 | Supported |  | High |
| C-02 | Cr regime II ordering | 2 | Supported |  | Medium |
| C-03 | β-Sc assignment | 2 | Contradicted | Major | High |
| C-04 | Sc oxidation | 2 | Supported |  | Medium |
| C-05 | High-temperature phases | 1 | Supported |  | Medium |
| D-01 | Sc map limits | 1 | Supported |  | High |
| D-02 | Transition above 700 °C | 2 | Supported |  | Medium |
| D-03 | Growth after 2000 s | 2 | Partially Supported | Major | Medium |
| D-04 | V (110) | 2 | Partially Supported | Minor | Medium |
| D-05 | Cu (200) growth | 2 | Partially Supported | Minor | Medium |
| D-06 | Structure before morphology | 2 | Partially Supported | Major | Medium |
| E-01 | Mn below 600 °C | 1 | Supported |  | High |
| E-02 | No time dependence at Ni edge | 1 | Unsupported | Minor | High |
| E-03 | MnO formation | 2 | Partially Supported | Minor | High |
| E-04 | Ni K-edge shift | 2 | Partially Supported | Minor | Medium |
| E-05 | SEM contrast | 2 | Partially Supported | Minor | Medium |
| E-06 | SEM–GISAXS agreement | 2 | Partially Supported | Minor | Medium |
| E-07 | Ni in Cr layers | 2 | Supported |  | High |
| E-08 | Mainly Ni diffusion | 2 | Supported |  | Medium |
| E-09 | Interconnected Ni(Cr) | 2 | Partially Supported | Major | Medium |
| E-10 | Oxidation-driven separation | 2 | Partially Supported | Major | Medium |
| E-11 | No Mn-Sc interdiffusion | 2 | Partially Supported | Major | Medium |
| E-12 | 10 nm spacing | 2 | Contradicted | Major | Medium |
| F-01 | Tri-signal loop | 2 | Partially Supported | Major | Medium |
| F-02 | Kinetic XANES boundary | 2 | Partially Supported | Major | Medium |
| F-03 | Flat boundaries | 1 | Supported |  | Medium |
| G-01 | Driving force | 1 | Supported |  | Medium |
| G-02 | Onset above 700 °C | 2 | Contradicted | Major | Medium |
| G-03 | Intermediate Cr states | 2 | Unsupported | Minor | Medium |
| G-04 | Intermetallic kinetics | 2 | Unsupported | Minor | Medium |
| G-05 | Mixing enthalpy insufficient | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 12, 3441 (2021) | full_text | confirmed |
| C-002 | Chung et al., Adv. Mater. Interfaces 10, 2300454 (2023) | abstract | confirmed |
| C-003 | Chung et al., arXiv:2501.13245 | full_text | confirmed |
| C-004 | Messina et al., arXiv:cond-mat/0703521 | full_text | confirmed |
| C-005 | Tsang et al., report IS-M-72 (1976) | full_text | confirmed |
| C-006 | NIST X-ray mass attenuation table, chromium | none | unverified |
| C-007 | Maffettone et al., arXiv:2301.09177 | full_text | confirmed |
| C-008 | Lei et al., Materials 17, 2335 (2024) | full_text | confirmed |
| C-009 | Dolique et al., Mater. Chem. Phys. 117, 142 (2009) | abstract | unverified |
| C-010 | Kulpa et al., J. Alloys Compd. 386, 82 (2005) | abstract | confirmed |
| C-011 | Nash, Bull. Alloy Phase Diagrams 7, 466 (1986) | metadata | unverified |
| C-012 | Takeuchi & Inoue, Mater. Trans. 46, 2817 (2005) | metadata | unverified |

## Appendix C: Limits of this review

- References [27], [29], [30] were not read; [28], [33] and the Sc transition source were read only as abstracts where listed; [32] was read in part; [19] as a preprint.
- C-006 is unverified: its values were seen only as a web-search excerpt, and the NIST host was refused by the session's network settings. The probe-depth estimate (A-04, I-1) rests on them.
- Densities used for the stoichiometry check, the V-versus-Mn oxidation remark and the Cr2O3 (024) spacing are recalled values, not checked against an opened source (the Cr2O3 line is also visible in the paper's Fig. S2).
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- The probe-depth figure is the reviewer's estimate for an ideal flat film, from unverified attenuation values.
