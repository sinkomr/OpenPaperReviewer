# Review of "A superconducting quantum point contact in Ge"

| | |
|---|---|
| Paper | arXiv:2611.16705v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2611.16705v1) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a gate-defined Ge/SiGe superconducting quantum point contact read out in an asymmetric SQUID. The core result holds: in device A the supercurrent modulation rises in three equal steps that correspond to three conductance plateaus, with forward-skewed current-phase relations. The quantities built on top of this are weaker. The individual channel transmissions come from a short-junction fit whose validity, scale factor and identifiability are not shown. Equilibrium thermal occupation accounts for only part of the temperature dependence, and Fig. 3f has tick labels that do not sit on its tick marks. Microwave-induced splitting of MAR features is shown but not its photon quantization, and the non-equilibrium origin of the driven CPR changes is a candidate, not a demonstration. The single most important reason for the narrowing is that model-dependent and mechanism statements are made without the test that would separate them from simpler explanations.

**In plain language.** The authors built a tiny gate-controlled bridge between superconductors in germanium and saw its supercurrent switch on in steps, one channel at a time. That part is convincing. How well each channel transmits, why the signal fades with temperature, and what microwaves do to it are less firmly shown.

## 2. What the paper establishes

- Quantized conductance and a proximity-induced zero-bias enhancement (A-01, A-03).
- A MAR-derived gap of about 76 µeV and Tc of 550 mK, consistent over three orders and similar in a second device (B-02, B-03).
- CPR access through a strongly asymmetric SQUID with a pinched-off null (C-01) and visible forward skew (C-02).
- Three supercurrent steps of about 5 nA matching three conductance plateaus in device A (C-03, C-04, C-06, F-01).
- Integer and faint half-integer Shapiro steps, and hf/2e resistance modulations in the SQPC (E-01, E-02, E-06).
- Switching-current statistics that simple escape models do not describe (C-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Transmissions rest on an untested model (D-01, D-02, D-03, D-04)

Eq. (1) and the step eΔ/ħ hold for a constriction short against ξ [C-001]. The channel is 500 nm and no ξ is given; with an assumed hole mass of 0.09 m0 and 0.5-2 meV kinetic energy, ħv/Δ is about 0.4-0.8 µm. Finite-length effects were reported in 350 nm Ge junctions [C-009]. The fit uses one gate-independent scale factor that is not reported, caps the number of modes at three, so the agreement of the non-zero count with the conductance plateaus is not an independent test. In the vector data of Fig. 3d, τ1 and τ2 coincide within 0.6 % in 73 of 89 gate points where both exceed 40 %. What stands: an effective skewness-and-amplitude parameter rises as modes open. What would resolve it: L/ξ, a finite-length fit, the scale factor, fit covariance, and runs with two and four modes.

#### I-2: The stepwise supercurrent is not reproduced in all data sets (D-07)

SI S3 states a clear stepwise evolution with distinct plateaus in the second cooldown of device A and in devices B and C. Fig. S7c (device B) shows no identifiable plateau, although Fig. S3b shows a conductance plateau; Fig. S8c (device C) shows one clear plateau and a second rise; Fig. S6c (device A) is noisy with weak shoulders. The staircase of Fig. 3c is not in question. Restating the result per device would resolve it.

#### I-3: Photon assistance of the MAR splitting is not shown (E-04)

The fans of Fig. 4d,e split with drive amplitude, which a slow classical modulation of the bias would also produce. Photon assistance is identified by sidebands at quantized spacing [C-014], here hf/(ne) with hf/e = 9.3 µV at 2.25 GHz; none are marked or visibly resolved. Line cuts at two frequencies would settle it.

#### I-4: Non-equilibrium origin of the driven CPR changes (E-10)

The evidence is the misfit of an adiabatic model. The drive also acts on the reference junction (Fig. 4a), and no control separates that, heating or switching-dynamics effects. The text of p. 6 says "suggests"; the conclusion states it as found.

## 4. Minor and cosmetic points

- Temperature dependence (C-09): with the paper's gap, Tc and the finite-temperature short-junction current [C-002], a calculation for this review gives a 10-16 % drop from 7 to 200 mK (20-27 % if the gap is 55 µeV), against about 40 % in Fig. 3e. The reference junction's switching current falls by 30 % over the same range (Fig. S9c), an untested alternative. An overlay of model and data would decide.
- SI S3 gives more than 75 % transmission for each mode; device B's second mode is zero and device C's reaches about 70 % within the measured gate range (D-06).
- Fig. 3f: y tick labels do not sit on the tick marks; its amplitudes differ from Fig. 3e by 2 nA or more at one end of the temperature range; the three-mode series is flat from 150 to 200 mK and the last one-mode point jumps (C-08).
- The gap of 55 µeV comes from an unassigned peak pair (B-01); the gate dependence of the gap compares two methods, and [67] was not found to report the trend cited (B-04).
- Device C's 30 µeV is not comparable with 55 or 82 µeV (B-05).
- Zero-bias conductance above 50 (2e2/h) is in no figure (A-04). The reference range of 0 to 1.5 µA is exceeded in Fig. S9 (A-05). One cooldown shows no clear plateaus (A-06).
- The causes listed for the reduced step omit finite length (C-05).
- Half-integer steps do not by themselves show interface transparency (E-03). "Lower bounds" on τ is asserted (D-05).
- MAR features are unresolved, not shown to leave the window (E-05); skew trends under drive are not quantified (E-07, E-08); α values are not given (E-09).
- Earlier work already tuned transmission by gate (F-02).
- A gate offset of about 15 mV between conductance and current steps is not mentioned (C-03).
- [26] was read only as an abstract, which does not concern the τ dependence it is cited for.
- Typos: "modulations of the resistance occur as multiples" (p. 6); reference [38] title.

## 6. References

[2], [29], [18], [27], [31], [33], [36], [37], [46], [47], [75], [76] support their use, [2] within the short-junction condition. [66] supports only gate control of the gap; [67] was not found to report the trend. [26] could not be judged from its abstract.

## 7. Methods

Sound: the asymmetric-SQUID design with a pinched-off null, MAR analysis over three orders, repeat devices and cooldowns, and an explicit statement that switching dynamics prevent a quantitative correction. Gaps: model validity and identifiability, the Fig. 3f axis, unstated excitation settings for Fig. 4d-i, no reference-only control under drive, and no data or code statement.

## 8. What would settle the open questions

1. Scale factor, L/ξ estimate, finite-length fit and fit covariance (I-1; smallest set for the transmission claims).
2. Model-versus-data overlay of amplitude and skew against T, with a corrected Fig. 3f (C-08, C-09).
3. Line cuts of Fig. 4d showing sideband spacing at two frequencies (I-3).
4. Driven CPR with the reference response separated, and α against power (I-4).
5. A per-device table of plateaus and fitted maxima (I-2, D-06).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: CPR access through asymmetric SQUID | established |
| C-03: Supercurrent plateaus match conductance plateaus | established |
| C-06: Modes open and close the supercurrent | established |
| D-03: Continuous tuning of individual transmissions | established in part |
| D-04: Gate tunability near first plateau | established in part |
| E-04: Photon-assisted MAR | established in part |
| E-06: Shapiro replicas | established |
| E-10: Non-equilibrium Andreev dynamics | established in part |
| F-01: Controlled number of highly transmitting channels | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Conductance quantization | 1 | Supported | none | High |
| A-02 | Half plateaus and subband spacing | 1 | Supported | none | Medium |
| A-03 | Zero-bias enhancement | 1 | Supported | none | High |
| A-04 | Zero-bias conductance value | 1 | Unsupported | Minor | High |
| A-05 | Reference junction range | 1 | Partially Supported | Minor | Medium |
| A-06 | Reproducibility of junction characteristics | 1 | Partially Supported | Minor | Medium |
| B-01 | Gap from tunneling peaks | 2 | Partially Supported | Minor | Medium |
| B-02 | Gap and Tc from MAR | 2 | Supported | none | High |
| B-03 | Agreement across devices and literature | 1 | Supported | none | High |
| B-04 | Gap depends on gate | 2 | Unsupported | Minor | Medium |
| B-05 | Device C tunneling gap | 1 | Contradicted | Minor | High |
| C-01 | CPR access through asymmetric SQUID | 1 | Supported | none | High |
| C-02 | Skewness and amplitude versus gate | 2 | Supported | none | High |
| C-03 | Supercurrent plateaus match conductance plateaus | 2 | Supported | none | High |
| C-04 | Step height against theory | 1 | Supported | none | High |
| C-05 | Causes of the reduced steps | 2 | Partially Supported | Minor | Medium |
| C-06 | Modes open and close the supercurrent | 2 | Supported | none | High |
| C-07 | Temperature dependence by mode number | 2 | Supported | none | Medium |
| C-08 | Amplitude falls with temperature | 2 | Partially Supported | Minor | High |
| C-09 | Thermal occupation explains the temperature dependence | 2 | Partially Supported | Minor | Medium |
| C-10 | Switching current underestimates critical current | 1 | Supported | none | Medium |
| D-01 | Skewness gives effective transmissions | 2 | Partially Supported | Major | Medium |
| D-02 | Unconstrained fits reproduce mode occupation | 2 | Partially Supported | Major | Medium |
| D-03 | Continuous tuning of individual transmissions | 2 | Partially Supported | Major | Medium |
| D-04 | Gate tunability near first plateau | 2 | Partially Supported | Major | Medium |
| D-05 | Transmissions are lower bounds | 2 | Unsupported | Minor | Low |
| D-06 | Transmissions above 75 % in all devices | 2 | Contradicted | Minor | High |
| D-07 | Stepwise evolution in all data sets | 2 | Partially Supported | Major | High |
| E-01 | Integer Shapiro steps | 1 | Supported | none | High |
| E-02 | Half-integer steps | 2 | Supported | none | Medium |
| E-03 | Half-integer steps as transparency evidence | 2 | Unsupported | Minor | Medium |
| E-04 | Photon-assisted MAR | 2 | Partially Supported | Major | Medium |
| E-05 | MAR features leave the window | 1 | Partially Supported | Minor | Medium |
| E-06 | Shapiro replicas | 2 | Supported | none | Medium |
| E-07 | Skewness under drive | 2 | Partially Supported | Minor | Medium |
| E-08 | Opposite skew trends at two frequencies | 2 | Unsupported | Minor | Low |
| E-09 | Adiabatic model | 2 | Partially Supported | Minor | Medium |
| E-10 | Non-equilibrium Andreev dynamics | 2 | Partially Supported | Major | Medium |
| F-01 | Controlled number of highly transmitting channels | 2 | Supported | none | High |
| F-02 | Advance over SNS studies | 2 | Partially Supported | Minor | High |
| F-03 | Promising platform | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. W. J. Beenakker, H. van Houten, Josephson current through a superconducting quantum point contact shorter than the coherence length, Phys. Rev. Lett. 66, 3056 (1991) | abstract | confirmed |
| C-002 | C. W. J. Beenakker, H. van Houten, The superconducting quantum point contact (1992; arXiv 2005) | full_text | confirmed |
| C-003 | H. Takayanagi, T. Akazaki, Andreev reflection at the superconductor-two-dimensional-electron-gas interface by a quantum point contact, Phys. Rev. B 52, R8633 (1995) | abstract | confirmed |
| C-004 | H. Takayanagi, T. Akazaki, J. Nitta, Observation of maximum supercurrent quantization in a superconducting quantum point contact, Phys. Rev. Lett. 75, 3533 (1995) | abstract | confirmed |
| C-005 | H. Irie et al., Josephson coupling through one-dimensional ballistic channel in semiconductor-superconductor hybrid quantum point contacts, Phys. Rev. B 89, 165415 (2014) | full_text | confirmed |
| C-006 | N. W. Hendrickx et al., Ballistic supercurrent discretization and micrometer-long Josephson coupling in germanium, Phys. Rev. B 99, 075435 (2019) | full_text | confirmed |
| C-007 | A. Tosato et al., Hard superconducting gap in germanium, Commun. Mater. 4, 23 (2023) | full_text | confirmed |
| C-008 | M. Hinderling et al., Direct microwave spectroscopy of Andreev bound states in planar Ge Josephson junctions, PRX Quantum 5, 030357 (2024) | full_text | confirmed |
| C-009 | S. C. ten Kate et al., Finite-length effects and Coulomb interaction in Josephson junctions based on Ge quantum wells and probed with microwave spectroscopy, Phys. Rev. Appl. 24, 064005 (2025) | full_text | confirmed |
| C-010 | E. M. Spanton et al., Current-phase relations of few-mode InAs nanowire Josephson junctions, Nat. Phys. 13, 1177 (2017) | full_text | confirmed |
| C-011 | M. Fuechsle et al., Effect of microwaves on the current-phase relation of SNS Josephson junctions, Phys. Rev. Lett. 102, 127001 (2009) | full_text | confirmed |
| C-012 | P. Virtanen et al., Theory of microwave-assisted supercurrent in diffusive SNS junctions, Phys. Rev. Lett. 104, 247003 (2010) | full_text | confirmed |
| C-013 | K. Ueda et al., Evidence of half-integer Shapiro steps originated from nonsinusoidal current phase relation in a short ballistic InAs nanowire Josephson junction, Phys. Rev. Res. 2, 033435 (2020) | full_text | confirmed |
| C-014 | D. J. Carrad et al., Photon assisted tunneling of high order multiple Andreev reflections in epitaxial nanowire Josephson junctions, Nano Lett. 22, 6262 (2022) | full_text | confirmed |
| C-015 | M. Kjaergaard et al., Quantized conductance doubling and hard gap in a two-dimensional semiconductor-superconductor heterostructure, Nat. Commun. 7, 12841 (2016) | full_text | confirmed |
| C-016 | N. van Loo et al., Electrostatic control of the proximity effect in the bulk of semiconductor-superconductor hybrids, Nat. Commun. 14, 3325 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- Preprints, not journal versions, were read for the references marked full text; [2], [25] and [26] only as abstracts. Journal records were checked against Crossref or OpenAlex.
- Background references without identifiers were not record-checked.
- Raw data were not available. Figure values were read from the PDF; Fig. 3 values partly from its vector content.
- The thermal and coherence-length numbers are estimates made for this review with the stated assumptions.
- The core-checklist benchmark sources are not cited as evidence here and were not opened.
