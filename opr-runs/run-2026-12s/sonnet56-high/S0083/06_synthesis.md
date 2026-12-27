# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500, v1 (9 Sep 2026) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22, verified 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports on-chip photoconductive sampling of zero-bias photocurrent in MoS2 and MoSe2 devices, with decay times of 48.5 ps and 14.2 ps, and concludes that hot-carrier super-diffusion, sustained by a hot-phonon bottleneck, sets the speed. The measurements themselves largely stand: fast zero-bias pulses, decay times that follow from the traces within their (unreported) uncertainty, no change of decay time with pump position, and a slow component that follows bias. The mechanism does not stand. The single most important reason is in the paper's own Fig. 4: the reflectance traces of Fig. 4a decay fastest for the thickest flake, while the phonon lifetimes plotted in Fig. 4c rise with thickness, so the claimed point-by-point tracking cannot be obtained from the data shown. Separately, the energy argument for the bottleneck fails: the phonon energies in the paper's own reference [6] allow the Klemens decay that the paper says is impeded. The paper's own fits also give the fast component a different lifetime at +0.3 and -0.3 V, against the stated bias immunity. No carrier spread, temperature or diffusivity is measured, and the contacts are not shown to be Ohmic.

**In plain language.** The authors built a very fast electrical probe and saw light-induced current pulses lasting tens of trillionths of a second. They say the length of the pulse is set by how slowly vibrations in the crystal drain away heat. The graph meant to show this disagrees with the other graph it is built from, and the physics argument for slow drainage does not hold as stated. Simpler causes, such as the electrical circuit itself, have not been ruled out.

## 2. What the paper establishes

- A zero-bias photocurrent pulse with a fast rise and a decay over tens of picoseconds in a MoS2/Au device, and a faster initial decay in a MoSe2/Ag device (B-01, B-02, B-03). About 50 ps follows from the MoS2 trace when its late plateau is treated as baseline. The MoSe2 trace fixes its time to about 10 to 25 ps.
- The decay time shows no trend with pump position, within about ±15% (C-04), so it is not a travel time from the illuminated point (C-06).
- Under bias a long-lived current appears that is close to linear in bias and changes sign with it (C-08), and it sits on top of a positive fast component present at all biases (C-09, in part).
- Cold-carrier diffusion over micrometres would be far slower than what is seen (B-05).
- MoS2 reflectance relaxation differs clearly and systematically between the 5, 13 and 30 nm flakes (Fig. 4a), although not in the direction Fig. 4c gives.

Done well: photoconductive sampling is a sound way to get a picosecond electrical time base without external electronics, and combining position scans, bias scans and optical pump-probe on the same material system is the right kind of programme for the question.

## 3. Main problems

### 3.1 Critical

#### I-1: The thickness correlation conflicts with the data it is built from (D-05, D-06, D-07)

Fig. 4c gives τph-ph of about 32, 45 and 65 ps for 5, 13 and 30 nm. In Fig. 4a the 30 nm trace falls to half in about 9 ps, the 13 nm trace in 22 ps and the 5 nm trace in 54 ps. Refitting the digitised traces gives slow components of roughly 110 to 175, 80 to 95 and 35 to 65 ps for 5, 13 and 30 nm. Swapping the legend would fix the order but not the values. The text cites a "Fig. 4d" that does not exist; the on-chip traces for these three thicknesses are not shown; the optical points have no error bars. The assignment of a reflectance time constant to phonon-phonon scattering is also untested, and surface recombination and trapping are known to give thickness-dependent lifetimes in MoS2 [C-010, C-009] (in [C-010] lifetimes lengthen with thickness, so it does not explain the order in Fig. 4a either). The conclusion that phonon dissipation is rate-limiting rests on this comparison. What would resolve it: the raw optical and on-chip traces for all three thicknesses, the fit parameters, and a test that separates recombination from phonon decay.

#### I-2: The stated origin of the bottleneck does not hold (D-02, D-03, D-04)

The paper says a gap of about 1 THz between acoustic and optical branches impedes Klemens decay. Klemens decay is closed by energy conservation only if the optical phonon exceeds twice the highest acoustic energy. Reference [6] gives longitudinal acoustic modes up to 29.2 meV and zone-centre optical modes of 48.6 to 50.9 meV [C-002]; 2 × 29.2 = 58.4 meV, so the channel is open. Anharmonic coupling could still be weak, but the paper offers no calculation or measurement of it. No phonon population or lifetime is measured. The cited work on MoS2 cooling finds hot phonons acting on a time scale of about 0.6 ps [C-011], which does not show a bottleneck lasting tens of picoseconds. What would resolve it: a three-phonon lifetime calculation or time-resolved Raman on these flakes.

#### I-3: Hot-carrier super-diffusion is not demonstrated (C-13, C-12, B-06, E-03)

No electron temperature, carrier spread or diffusivity is measured. The sources given for a tenfold-or-larger hot diffusivity in TMDs could not be found: no article matches reference [14] as cited, none matches [21] as cited, and [13] concerns a perovskite [C-008]. An order-of-magnitude check, assuming one-dimensional diffusion, a spot of radius about 0.8 µm and collection at the contact: with D ten times the cold value for 100 cm2/Vs (about 26 cm2/s), carriers move about 0.2 µm in 10 ps (0.5 µm even for 410 cm2/Vs), yet a pump 2 µm from the edge gives about 70% of the peak signal without visible delay. That would need D near 2000 cm2/s, or a different explanation such as a wide spot, stray light or a circuit effect. Picosecond speed is not specific to hot carriers: defect capture gives 3 to 5 ps response in monolayer MoS2 detectors [C-003]. What would resolve it: imaging of carrier or temperature spread in time and space, gate and fluence dependence, and the spot size.

#### I-4: The contacts are not shown to be Ohmic (A-04, A-03, C-03)

No I-V curve, contact resistance or barrier height is given. The linear bias dependence of the slow current says nothing about a local junction field. Reference [12], cited for low-defect evaporated contacts, reports that thermally evaporated Au bonds to MoS2 and creates defects and midgap states [C-004]. The contacts here have 10 nm of Ni under the Au, so this applies by analogy. The WSe2 comparison changes material as well as contact. So a photovoltaic current from a junction field is not excluded. What would resolve it: transport data on the measured devices and a gate or contact-type series on MoS2 alone.

#### I-5: "Phonon engineering" and the MoSe2 comparison (E-06, D-08)

The design paradigm rests on I-1 and on one MoSe2 pulse compared with one MoS2 pulse. MoSe2 has no pump-probe or phonon data, the contact metal changes too, and the source cited for faster cooling, [28], was not found. No device property is changed by engineering phonons. What would resolve it: a series that changes phonon decay while holding geometry and contacts fixed.

### 3.2 Major

#### I-6: The circuit's own response is not characterised (A-01)

No instrument response, device RC or line geometry is given. An RC of 1 kΩ × 50 fF is 50 ps, the size of the reported MoS2 decay, and a circuit time would also be independent of pump position. Electrical readout of TMD devices can be RC-limited [C-005]. What would resolve it: measured system response and R, C for each device.

#### I-7: The bandwidths are not 3-dB values consistent with the lifetimes (B-04)

The line that fixes 4.4 and 7.5 GHz in Fig. 1c is at half the current (-6 dB electrical). For a single exponential the conventional 3-dB frequency is 1/(2πτ): 3.3 GHz for 48.5 ps and 11.2 GHz for 14.2 ps. Half current would give 5.7 and 19 GHz. Neither pair matches, and the MoSe2/MoS2 ratio is 1.7 where the lifetimes give 3.4. The 4.4 GHz value is reproduced by transforming the plotted MoS2 trace without removing the baseline that the lifetime needs.

#### I-8: Bias immunity holds for polarity, roughly for amplitude, and not for lifetime (C-09, C-10, C-11)

The paper says the lifetime of the fast component is unchanged by bias. Its own fitted curves say otherwise: at +0.3 V (Fig. 3a) the fast component falls to half about 39 ps after its peak, with a tail time near 40 ps; at -0.3 V (Fig. 3c) after about 27 ps, with a tail time near 21 ps. Lifetime against bias is never plotted: Fig. 3e shows current, although its caption says response time. The amplitude at -0.3 V is about 127 pA in Fig. 3c and about 160 pA in Fig. 3e. The fits miss the data, so these differences may come from the decomposition, but then it cannot show immunity either. The data still disfavour drift across the channel under the applied field; they do not exclude drift in a junction field. What would resolve it: one stated fit model, residuals, and lifetime and amplitude against bias with uncertainties.

## 4. Minor and cosmetic points

- A switch lifetime below 2 ps does not show sub-picosecond system resolution; the rise in Fig. 1b is about 10 ps (A-02).
- The WSe2 trace ends at 350 ps, so "nanosecond tails" are not shown (C-01).
- The Ohmic trace keeps a plateau of about 0.12 of peak (C-02).
- The fall of signal into the channel is not shown to be exponential, and Fig. 2c and Fig. 2d disagree at 4 µm: about 80 pA against 12 pA (C-05).
- The bi-exponential fits of Fig. 3 miss the data by up to about 30 pA (C-07).
- The paper says direct time-domain study was lacking, while its references [7] and [15] report picosecond time-resolved photocurrent from TMD devices; only the hot-carrier question was left open by them [C-003, C-005] (E-04).
- The gap is nearer 1.5 THz in the source opened, and "Fig. 4a" shows no dispersion (D-01).
- The cited calculations give intrinsic MoS2 mobilities of 130 to 410 cm2/Vs, above the quoted 10 to 100 (E-01).
- Reference [7] reports picosecond response, against its citation for microsecond to millisecond response (E-02).
- No dark current or responsivity is reported for the detector claim (E-05).
- Cosmetic: "Fig. 4d" does not exist; Fig. 3e caption says response time, the axis says current; printed titles of [22], [24] and [25] differ from the records; Fig. 2b replots the Fig. 1b MoS2 trace with a shifted time zero without saying so; the device labelled MoS2/Au has Ni against the MoS2; reference [18], cited with the LT-GaAs switch, describes silicon-on-sapphire switches [C-023].

## 6. References

- Contradict the use made of them: [5] (mobility), [7] (response time), [12] (evaporated contacts).
- Support in part: [6] (gap yes; mobility range and MoSe2 no), [15], [18] (sub-picosecond switches, but silicon-on-sapphire, not LT-GaAs), [23], [24], [26].
- Does not support: [13] (perovskite, cited for TMDs).
- Could not access, not found as cited: [14], [21], [28]. The authors should give correct records. For [14], a similarly named study of hot electrons in gold exists [C-018]; for [21], a perovskite article sits at matching pages of another journal [C-019].

## 7. Methods

- Sampling: a good choice of technique; its response is not characterised.
- Contacts: fabrication described; no transport evidence.
- Position and bias scans: informative and reasonably sampled; spot size missing.
- Pump-probe: no fit parameters; conflicts with Fig. 4c; probes populations, not phonons.
- Processing: deconvolution, baseline, window and fit model not stated.
- Statistics: single devices, thickness of the main device not stated, few uncertainties.
- Availability: data on request; no code.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 to 4.

1. Raw ΔR/R and on-chip traces, with fits, for the 5, 13 and 30 nm flakes, and a corrected Fig. 4 (I-1).
2. A three-phonon calculation or time-resolved Raman to replace the gap argument (I-2).
3. Space- and time-resolved measurement of carrier or electron-temperature spread, with the spot size (I-3).
4. I-V, contact resistance and gate dependence on the measured devices (I-4).
5. Instrument response and device RC; decay time against geometry at fixed thickness (I-6).
6. MoSe2 pump-probe on matched flakes with the same contact metal (I-5).
7. Bandwidth at the conventional 3-dB point with the analysis stated; lifetime against bias, explaining the Fig. 3a and 3c difference (I-8); correct references [14], [21], [28].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: parasitic delays eliminated, intrinsic response captured | established in part |
| A-04: no built-in field or Schottky barrier | not established |
| B-02: 48.5 ps in MoS2/Au | established |
| B-03: 14.2 ps in MoSe2/Ag | established |
| B-04: 3-dB bandwidths 4.4 and 7.5 GHz | established in part |
| C-04: decay time independent of position | established |
| C-09: fast component immune to bias | established in part (polarity and, roughly, amplitude; not lifetime, C-10) |
| C-11: drift-limited transport ruled out | established in part |
| C-13: hot-carrier super-diffusion is the mechanism | not established |
| D-02: gap impedes Klemens decay | contradicted |
| D-06: extraction time tracks phonon time | contradicted |
| D-07: phonon dissipation limits extraction | not established |
| E-06: phonon engineering established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | parasitic delays eliminated | 2 | Partially Supported | Major | High |
| A-02 | sub-picosecond resolution | 1 | Partially Supported | Minor | Medium |
| A-03 | low-defect evaporated contacts | 2 | Contradicted | Major | Medium |
| A-04 | no built-in field or Schottky barrier | 2 | Unsupported | Critical | High |
| B-01 | pulse and decay | 1 | Supported | none | High |
| B-02 | 48.5 ps in MoS2/Au | 2 | Supported | none | Medium |
| B-03 | 14.2 ps in MoSe2/Ag | 2 | Supported | none | Medium |
| B-04 | 3-dB bandwidths | 2 | Partially Supported | Major | High |
| B-05 | cold-carrier diffusion time | 1 | Supported | none | High |
| B-06 | speed demonstrates hot-carrier transport | 3 | Unsupported | Major | High |
| C-01 | Schottky device, nanosecond tails | 2 | Partially Supported | Minor | High |
| C-02 | clean single exponential, no slow tail | 1 | Partially Supported | Minor | High |
| C-03 | no barrier, so no drift | 2 | Unsupported | Major | High |
| C-04 | lifetime independent of position | 2 | Supported | none | Medium |
| C-05 | exponential fall into the channel | 1 | Partially Supported | Minor | High |
| C-06 | no transit time from the pump spot | 2 | Supported | none | Medium |
| C-07 | two-component decomposition | 1 | Partially Supported | Minor | High |
| C-08 | slow component linear in bias | 1 | Supported | none | High |
| C-09 | fast component polarity and amplitude independent of bias | 2 | Partially Supported | Major | Medium |
| C-10 | fast component lifetime independent of bias | 2 | Contradicted | Major | Medium |
| C-11 | drift-limited transport ruled out | 2 | Partially Supported | Major | Medium |
| C-12 | hot diffusion coefficient ten times larger | 2 | Unsupported | Major | High |
| C-13 | hot-carrier super-diffusion is the mechanism | 3 | Unsupported | Critical | High |
| D-01 | acoustic-optical gap | 2 | Partially Supported | Minor | High |
| D-02 | gap impedes Klemens decay | 3 | Contradicted | Critical | High |
| D-03 | pronounced hot-phonon bottleneck | 3 | Unsupported | Major | Medium |
| D-04 | phonon reservoir sustains super-diffusion | 3 | Unsupported | Major | Medium |
| D-05 | the fitted time is the phonon scattering lifetime | 2 | Unsupported | Major | High |
| D-06 | extraction time tracks the phonon time | 3 | Contradicted | Critical | High |
| D-07 | phonon dissipation limits extraction | 3 | Unsupported | Critical | High |
| D-08 | faster cooling in MoSe2 | 2 | Unsupported | Major | High |
| E-01 | intrinsic mobility of 10-100 | 1 | Contradicted | Minor | High |
| E-02 | typical detectors in microseconds to milliseconds | 1 | Partially Supported | Minor | High |
| E-03 | super-diffusion revealed within TMDCs | 2 | Unsupported | Major | Medium |
| E-04 | no direct time-domain study before | 3 | Partially Supported | Minor | Medium |
| E-05 | speed, vanishing dark current, self-powered | 2 | Partially Supported | Minor | High |
| E-06 | phonon engineering established | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kaasbjerg et al. 2012, ref [5] | full_text | confirmed |
| C-002 | Li et al. 2013, ref [6] | full_text | confirmed |
| C-003 | Wang et al. 2015, ref [7] | full_text | confirmed |
| C-004 | Hong et al. 2023, ref [12] | full_text | confirmed |
| C-005 | Massicotte et al. 2016, ref [15] | full_text | confirmed |
| C-006 | Liu et al. 2018, ref [20] | abstract | confirmed |
| C-007 | Allain et al. 2015, ref [16] | abstract | corrected |
| C-008 | Guo et al. 2017, ref [13] | abstract | confirmed |
| C-009 | Shi et al. 2013, ref [26] | abstract | confirmed |
| C-010 | Wang, Zhang and Rana 2015, arXiv:1510.08563 | full_text | confirmed |
| C-011 | Nie et al. 2014, ref [25] | abstract | confirmed |
| C-012 | Ridley 1989, ref [24] | abstract | confirmed |
| C-013 | Molina-Sánchez et al., arXiv:1606.03017 | full_text | corrected |
| C-014 | Klemens 1966, ref [23] | abstract | confirmed |
| C-015 | Buscema et al. 2013, ref [9] | abstract | confirmed |
| C-016 | Zhang et al. 2015, ref [10] | abstract | confirmed |
| C-017 | Najafi et al. 2017 | full_text | confirmed |
| C-018 | Block et al. 2019 | abstract | confirmed |
| C-019 | Sung et al., Nature Physics 16, 171 | abstract | confirmed |
| C-020 | Lugli et al. 1989, ref [27] | abstract | confirmed |
| C-021 | Kufer et al. 2015, ref [8] | abstract | confirmed |
| C-022 | Tielrooij et al. 2015, ref [22] | abstract | confirmed |
| C-023 | Smith et al. 1988, ref [18] | abstract | confirmed |
| C-024 | ref [14] as printed | none | unverified |
| C-025 | ref [21] as printed | none | unverified |
| C-026 | ref [28] as printed | none | unverified |

## Appendix C: Limits of this review

- References [1]-[4], [11], [17], [19], [29], [30] were checked as records only; no finding rests on them.
- [14], [21] and [28] were not found; a source indexed under different details could exist.
- [6], [15] and [5] were read as arXiv versions, not the journal versions.
- Values from plots were digitised from rendered figures; refits and Fourier transforms carry that uncertainty and depend on the windows chosen.
- No raw data, code or supplementary material was available.
- The mass ratios and the diffusion estimates use standard atomic masses and the Einstein relation; the spot size is assumed, not reported.
