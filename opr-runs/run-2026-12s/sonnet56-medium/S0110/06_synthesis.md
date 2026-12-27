# Review of "Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.39523v1 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2610.39523v1) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-direction asymmetry ("diode-like" transport) in a 128 nm Mo film and a 100 nm NbN film measured in a closed-cycle refrigerator (CCR), largely removed in a 14 T cryostat, and attributes this to Joule heating and thermalization. The data show large switching/retrapping hysteresis in the CCR, but no polarity asymmetry: the up and down sweeps are point reflections of each other, so |Ic+| = |Ic−| within the reading precision. The reported diode parameter η (0.71, 0.84) is formed from one switching and one retrapping current, and so measures hysteresis width. The comparison between cryostats also changes more than the cooling: the Mo normal-state resistance differs about 2.7 times, and the NbN traces differ in temperature, current range and sweep content. Self-heating remains a plausible origin of the CCR hysteresis.

**In plain language.** A superconducting diode lets more current flow without resistance one way than the other. These films do not do that: in the published graphs the limit is the same in both directions. What differs is the current at which resistance appears on the way up and disappears on the way down, which is a familiar heating effect.

## 2. What the paper establishes

- The Mo film superconducts near 5.8 K (A-01), well above the bulk value, and contains oxide phases (A-03); it is about 128 nm thick (A-06). Weak links are offered only as a possibility (A-07).
- In the CCR it shows large, reproducible-looking hysteresis (B-01), and the switching current falls with field (B-04). Sweeping in both directions was good practice.
- I²R is independent of polarity (D-01), and self-heating is a reasonable origin for the hysteresis (D-02) [C-002].
- The percentage arithmetic is correct (C-05), and the plotted model runs equilibrate faster with convection (E-03).
- The recommendation to separate thermal hysteresis from real nonreciprocity is sound (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: No current-direction asymmetry is present; η measures hysteresis (B-02, C-04, C-06, D-07, B-03, D-04, D-06)

Zero-voltage ranges read from the panels (about ±0.5 mA):

| Panel | Upward sweep (mA) | Downward sweep (mA) | Switching magnitudes |
|---|---|---|---|
| Fig. 4a, Mo, CCR | −2.2 to +12.2 | +2.3 to −12.2 | 12.2, 12.2 |
| Fig. 4b, Mo, 14 T | −3 to +4 | +3 to −4 | 4, 4 |
| Fig. 4c, NbN, CCR | −1.2 to +11.5 | +1.2 to −12.1 | 11.5, 12.1 (below one step) |

Fig. 1c shows the same symmetry at each field (B-03). The paper defines IC+ as the superconducting-to-normal current and IC− as the normal-to-superconducting current of one upward sweep (§3.2.4). This gives (12 − 2)/(12 + 2) = 0.71 and (11.5 − 1)/(11.5 + 1) = 0.84, reproducing the quoted values. A diode efficiency compares the critical currents of the two directions [C-001]; on that definition these figures give about zero. The two sides of a single sweep differ through sweep history (D-04), so the "diode-like" appearance is hysteresis (D-06), and the statement that pronounced asymmetry can emerge from heating is not borne out (D-07).

*Possible reply:* "diode-like" refers to the two sides of one sweep, and §3.2.4 says the result is not "direct evidence that the intrinsic critical current differs between the two current polarities". But §3.1 and §3.2.4 also state that the switching currents differ between the two directions. The one-sweep difference reverses when the sweep is reversed, as the paper's own second trace shows, and is present in any hysteretic junction. *Resolution:* report |Ic+| and |Ic−| from transitions out of the zero-voltage state, with repeats.

#### I-2: The cryostat comparison does not isolate cooling (C-07, D-03, C-01, C-02, C-03)

Mo: the slope at 20 mA is about 7.3 Ω in Fig. 4a and 2.7 Ω in Fig. 4b (R(T) gives 7.5 Ω), and switching drops from 12 to 4 mA at the same quoted 4.5 K (C-02). A film in the zero-voltage state dissipates essentially nothing, so better cooling should not lower its switching current. NbN: 10 K, ±20 mA, two sweeps against 12 K, ±4 mA, one smooth sweep (C-03); η = 0 cannot be obtained from a single trace without a loop (C-07). The narrower hysteresis in Fig. 4b is real (C-01), but its cause is not identified (D-03). A rough estimate, assuming a uniform hot state, shows that the change of retrapping current from about 2 to 3 mA is of the size expected from the resistance change alone (I_r ∝ R^-1/2 gives 3.3 mA). *Resolution:* one mounted device with unchanged R_N, identical sweeps, thermal coupling varied.

### 3.2 Major

#### I-3: Better thermal coupling and the simulation are not evidence about 4 K (E-02, E-04)

No temperature, power or time-constant measurement supports the stated better coupling (E-02). The Energy2D model uses room-temperature constants, no Joule source and unspecified fluid properties, and contains no transport quantity, so it cannot link to the data (E-04). With the paper's constants, the minute scale of Fig. 6 can be set by the copper holder warming through the tape (about 380 s), not by the film and substrate. *Resolution:* measured thermal response and a model at 4 K with P = IV.

## 4. Minor and cosmetic points

- A-02: the Tc enhancement is real; disorder and strain as causes are not tested. Mo oxynitride films reach about 6.8 K [C-003], so composition including N should be checked.
- A-04: the text assigns the prominent XRD peaks to Mo; Fig. 3a assigns them to MoO2. State the X-ray wavelength.
- A-05: one weak Raman hump is limited evidence for MoO3 (modes at 817 and 992 cm⁻¹ [C-005]); ref. [31] concerns MoO2 by its title.
- C-08: the NbN film is not characterized.
- D-05: the return current is not "always" lower (no loop in the absence of hysteresis).
- E-01: the 1–1.5 W capacity for the RDK-101D is unsourced; search summaries (not opened, unverified) suggest 0.1–0.2 W and a different maker [C-007].
- F-02: the Hu et al. 2007 proposal is reference [27], not [15].
- F-03: ref. [16] is listed as 2010 and could not be read.
- The stated 1 mA step does not match the 2 mA transition widths in Figs. 1b and 4a; Fig. 1c extends to ±25 mA. Fig. 2b repeats one trace of Fig. 1b.
- "Jsw" is used for both the intrinsic and observed densities (§3.2.4); JC is written where current is plotted.

## 6. References

[27] supports the description attributed to [15]. [31], [32], [33] and [16] could not be read; their records match. The diode-efficiency definition used here comes from a preprint review [C-001], and the thermal origin of hysteresis from [C-002].

## 7. Methods

Sound: both sweep directions were measured; thickness by cross-section; several structural probes. Gaps: the diode quantity (Topic 1); no sweep rate or uncertainties (Topic 2); non-matched cryostat comparisons (Topic 3); no direct heating test and an unsuitable model (Topic 4); no composition or NbN characterization (Topic 5); no data statement or repeats (Topic 6).

## 8. What would settle the open questions

The first two resolve the Critical findings.

1. Tabulate |Ic+| and |Ic−|, each from the zero-voltage state, with repeats at a finer step.
2. Repeat both sweeps on one device with R(T) confirmed unchanged, identical temperature, range and rate.
3. Retrapping current against bath temperature, sweep rate and pulse width.
4. Sample-stage thermometry and a 4 K thermal model.
5. Composition and phase analysis of both films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Tc ≈ 5.8 K | established |
| B-01: hysteresis in the CCR | established |
| B-02: current-direction asymmetry in the CCR | contradicted |
| C-01: more symmetric response in 14 T system | established in part |
| C-04: Mo η falls 0.71 to 0.16 | contradicted |
| C-06: NbN nonreciprocal in the CCR | contradicted |
| C-07: NbN diode-like response vanishes | not established |
| D-03: environment dependence is electrothermal | not established |
| D-04: asymmetry from relaxation and sweep history | established in part |
| D-06: response strongly electrothermal | established in part |
| D-07: pronounced asymmetry emerges from heating | contradicted |
| F-01: separate thermal hysteresis from nonreciprocity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc of the Mo film | 1 | Supported | none | High |
| A-02 | Cause of the Tc enhancement | 2 | Partially Supported | Minor | Medium |
| A-03 | Mo and oxide phases coexist | 1 | Supported | none | Medium |
| A-04 | Which phase gives the prominent peaks | 1 | Contradicted | Minor | High |
| A-05 | Raman hump as MoO3 | 1 | Partially Supported | Minor | Medium |
| A-06 | Film thickness | 1 | Supported | none | Medium |
| A-07 | Possible weak links | 2 | Supported | none | Medium |
| B-01 | Hysteresis in the CCR | 1 | Supported | none | High |
| B-02 | Current-direction asymmetry in the CCR | 2 | Contradicted | Critical | High |
| B-03 | Asymmetry persists in field | 2 | Contradicted | Major | High |
| B-04 | Switching current falls with field | 1 | Supported | none | High |
| C-01 | More symmetric response in the 14 T system | 2 | Partially Supported | Major | High |
| C-02 | Same electrical configuration for Mo | 1 | Unsupported | Major | Medium |
| C-03 | Identical electrical conditions for NbN | 1 | Contradicted | Major | High |
| C-04 | Mo diode parameter 0.71 and 0.16 | 2 | Contradicted | Critical | High |
| C-05 | Percentage reduction | 1 | Supported | none | High |
| C-06 | NbN nonreciprocity in the CCR | 2 | Contradicted | Critical | High |
| C-07 | NbN response vanishes in the 14 T system | 2 | Unsupported | Critical | High |
| C-08 | NbN as weak-link-free control | 2 | Unsupported | Minor | Medium |
| D-01 | Joule power is even in current | 1 | Supported | none | High |
| D-02 | Self-heating as origin of hysteresis | 1 | Supported | none | Medium |
| D-03 | Environment dependence is electrothermal | 2 | Unsupported | Critical | Medium |
| D-04 | Asymmetry from relaxation and sweep history | 2 | Partially Supported | Major | High |
| D-05 | Return always at lower current | 1 | Partially Supported | Cosmetic | Medium |
| D-06 | Diode-like response strongly electrothermal | 2 | Partially Supported | Major | Medium |
| D-07 | Pronounced asymmetry can emerge from heating | 2 | Contradicted | Critical | High |
| E-01 | CCR cooling capacity | 1 | Unsupported | Minor | Low |
| E-02 | Better thermal coupling in the 14 T system | 2 | Unsupported | Major | Medium |
| E-03 | Faster equilibration with convection | 1 | Supported | none | Medium |
| E-04 | Simulations link transport to thermal pathway | 2 | Unsupported | Major | High |
| F-01 | Need to separate thermal hysteresis from nonreciprocity | 1 | Supported | none | High |
| F-02 | Hu et al. 2007 citation | 1 | Contradicted | Cosmetic | High |
| F-03 | Py/Nb observation | 1 | Cannot Evaluate | Cosmetic | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Nadeem, M. S. Fuhrer, X. Wang, Superconducting Diode Effect -- Fundamental Concepts, Material Aspects, and Device Prospects, arXiv preprint (2023) | full_text | confirmed |
| C-002 | H. Courtois, M. Meschke, J. T. Peltonen, J. P. Pekola, Origin of Hysteresis in a Proximity Josephson Junction, Phys. Rev. Lett. 101, 067002 (2008) | full_text | confirmed |
| C-003 | J. A. Hofer et al., Electrical conductivity in extremely disordered molybdenum oxynitrides thin films, arXiv preprint (2019) | full_text | confirmed |
| C-004 | J. Hu, C. Wu, X. Dai, Josephson Diode (published as Proposed Design of a Josephson Diode, Phys. Rev. Lett. 99, 067004, 2007) | full_text | confirmed |
| C-005 | S. A. Ali et al., Helicity-selective Raman scattering from in-plane anisotropic alpha-MoO3, arXiv preprint (2021) | full_text | confirmed |
| C-006 | H. Wu et al., Ultrathin Molybdenum Dioxide Nanosheets as Uniform and Reusable Surface-Enhanced Raman Spectroscopy Substrates with High Sensitivity, Small 14, 1802276 (2018) | metadata | unverified |
| C-007 | Sumitomo (SHI) Cryogenics, RDK-101D 4K Cryocooler Series specification | none | unverified |
| C-008 | A. V. Gurevich, R. G. Mints, Self-heating in normal metals and superconductors, Rev. Mod. Phys. 59, 941 (1987) | metadata | unverified |
| C-009 | J. Viña et al., Self-heating effects on the transition to a highly dissipative state at high current density in superconducting YBa2Cu3O7 thin films, Phys. Rev. B 68, 224506 (2003) | metadata | unverified |
| C-010 | G. Carapella, P. Sabatino, G. Costabile, Asymmetry, bistability, and vortex dynamics in a finite-geometry ferromagnet-superconductor bilayer structure, Phys. Rev. B 81, 054503 (2010) | metadata | unverified |
| C-011 | G. Hu et al., Tunable zero-field superconducting diode effect in two-dimensional ferromagnetic/superconducting Fe3GeTe2/NbSe2 heterostructure, Nano Research 18, 94907068 (2025) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; currents and slopes were read from raster figures (about ±0.5 mA).
- Publisher hosts and the cryocooler maker's site were not reachable: refs [16], [31], [32], [33] and the specification (C-007) are unverified.
- Several Crossref bibliographic queries were rate-limited, so some background reference records were not checked.
- Film geometry, contacts and sweep timing are not reported; no supplementary material exists.
