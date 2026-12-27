# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500, version v1 (9 September 2026) |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-20) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures zero-bias photocurrent transients at metal contacts to exfoliated MoS2 and MoSe2 flakes with an on-chip photoconductive sampling circuit, and reports decay times of 48.5 ps and 14.2 ps. It shows that the decay time does not depend on where the pump is placed and that a fast component keeps its sign and size under bias. From this it concludes that the current is carried by super-diffusing hot carriers, and, from a three-point comparison with transient-reflectance time constants, that a hot-phonon bottleneck sets the speed. The measurements of the transients, the position independence of the decay time and the bias independence of the fast amplitude stand. The two mechanism claims in the title do not. No transport quantity is measured, the paper's own position scan shows the same transient with the pump on the opaque gold electrode and several micrometres from the edge, and a published time-domain study of metal-MoS2 photodetectors, on monolayer MoS2 (the paper's ref. [7]), attributes picosecond response to the carrier lifetime. The single most important reason for the phonon claim failing is internal: the reflectance kinetics in Fig. 4a decay faster in thicker flakes, while the "phonon lifetime" plotted from them in Fig. 4c grows with thickness, and the paper does not say how one was obtained from the other. Three references that carry the mechanism ([14], [21], [28]) could not be found as cited.

**In plain language.** The authors built a fast on-chip stopwatch for the electrical pulse a thin semiconductor flake gives when a laser flash hits it next to a metal contact, and they find the pulse lasts a few tens of trillionths of a second. That measurement looks sound. They then say the pulse is carried by unusually energetic electrons spreading quickly, and that its duration is set by how slowly vibrations of the crystal lose their energy. The paper does not measure either of those things, and some of its own figures are hard to square with them, so those explanations are not established.

## 2. What the paper establishes

- Zero-bias photocurrent transients at the contact edge rise in 5 to 7 ps and decay over tens of picoseconds (B-01), with dominant decay constants near 48 ps for one MoS2/Au device and 14 ps for one MoSe2/Ag device (B-02, without uncertainties).
- The fitted decay time shows no trend with pump position over ±5 µm, staying between 38 and 50 ps (C-05), and the traces peak at the same delay at every position, so the decay is not a transit time from the excitation point (C-06).
- Under bias the transient contains a slow part that is linear in bias and reverses sign with it (C-07), and a fast part whose sign is fixed and whose amplitude stays within 150 to 168 pA over ±1 V (C-08).
- Transient reflectance was measured on MoS2 flakes of three thicknesses, and the kinetics change monotonically with thickness (E-03).
- The experimental conditions are stated consistently between Methods and captions (A-05, A-06). Fits are drawn on the data in Figs. 2c, 3 and 4a, so their quality can be seen, and separate panels show separate data.
- In narrower forms: the on-chip readout removes the limits of an external circuit and resolves features of a few picoseconds (A-04); the spectra of the two transients fall to half amplitude at 4.4 and 7.5 GHz (B-03); channel transit and bias-driven drift are excluded as the origin of the fast current (D-01); three plotted lifetime pairs agree within error bars (E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: Hot-carrier super-diffusion is inferred by elimination and not measured (D-02, B-05, D-03)

The paper identifies the mechanism from three observations: a fast response, position independence and bias independence. None measures transport. No diffusion coefficient, spatial spreading, carrier temperature, or dependence on photon energy, fluence or gate is reported.

The paper's own data weigh against the reading. With the order-of-magnitude enhancement the paper assumes (D-03), Dhot = 26 cm²/s at most, and carriers cover √(Dt) = 0.36 µm in 48.5 ps. Fig. 2d shows signal with the pump 2 to 4 µm from the edge, with the same lifetime and peak delay; covering 4 µm in 44.6 ps would need about 3600 cm²/s. Fig. 2d also shows 100 to 200 pA with the pump on the 200 nm gold electrode, where no carriers are photoexcited in the MoS2 at the spot, again with the same lifetime (Fig. 2c inset). The traces rise in 5 to 7 ps, not on the sub-picosecond scale on which carriers in few-layer MoS2 are hot (C-006: cooling in about 0.6 ps).

A fast decay does not require fast transport. A photocurrent pulse ends when the population driving it decays. C-001, the paper's ref. [7], measured metal-MoS2 photodetectors in the time domain and concluded that "the fast carrier recombination times determine the speed". That ordinary explanation, a thermoelectric current from heating of the contact region, a built-in-field current (I-3) and the device's RC time (I-5) are all untested.

The quantitative premise, Dhot ≫ Dcold, rests on refs. [14] and [21], neither of which can be found as cited. The nearest records concern graphene (C-007) and a lead halide perovskite (C-008) on femtosecond to sub-picosecond scales.

What would resolve it: a direct transport measurement (spatiotemporal imaging, or decay against channel length at fixed spot); the photocurrent against photon energy, fluence and gate; a null with the pump on metal away from the flake; the spot size; correct details for [14] and [21].

#### I-2: The phonon bottleneck is not shown to set the response time (E-06, E-02, E-04, E-05, F-04)

The claim is a causal reading of Fig. 4c, three thicknesses at which a photocurrent decay time and an optical time constant agree within error bars. Four links are missing.

First, the optical values cannot be traced to the data. In Fig. 4a the normalised reflectance decays faster as thickness increases: the 1/e times read from the figure are about 99, 49 and 17 ps for 5, 13 and 30 nm. Fig. 4c gives τph-ph as 32, 45 and 65 ps, the opposite order. The Methods mention a bi-exponential fit and do not say which constant is reported; the Fig. 4c values resemble the faster constant for the thin flake and the slower for the thick one (E-04). By any single definition applied to both experiments, the optical decay shortens with thickness while the photocurrent decay lengthens (E-05).

Second, nothing shows that the reflectance decay measures optical-to-acoustic phonon scattering and not the carrier or exciton population (E-04).

Third, the physical argument for a bottleneck does not hold on the phonon frequencies available. A gap blocks decay of an optical phonon into two acoustic phonons only if the optical frequency exceeds twice the acoustic maximum. With optical modes near 400 cm⁻¹ (C-004) and lower branches reaching roughly 240 cm⁻¹ (derived from C-005: lowest upper-branch mode at 289 cm⁻¹ less the 49 cm⁻¹ gap), the channel is open in MoS2 (E-02). The paper's ref. [25] (C-006) does report hot phonons in carrier cooling in few-layer MoS2, but with cooling over in about 0.6 ps. The gap is also the same in all three flakes, so it cannot by itself explain a lifetime that changes by more than a factor of two with thickness.

Fourth, equal time constants do not show that one process limits the other. If both signals follow the photoexcited carrier population, they share a time constant with no phonon involved; C-001 reports that its photoresponse time scales "match well" those of optical pump-probe studies for that reason.

The comparison has three points, one flake each, no error bars on the optical values, different pump photon energies in the two experiments (3.1 eV and 1.82 eV), and no shown photocurrent transients for the 5 nm and 30 nm devices. The design principle drawn from it (F-04) has no independent support.

What would resolve it: both fitted optical time constants per flake with uncertainties; both experiments on the same flakes at the same pump wavelength and stated fluence; fluence and temperature dependence; a time-resolved measurement of the optical-phonon population; calculated or measured phonon lifetimes.

### 3.2 Major

#### I-3: The contacts are not characterised, so drift in a built-in field is not excluded (A-01, A-02, C-03, D-01)

The contacts are called Ohmic and free of built-in fields without a current-voltage curve, barrier height or any interface measurement (A-01, A-02). The paper's ref. [20] (C-003) describes disorder and Fermi-level pinning as typical of metal-semiconductor interfaces. The control (C-03) compares MoS2/Au with WSe2/Au, a different semiconductor, and that device is not described in the Methods. A photovoltaic current in a built-in field at the contact has a fixed sign, arises only near the contact and is insensitive to a small applied bias, so position and bias independence do not exclude it. What stands of D-01 is narrower: channel transit and bias-driven drift are excluded. Resolved by current-voltage curves with temperature, a same-material contact control, and gate-dependent photocurrent (all data are at Vgate = 0).

#### I-4: Bias independence of the fast lifetime is not shown (C-09)

The text says the fast component's lifetime is unchanged by bias and cites Fig. 3c-f. The caption of Fig. 3e says it plots response time; its axis is "PTE Current (pA)". No panel shows a lifetime against bias. The fast components drawn at +0.3 V and −0.3 V decay with constants of about 39 ps and about 20 ps (read from Fig. 3a and 3c), and the fit at −0.3 V misses the data by up to 40 pA (C-10). Resolved by the fitted fast lifetime with uncertainty at each bias.

#### I-5: "Intrinsic" response and "3-dB" bandwidth (A-04, B-03)

No instrument response or device RC estimate shows that the decay is intrinsic to the interface; a 10 kΩ resistance with 5 fF gives 50 ps (both values assumed, A-04). The bandwidths are read at half amplitude in Fig. 1c, which is a 6 dB point in electrical terms (some detector work calls it the optical 3-dB point; the paper states no criterion). Under either reading they do not follow from the lifetimes: 14.2 ps implies 11.2 GHz (at 0.707) or 19.4 GHz (at 0.5), not 7.5 GHz; 48.5 ps implies 3.3 or 5.7 GHz against the reported 4.4 GHz. The spectral point spacing of 0.7 GHz implies a 1.4 ns record or zero padding that is not described. Resolved by the instrument response, a device RC estimate, and a stated criterion and procedure with uncertainties.

#### I-6: The MoSe2 comparison does not isolate the phonon spectrum (E-09)

One MoSe2/Ag device is compared with one MoS2/Au device. They differ in metal and in unstated thickness, while thickness alone moves the MoS2 lifetime from 29 to 70 ps. No pump-probe data on MoSe2 are shown. The supporting statements rest on references that do not treat MoSe2 (E-07) or cannot be found (E-08). Resolved by matched devices of both materials with both measurements.

#### I-7: Prior time-domain work is in the reference list but not acknowledged (F-03)

The Introduction says the questions addressed "have remained elusive due to the lack of direct time-domain experimental interrogation". The paper's refs. [7] (C-001) and [15] (C-002) are time-resolved photocurrent or photovoltage measurements on TMDC devices, reporting 3 to 5 ps and 5.5 ps. Ref. [7] reports bandwidths up to 300 GHz for metal-MoS2 detectors on monolayer MoS2, forty to seventy times the values here, and is cited in the Introduction for microsecond to millisecond response (F-02). Resolved by comparing results and interpretation with those two works.

## 4. Minor and cosmetic points

- A-03: "sub-picosecond temporal resolution" is not shown; the switch lifetime is "<2 ps" and the traces rise in 5 to 7 ps.
- B-04: cold-carrier diffusion over 1 µm at 10 to 100 cm²V⁻¹s⁻¹ takes 4 to 39 ns, not hundreds of picoseconds; the error favours the paper's contrast.
- C-01: the Schottky trace is shown to 350 ps only; "nanosecond tails" are not shown.
- C-02: the Ohmic traces are not "free of slow drift tails"; a level near 10% of the peak persists to 350 to 400 ps (Figs. 2b, 2c).
- C-04: the peak current does not fall exponentially with distance; Fig. 2c (85 pA) and Fig. 2d (12 pA) disagree at +4 µm; the text gives a scan of ±4 µm and the panels show ±5 and ±6 µm.
- C-10: the two-component fit function and its parameters are not given.
- E-01: the gap value of about 1.0 THz is not in ref. [5]; C-005 gives 1.47 THz for bulk MoS2.
- E-07, E-08: statements about MoSe2 cite sources that do not treat it or cannot be found.
- F-01: ref. [5] gives an intrinsic mobility near 410 cm²V⁻¹s⁻¹, not 10 to 100.
- F-02: ref. [7] is cited for slow response and reports a picosecond response.
- F-05: responsivity, efficiency and noise are not reported.
- Figure references: the text cites a phonon dispersion in "Fig. 4a" and a "Fig. 4d"; Fig. 4 has three panels and no dispersion. The lifetime against position is in the inset of Fig. 2c, not Fig. 2d.
- Reference list: titles of [22], [24] and [25] differ from the records; [23] has one author and is cited "et al.".
- B-02, C-05, C-08: Supported, with no uncertainties or device counts given.

## 6. References

- [7] (C-001), full text: contradicts its use for slow response (F-02); it is prior time-domain work on metal-MoS2 junction photodetectors (monolayer MoS2) and supplies the lifetime-limited explanation.
- [5] (C-004), full text of the arXiv version: supports in part. A phonon gap in MoS2 exists; the mobility it gives is 410 cm²V⁻¹s⁻¹; it has no gap value and nothing on MoSe2.
- [20] (C-003), abstract: supports in part; pinning-free contacts are shown for laminated, not evaporated, metal.
- [15] (C-002), abstract: itself a time-domain measurement of carrier extraction.
- [14], [21], [28]: could not be found as cited. Crossref has no article with any of the three titles, and OpenAlex lists none at the stated journal, volume and first page. Nearest records for [14] and [21] are C-007 (graphene) and C-008 (a perovskite, in another journal). These three carry the super-diffusion premise and the MoSe2 cooling statement.
- [23] (C-009), abstract: supports in part. It derives the lifetime of an optical phonon decaying into two acoustic phonons; it does not treat MoS2 or a gap that impedes the channel.
- All other records exist; no notices were found on any.

## 7. Methods

- On-chip sampling: appropriate and fast enough for the decays reported; instrument response, device RC, spot size, fluence and power dependence are missing. If the focus is diffraction limited, the fluence is of order 1 mJ/cm².
- Contacts: fabrication is described; no electrical characterisation of any device.
- Position scan: the right experiment; the spot size, the signal on gold and a disagreement between panels limit it.
- Fitting and FFT: none of the four procedures is specified; lifetimes and bandwidths are mutually inconsistent for MoSe2/Ag; the choice of bi-exponential component in Fig. 4 is unstated.
- Transient reflectance: standard and shown with fits; the assignment to phonon scattering and the matching of conditions with the photocurrent experiment are not established.
- Replication: one device or flake per result; no device counts; error bars only on τPTE in Fig. 4c.
- Data: available on request only.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that addresses the Critical findings.

1. For each flake in Fig. 4: both fitted optical time constants and amplitudes with uncertainties, the photocurrent transient of the same flake, and both experiments at the same pump wavelength and stated fluence (I-2).
2. A direct test of transport: decay time against channel length at fixed spot, or spatiotemporal imaging; together with the spot size and a null with the pump on metal away from the flake (I-1).
3. Fluence, temperature and photon-energy dependence of the photocurrent decay, compared with the carrier lifetime (I-1, I-2).
4. Current-voltage curves with temperature for every device, and gate-dependent zero-bias photocurrent (I-3).
5. Instrument response and device RC; the FFT criterion and record (I-5).
6. Fast-component lifetime with uncertainty at each bias (I-4).
7. Matched MoS2 and MoSe2 devices, with pump-probe on both (I-6).
8. Correct details for refs. [14], [21] and [28]; a discussion of refs. [7] and [15] (I-1, I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: parasitic delays eliminated, intrinsic response captured | established in part |
| B-02: lifetimes of 48.5 ps and 14.2 ps | established |
| B-03: intrinsic 3-dB bandwidths of 4.4 and 7.5 GHz | established in part |
| C-05: lifetime constant across the position scan | established |
| C-08: fast component polarity and amplitude independent of bias | established |
| D-01: drift-limited transport ruled out | established in part |
| D-02: hot-carrier super-diffusion is the mechanism | not established |
| E-05: electrical lifetime tracks the phonon lifetime | established in part |
| E-06: phonon bottleneck is the rate-limiting step | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Evaporated contacts are Ohmic | 2 | Unsupported | Major | High |
| A-02 | No built-in fields at the contacts | 2 | Unsupported | Major | Medium |
| A-03 | Sub-picosecond resolution | 1 | Unsupported | Minor | Medium |
| A-04 | Intrinsic response, parasitics removed | 2 | Partially Supported | Major | Medium |
| A-05 | Laser source, sampling experiment | 1 | Supported | none | High |
| A-06 | Laser source, pump-probe | 1 | Supported | none | High |
| B-01 | Fast rise, exponential decay | 1 | Supported | none | High |
| B-02 | Lifetimes 48.5 ps and 14.2 ps | 2 | Supported | none | Medium |
| B-03 | 3-dB bandwidths 4.4 and 7.5 GHz | 2 | Partially Supported | Major | High |
| B-04 | Cold diffusion takes hundreds of ps | 1 | Partially Supported | Minor | High |
| B-05 | GHz response shows hot-carrier transport | 3 | Unsupported | Major | High |
| C-01 | Schottky devices show long tails | 1 | Partially Supported | Minor | High |
| C-02 | Ohmic devices free of slow tails | 1 | Partially Supported | Minor | High |
| C-03 | No barrier verifies decoupling from drift | 2 | Unsupported | Major | High |
| C-04 | Peak current falls exponentially | 1 | Partially Supported | Minor | High |
| C-05 | Lifetime constant with position | 2 | Supported | none | Medium |
| C-06 | No channel-length-dependent transit | 2 | Supported | none | Medium |
| C-07 | Slow component linear in bias | 1 | Supported | none | Medium |
| C-08 | Fast polarity and amplitude bias-independent | 2 | Supported | none | Medium |
| C-09 | Fast lifetime bias-independent | 2 | Unsupported | Major | Medium |
| C-10 | Two-component decomposition | 1 | Partially Supported | Minor | High |
| D-01 | Drift-limited transport ruled out | 2 | Partially Supported | Major | Medium |
| D-02 | Hot-carrier super-diffusion identified | 3 | Unsupported | Critical | Medium |
| D-03 | Dhot an order of magnitude above Dcold | 2 | Unsupported | Major | Medium |
| E-01 | Phonon gap of about 1.0 THz in MoS2 | 1 | Partially Supported | Minor | Medium |
| E-02 | Gap impedes Klemens decay | 2 | Unsupported | Major | Medium |
| E-03 | Pump-probe on three thicknesses | 1 | Supported | none | High |
| E-04 | τph-ph varies with thickness | 2 | Partially Supported | Major | Medium |
| E-05 | τextraction tracks τph-ph | 2 | Partially Supported | Major | Medium |
| E-06 | Phonon bottleneck is rate-limiting | 3 | Unsupported | Critical | Medium |
| E-07 | Narrower gap in MoSe2 | 1 | Unsupported | Minor | Medium |
| E-08 | Faster cooling in MoSe2 | 2 | Unsupported | Minor | Medium |
| E-09 | MoSe2 corroborates the framework | 2 | Unsupported | Major | High |
| F-01 | Mobility typically 10 to 100 | 1 | Partially Supported | Minor | High |
| F-02 | Typical detectors respond in µs to ms | 1 | Partially Supported | Minor | High |
| F-03 | No prior time-domain interrogation | 2 | Contradicted | Major | Medium |
| F-04 | Phonon engineering paradigm | 3 | Unsupported | Major | High |
| F-05 | Multi-GHz, zero bias, low dark current | 2 | Partially Supported | Minor | Medium |

Counts: 9 Supported, 14 Partially Supported, 14 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Nature Communications 6, 8831 (2015); the paper's ref. [7] | full_text | confirmed |
| C-002 | Massicotte et al., Nature Nanotechnology 11, 42 (2016); ref. [15] | abstract | confirmed |
| C-003 | Liu et al., Nature 557, 696 (2018); ref. [20] | abstract | confirmed |
| C-004 | Kaasbjerg et al., Physical Review B 85, 115317 (2012); ref. [5] | full_text | confirmed |
| C-005 | Molina-Sánchez and Wirtz, arXiv:1109.5499 (2011) | full_text | confirmed |
| C-006 | Nie et al., ACS Nano 8, 10931 (2014); ref. [25] | abstract | confirmed |
| C-007 | Block et al., Nature Nanotechnology 16, 1195 (2021); nearest record to ref. [14] | abstract | confirmed |
| C-008 | Sung et al., Nature Physics 16, 171 (2020); nearest record to ref. [21] | abstract | confirmed |
| C-009 | Klemens, Physical Review 148, 845 (1966); ref. [23] | abstract | confirmed |

## Appendix C: Limits of this review

- References [14], [21] and [28] could not be found as cited, so what they report could not be read. The review does not conclude that no such works exist, only that the records as printed were not found in Crossref or OpenAlex.
- Not opened: [6], [8], [9], [10], [12], [16], [18], [24], [27]. Statements in the claim blocks that mention these say so. No verdict rests on an unopened source.
- C-002, C-003, C-006, C-007, C-008 and C-009 were read as abstracts only (C-009 in the verification phase, from the OpenAlex record).
- The top of the acoustic branches in MoS2 used in E-02 (about 240 cm⁻¹) is derived from two values in C-005 (a mode at 289 cm⁻¹ and a 49 cm⁻¹ gap) and not read directly from its dispersion; the optical penetration depth of gold used in D-02 is a recalled textbook value. Both are marked in the blocks and should be checked by a specialist.
- Values read from figures carry the reading uncertainties stated; the figures are raster images. The bi-exponential constants quoted for Fig. 4a come from ten digitised points per curve and are indicative only; the 1/e times are more robust.
- No raw data, supplementary material or code were available. One device or flake is shown per result, so nothing can be said about reproducibility.
- This is an AI-assisted draft for a qualified person to check; no person has checked it.
