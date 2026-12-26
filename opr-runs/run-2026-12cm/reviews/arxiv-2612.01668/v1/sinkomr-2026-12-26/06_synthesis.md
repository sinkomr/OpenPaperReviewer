# Review of "Non-volatile control of surface acoustic waves"

| | |
|---|---|
| Paper | arXiv:2612.01668v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper switches phase-change films on LiNbO3 with a laser to set the amplitude (Ge2Sb2Te5) or phase (GeTe) of surface acoustic waves, then builds a phononic-crystal reflector, waveguide phase shifters and Mach-Zehnder interferometers. The central demonstrations hold: large reversible attenuation steps, a delay-line phase shift close to the screening limit, a switchable band-gap dip and continuously programmable interferometer transmission. The main problem is the size of the phase shift in the waveguides: the phase traces in Fig. 4C give about 0.82π, not the quoted 1.2π, and the length sweep of the 41 % interferometer implies less still (E-03). Several secondary numbers and explanations also conflict with the paper's data.

**In plain language.** The authors show that a thin film that can be switched between two solid states can change how sound travels along a chip surface, and that the setting stays without power. That part is well shown. For the narrow-channel version of the device, the quoted size of the shift appears to be too large by about half, and parts of the paper disagree about it.

## 2. What the paper establishes

- Ge2Sb2Te5 gives reversible, multilevel attenuation of about 0.06 dB/µm (B-01, B-02, B-06).
- A 150 µm GeTe film shifts the delay-line phase by about 0.56 π, about 92 % of the screening limit, with under 2 dB change in loss, over about 40 cycles (C-03, C-04, C-09). The simultaneous reflectivity, resistance and phase record is a well-designed measurement (C-01, C-02).
- A GeTe pillar array gives a band-gap dip that largely disappears when amorphized, about 10 dB at 307 MHz (D-01, D-03).
- Waveguides show phase modulation with overlapping transmission magnitude (E-02); interferometers give continuously programmable transmission over 15 dB or more (F-01, F-02), with odd-mode conversion seen in surface-tilt maps (F-04).
- Together these support non-volatile SAW control with PCM films in laser-programmed devices (G-01, G-02). Long-term retention is not measured and rests on known PCM behaviour.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quoted waveguide phase shift does not match the paper's data (E-03)

The paper states about 1.2 π (1.8e-3 π/µm) for the 660 µm, 41 % modulator. In Fig. 4C the amorphous phase minus the crystalline phase is +0.82 π modulo 2π across 301-314 MHz. The expected sign is positive (Fig. 2C, Eq. (2), Fig. S4: removing screening speeds the wave), so the traces give 0.82 π, or 1.24e-3 π/µm; 1.2 π is what the opposite sign would give. This holds unless the legend colours are swapped. The smaller value sits closer to the simulation (0.93e-3 π/µm) and to the 52 % interferometer. It does not remove a second inconsistency: the 41 % interferometer in Fig. 5D changes by only about 1 dB while its first millimetre, over the cutout, is amorphized, and reaches its null near 2.1 mm, after a second row is switched (F-03). A misaligned first row or a mislabelled axis are possible causes. Raw phase data, and unwrapped phase against switched length on a 41 % device, would resolve both. Phase modulation itself (E-02) is not affected.

## 4. Minor and cosmetic points

- Amorphous GeTe: the stated 6.58e-2 S/m gives sheet values about 25 times below the band in Fig. 1A (A-04).
- "About 1 dB" between end states is 1.8 dB in Fig. 2C (C-05).
- An impedance mismatch of this film gives of order 0.003 dB, not the difference seen (C-06).
- The current measurement lacks a direction-reversal or off-band control, and the σ(T) values have no stated source (C-07, C-08).
- "Electrical properties still intact" after cycling is more than a saturating phase can show (C-10).
- Exponential decay in the crystal is not quantified (D-02). The 2 dB broadband change attributed to amorphous-state attenuation is not predicted by the stated conductivity (D-04).
- Fig. S5 group-velocity contrasts imply 19-36 ns against 1.7 ns in Fig. 4C (E-04); its account of the higher amorphous loss does not fit the numbers (E-05).
- No uncertainties, laser fluences, device count or retention time; processing parameters are incomplete.

## 6. References

Refs. 14, 23, 26 and 39 support their use. Ref. 21 supports it in part (V2O3 hysteresis not mentioned). Ref. 20 supports the number apart from the frequency, not in the abstract. Refs. 35 and 43 are supported in part from abstracts. Refs. 25, 30, 31, 32 and 40 could not be read beyond the abstract, so the GST conductivity, the coupling value from ref. 32, the current relation of ref. 40 and several quoted numbers are unverified; Eqs. (1)-(2) were checked against ref. 21 instead.

## 7. Methods

Model and limits are standard and recompute. State tracking by three simultaneous probes and about 40 cycles are strengths. Gaps: film conductivities (Topic 1), consistency of guided-wave results (Topic 2), switching parameters and retention (Topic 3), current controls (Topic 4), processing parameters (Topic 5), uncertainties, device count and data deposit (Topic 6).

## 8. What would settle the open questions

1. Raw phase for Fig. 4C, and unwrapped phase against switched length for one 41 % waveguide and interferometer, with FE at the same d/w and reflectance maps (resolves I-1).
2. Raw and time-gated S-parameters for Fig. S5.
3. Tabulated film conductivities with temperature.
4. Current with the drive from the other IDT and off band.
5. Repeat reads after days; fluences, device counts and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: non-volatile SAW control with PCM films | established |
| B-01: GST programmable attenuation | established |
| C-04: GeTe low-loss phase modulation | established |
| C-03: 0.55 π in agreement with theory | established |
| B-06: levels retained without control | established |
| D-03: switchable reflector | established |
| E-02: pure phase modulation of guided SAWs | established |
| F-02: continuous interferometer programming | established |
| G-02: reconfigurable control in RF circuits | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Attenuation and velocity relations | 1 | Supported | none | High |
| A-02 | Electromechanical coupling value | 1 | Supported | none | Medium |
| A-03 | Prior approaches need sustained fields | 1 | Supported | none | Medium |
| A-04 | GeTe sheet conductivity in the map | 1 | Partially Supported | Minor | Medium |
| A-05 | Two materials give two regimes | 2 | Supported | none | High |
| B-01 | GST programmable attenuation | 2 | Supported | none | High |
| B-02 | Attenuation contrast value | 2 | Supported | none | Medium |
| B-03 | Transmission settling time | 1 | Supported | none | Medium |
| B-04 | Cooling time bound | 1 | Supported | none | Medium |
| B-05 | Mechanism in the GST device | 2 | Supported | none | Medium |
| B-06 | Retention of programmed levels | 1 | Supported | none | Medium |
| C-01 | Resistance contrast | 1 | Supported | none | High |
| C-02 | Reflectivity contrast | 1 | Supported | none | High |
| C-03 | Phase contrast and theory | 2 | Supported | none | High |
| C-04 | Low-loss phase modulation | 2 | Supported | none | High |
| C-05 | Transmission difference between end states | 1 | Contradicted | Minor | High |
| C-06 | Impedance mismatch explanation | 2 | Unsupported | Minor | Medium |
| C-07 | Current scaling | 1 | Partially Supported | Minor | Medium |
| C-08 | Current verifies the mechanism | 2 | Partially Supported | Minor | Medium |
| C-09 | Phase unaffected by extended cycling | 1 | Supported | none | High |
| C-10 | Film electrical properties intact | 1 | Partially Supported | Minor | Medium |
| D-01 | Band gap in simulation and experiment | 2 | Supported | none | High |
| D-02 | Exponential decay inside the crystal | 1 | Partially Supported | Minor | Medium |
| D-03 | Switchable reflector | 2 | Supported | none | High |
| D-04 | Cause of the 2 dB broadband decrease | 1 | Unsupported | Minor | Medium |
| D-05 | Residual dip | 1 | Supported | none | Low |
| E-01 | Simulated cutout optimum | 1 | Supported | none | Medium |
| E-02 | Pure phase modulation of guided SAWs | 2 | Supported | none | High |
| E-03 | Guided phase shift value | 2 | Contradicted | Major | Medium |
| E-04 | Group-velocity contrast attribution | 2 | Contradicted | Minor | Medium |
| E-05 | Amorphous waveguides lossier | 1 | Unsupported | Minor | Medium |
| F-01 | Interferometer extinction | 2 | Supported | none | Medium |
| F-02 | Continuous programming | 2 | Supported | none | High |
| F-03 | Cutout dominates the programmed response | 2 | Contradicted | Minor | Medium |
| F-04 | Mode conversion mechanism | 2 | Supported | none | Medium |
| G-01 | Non-volatile SAW control with PCMs | 2 | Supported | none | High |
| G-02 | Reconfigurable control in RF circuits | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Müller et al. 2005 | full_text | confirmed |
| C-002 | Shao et al. 2022 | full_text | corrected |
| C-003 | Zhang et al. 2026 | full_text | confirmed |
| C-004 | Xu et al. 2025 | full_text | confirmed |
| C-005 | Kato and Tanaka 2005 | abstract | unverified |
| C-006 | Rotter et al. 1998 | abstract | confirmed |
| C-007 | Yamaguchi et al. 1980 | abstract | confirmed |
| C-008 | Čiplys and Rimeika 1998 | abstract | unverified |
| C-009 | Najmi et al. 2026 | abstract | confirmed |
| C-010 | Yamagata et al. 2023 | abstract | confirmed |
| C-011 | Weinreich et al. 1959 | abstract | unverified |
| C-012 | El-Hinnawy et al. 2013 | abstract | confirmed |
| C-013 | Wixforth et al. 1989 | abstract | unverified |

## Appendix C: Limits of this review

- Refs. 25, 30, 31, 32, 35, 40, 43, 20 and 39 were read as abstracts only; publisher hosts refused or were unreachable and no open copy was obtained. Numbers attributed to them beyond the abstract are unverified. Ref. 3 and background references were not read.
- Refs. 21 and 23 were read as arXiv preprints.
- Values from plots are read by eye from 300 dpi renders; reading errors are about ±0.1 dB (Fig. 2C), ±0.05 mm (Fig. 5D).
- No raw data were available. The order-of-magnitude estimates assume v ≈ 3900 m/s, K² = 0.053 and thin-film acoustoelectric theory; they do not include waveguide dispersion.
- The search for prior PCM-SAW work was not exhaustive.
