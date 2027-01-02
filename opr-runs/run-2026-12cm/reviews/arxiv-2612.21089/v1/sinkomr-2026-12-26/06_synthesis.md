# Review of "Nanoscale quality-factor collapse and avoided-crossing phonon conversion at a van der Waals step"

| | |
|---|---|
| Paper | arXiv:2612.21089v1 |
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

The paper images gigahertz vibrations next to one 16-layer step on one freestanding MoS2 crystal. It shows that the breathing oscillation decays faster next to the step, that travelling waves near 43 GHz leave the step, and that the breathing frequency is red-shifted near it. The explanations built on these are much weaker than stated. The paper's own dispersion curves and simulation do not place a fast 43 GHz wave where one is measured on the thicker terrace; the simulation accounts for about a third of the measured extra decay rate with the plotted estimator; and the "order-of-magnitude softer" interlayer shear modulus comes from applying a static strip formula to a dynamic frequency profile, a step the paper's own simulation does not support.

**In plain language.** A tiny step on an ultrathin crystal does seem to disturb its vibrations: they die out faster nearby and send ripples sideways. The paper's account of why, and its estimate of how weakly the layers are bonded near the step, are not yet shown.

## 2. What the paper establishes

- Two terraces with distinct breathing frequencies are resolved in the primary scan (A-02, in part).
- Fitted breathing decay is faster next to the step than far from it, in several scans of that step (B-01, B-02, in part).
- Sloped wavefronts leave the step into both terraces, with peaks near 43 GHz (C-01, C-02, in part).
- The 59L peak is compatible within window resolution with the S1 branch near the crossing (C-04, in part).
- The calculated S0–S1 gap of 7.9 GHz is correct; an independent solve made for this review reproduces it (C-03).
- In a lossless 2D model a step radiates guided waves and a flat plate does not (E-01).
- Nonlinear contour contrast, in the forward model tested, does not create the long softening length (A-04).
- The time dependence of the halo is reported with appropriate caution (D-07).

Methods done well: phase-rectified demodulation checked against the contour gradient, a matched flat-plate control, welded-truth synthetic controls, wide bootstrap intervals reported as such, and a stated finite-window ceiling on Q.

## 3. Main problems

### 3.1 Critical

#### I-1: Conversion through the avoided crossing is not demonstrated (C-05, C-04)

Near the measured peak on 59L (0.0346 rad/nm, 43 GHz) the paper's constants put the S1 branch at 44.0–44.8 GHz (h = 37.06 nm, implied by the measured breathing frequency, to 36.3 nm nominal), within the 7.2 GHz window width, with a phase speed of about 8 km/s. That branch is slow: its group speed there is 1.6–1.8 km/s, and at 43 GHz exactly every symmetric mode travels below 1 km/s. A 43 GHz packet therefore cannot cover about 1000 nm in 150 ps, as the fronts in the 59L map seem to; those may be lower-frequency S0 waves, which would not be locked to the cavity. The paper's own simulated spectrum (fig. S6C) peaks near 33–35 and 50–55 GHz with little power at 43 GHz. No step of another height or thickness is measured, and direct launching at a free edge, reported earlier [C-002, C-017], is not excluded. The waves are real features of the data; their attribution to resonant conversion through the crossing is not shown. The curves were re-solved for this review by a Legendre Rayleigh–Ritz method (checked with a partial-wave solution) with C11 = 238, C13 = 23, C33 = 52, C44 = 19 GPa, ρ = 5060 kg/m³.

![Re-solved 59L dispersion with the measured peak and the simulated peak band](figures/dispersion_59L.png)

*The measured peak (black, bars are the window width) lies between the branches, within reach of S1, which is nearly flat there; the simulation puts its S0 power in the grey band. Curves computed for this review from the constants in Zhang et al., arXiv:2612.21089v1; points transcribed from its Fig. 3D, section S5 and fig. S6C.*

To resolve it: fit the measured (f, k) ridge and front speed, run the stepped simulation with C13 = 0, and test steps with other thicknesses.

#### I-2: The softer shear modulus is not determined by the data (D-03, D-05)

C44 is solved from a fitted frequency length assumed equal to a static Saint-Venant decay length. Nothing shows the breathing frequency follows that static field. In the paper's own simulation a step with uniform C33 gives a slight blue-shift and a length of 9.9 nm; a red-shift appears when a C33 reduction with a chosen length is put in by hand (section S2). The earlier study of this effect explained it with bond dilation and atomic displacements, without soft shear [C-001]. The slip stiffness follows from the same number (and computes to 1.1–1.5 GPa/nm, not 1.2–1.6). To resolve it: a simulation in which changing only C44 near the step reproduces the measured f(d⊥), or a direct shear measurement.

### 3.2 Major

#### I-3: The simulation does not closely reproduce the measured loss (E-02, E-03)

The paper compares percentage drops from very different baselines. Losses add as rates. At 43.25 GHz the measured added rate is 7.59 ns⁻¹; the plotted model values give 2.1–2.5 ns⁻¹ (damped-cosine values: about 2.0–5.3). Added to the measured interior rate, the model predicts a drop of 52–56 % (51–73 %), not 80 %. Intrinsic damping therefore widens the gap; it does not explain the model's larger percentage. The model also has almost no loss at 300 nm, where the data do. Radiation is a plausible contributor, not shown to be the whole cause. To resolve it: pass simulated frames through the experimental pipeline with intrinsic damping included.

#### I-4: The size of the Q drop is specific to one scan and estimator (B-01)

A near-step reduction is seen. Its size ranges from about 30 % to 90 % across the paper's scans and estimators, interior Q is weakly constrained (lifetimes longer than the fit window; 146.6 or 309.8 on 43L by two baselines), and all scans are of one step. To resolve it: one pipeline over all scans and a second step or step-free control.

#### I-5: The terrace-width design rule is not established (F-04)

The "~250 to 300 nm" width is three frequency-shift lengths, but Q follows the damping profile, whose free-fit length on the primary 59L scan is 173 nm (section S1), three of which are about 520 nm. The scans disagree on where Q passes 100 (Fig. 2D): near 140 nm in the 19° 59L scan, nowhere in the primary 59L bins. No terrace of another width was measured. To resolve it: Q on terraces of several widths.

#### I-6: The halo length and its ratio to the welded value are loosely constrained (D-01, D-02)

A red-shift is visible, but the 95 % intervals are 36–180 and 45–208 nm, processing variants run from 30 to 96 nm, and the 43L value rests on dropping d⊥ < 125 nm (all strips: 248 nm). The same pipeline returns 19 and 26 nm for welded-truth data, so like-for-like ratios are about 4.1 and 3.5, with wide ranges. To resolve it: the same fit on every scan with one exclusion rule.

#### I-7: The 6.7 km/s speed is calculated, not measured (C-01)

Step-launched waves are imaged. The 6.71 km/s line is a theory overlay; the data-derived numbers are phase speeds of 7.6–8.0 km/s and a crest fit of 7.38 ± 0.42 km/s. To resolve it: fitted front speeds with uncertainties on unfiltered data.

## 4. Minor and cosmetic points

- A-01: suppression of breathing contrast at [0001] is assumed.
- A-02: frequencies differ between 29° and 19° by 2.55 and 1.43 GHz, far more than the quoted ± 0.03–0.10 GHz and more than the near-step shift.
- A-03: randomized scans are shown to match asymptotes, not the halo.
- B-02, B-03: scans agree in sign only; step-localized alternatives are not excluded.
- B-04: "within ~100 to 200 nm" holds as a decay length and in some scans; on the primary 59L profile the excess loss reaches about 400 nm.
- C-02: the 43L spectrum is not a sharp single peak.
- D-04: the profiles are not shown to be smooth or symmetric.
- D-06: the slip mechanism is speculation.
- F-01: ref. 19 is a simulation, cited as an all-optical benchmark.
- F-02 (cosmetic): ref. 50 is a simulation, cited as vibrational EELS.
- F-03: step-launched waves were reported earlier, including in refs. 22 and 43.
- F-05: no numerical comparison backs the reconciliation with optical data.
- F-06: generalization to other materials is extrapolation from one step.
- Drift correction: the smoothed shifts applied to the frames still oscillate at 30–45 GHz (fig. S1B); results without this are not shown.
- Table 1 gives 8.0 km/s for 43L where the text gives 7.6–7.8; the compliant simulation uses C44 = 1.75 GPa while Fig. 5B's caption gives 0.7–0.9 GPa.

## 6. References

Refs. 20, 43 and 51 support their use. Refs. 17, 22 and 31/34 support it in part. Ref. 19 and ref. 50 do not support it (both are simulations). Refs. 7 and 16 could not be judged from what was reached. Elastic constants (ref. 10) were not checked against the source.

## 7. Methods

The imaging, demodulation and control design are a reasonable basis (Topics 1, 3). The gaps are the unshown effect of drift registration (Topic 2), between-scan spread left out of quoted values (Topic 3), a static formula applied to a dynamic profile (Topic 4), a simulation not compared in the measured quantity (Topic 5), and a single step with data not yet public (Topic 6).

## 8. What would settle the open questions

1. (Critical) Measured (f, k) ridge and front speeds against the branches, with a stepped simulation at C13 = 0.
2. (Critical) A forward simulation in which only near-step C44 changes, compared with f(d⊥).
3. Simulated frames through the experimental Q pipeline with intrinsic damping.
4. All scans through one pipeline, with between-scan uncertainties and no 30–45 GHz drift correction.
5. Steps of several heights and a step-free control region; public data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Q falls by nearly 80 % near the step | established in part |
| C-01: 6.7 km/s step-launched waves, frequency-locked | established in part |
| C-05: resonant conversion across the avoided crossing | not established |
| E-02: model closely reproduces the Q collapse | established in part |
| E-03: radiation drives the collapse | established in part |
| D-02: softening five to six times beyond welded limits | established in part |
| D-03: order-of-magnitude softer shear compliance | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tilted versus zone-axis contrast | 2 | Partially Supported | Minor | Medium |
| A-02 | Two terrace frequencies | 1 | Partially Supported | Minor | High |
| A-03 | Randomized scans and drift | 2 | Partially Supported | Minor | High |
| A-04 | Diffraction nonlinearity control | 2 | Supported | none | Medium |
| B-01 | Q falls by nearly 80 % | 2 | Partially Supported | Major | High |
| B-02 | Reproduced in every geometry | 2 | Partially Supported | Minor | High |
| B-03 | Ordinary causes ruled out | 2 | Partially Supported | Minor | Medium |
| B-04 | Loss confined to 100–200 nm | 2 | Partially Supported | Minor | Medium |
| C-01 | Waves launched from the step | 2 | Partially Supported | Major | Medium |
| C-02 | 43 GHz peak on both terraces | 2 | Partially Supported | Minor | Medium |
| C-03 | Dispersion solution and avoided crossing | 1 | Supported | none | High |
| C-04 | Observed packet explained by the crossing | 3 | Partially Supported | Major | Medium |
| C-05 | Resonant conversion demonstrated | 3 | Unsupported | Critical | Medium |
| D-01 | Red-shift and decay lengths | 2 | Partially Supported | Major | High |
| D-02 | Fivefold to sixfold beyond welded | 3 | Partially Supported | Major | High |
| D-03 | Softer interlayer shear compliance | 3 | Unsupported | Critical | Medium |
| D-04 | Symmetric halos | 2 | Partially Supported | Minor | High |
| D-05 | Interfacial slip stiffness | 2 | Unsupported | Major | High |
| D-06 | Riser activates slip | 3 | Unsupported | Minor | Medium |
| D-07 | Time dependence of the halo | 1 | Supported | none | Medium |
| E-01 | Step radiates, flat plate does not | 1 | Supported | none | High |
| E-02 | Model reproduces the Q collapse | 2 | Partially Supported | Major | High |
| E-03 | Radiation, not friction, drives the loss | 3 | Partially Supported | Major | Medium |
| F-01 | Optical benchmarks for Q | 1 | Partially Supported | Minor | Medium |
| F-02 | Vibrational EELS citation | 1 | Contradicted | Cosmetic | Medium |
| F-03 | Question was open | 2 | Partially Supported | Minor | Medium |
| F-04 | Radiative loss channel for design | 2 | Unsupported | Major | Medium |
| F-05 | Reconciles optical lifetimes | 2 | Unsupported | Minor | Medium |
| F-06 | Generalization to other materials | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Zhang, D. J. Flannigan, Imaging nanometer phonon softening at crystal surface steps wit… | abstract | confirmed |
| C-002 | Y. Zhang, D. J. Flannigan, Observation of anisotropic strain-wave dynamics and few-layer d… | abstract | confirmed |
| C-003 | D. R. Cremons, D. A. Plemmons, D. J. Flannigan, Femtosecond electron imaging of defect-mod… | full_text | confirmed |
| C-004 | M. Aversa et al., Guided acoustic waves in MoS2 thin flakes. ACS Appl. Opt. Mater. 4, 2235… | full_text | confirmed |
| C-005 | M. Aversa et al., Coherent acoustic phonons in supported and suspended MoS2 nanocavities.… | abstract | confirmed |
| C-006 | J. A. Avendano Bolivar, K. Brenner, Computing the energy dissipation of suspended and supp… | abstract | confirmed |
| C-007 | C. O. Horgan, J. G. Simmonds, Asymptotic analysis of an end-loaded, transversely isotropic… | metadata | unverified |
| C-008 | Z. Chu et al., Visualizing nanoscopic acoustic mode competition in a van der Waals ferroel… | full_text | confirmed |
| C-009 | P. Giese, M. S. Nissen, S. Helveg, J. Schiotz, Visualizing phonon edge states on molybdenu… | abstract | confirmed |
| C-010 | J. P. Oviedo et al., In situ TEM characterization of shear-stress-induced interlayer slidi… | abstract | confirmed |
| C-011 | M. K. Zalalutdinov et al., Acoustic cavities in 2D heterostructures. Nat. Commun. 12, 3267… | abstract | confirmed |
| C-012 | J. L. Feldman, Elastic constants of 2H-MoS2 and 2H-NbSe2 extracted from measured dispersio… | metadata | unverified |
| C-013 | G. Levita, A. Cavaleiro, E. Molinari, T. Polcar, M. C. Righi, Sliding properties of MoS2 l… | abstract | confirmed |
| C-014 | I. Choi, C. O. Horgan, Saint-Venant's principle and end effects in anisotropic elasticity.… | abstract | confirmed |
| C-015 | A. Virlouvet, A. Khater, H. Aouchiche, O. Rafil, K. Maschke, Scattering of vibrational wav… | abstract | confirmed |
| C-016 | J. A. Avendano Bolivar, K. Brenner, Computing coherent phonon lifetimes in layered acousti… | abstract | confirmed |
| C-017 | A. Feist, N. Rubiano da Silva, W. Liang, C. Ropers, S. Schafer, Nanoscale diffractive prob… | abstract | confirmed |
| C-018 | D. X. Du, D. J. Flannigan, Imaging phonon dynamics with ultrafast electron microscopy: Kin… | abstract | confirmed |
| C-019 | J. Virieux, P-SV wave propagation in heterogeneous media; velocity-stress finite-differenc… | abstract | confirmed |
| C-020 | H. R. Kunsch, The jackknife and the bootstrap for general stationary observations. Ann. St… | abstract | confirmed |
| C-021 | Publisher correction to Sood et al., An electrochemical thermal transistor (ref. 3), Nat.… | metadata | unverified |
| C-022 | Han et al., Author Correction: Ultrasoft slip-mediated bending in few-layer graphene. Nat.… | metadata | unverified |
| C-023 | Data record for ref. 20, University of Minnesota data repository | none | unverified |

## Appendix C: Limits of this review

- One specimen's data; movies S1, S2 and the analysis scripts (Data S1) were not available, and no raw data were reanalysed.
- Values read from plots carry the stated reading uncertainties.
- Sources whose full text was paywalled or not reached were read as abstracts only (refs. 7, 16, 18, 19, 20, 22, 24, 31, 34, 39, 50); refs. 10 and 36 not at all, and the two publisher corrections noted in the reference triage were not read. Ref. 17 was read as its arXiv preprint. Refs. 43 and 51 were read in part through a fetch tool.
- The data record for ref. 20 could not be opened, so whether the scans are shared is unknown.
- The dispersion re-solve assumes the paper's constants and a flat, free plate; frequencies near 43 GHz shift by about 2 % with the assumed thickness. The rate comparison in I-3 assumes additive losses and reads model values from section S5.
