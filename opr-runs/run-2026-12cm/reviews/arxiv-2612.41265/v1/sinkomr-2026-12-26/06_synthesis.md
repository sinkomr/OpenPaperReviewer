# Review of "The coherent layer breathing mode modulates exciton hybridization in a moiré heterobilayer"

| | |
|---|---|
| Paper | arXiv:2612.41265v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary information was not available.

## 1. Summary

The paper reports pump-probe reflectivity on a near-aligned (1.8°) and a 12° MoSe2/WS2 heterobilayer. The central observation holds: the aligned device shows a long-lived ~0.61 THz oscillation across the hybridised B excitons, with derivative-like spectra of opposite orientation at the two ends, and none is visible at 12°. The interpretation is less secure than stated. The frequency (20 cm^-1) is well below the ~30 cm^-1 expected for a bilayer breathing mode, and the comparison the paper offers ([34], 0.8 THz) does not agree with it; the confirming Raman data were not available. The model gives opposite shifts when conduction tunnelling is varied alone, which the abstract describes as varying gap and tunnelling; in a re-implementation the opposition disappears if valence tunnelling changes in proportion. The 1.5 meV shift and 0.85 meV tunnelling modulation come from the peak position of a difference spectrum, which is not the exciton energy.

**In plain language.** Two atom-thin crystals stacked almost in line are made to vibrate with a laser flash, and their light reflection flickers in step. The flicker is real and clear. Exactly which vibration it is, and how large a change in the coupling between the layers it causes, are not yet established.

## 2. What the paper establishes

- A coherent, damped 0.61 THz modulation of the hybridised B-exciton reflectivity in the 1.8° device, visible in raw traces and resolved across the spectrum with amplitude and phase (C-01, C-05, D-01).
- No comparable oscillation in the 12° device (C-02).
- A modulation of about a quarter of the signal at the same delay (C-03).
- Oppositely oriented spectral responses near 1.95 and 1.82 eV, most simply read as opposite energy shifts (D-02).
- Static spectra consistent with strong hybridisation at small angle and little at large angle (A-02, A-03, B-02).
- A near-zero phase relative to excitation, consistent with displacive excitation (C-12).

The broadband amplitude-and-phase analysis is an informative way of presenting the coupling, and the raw data carry the main observation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The vibration's identity as the heterobilayer breathing mode (C-06, C-07, C-08)

0.61 THz is 20.4 cm^-1. The paper calls this consistent with MoSe2/WSe2 [34] and WSe2 homobilayers [30]. [34] reports 0.8 ± 0.03 THz [C-005]. Raman values for bilayer MoSe2 and WSe2 are 30.5 and 29.5 cm^-1, and measured heterobilayers give 30–35 cm^-1 [C-007]. A spring estimate with the force constant of [C-008] gives about 0.97 THz for MoSe2/WS2. A trilayer region, a mode of the bilayer against the hBN, or weak interfacial contact could give a lower frequency; none is addressed. The paper cites Raman confirmation in the supplement, which was not available, so the assignment is not ruled out; it is not shown. Resolve with low-frequency Raman spectra on the device and reference areas.

#### I-2: The model link between the mode and tunnelling, and the direction of the first motion (E-02, E-04, E-05)

Only t_X−IX is varied; no gap enters, and valence tunnelling (66 meV, the larger fitted value) is frozen. A re-implementation (methods, Topic 4) reproduces the paper's branch energies and, with it frozen, a positive slope for the upper branch (+1.5 to +1.7; paper 1.77), and gives about −0.8 with it scaled with t_e, so that all branches move together. The break-even is a fractional change of t_h about 0.7 of that of t_e. The "compression" reading uses the same one-parameter sign. This rests on the reviewer's reconstruction (B-exciton sector, assumed lattice constants), hence Medium confidence. Resolve by recomputing Fig. 4d with all gap-dependent parameters varied.

#### I-3: The energy shift and the tunnelling modulation (D-05, E-03)

Fig. 4b tracks the photobleaching peak of ΔR/R; the fit used is not described. The position of that peak is not the resonance energy: depending on the bleaching fraction, the slow pump-induced shift and the linewidth, it can move much more than the resonance, much less, or in the opposite direction (methods, Topic 3). Its sign, read as a resonance shift, is also opposite to what Fig. 4a and its caption imply in the same time windows. The plotted oscillation shows no decay from 4 to 12 ps although the fit gives τ = 8 ps, and its maxima come about 0.3 ps before those of the 1.96 eV trace. So 1.5 meV, 0.85 meV and 3.5 % are not established. Resolve by fitting a resonance model to the pumped reflectance at each delay.

![Fig. 4b of the paper: an oscillation of nearly constant amplitude](figures/fig4b.png)

*The amplitude does not decay between 4 and 12 ps. From Fig. 4b of Genco et al., arXiv:2612.41265v1; cropped.*

## 4. Minor and cosmetic points

- Twist angle 1.8° has no stated measurement or uncertainty against a 2° alignment tolerance; stacking type not given (A-01).
- Features at 1.81 and 1.84 eV rest on an unavailable derivative spectrum (A-04, A-05).
- The "almost perfect" match of calculated energies follows a three-parameter fit (A-06).
- The pump excites hybrid states with large interlayer weight, so injection is not purely into MoSe2 (B-01).
- "Hole transfer" to WS2 is not allowed by the paper's own band alignment; electron transfer is presumably meant (B-04).
- Fig. 2e legend appears swapped relative to the text and to Fig. 3 (B-07, B-08).
- "25 % of the maximum incoherent signal" is about 19 % on Fig. 3a (C-04).
- Fig. 3b caption: the dashed lines at 1.81 and 1.84 eV are not PB peaks; Fig. 2 puts hX_B,2 at 1.875 eV (D-04).
- The two lower resonances are not separately resolved in the oscillatory signal (D-03).
- Twist-independence of the frequency is taken from other systems (C-10); the accounts of [34] and [46] need qualification (F-01, F-03); [35] and the 50 cm^-1 value from [30] could not be checked (F-02, C-09).
- Eq. (1) is printed without the square on the first bracket term (noted under E-01).
- The axis of the Fig. 3a FT inset is labelled ω (THz) while f is plotted.
- No data or code availability statement.

## 6. References

[8] and [23] support the hybridisation framework (correction notice on [8] not opened). [34] does not agree with the frequency it is cited for. [46], read as abstract only, proposes a mechanism for its own oscillations. [30] and [35] were read as abstracts only. Other references were not checked.

## 7. Methods

Sound: encapsulated samples, broadband probe, raw traces shown, amplitude and phase resolved, a large-angle comparison. Gaps: twist angle and stacking; one device per angle and one fluence; processing and noise not described; energies taken from difference-spectrum peaks; model variation of one parameter; supplement and data not available.

## 8. What would settle the open questions

The first three would resolve the Major findings.

1. Low-frequency Raman on the 1.8° device, monolayer and hBN-only areas (I-1).
2. Fig. 4d with t_h, t_e and E_Y as functions of gap (I-2).
3. Resonance-model fit of R(1 + ΔR/R) at each delay (I-3).
4. Fluence and twist dependence on further devices.
5. Twist and stacking measurement; upper limit on the 12° oscillation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: long-lived oscillations at 0.61 THz | established |
| C-02: none at 12° | established |
| C-03: modulation up to ~25 % | established |
| C-07: identified as the LBM | not established |
| D-02: opposite energy shifts | established |
| E-02: calculations reproduce the shifts | established in part |
| E-04: LBM modulates hybridisation | established in part |
| E-05: initial compression | established in part |
| F-05: route to all-optical control | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Twist angles | 1 | Partially Supported | Minor | High |
| A-02 | 12° spectrum resembles monolayers | 1 | Supported | none | High |
| A-03 | No hybridisation at 12° | 1 | Supported | none | Medium |
| A-04 | Three features replace the B exciton | 1 | Cannot Evaluate | Minor | High |
| A-05 | Hybridisation assignment | 2 | Partially Supported | Minor | Medium |
| A-06 | Calculated energies match | 2 | Partially Supported | Minor | High |
| A-07 | Layer composition | 2 | Supported | none | Medium |
| A-08 | 12° calculation | 1 | Cannot Evaluate | Minor | High |
| B-01 | Selective injection into MoSe2 | 1 | Partially Supported | Minor | Medium |
| B-02 | Structured transient spectra | 1 | Supported | none | High |
| B-03 | Derivative line shapes at 12° | 1 | Supported | none | High |
| B-04 | Hole transfer to WS2 | 2 | Contradicted | Minor | High |
| B-05 | Pulse-limited MoSe2 rise | 1 | Supported | none | Medium |
| B-06 | Faster hybrid rise than WS2 | 1 | Supported | none | High |
| B-07 | hX_B,3 rises later than hX_B,2 | 2 | Contradicted | Minor | High |
| B-08 | Rise time and admixture | 2 | Unsupported | Minor | Medium |
| C-01 | Long-lived oscillation at 0.61 THz | 2 | Supported | none | High |
| C-02 | No oscillation at 12° | 1 | Supported | none | Medium |
| C-03 | Modulation up to about 25 % | 2 | Supported | none | Medium |
| C-04 | 25 % of the maximum incoherent signal | 2 | Contradicted | Minor | High |
| C-05 | Frequency and damping time | 2 | Supported | none | Medium |
| C-06 | Agreement with earlier LBM observations | 2 | Contradicted | Major | High |
| C-07 | Identification as the layer breathing mode | 2 | Cannot Evaluate | Major | Medium |
| C-08 | Raman confirmation | 2 | Cannot Evaluate | Major | High |
| C-09 | Intralayer modes at 50 cm^-1 or more | 1 | Cannot Evaluate | Minor | High |
| C-10 | Distinct from moiré phonons | 2 | Partially Supported | Minor | Medium |
| C-11 | Oscillation in the A-exciton region | 2 | Cannot Evaluate | Minor | High |
| C-12 | Cosine phase and displacive excitation | 2 | Supported | none | Medium |
| D-01 | Two phase steps | 2 | Supported | none | High |
| D-02 | Opposite energy shifts | 3 | Supported | none | Medium |
| D-03 | Shared node for the two lower resonances | 2 | Unsupported | Minor | High |
| D-04 | Dashed lines mark PB peaks | 2 | Contradicted | Minor | High |
| D-05 | Energy-shift amplitude 1.5 meV | 2 | Unsupported | Major | Medium |
| E-01 | Hybridisation parameters | 2 | Supported | none | Medium |
| E-02 | Calculations reproduce the opposite shifts | 2 | Partially Supported | Major | Medium |
| E-03 | Tunnelling modulation 0.85 meV | 2 | Unsupported | Major | Medium |
| E-04 | The LBM modulates exciton hybridisation | 3 | Partially Supported | Major | Medium |
| E-05 | Initial compression | 2 | Partially Supported | Major | Medium |
| F-01 | Account of Li et al. | 2 | Partially Supported | Minor | Medium |
| F-02 | Account of Kim et al. | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | Mechanism unresolved in Park et al. | 2 | Partially Supported | Minor | Medium |
| F-04 | Ultrafast control largely unexplored | 1 | Supported | none | Low |
| F-05 | Route towards all-optical control | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Alexeev 2019 | full_text | confirmed |
| C-002 | Ruiz-Tijerina 2019 | full_text | confirmed |
| C-003 | Jeong 2016 | abstract | confirmed |
| C-004 | Kim 2024 | abstract | confirmed |
| C-005 | Li 2023 | full_text | confirmed |
| C-006 | Park 2026 | abstract | confirmed |
| C-007 | Lui 2015 | full_text | confirmed |
| C-008 | Zhao 2013 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary information (Figs. S1–S3, S5, Raman) not available.
- [30], [35], [46] read as abstracts; [8], [23], Lui and Zhao read as arXiv versions.
- Most background references and checklist benchmarks were not opened.
- Plot values are read from rendered figures; no raw data.
- The model test is a reconstruction of the B-exciton sector with assumed lattice constants. The lineshape check is a single-Lorentzian illustration, not a fit to the data.
- The arXiv listing abstract was not compared word for word.
