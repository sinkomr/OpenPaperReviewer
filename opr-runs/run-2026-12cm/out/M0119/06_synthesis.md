# Review of "Twisted Bilayer Graphene Hot-Electron Dynamics Near the Magic Angle"

| | |
|---|---|
| Paper | arXiv:2612.30127v1 (with ancillary Supporting Information) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports mid-infrared transient-absorption microscopy of low-angle twisted bilayer graphene (TBG) and reads the results as a ~200 fs relaxation bottleneck in gapped moiré bands, set by interzone scattering, with strong gate tunability. The measurements show a resonant response near 0.3-0.4 eV in the twisted regions, several times stronger than in neighbouring monolayer (MLG), with a fitted fast decay near 0.19 ps and a twofold gate modulation in one 1.5° region. The mechanism is not established: similar fast times appear off resonance and are close to the instrument width (0.16-0.18 ps), and no measurement isolates interzone scattering. Several statements also disagree with the paper's own figures and table, including the 1.6 K gate factor (2.1×, not 3×), the on/off comparison with bilayer and the monolayer kinetics.

**In plain language.** Two graphene sheets twisted by about 1.5° absorb and respond to infrared light much more strongly than one sheet, and a voltage can change the strength. The paper shows this. It does not yet show why the excited electrons relax the way they do, and some quoted numbers need correction.

## 2. What the paper establishes

- Twisted regions of tens of µm show a spatially localized resonant TA response; the maps with monolayer in the same field of view are a sound internal reference (B-02, B-04, B-05, C-11).
- One 1.6° region responds 3.8× more than monolayer at 0.30 eV (part of B-01), and 3.5× more at 0.33 eV than at 0.55 eV (B-04). A sign change appears at 0.41 eV (B-05).
- At 298 K one 1.5° region's signal doubles between neutrality and about four electrons per moiré cell, against 1.28× for bilayer and 1.05× for monolayer (D-02, D-04), with unchanged normalized kinetics (D-05).
- Resonance energy varies with angle and the response can be gated, which supports the statement of potential for tunable photonics (E-03).
- The SI gives a fit table, a rate-law derivation and a Kubo spectrum, which made checking possible.

## 3. Main problems

### 3.1 Critical

#### I-1: Interzone scattering is not tested (C-02)

The support is a schematic (Fig. 3c), the small size of the mini zone and a citation. No measurement separates interzone scattering from electron-electron redistribution, optical-phonon emission (which the Fig. 4b inset itself draws) or intraband cooling. The cited study [C-002] concerns picosecond cooling near the magic angle, not a 0.2 ps step at 1.5-1.6°. Resolution: lattice-temperature, fluence and angle dependence of the fast time, compared with calculated rates.

### 3.2 Major

#### I-2: No resonance-specific bottleneck is shown (C-01, C-07)

Table S1 gives TBG fast times of 0.19 ps at 0.31-0.33 eV, but 0.17 ps at 0.55 eV and 0.13 ps at 0.41 eV; MLG has 0.12 ps at 0.55 eV. The instrument width is 0.16-0.18 ps. Near resonance TBG relaxes earlier than MLG, which has slower fast parts (0.48-0.56 ps) and needs a rise term. A fast component is shown; that resonance delays relaxation is not. Resolution: shorter pulses or a measured response function, a detuning and fluence series with uncertainties.

#### I-3: Monolayer decay is not monoexponential in Table S1 (C-04)

MLG is called monoexponential at these probes, but the table gives two comparable components at 0.31 eV (45% at 0.48 ps) and 0.33 eV (41% at 0.56 ps). Fig. 4d shows only mild early curvature for MLG, much less than for TBG, so a contrast remains, but weaker than the one the conclusions use to infer different mechanisms. Resolution: reconcile text, table and fits.

#### I-4: The acoustic-phonon step lacks support (C-09)

The estimate ħvq with v = 2.1×10⁴ m/s (assumed) and q = 2π/8.9 nm is about 10 meV, against a gap of 80-90 meV. High-order umklapp, as discussed for cooling in [C-002], could supply momentum, but no rate is calculated.

#### I-5: The gap value is model-dependent and inconsistent (A-09)

The flat-to-remote gap reads about 35-40 meV in the Fig. 2a inset and about 80-90 meV in Figs. 3d, 4b and 5c. Model parameters are not given. Li et al. measured 50 (46) meV at 1.46° and calculate 39 meV [C-001, preprint]. A gap of some tens of meV is plausible; the 60-90 meV value and its role as a bottleneck are not established.

#### I-6: Assignment and crossover rest on the model (A-02, E-04)

The measured low-angle energies also follow the extrapolated M-point law: with the SI constants, E = 4.75 tanh(0.0413 θ) eV gives 0.29, 0.31, 0.39 and 0.41 eV at 1.5, 1.6, 2.0 and 2.1°. A moiré-band assignment is consistent with continuum models and prior work [C-001], but these data do not discriminate, and no point locates a threshold at 2.5°. The kinetic comparison is 1.6° at 0.30 eV against 7.5° at 1.4 eV, with similar lifetimes (0.19 and 0.26 ps; 1.9 and 1.94 ps); the difference lies in how each compares with its monolayer.

#### I-7: The angle match is not independent (A-05)

The simulated curve was adjusted to the geometric angles (p. 2; SI S3), so their agreement cannot confirm it. The SI polynomial also returns 1.67° for a 0.30 eV peak labelled 1.5°. Resolution: test on regions not used in the adjustment.

#### I-8: Enhancement is not uniform 4-5× (B-01)

The quantified 1.6° trace gives 3.8×; the 1.5° maps vary across the region and with gate voltage; 7.5° TBG shows 4.5× too, so the factor is not specific to moiré bands. Resolution: ratios over several regions with probe, delay and gate stated.

#### I-9: Gate factors are misread (D-01, D-03)

In Fig. 5d the 2.0° signal goes from 2.85 to 6.0 ×10⁻³, a ratio of 2.1 (1.18 from zero field). The "~3X" arrow equals the difference in units of 10⁻³, and the monolayer arrow "~1.5X" equals its difference of 1.45, while its ratio is about 6. The abstract's "2–3" rests on 2.0 at 298 K (supported) and this 3. At 1.6 K the control changes by a larger factor than the sample.

![Fig. 5d: TBG and monolayer signal against applied field at 1.6 K](figures/fig5d_gate_1p6K.png)

*Compare the dashed baselines and arrow ends with the y axis. From Fig. 5d of Thorp et al., arXiv:2612.30127v1; CC BY 4.0; cropped and resized.*

#### I-10: The 10× on/off comparison does not follow (D-07)

Fig. 5b gives 2.0 for TBG and 1.28 for bilayer: a ratio of on/off values of 1.6, or of changes of 3.6.

## 4. Minor and cosmetic points

- A-01: the moiré period at 7.5° is 1.88 nm, not 0.9 nm.
- A-03, A-04: two different descriptions of the curve adjustment; angle labels (1.5/1.6°) and the 2.0° resonance (0.41, 0.44, 0.46 eV) change between places.
- A-06: figures show absorption 1.51 and TA 1.43 eV at 7.5°, not 1.47 and 1.49 eV.
- A-07: the 1.5° main peak is not bracketed by data; Fig. 5b calls 0.30 eV Γ2res.
- A-08: Li et al. used infrared transmission, not photocurrent, and report no peak near 370 meV [C-001].
- B-03: Fig. 4b slices are on a scale about ten times below Fig. 4c.
- B-06, B-07: the excited-state-absorption origin and the 1-1.2° region are not tested.
- C-06: Table S1 gives TBG slow times of 1.82, 1.89 and 1.81 ps, not a 1.5 to 1.9 ps rise matching MLG. Both are still of order 2 ps, so the supercollision assignment can stand on that, without the shared trend.
- C-05: the table has one TBG component at 0.41 eV. At 0.55 eV its TBG times are longer than MLG's, while Fig. 4d shows TBG falling faster; table and figure need reconciling.
- C-03, C-08, C-10, D-06: fit precision and resolution; half-photon-energy argument.
- E-01: Cao et al. place the insulating and superconducting phases by band filling, not in momentum space [C-004].
- "Supporting Information Fig. S5" does not exist (content is in Fig. S3); Movies M1-M3 are not in the ancillary files.

## 6. References

Li et al. (ref 16) supports the lowest peak only in part; Mehew et al. (ref 17) supports umklapp cooling near the magic angle, not the 0.2 ps step; Cao et al. (ref 4) does not support the momentum-space placement; Graham et al. (ref 46) supports supercollisions in monolayer. Havener et al. (ref 21): the preprint does not contain the A tanh(Bθ) law; the published version was not opened, so this is not judged an error. All five were read as arXiv preprints.

## 7. Methods

Sound: in-field monolayer reference, bilayer and monolayer gate controls, a published fit table, fill factor consistent with the capacitor estimate. Gaps: no pump fluence; fast times at the instrument width; angles tied to an adjusted model; unstated band parameters; no sample counts; probe range in Methods narrower than the data shown; field axis at 1.6 K not reconciled with SI voltages.

## 8. What would settle the open questions

1. Time resolution well below 0.1 ps with a measured response, and fast time against detuning and fluence (smallest set for I-1, together with item 2).
2. Lattice-temperature and angle dependence compared with calculated interzone, intrazone and optical-phonon rates.
3. Diffraction or transport angles for the measured regions, spanning 1-4°.
4. Band parameters, code and one gap value compared with transport.
5. Raw gate sweeps, field conversion and corrected ratios; corrected Table S1 or text.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: In this regime, the lowest-energy photonic resonance shifts from the M-point saddle point... | established in part |
| A-09: For 1.5° to 1.6° TBG, the moiré bands have a ∼60-90 meV gap that forms a hot-carrier relax... | established in part |
| B-01: showing a uniform ∼4-5-fold enhancement in TA response over the surrounding monolayer grap... | established in part |
| C-01: Resonantly probing hot carriers excited in the moiré band reveals a ∼200 fs relaxation bot... | established in part |
| C-02: with thermalization dominated by interzone scattering.... | not established |
| D-01: Electrostatic gating further enhances the TA response by a factor of 2–3 as the moiré fill... | established in part |
| E-03: This strong hot-electron modulation in small-angle TBG response highlights its potential a... | established |
| E-04: Hot-electron cooling in twisted bilayer graphene (TBG) undergoes a pronounced crossover as... | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Moiré period range | 1 | Contradicted | Minor | High |
| A-02 | Shift of the lowest resonance from M to Γ | 2 | Partially Supported | Major | Medium |
| A-03 | Angles from an adjusted theory curve | 2 | Partially Supported | Minor | High |
| A-04 | Geometric and spectral angles agree | 2 | Partially Supported | Minor | Medium |
| A-05 | Simulated angles match geometric angles | 2 | Unsupported | Major | High |
| A-06 | 7.5° absorption and TA energies | 1 | Contradicted | Minor | Medium |
| A-07 | Second resonance 80 meV higher | 2 | Partially Supported | Minor | Medium |
| A-08 | Agreement with Li et al. | 2 | Contradicted | Minor | Medium |
| A-09 | A 60-90 meV gap forms the bottleneck | 3 | Partially Supported | Major | Medium |
| B-01 | Uniform 4-5× enhancement | 2 | Partially Supported | Major | High |
| B-02 | 5× at 2.5° | 1 | Supported | none | Medium |
| B-03 | Uniform spectral peak at 0.32 eV | 1 | Partially Supported | Minor | Medium |
| B-04 | 3.6× resonant over off-resonant | 1 | Supported | none | High |
| B-05 | Negative signal at 0.41 eV | 1 | Supported | none | High |
| B-06 | ESA from a band near K | 2 | Unsupported | Minor | Medium |
| B-07 | Near-magic-angle region from kinetics | 2 | Unsupported | Minor | High |
| C-01 | A 200 fs relaxation bottleneck | 2 | Partially Supported | Major | Medium |
| C-02 | Interzone scattering dominates thermalization | 3 | Unsupported | Critical | High |
| C-03 | Fast time of 0.19 ps | 1 | Partially Supported | Minor | Medium |
| C-04 | Monolayer decay is monoexponential | 1 | Contradicted | Major | Medium |
| C-05 | TBG biexponential and faster at all energies | 1 | Contradicted | Minor | Medium |
| C-06 | Slow time tracks monolayer with probe energy | 2 | Contradicted | Minor | High |
| C-07 | Distinct resonant lifetime at 86% | 2 | Partially Supported | Major | Medium |
| C-08 | Optical phonons cannot cool below 0.4 eV | 2 | Partially Supported | Minor | Medium |
| C-09 | Interzone acoustic phonons relax the carriers | 3 | Unsupported | Major | Medium |
| C-10 | Fourfold faster than at 1.5° | 2 | Unsupported | Minor | High |
| C-11 | 7.5° enhancement | 1 | Supported | none | High |
| D-01 | Gate enhancement of 2-3× | 2 | Partially Supported | Major | High |
| D-02 | Gate response of TBG, BLG, MLG | 1 | Supported | none | High |
| D-03 | Threefold rise at 1.6 K | 2 | Contradicted | Major | High |
| D-04 | Fill factor 4 near 21-22 V | 1 | Supported | none | High |
| D-05 | Kinetics independent of gate | 1 | Supported | none | Medium |
| D-06 | Decay times rise with field | 1 | Partially Supported | Minor | Medium |
| D-07 | Ten times larger on/off than bilayer | 2 | Contradicted | Major | High |
| E-01 | Superconducting and insulating phases placed in k-space | 1 | Unsupported | Minor | Medium |
| E-02 | Novelty of resonant kinetics | 2 | Supported | none | Low |
| E-03 | Potential as tunable photonic material | 2 | Supported | none | Medium |
| E-04 | Pronounced crossover in cooling below 2.5° | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al. 2024 (arXiv:2404.05716v1) | full_text | confirmed |
| C-002 | Mehew et al. 2024 (arXiv:2301.13742v1) | full_text | confirmed |
| C-003 | Havener et al. 2014 (arXiv:1309.2011v2) | full_text | confirmed |
| C-004 | Cao et al. 2018 (arXiv:1803.02342v2) | full_text | confirmed |
| C-005 | Graham et al. 2013 (arXiv:1310.6428v1) | full_text | confirmed |
| C-006 | Zhou et al. 2021 (arXiv:2106.07640) | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of the six sources were not opened; preprints were read (abstract only for Zhou et al.). The Li et al. repository copy at UNIGE was refused by the network settings.
- Havener et al.'s published fit form could not be checked. Sun et al. and other method references were checked as records at most. References without a DOI in the lookup were not checked.
- Movies M1-M3 were not available. No raw data or code.
- Values read from figures carry reading uncertainty; map colour scales give only coarse ratios.
- The novelty search behind E-02 was limited.
- The acoustic velocity and SiO2 permittivity used in estimates are assumed textbook values, not checked against a source in this run.
