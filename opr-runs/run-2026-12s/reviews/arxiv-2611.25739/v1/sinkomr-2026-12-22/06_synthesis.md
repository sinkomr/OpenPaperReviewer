# Review of "Thermally driven multiple sliding states and avalanche dynamics in rhombohedral Pb(TaSe2)2 nanoflakes"

| | |
|---|---|
| Paper | arXiv:2611.25739v1 (journal reference on arXiv: Materials Today 101, 103532; published version and supplement not obtained) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that exfoliated Pb(TaSe2)2 flakes, unlike the bulk crystal, switch stacking through many sharp resistance steps with wide hysteresis, that step sizes follow a universal power law (α = 1.8-2) indicating collective domain avalanches, and that thermal cycling gives non-volatile multi-level memory. The steps and enhanced hysteresis in roughly 25-132 nm flakes are well shown, and setting several resistance levels thermally is demonstrated. The avalanche analysis supports only an approximate power law over about one decade in step size: there is no statistical test, the stated four decades in volume are under three in the figure, and domain motion is inferred, not measured. Statements about the thinnest flakes (10 and 4.7 nm) conflict with the paper's own Fig. 1c. The most important reason for narrowing the conclusions is that "universal avalanche dynamics" rests on visual log-log fits and an assumed volume conversion.

**In plain language.** Thin flakes of this layered material change their internal stacking in small jerks, which show up as steps in electrical resistance. The data show the steps and show that temperature history can set a few different resistance values. They do not yet show that the steps obey a universal law or reveal how domains move. For the very thinnest flake the plotted data show no repeating loop at all.

## 2. What the paper establishes

- Flakes of about 25-132 nm show many sharp resistance steps and several times the bulk hysteresis (A-03, C-06; A-02 in part). The bulk crystal from the same material is a useful comparison.
- The total resistance change is slightly smaller in thinner flakes (A-08).
- One 29 nm lamella contains both ABC and ABAB stacking (B-01, B-03).
- Neighbouring contact pairs can step independently (C-02); the bulk transition is two-step (C-05).
- Four definitions of step size give the same slopes at 52 nm (D-03), as expected algebraically.
- In one device, thermal protocols set five to six distinct levels (E-01, E-02, E-03).
- Data from two parent crystals and many thicknesses is a strength.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The universal power law is not demonstrated as stated (D-01, D-06, D-07, D-08)

Fig. 4a is linear over about one decade and steepens above ΔR/R ≈ 1e-2. No estimator, fit range, event count, uncertainty or alternative distribution is given; least-squares log-log fits can mislead [C-006]. The collapse in Fig. 4c uses an unstated normalisation, omits the 45 nm flake, and spans about 2.8 decades, not four. Fig. 4e places 3R-MoS2 (about 1.55) and two vortex points outside the 1.8-2.0 band, and mixes drive-integrated with non-integrated exponents [C-003, C-004, C-007] (D-10, Minor). Calculation: log10(0.75/0.0011) = 2.8. Resolution: maximum-likelihood refit of the step lists with model comparison, a stated normalisation and a finite-size scaling collapse.

#### I-2: Domain motion and collectivity are inferred, not measured (D-05, D-11, D-12)

The domain volume assumes ΔR is proportional to switched volume; the details are in Supplementary Note 2, not available. As described it rescales step size by a per-sample constant. No waiting times, durations or imaging of events show collective triggering. Resolution: Note 2 with uncertainties, and imaging or time-resolved data tying steps to domains.

#### I-3: Statements about the thinnest flakes conflict with Fig. 1c (A-02, A-05)

At 4.7 nm the later cooling and warming curves coincide from about 75 to 390 K and have no steps; only the first warming differs. The statement that cooling and warming do not overlap, and the Fig. 1f mixed region down to about 250 K at the thinnest points, are not borne out (the diagram, A-09, is Minor: its thicker points stand). The first-warming change could be irreversible annealing or contact settling (hypothesis; repeated cycling on a fresh flake with a non-transforming reference flake would separate them). Resolution: full multi-cycle data and step lists for 10 and 4.7 nm.

#### I-4: The structural origin of individual steps is not shown (B-04, B-06)

One static 300 K image of one lamella shows coexistence; the history that selects the loop branch is not given. No wavy layer displacement is visible in the region marked as a ripplocation (B-02, Minor). No step is correlated with a structural change. Resolution: in-situ STEM or diffraction through the transition, with a displacement analysis.

#### I-5: Memory benchmark and non-volatility (E-05, E-06)

Fig. 5a plots about 23-50 states for this work; six are demonstrated as settable. A compared reference (41) reports 3,024 states [C-010] and no such point appears. Retention and current robustness are only in Supplementary Fig. 5, not available. Resolution: one counting rule for all works, repeated writes with level spread, and the retention data.

#### I-6: Dominant pinning mechanism is asserted (F-01)

No control varies defects or strain. The growth paper for this compound reports excess Ta between the TaSe2 slabs [C-001], which the reviewed paper does not mention. Resolution: crystals with different Ta excess, and flakes on different substrates or suspended.

## 4. Minor and cosmetic points

- The two thinnest points of Fig. 1f have no visible source in Fig. 1c (A-09); the ripplocation in Fig. 2c is not shown (B-02).
- The comparison of exponents in Fig. 4e includes values outside the band and mixes kinds of exponent (D-10).
- Ramp-rate robustness is shown for one flake over a factor of two (A-04); Supplementary Figs. 2 and 3 were not available (D-02, Cannot Evaluate).
- ΔT in Fig. 1d is evidently the temperature span of the loop; define it and give uncertainties (A-06).
- The 29 nm flake is in the mixed state at 300 K only on warming (B-05).
- Fig. 3a does not show the curves collapsing outside the window (C-01); simultaneity with a shared electrode is ambiguous (C-03); recurrence of step temperatures is not tested against chance (C-04).
- Agreement of four step-size definitions is algebraic (D-04); the finite-size origin of the cutoff is untested (D-09).
- "Reproducibility" lacks repeated writes (E-04); "energy-efficient" has no energy data (E-07); the closing significance sentence is too vague to test (F-02).
- State probe configuration, excitation, ramp rates and step-detection threshold.

## 6. References

Supports: ref. 26 (structures), ref. 27 (hysteresis record), ref. 33 (exponent); refs 6 and 24 (electric-field switching, abstracts). Supports in part: ref. 28 (static domain sizes, 1.55), ref. 31 (theory paper compiling experiments). Does not support the finite-size reading: ref. 40 (cutoffs set by stress). Contradicts the multiplicity comparison: ref. 41 (abstract). Could not access sufficiently: refs 32, 34. Publisher corrections exist on refs 14, 22, 29, 51, 56, all background uses. Most of the 67 references were checked for record only; refs 42-59 data for Fig. 5a were not checked.

## 7. Methods

Sound: bulk comparison, two crystals, adjacent contact pairs, atomic-resolution imaging with a clear column-alignment criterion, explicit thermal protocols for level setting. Gaps: measurement parameters unstated; step detection and power-law inference undocumented; volume conversion and several robustness tests only in the unavailable supplement; no in-situ structural data; composition not reported.

## 8. What would settle the open questions

1. Release step lists and refit with maximum likelihood, goodness of fit and alternatives (smallest set for I-1, with a stated collapse normalisation).
2. Full cycles for 10 and 4.7 nm flakes (I-3).
3. Supplementary Note 2 and Fig. 5; repeated-write statistics and retention (I-2, I-5).
4. In-situ structural measurement with simultaneous transport (I-4).
5. Composition and substrate controls (I-6).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Sharp multistep jumps in nanoflakes, unlike bulk | established in part |
| A-03: Thinning enhances hysteresis | established |
| B-03: ABC and ABAB domains coexist in a 29 nm flake | established |
| B-04: Coexistence demonstrates the ABC to ABAB transition | established in part |
| B-06: Jumps are domain transitions with ripplocations | established in part |
| D-01: Jump sizes follow a power law | established in part |
| D-06: All thicknesses collapse onto one universal power law | established in part |
| D-08: α lies in 1.8-2.0 | established in part |
| D-11: Jumps show collective avalanche dynamics | established in part |
| D-12: Statistics quantify domain motion | established in part |
| E-02: Thermal multi-level switching with write/erase | established |
| E-05: Levels are non-volatile | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flake source and thickness range | 1 | Supported | none | High |
| A-02 | Stepwise jumps in nanoflakes | 2 | Partially Supported | Major | High |
| A-03 | Enhanced hysteresis | 2 | Supported | none | High |
| A-04 | Ramp-rate robustness | 1 | Partially Supported | Minor | Medium |
| A-05 | No overlap in ultrathin flakes | 2 | Contradicted | Major | High |
| A-06 | Hysteresis width versus thickness | 2 | Partially Supported | Minor | Medium |
| A-07 | Among the widest hysteresis | 2 | Supported | none | Medium |
| A-08 | Total resistance change versus thickness | 1 | Supported | none | High |
| A-09 | Temperature-thickness phase diagram | 2 | Contradicted | Minor | Medium |
| B-01 | Bulk ABC stacking | 1 | Supported | none | Medium |
| B-02 | Ripplocations in region I | 2 | Unsupported | Minor | Medium |
| B-03 | Coexisting ABC and ABAB domains | 2 | Supported | none | Medium |
| B-04 | Coexistence demonstrates the transition | 2 | Partially Supported | Major | Medium |
| B-05 | 29 nm flake in mixed phase at 300 K | 1 | Partially Supported | Minor | Medium |
| B-06 | Jumps correspond to domain transitions | 2 | Partially Supported | Major | Medium |
| C-01 | Contact pairs differ inside the window | 1 | Partially Supported | Minor | Medium |
| C-02 | Local jump in one segment | 2 | Supported | none | Medium |
| C-03 | Simultaneous jump as extended domain | 2 | Partially Supported | Minor | Medium |
| C-04 | Reproducible jump temperatures | 2 | Partially Supported | Minor | Medium |
| C-05 | Bulk two-step transition | 1 | Supported | none | High |
| C-06 | Multistep spread in flakes | 1 | Supported | none | High |
| C-07 | Possible causes of wider hysteresis | 1 | Supported | none | Medium |
| D-01 | Power law in jump sizes | 2 | Partially Supported | Major | High |
| D-02 | Independence of ramp rate and direction | 2 | Cannot Evaluate | Minor | High |
| D-03 | Four size definitions agree | 1 | Supported | none | High |
| D-04 | Agreement shows intrinsic feature | 1 | Unsupported | Minor | High |
| D-05 | Domain volume estimate | 2 | Cannot Evaluate | Major | High |
| D-06 | Universal collapse | 3 | Partially Supported | Major | Medium |
| D-07 | Four orders of magnitude | 3 | Contradicted | Major | High |
| D-08 | Exponent range 1.8-2.0 | 3 | Partially Supported | Major | Medium |
| D-09 | Cutoff attributed to finite size | 2 | Unsupported | Minor | Medium |
| D-10 | Consistency with other systems | 2 | Partially Supported | Minor | Medium |
| D-11 | Collective avalanche behaviour | 2 | Partially Supported | Major | Medium |
| D-12 | Quantifying domain motion | 2 | Partially Supported | Major | Medium |
| E-01 | Five states set by turn-around temperature | 2 | Supported | none | High |
| E-02 | Controllable multi-level switching with write/erase | 2 | Supported | none | Medium |
| E-03 | At least six plateaus | 2 | Supported | none | Medium |
| E-04 | Reproducibility | 2 | Unsupported | Minor | High |
| E-05 | Retention and current robustness | 2 | Cannot Evaluate | Major | High |
| E-06 | State multiplicity surpasses others | 2 | Unsupported | Major | High |
| E-07 | Energy-efficient write/erase | 1 | Unsupported | Minor | High |
| F-01 | Pinning by defects and strain dominates | 2 | Unsupported | Major | Medium |
| F-02 | Insights for other 2D materials and devices | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yang et al., Commensurate Stacking Phase Transitions in an Intercalated Transition Metal Dichalcogenide, Adv. Mater. 34, 2108550 (2022) | full_text | confirmed |
| C-002 | Lv et al., Unconventional Hysteretic Transition in a Charge Density Wave, Phys. Rev. Lett. 128, 036401 (2022) | full_text | confirmed |
| C-003 | Liang et al., Shear-Strain-Induced Two-Dimensional Slip Avalanches in Rhombohedral MoS2, Nano Lett. 23, 7228 (2023) | full_text | confirmed |
| C-004 | Perković, Dahmen and Sethna, Avalanches, Barkhausen Noise, and Plain Old Criticality, Phys. Rev. Lett. 75, 4528 (1995) | full_text | confirmed |
| C-005 | Baity, Sasagawa and Popović, Collective Dynamics and Strong Pinning near the Onset of Charge Order in La1.48Nd0.4Sr0.12CuO4, Phys. Rev. Lett. 120, 156602 (2018) | full_text | confirmed |
| C-006 | Clauset, Shalizi and Newman, Power-law distributions in empirical data, SIAM Rev. 51, 661 (2009) | full_text | confirmed |
| C-007 | Uhl et al., Universal Quake Statistics: From Compressed Nanocrystals to Earthquakes, Sci. Rep. 5, 16493 (2015) | full_text | confirmed |
| C-008 | Kushima et al., Ripplocations in van der Waals Layers, Nano Lett. 15, 1302 (2015) | abstract | confirmed |
| C-009 | Hart et al., Emergent layer stacking arrangements in c-axis confined MoTe2, Nat. Commun. 14, 4803 (2023) | abstract | confirmed |
| C-010 | Wang et al., Manipulating thousands of non-volatile polarization states within one sliding ferroelectric transistor at room temperature, Nat. Electron. 9, 257 (2026) | abstract | confirmed |
| C-011 | Cai et al., 8-bit states in 2D floating-gate memories using gate-injection mode for large-scale convolutional neural networks, Nat. Commun. 16, 2649 (2025) | abstract | confirmed |
| C-012 | Ko et al., Operando electron microscopy investigation of polar domain dynamics in twisted van der Waals homobilayers, Nat. Mater. 22, 992 (2023) | abstract | confirmed |
| C-013 | Mallik et al., Thermally Driven Multilevel Non-Volatile Memory with Monolayer MoS2 for Brain-Inspired Artificial Learning, ACS Appl. Mater. Interfaces 15, 36527 (2023) | abstract | corrected |
| C-014 | Meng et al., Sliding induced multiple polarization states in two-dimensional ferroelectrics, Nat. Commun. 13, 7696 (2022) | abstract | confirmed |
| C-015 | Chen et al., Deterministic 1D Domain Wall Motion with Nucleation-Free Nature in Sliding Ferroelectrics, Phys. Rev. X 16, 011066 (2026) | abstract | confirmed |
| C-016 | Friedman et al., Statistics of Dislocation Slip Avalanches in Nanosized Single Crystals Show Tuned Critical Behavior Predicted by a Simple Mean Field Model, Phys. Rev. Lett. 109, 095507 (2012) | abstract | confirmed |
| C-017 | Field et al., Superconducting Vortex Avalanches, Phys. Rev. Lett. 74, 1206 (1995) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. 1-5, Notes 1-2 and Table 1 were not obtained (no arXiv ancillary files; publisher host not reachable). The published journal version was not read.
- Raw data and code not available; plotted values were read by eye from rendered figures.
- Refs 6, 24, 32, 34, 35 and 65 read at abstract level only; the abstracts of refs 32 and 34 do not give the exponents plotted in Fig. 4e. Most other references not read.
- No independent refit of the power laws was possible without the step lists.
