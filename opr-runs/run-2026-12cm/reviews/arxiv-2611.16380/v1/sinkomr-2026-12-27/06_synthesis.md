# Review of "Dynamic Tunneling a Prior Phenomenon to Intermediate Resistive States in Defect Engineered Mn-SrTiO3 RRAM Devices"

| | |
|---|---|
| Paper | arXiv:2611.16380v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-27) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistive switching in Pt/2% Mn:SrTiO3/Pt devices of six thicknesses, attributes small current spikes near the switching transitions to dynamic tunnelling between two oppositely charged filaments, and supports this with XPS and a compact model. The bipolar, apparently forming-free switching and 1000 s retention are shown. The tunnelling interpretation, the XPS observation of filaments and segregation, and the enhancement from two filaments are not established. The main reason is that none of these has an independent test: the spike is inserted into the model at the measured voltage, the XPS has no unswitched-electrode control and cannot see a filament, and there is no comparison device. Several quantitative statements (ON/OFF above 100, 0.4% simulation agreement, the vacancy ratio) disagree with the paper's own figures.

**In plain language.** The devices do switch between a high and a low resistance and keep those values for about a quarter of an hour. The paper's explanation of the small current blips as electrons tunnelling between two tiny filaments has not been tested. The chemical measurements cannot show the filaments. Some headline numbers are larger than the graphs support.

## 2. What the paper establishes

- Films of 25 to 870 nm with thickness linear in laser pulses (A-01), showing perovskite reflections (A-03) and columnar contrast in the thick films (A-05).
- Bipolar switching with set at negative bias in all shown devices (B-01), with first-sweep set voltages like later ones (B-02).
- Two distinct states retained to 1000 s at 0.1 V (B-05).
- A Ti4+ doublet in the pristine films (C-01).
- In narrower form: ON/OFF of order 10 to 100 (B-03); devices still switching in the 1000th sweep (B-04); multi-step reset in some thicker devices (B-09); small current excursions in selected sweeps (D-01).

The closed-form set-voltage and window expressions (Eqs. 9, 11) reproduce the tabulated values, and the paper states that its model is a proof of concept.

## 3. Main problems

### 3.1 Critical

#### I-1: Tunnelling is assumed in the fit, not tested (D-02, D-03, E-02, E-04)

The evidence for tunnelling is a small current excursion (one clear single-point peak in the 25 nm set sweep) and a model with an Esaki-type term. Table S2 says the peak voltage is "placed at measured bias", and the carrier densities are those that put Eq. 2 there (recomputed: Vp = 0.4025 and 0.540 V with Nref = 1e20 cm^-3, not stated in the paper). A fit of this kind matches the spike whatever causes it. The model's tunnelling branch is restricted to negative bias, so nothing supports tunnelling after reset rupture. The Conclusion words tunnelling as a possibility, but the abstract says it is observed. Partial filament formation and re-rupture, a second conduction path, probe contact noise and instrument range changes are not excluded. A measurement that would discriminate: occurrence statistics, temperature and sweep-rate dependence of the excursion, with a prediction made before fitting.

#### I-2: XPS does not show filaments or segregation, and filament composition is not measured (C-05, C-09)

Spectra come from the vicinity of electrodes, partly on the edge, with no unswitched-electrode control, spatial series or spot size. XPS cannot resolve nanometre filaments or look under a 20 nm Pt electrode. Air exposure and probing can change the same spectra. No local measurement gives the filament composition, and the text offers several. STEM-EELS on a switched device, and control electrodes for XPS, would address this.

#### I-3: No comparison shows an enhancement (B-10)

No electrical data exist for undoped SrTiO3 or any other reference device, so "enhancement" from two filaments has nothing to be measured against. The paper's remark that a forming step is "usually" needed is not a like-for-like baseline. Undoped devices of the same thickness and protocol would settle it.

### 3.2 Major

#### I-4: ON/OFF, endurance and multi-state statements exceed the data (B-03, B-04, B-09)

Fig. 8 labels ON/OFF 75, 75 and 80 for three of six devices (75 to 120 over all six): of order 100, as the Conclusion says, but not "over" 100 as the abstract says. Ratios read from the sweeps of Fig. 2 at low bias are mostly 20 to 90. Only cycles 1 and 1000 are plotted, so no ratio across 1000 cycles is shown. No intermediate state is programmed or retained and no defect variable is varied. What would resolve it: per-cycle resistance over several devices, and a multi-level programming experiment.

#### I-5: The current spikes are shown in selected sweeps only (D-01)

The features in Fig. 2f are comparable to unmarked jitter. The paper itself says the set-region spike disappears after 10 cycles in the thinnest films. The statement that they recur over 1000 cycles is not backed by a plot or count.

#### I-6: XPS fits and their reading disagree with the plots (A-07, C-02, C-03, C-04, C-08)

The as-grown Mn 2p trace (Fig. 3h) is noise, yet Mn4+ is said to predominate. After switching, the Mn3+ components are minor in the plotted fits, and the Mn0 component is much larger in 2p1/2 than in 2p3/2, the reverse of a p doublet. Fig. 3d gives 0.86 for the doubly ionised vacancy ratio of the 25 nm film, while the components in Fig. 3k give about 0.2 (the singly ionised component, which is large, is not in that ratio). Ti2O3 is invoked although the Ti spectra are labelled Ti4+ only.

![Fig. 3k components beside the Fig. 3d ratio](figures/fig3k_3d.png)

*Left: in the SMTO25 O 1s fit the blue (Vo··) component is far smaller than the red (lattice O) one, about a fifth of its area. Right: the plotted ratio is 0.86. From Fig. 3 of Velpandi et al., arXiv:2611.16380v1; CC BY 4.0; panels k and d cropped, rescaled and placed side by side.*

#### I-7: Premises about the defects are unshown (A-08, D-05)

Mn3+ in the as-grown films is not shown, and the cited EPR abstract reports Mn2+ and Mn4+ in stoichiometric SrTiO3. The reported rise of Mn near the top electrode is not quantified or normalised and has no unswitched-electrode control.

#### I-8: The model does not match the data or its own documentation as stated (E-01, E-05)

The claimed agreement to better than 0.4% is contradicted by Fig. 4b: the simulated HRS is about a factor of four low at +1 V, and the LRS differs by 10 to 30%. Eq. 7 as printed would give about 1e37 A at 0.8 V; kappa corresponds to an effective mass of 0.5 me, not the listed values; g_tun is 0.6 nm in the text and 0.80 nm in Table S2.

![Simulation against experiment](figures/fig4b.png)

*The orange (simulation) and purple (experiment) high-resistance branches separate by up to a factor of four at positive bias. From Fig. 4b of Velpandi et al., arXiv:2611.16380v1; CC BY 4.0; cropped.*

## 4. Minor and cosmetic points

- XRR fringes are weak and do not extend beyond 4° (A-02).
- The Si(400) assignment of the broad 68° feature is doubtful (A-04).
- The Mn EDX map does not isolate Mn from background (A-06); the cited work supports amphoteric Mn but not Mn3+ (A-09); the 2% optimum could not be checked (A-10).
- Two of six devices drift in retention (B-06); thickness trends are not monotonic (B-07); the termination explanation is untested (B-08).
- Surface-Sr fit and Mn-burial inference are weak (C-06, C-07).
- The p-type and n-type labels of the two filaments are swapped relative to defect chemistry and to the model of p. 17 (D-04).
- Measured resistance rises with thickness only broadly, not monotonically, and the simulation covers 20 to 30 nm (E-06). Fig. 6b shows set voltage independent of g_tun and spike height far from proportional to it, against the text (E-07).
- The second circled spike exists only in the simulation (E-03).
- Labels: SMTO27 for the 25 nm film in Figs. 2 and 8; the Fig. S3 caption gives 54, 110, 870 nm while the panels read 54, 220, 450; Table S1 averages do not match their entries; the arXiv listing abstract differs from the PDF abstract.

## 6. References

Refs 42 and 43 support the model's filament-growth and leakage ingredients only in part. Ref 29 (abstract) supports amphoteric Mn but not Mn3+. Ref 10 (abstract) supports the parallel-filament picture. Refs 12 and 37 could not be read. All DOI records checked match.

## 7. Methods

Growth and structural characterisation are adequate for thickness and phase; composition and valence of the films are missing. Switching data cover six thicknesses but give one example each, without device counts or an endurance series. XPS fitting lacks constraints and controls. The model is documented inconsistently and tests no independent prediction. No data or code statement is given.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) statistics of the current excursion over many cycles and devices with temperature and sweep-rate dependence; (2) STEM-EELS of switched devices and XPS with unswitched control electrodes; (3) undoped reference devices.

Further: per-cycle HRS and LRS; multi-level programming with retention; constrained XPS refits with areas; simulation code and residuals.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: Engineered oppositely charged defects | established in part |
| B-01: Bipolar switching | established |
| B-02: Forming-free | established |
| B-03: ON/OFF above 100 | established in part |
| B-04: Endurance | established in part |
| B-05: Retention | established |
| B-09: Multi-state control | established in part |
| B-10: Enhancement from two filaments | not established |
| C-05: Filaments and segregation seen by XPS | not established |
| C-09: Filament composition | not established |
| D-01: Current spikes | established in part |
| D-02: Tunnelling in SET | not established |
| D-03: Tunnelling after RESET rupture | not established |
| E-02: Simulation shows tunnelling | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thickness series | 1 | Supported | none | High |
| A-02 | XRR fringes | 1 | Partially Supported | Minor | Medium |
| A-03 | Perovskite films | 1 | Supported | none | Medium |
| A-04 | 69 degree peak | 1 | Unsupported | Minor | Medium |
| A-05 | Columnar growth | 1 | Supported | none | Medium |
| A-06 | Mn homogeneity | 1 | Partially Supported | Minor | Medium |
| A-07 | As-grown Mn valence | 2 | Unsupported | Major | High |
| A-08 | Engineered oppositely charged defects | 2 | Partially Supported | Major | Medium |
| A-09 | Mn dopant behaviour | 1 | Partially Supported | Minor | Medium |
| A-10 | Choice of 2% | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Bipolar switching | 1 | Supported | none | High |
| B-02 | Forming-free | 1 | Supported | none | Medium |
| B-03 | ON/OFF above 100 | 2 | Partially Supported | Major | High |
| B-04 | Endurance | 2 | Partially Supported | Major | High |
| B-05 | Retention | 1 | Supported | none | Medium |
| B-06 | Retention quality | 1 | Partially Supported | Minor | High |
| B-07 | Thickness trend | 1 | Partially Supported | Minor | High |
| B-08 | Set voltage and termination | 2 | Unsupported | Minor | Medium |
| B-09 | Multi-state control | 3 | Partially Supported | Major | High |
| B-10 | Enhancement from two filaments | 2 | Unsupported | Critical | High |
| C-01 | Ti valence | 1 | Supported | none | High |
| C-02 | Mn valence after switching | 2 | Contradicted | Major | High |
| C-03 | Metallic Mn | 3 | Unsupported | Major | High |
| C-04 | Vacancy accumulation | 2 | Contradicted | Major | High |
| C-05 | Filaments and segregation seen by XPS | 3 | Unsupported | Critical | High |
| C-06 | Sorbed species and Sr | 2 | Unsupported | Minor | Medium |
| C-07 | Thickness and Mn burial | 2 | Unsupported | Minor | Medium |
| C-08 | Ti2O3 and SrO filaments | 3 | Unsupported | Major | High |
| C-09 | Filament composition | 3 | Unsupported | Critical | High |
| D-01 | Current spikes | 2 | Partially Supported | Major | High |
| D-02 | Tunnelling in SET | 3 | Unsupported | Critical | High |
| D-03 | Tunnelling after RESET rupture | 3 | Unsupported | Critical | High |
| D-04 | Carrier types | 2 | Contradicted | Minor | High |
| D-05 | Where Mn goes | 2 | Unsupported | Major | High |
| E-01 | 0.4% agreement | 2 | Contradicted | Major | High |
| E-02 | Simulation shows tunnelling | 2 | Unsupported | Critical | High |
| E-03 | Spikes in both curves | 1 | Partially Supported | Minor | High |
| E-04 | Filament carrier density | 2 | Unsupported | Major | High |
| E-05 | Model as documented | 2 | Partially Supported | Major | High |
| E-06 | Simulated thickness dependence | 2 | Partially Supported | Minor | Medium |
| E-07 | Role of tunnelling gap | 2 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chung et al., Materials 16, 182 (2022) | full_text | confirmed |
| C-002 | Ranjith et al., APL 92, 232905 (2008) | full_text | confirmed |
| C-003 | Maier et al., Adv. Funct. Mater. 26, 8325 (2016) | abstract | confirmed |
| C-004 | Asapu and Maiti, IEEE TED 64, 3145 (2017) | abstract | confirmed |
| C-005 | Idriss, Surf. Sci. 712, 121894 (2021) | metadata | unverified |
| C-006 | Murugan et al., Mater. Lett. 404, 139571 (2026) | metadata | unverified |
| C-007 | Broyles et al., arXiv:2608.23430 | full_text | confirmed |
| C-008 | Yablonskikh et al., arXiv:cond-mat/0203069 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs 12 and 37 and the textbook ref 41 were not read; refs 29 and 10 only as abstracts. Statements about what ref 12 or ref 37 contain are unverified; no verdict of Contradicted or severity of Critical rests on them.
- C-007 and C-008 were consulted for the specific passages quoted.
- Values read from figures carry about 10-30% uncertainty on log axes; no raw data are available.
- The XPS doublet-ratio, sampling-depth and cation-mobility arguments and the ad hoc checklist items are reviewer judgement with no benchmark source opened.
- The simulation could not be rerun.
