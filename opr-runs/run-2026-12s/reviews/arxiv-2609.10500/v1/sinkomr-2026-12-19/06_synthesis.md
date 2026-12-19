# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500, version v1 (9 Sep 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, retraction or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6); the Phase 7 sub-agent ran as Claude Sonnet 5.5 (claude-sonnet-5-5) with effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Three references that carry the mechanism ([14], [21], [28]) did not resolve to the cited works, so the statements resting on them were judged on the paper's own evidence and are marked unverified (Appendix B).

## 1. Summary

The paper reports on-chip time-domain sampling of the zero-bias photocurrent at evaporated metal contacts to MoS2 and MoSe2 flakes, with decays of ≈48.5 ps (MoS2/Au) and ≈14.2 ps (MoSe2/Ag), and argues that the response is hot-carrier super-diffusion limited by a phonon bottleneck whose rate matches an optical-to-acoustic phonon lifetime measured by pump–probe reflectance. The waveforms, their decay times and the bias-driven slow component are shown and credible. The mechanism and the phonon link are not established: the contacts are not electrically characterised, the readout's own response is not measured, a photocurrent of comparable size and the same decay appears when the pump is 4 µm inside the Au electrode, and the τextraction–τph-ph correlation consists of three points whose τph-ph values rise with thickness although the ΔR/R decays in the same figure fall faster with thickness. The single most important reason is that no measurement addresses carrier transport, phonon populations or the readout response, so the headline mechanism rests on the absence of alternatives that are not tested.

**In plain language.** The authors measure how fast a tiny electrical signal appears and fades when a laser hits the contact between a metal and an atom-thin semiconductor, and they find it fades within tens of picoseconds (a picosecond is a millionth of a millionth of a second). That is a real and interesting measurement. They explain it by hot electrons racing into the metal, kept hot by a slow-cooling lattice, and by a match between this time and a separate optical measurement. But they do not test the simpler explanations (the electrical circuit's own speed, or heating of the metal), and the match they show does not stand up to a look at their own figure.

## 2. What the paper establishes

- A zero-bias, transient photocurrent is recorded with on-chip sampling at metal–MoS2 and metal–MoSe2 contacts, decaying with time constants of ≈48 ps (MoS2/Au) and ≈14 ps (MoSe2/Ag); the numbers agree with the plotted traces within reading uncertainty (B-01, B-02).
- The response decays much faster than cold-carrier drift or diffusion across micrometres could (≈1–15 ns for μ = 100 cm²/Vs over 0.5–2 µm, my calculation), so it is not limited by band-edge transit across the channel (part of B-04, C-03).
- The decay time of the zero-bias response is position-independent over ±4 µm (Fig. 2c inset), and the slow component is linear in bias and odd in sign, the usual photoconductive signature, while the fast component keeps its sign and (to ≈10–20 %) its amplitude over ±1 V (C-01, C-04, C-05). A bias-driven photoconductive origin of the fast component is therefore excluded.
- The measurement approach is sound in principle: on-chip sampling at an edge contact, with bias, position and thickness varied in the same chain, is a good platform. The paper gives the deposition conditions and the laser and lock-in parameters in enough detail for a repeat to be attempted, apart from the items in section 8.

## 3. Main problems

### 3.1 Critical

#### I-1: "Hot-carrier super-diffusion" is not demonstrated (D-01, D-02, D-03, B-04)

No measurement in the paper addresses carrier temperature, energy distribution, diffusion coefficient or spatial spreading. The three indirect observations offered (contact, spatial lifetime invariance, bias immunity) are consistent with a photothermoelectric (PTE) current, which the paper itself labels PTE in Figs 3e and 4, or with a contribution from the circuit or the electrode. Fig. 2c,d shows ≈100 pA, with the same ≈45 ps decay, when the pump is 4 µm inside the Au electrode, and a profile ≈5 µm wide (FWHM, ±1) against a diffraction-limited spot of ≈0.7 µm (the real spot size is not stated); this is not discussed and is not what a TMDC-only hot-carrier picture predicts: either an electrode or circuit contribution exists, or the spot is much wider than the diffraction limit, which would also weaken the position resolution behind C-01. The Methods call the 680 nm probe of the pump–probe experiment on MoS2 resonant with the A exciton (p. 12), so for the MoS2 devices excess energy is probably small (nothing is said for MoSe2); the pulse energy (12.5 pJ, ≈2 mJ/cm² peak by my estimate) is high and no power dependence is shown. The sources for "D_hot ≫ D_cold" are [14], which could not be located, and [21], whose record differs from the cited title and journal (perovskite films). What would resolve it: a metal-only control, excitation-energy and power series, a gate series, and a direct transport measurement.

#### I-2: The τextraction ≈ τph-ph correlation and "phonon engineering" are not established (E-01, E-02, E-03, E-04, E-09)

Fig. 4c shows two sets of three lifetimes agreeing within ≈5 ps (differences ≈3, 0 and 5 ps). The on-chip traces behind τPTE are not shown, the thicknesses of the earlier devices are not stated, the definition of τph-ph is missing, and the τph-ph series has no error bars. The decays in Fig. 4a become faster with thickness (to 0.37 in ≈100, ≈55 and ≈15 ps at 5, 13, 30 nm; ±10 %) while τph-ph in Fig. 4c rises from ≈32 to ≈65 ps, so the plotted τph-ph is neither the decay time nor either component of a bi-exponential fit of the Fig. 4a traces as drawn (a Phase 7 re-fit gives slow ≈170, ≈90, ≈55 ps and fast ≈20, ≈10, ≈13 ps). A ΔR/R decay at the A-exciton resonance is not shown to measure an optical-phonon lifetime. Three points ordered by thickness cannot show causation, and no experiment changes the phonon lifetime at fixed thickness. No device with an engineered phonon spectrum is reported, so "phonon engineering" as a design paradigm is a hypothesis. What would resolve it: the on-chip traces and the fit definitions, error bars on both series, and a phonon-specific measurement, with an intervention at fixed thickness.

### 3.2 Major

#### I-3: The phonon-bottleneck argument and the MoSe2 comparison (E-06, E-07, E-08)

From [5]'s dispersion (opened) the zone-centre optical modes lie at 48–50 meV and the acoustic maximum is ≈28.7 meV, so twice the acoustic maximum (≈57 meV) exceeds the optical energy: the Klemens channel is energetically open, and a gap between the branches does not by itself impede it. No decay rate is computed. The gap in [5] is ≈1.5 THz (±0.3), not "~1.0 THz". The hot-phonon bottleneck is asserted without any phonon or carrier-density measurement. The MoSe2 comparison is one MoSe2/Ag device against one MoS2/Au device with different metal, unstated thickness and geometry, no MoSe2 phonon or pump–probe data, [5,6] being MoS2 only and [28] not found. What would resolve it: matched-contact devices of both materials, a computed phonon lifetime, MoSe2 pump–probe.

#### I-4: The readout is not shown to be "intrinsic", and the bandwidth does not follow from the lifetime (A-01, B-03)

No instrument response function, circuit R·C, device resistance or line impedance is given; the observed rise is ≈10 ps, not sub-ps, and the MoSe2/Ag decay (14.2 ps) is comparable to it. A gate or channel-length series would test an R·C origin and is absent. The "3-dB bandwidths" are read at a 0.5 amplitude guide line (the paper does not define its convention; 0.5 is the half-photocurrent convention, the electrical −3 dB level is 0.707, where the points are ≈3.3 and ≈5 GHz), and the MoSe2/Ag value (7.5 GHz) is a factor ≈2.6 below the 19 GHz (0.5 level) that its 14.2 ps decay allows: f·τ is 0.21 for MoS2/Au and 0.11 for MoSe2/Ag. This indicates the spectrum is limited by the rise or the readout. What would resolve it: a measured IRF, deconvolved spectra and a gate series.

#### I-5: Ohmic classification of the contacts and exclusion of drift (A-03, A-05, C-06)

No I–V curve, contact resistance or barrier is shown; the MoS2 contact metal is Ni, but the devices are labelled Au. [12], cited for Ohmic evaporated contacts, contains no Ohmic characterisation (its one I–V curve, for a sputtered or transferred Au sample, is asymmetric and attributed to Schottky junctions). The Schottky comparison (Fig. 2b) uses WSe2/Au, a different semiconductor, with no I–V, and the bias independence of the fast component does not exclude a zero-bias photovoltaic current from residual band bending, which [10] shows to coexist with PTE and to change with gate voltage (kept at 0 V here). What would resolve it: I–V and a gate series for the devices shown, and a same-material contact comparison.

## 4. Minor and cosmetic points

- A-02: the LT-GaAs lifetime is plausible; the system resolution is not shown (rise ≈10 ps).
- A-04: the Ohmic trace has a pedestal (≈0.1) and no single-exponential fit is shown.
- C-02, C-03, C-05: Fig. 2d is not shown exponential and extends into the Au (≈40 % of peak at −4 µm); the text omits the Au side. The ≈127 pA (Fig. 3c) differs from ≈150–155 pA (Fig. 3e) at −0.3 V; Fig. 3e's caption says response time but the axis is current; no lifetime versus bias is plotted.
- E-05: gap ≈1.5 THz in [5] rather than ~1.0 THz; the text cites Fig. 4a (ΔR/R) for a dispersion that is not shown and a Fig. 4d that does not exist.
- F-01: [5,6] give calculated intrinsic mobilities of ≈130–410 cm²/Vs, not 10–100.
- F-02: [7] reports a ≈3 ps intrinsic response in metal–MoS2 detectors, not µs–ms.
- F-03: electrical time-resolved measurements in TMD devices already exist ([7], [15]).
- F-04: no dark current, responsivity or noise data for "self-powered" operation.
- Cosmetic: the MoS2 contact is Ni/Au, labelled "Au"; the title of [22] reads "sub-picosecond ... thermalization" but the record says "femtosecond ... carrier heating"; [25] is cited for "monolayer MoS2" but the record is few-layer; [24]'s title differs from its record.
- Data are "available from the corresponding author upon reasonable request"; no raw traces are deposited.

## 5. Concerns raised at intake

Not applicable (standard review; the run was not interactive).

## 6. References

Opened in full: [5] and [6] (mobility lower in measurements, gap and dispersion for MoS2 only; Supports in part), [7] (reports ≈3 ps intrinsic response; Contradicts its use for µs–ms response), [10] (steady-state scanning photocurrent, no transients; Does not support the transient claim, supports PTE/PV coexistence), [12] (SWIR absorption and sputter-versus-evaporation, no Ohmic data; Does not support), [15] (electrical time-resolved photocurrent with RC and instrument bounds; Supports in part). Could not be located as cited: [14], [28]; [21] resolves to a different title and journal. Not opened and used only as record checks: [16], [18], [22]–[27].

## 7. Methods

- Readout: an established technique, but no IRF, circuit parameters or power dependence (Topic 1).
- Contacts: deposition conditions given; no electrical characterisation (Topic 2).
- Spatial and bias series: informative observations (slow-component linearity, sign and amplitude stability); no fit table, gate series, metal-only control (Topic 3).
- Pump–probe: plausible kinetics, undefined τph-ph, opposite trend to the plotted lifetimes (Topic 4).
- Excitation, processing, statistics and availability gaps (Topics 5–8).

## 8. What would settle the open questions

1. A measured instrument response and the decay time versus gate voltage on one device (settles I-4, and tests R·C in I-1). Smallest set for the Critical findings together with items 2 and 3.
2. A metal-only control (pump on the electrode with the TMDC removed or absent), with pump-power and excitation-energy series (settles I-1).
3. The on-chip traces for each thickness, the definition and fits of τph-ph with error bars, and a phonon-specific measurement at fixed thickness (settles I-2).
4. I–V curves of every device shown, and a same-material comparison of Ohmic and Schottky contacts (settles I-5).
5. Matched-contact MoS2 and MoSe2 devices, with MoSe2 pump–probe and a computed optical-phonon decay rate (settles I-3).
6. Raw traces and a device table (thickness, geometry, contact, figure) deposited.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: intrinsic, parasitic-free photoresponse readout | established in part |
| B-02: lifetimes of 48.5 and 14.2 ps | established |
| B-03: intrinsic 3-dB bandwidths of 4.4 and 7.5 GHz | established in part |
| B-04: multi-GHz response shows circumvention of drift limits by hot-carrier transport | established in part |
| C-06: position-independent, bias-immune, ruling out drift-limited transport | established in part |
| D-01: hot-carrier super-diffusion by an electron-temperature gradient | not established |
| E-01: response time synchronized with the phonon scattering lifetime | not established |
| E-04: the hot-phonon bottleneck is the rate-limiting step | not established |
| E-08: MoSe2's faster response from a weaker bottleneck | established in part |
| E-09: phonon engineering as a design paradigm | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | "Intrinsic", parasitic-free readout of the interfacial photoresponse | 2 | Partially Supported | Major | Medium |
| A-02 | LT-GaAs resolution | 1 | Partially Supported | Minor | Medium |
| A-03 | Evaporated contacts are Ohmic and field-free | 2 | Unsupported | Major | Medium |
| A-04 | Single-exponential Ohmic traces | 1 | Partially Supported | Minor | Medium |
| A-05 | Absence of a barrier "directly verifies" no drift | 2 | Unsupported | Major | Medium |
| B-01 | Waveform shape | 1 | Supported | none | Medium |
| B-02 | Lifetimes 48.5 ps and 14.2 ps | 2 | Supported | none | Medium |
| B-03 | "Intrinsic" 3-dB bandwidths 4.4 and 7.5 GHz | 2 | Partially Supported | Major | Medium |
| B-04 | Multi-GHz response "demonstrates" circumvention of drift limits by hot-carrier transport | 3 | Partially Supported | Major | Medium |
| C-01 | Lifetime constant with position | 2 | Supported | none | Medium |
| C-02 | Peak current "decreases exponentially" into the channel | 1 | Partially Supported | Minor | Medium |
| C-03 | Spatial invariance shows no channel-length-dependent transit | 2 | Partially Supported | Minor | Medium |
| C-04 | Slow component is photoconductive | 1 | Supported | none | High |
| C-05 | Fast component "completely" bias-immune | 2 | Partially Supported | Minor | Medium |
| C-06 | "Position-independent and bias-immune ... ruling out conventional drift-limited transport" | 2 | Partially Supported | Major | Medium |
| D-01 | "Hot-carrier super-diffusion driven by an interfacial electron temperature gradient" | 3 | Unsupported | Critical | Medium |
| D-02 | D_hot ≫ D_cold (citation) | 3 | Unsupported | Major | Low |
| D-03 | Non-thermalized carrier distribution | 2 | Unsupported | Major | Medium |
| E-01 | Response time "quantitatively synchronized" with the phonon scattering lifetime | 3 | Unsupported | Critical | Medium |
| E-02 | τextraction tracks τph-ph point by point | 3 | Partially Supported | Major | Medium |
| E-03 | ΔR/R decay is the optical-to-acoustic phonon scattering lifetime | 3 | Unsupported | Major | Medium |
| E-04 | The bottleneck is the rate-limiting step | 3 | Unsupported | Critical | Medium |
| E-05 | A ≈1.0 THz acoustic–optical gap [5,6] | 1 | Partially Supported | Minor | Medium |
| E-06 | The gap "severely impedes" Klemens decay | 2 | Unsupported | Major | Medium |
| E-07 | A pronounced hot-phonon bottleneck is triggered | 3 | Unsupported | Major | Medium |
| E-08 | MoSe2/Ag's 14.2 ps follows from a weaker bottleneck | 3 | Partially Supported | Major | Medium |
| E-09 | "Phonon engineering" as a paradigm | 3 | Unsupported | Critical | High |
| F-01 | Mobility "10-100 cm2V-1s-1" [5,6] | 1 | Partially Supported | Minor | High |
| F-02 | µs–ms response [7,8] | 1 | Partially Supported | Minor | Medium |
| F-03 | "An experimental blind spot" | 2 | Partially Supported | Minor | Medium |
| F-04 | Zero-bias device metrics "vanishing dark current, self-powered" | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [5] Kaasbjerg et al., Phys. Rev. B 85, 115317 (2012) | full text | confirmed |
| C-002 | [6] Li et al., Phys. Rev. B 87, 115418 (2013) | full text | confirmed |
| C-003 | [7] Wang et al., Nat. Commun. 6, 8831 (2015) | full text | confirmed |
| C-004 | [12] Hong et al., Light Sci. Appl. 12, 280 (2023) | full text | confirmed |
| C-005 | [10] Zhang et al., Sci. Rep. 5, 7938 (2015) | full text | confirmed |
| C-006 | [15] Massicotte et al., Nat. Nanotechnol. 11, 42 (2016) | full text | confirmed |
| C-007 | [14] Block et al. as cited (not located) | none | unverified |
| C-008 | [21] Sung et al. as cited (record differs) | metadata | unverified |
| C-009 | [28] Wang et al. as cited (not located) | none | unverified |
| C-010 | [25] Nie et al., ACS Nano 8, 10931 (2014) | metadata | unverified |
| C-011 | [24] Ridley, Semicond. Sci. Technol. 4, 1142 (1989) | metadata | unverified |
| C-012 | [22] Tielrooij et al., Nat. Nanotechnol. 10, 437 (2015) | metadata | unverified |
| C-013 | [23] Klemens, Phys. Rev. 148, 845 (1966) | metadata | unverified |
| C-014 | [18] Smith et al., IEEE J. Quantum Electron. 24, 255 (1988) | metadata | unverified |
| C-015 | [16] Allain et al., Nat. Mater. 14, 1195 (2015) | metadata | unverified |
| C-016 | [26] Shi et al., ACS Nano 7, 1072 (2013) | metadata | unverified |
| C-017 | [17] Auston et al., Appl. Phys. Lett. 26, 101 (1975) | metadata | unverified |
| C-018 | [27] Lugli and Ferry, Phys. Rev. B 39, 7852 (1989) | metadata | unverified |
| C-019 | [8] Kufer et al., Nano Lett. 15, 7307 (2015) | metadata | unverified |
| C-020 | [11] Gabor et al., Science 334, 648 (2011) | metadata | unverified |
| C-021 | [9] Buscema et al., Nano Lett. 13, 358 (2013) | metadata | unverified |
| C-022 | [20] Liu et al., Nature 557, 696 (2018) | metadata | unverified |
| C-023 | Munafò et al., Nat. Hum. Behav. 1, 0021 (2017) (standard-practice reference, methods) | metadata | unverified |
| C-024 | JCGM 100:2008 (standard-practice reference, methods) | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; none was missing.
- [14], [21] and [28] could not be located as cited, so what the paper attributes to them could not be checked; [22]–[27] were checked for record only (not opened).
- Figure values were read off panels cropped at 300–400 dpi; reading uncertainties are given where used. The numbers for fluence, RC and diffusion times are order-of-magnitude estimates from stated assumptions (spot size, mobility, example R and C), not the paper's values.
- The ranges of device resistance, geometry and thickness were not stated by the paper; the R·C figure is an illustration, not a finding.
- No attempt was made to reproduce the measurements, and no author-supplied data were available.
