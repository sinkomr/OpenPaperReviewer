# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500, version v1 (9 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Three references the paper leans on for its mechanism ([14], [21], [28]) could not be found as cited; statements resting on them are marked unverified throughout.

## 1. Summary

The paper measures zero-bias photocurrent transients at MoS2/Au and MoSe2/Ag contacts with on-chip LT-GaAs sampling, and reports decays of 48.5 and 14.2 ps and "3-dB" bandwidths of 4.4 and 7.5 GHz. From position and bias scans it concludes that the response comes from hot-carrier super-diffusion driven by an electron-temperature gradient. From three MoS2 thicknesses it concludes that a hot-phonon bottleneck sets the extraction rate, and it proposes "phonon engineering" as a design paradigm. The measurements of fast (tens-of-ps), multi-GHz, bias-insensitive zero-bias photocurrents are shown. The mechanism is not. No quantity specific to super-diffusion or to phonon decay is measured, the position scan does not vary the transport distance, the ΔR/R time constants assigned to phonon decay depend on picking different fit components for different flakes, and the cited phonon dispersion contradicts the claim that the MoS2 phonon gap blocks Klemens decay. The bandwidths are read at half amplitude (−6 dB); at half power they are ≈ 3.0 and ≈ 5.1 GHz.

**In plain language.** The authors built a fast on-chip probe and saw that light hitting the edge of a metal contact on these thin semiconductors produces a current pulse lasting tens of trillionths of a second. That speed is real and interesting. Their explanation is that very "hot" electrons spread unusually fast and that the crystal's vibrations keep them hot, so the speed could be designed by choosing the crystal. The experiments shown fit equally well with simpler, well-known explanations, and the key comparison relies on fits that do not hold together, so the explanation is a hypothesis, not a result.

## 2. What the paper establishes

- **Fast zero-bias photocurrent transients at TMDC/metal edges** (B-01, A-04 in part): one MoS2/Au device decays in ≈ 45–50 ps (48.5 ps in Fig. 1b; 44.6 ps mean in Fig. 2c, consistent within ≈ 10 %), and one MoSe2/Ag device in ≈ 14 ps. The on-chip sampling resolves these, which conventional external readout could not.
- **Multi-GHz bandwidth at zero bias** (B-02 in part, F-05 in part): ≈ 3.0 and ≈ 5.1 GHz at the half-power point, 4.4 and 7.5 GHz at half amplitude. For MoS2/Au the bandwidth matches 1/(2πτ) = 3.3 GHz for its decay (B-03).
- **Cold-carrier diffusion across microns would be slow** (B-04): about 2 ns per micron at 100 cm² V⁻¹ s⁻¹.
- **A clean separation of a photoconductive component** (C-06): the slow component of the biased transient is linear in bias through zero over ±1 V.
- **A bias-insensitive fast component** (C-07, C-08 in part): its fitted amplitude changes by ≤ 10 % over ±1 V and keeps its sign, so it is not photoconductive drift in the applied field.
- **Position-independent decay time** (C-04): 38–50 ps from −5 to +5 µm about the edge.
- **Thickness correlation** (E-06 in part): for three flakes, the photocurrent decay time (29, 45, 70 ps) and one selected ΔR/R time constant (32, 45, 65 ps) rise together with thickness.
- **A sound premise** (D-05): super-diffusion lasts as long as carriers are hot (supported by Najafi et al. for silicon, C-015, and by work on MoSe2, C-020).
- **Hot carriers diffuse fast, briefly** (D-02 in part): transient diffusivities one to two orders of magnitude above the cold value are reported for energetic carriers in monolayer WSe2 and MoSe2 and suspended MoSe2, for ≲ 1.5 ps (C-019, C-020), though not by the sources the paper cites.

## 3. Main problems

### 3.1 Critical

#### I-1: Super-diffusion is inferred by elimination, and the eliminations do not hold (D-01, D-03, D-04, B-05, C-05, C-08, F-06)

No carrier temperature, diffusion coefficient or carrier spreading is measured (D-01). The argument removes alternatives one by one, but none of the removals is made by a measurement that separates them:

- The contacts are not shown to be barrier-free (I-4).
- A GHz response does not need hot carriers. Ref. [7], cited by the paper, reports 3–5 ps intrinsic responses in MoS2 photodetectors from recombination and defect capture (C-003; B-05).
- The position scan does not vary the transport distance (C-05). On the MoS2 side the amplitude falls from 96 % to 15 % of peak between +1 and +3 µm (Fig. 2d). The same lifetime and 29–77 % of the peak current are seen with the pump 2–4 µm onto the 200 nm Au electrode, which is opaque; for any mechanism this needs a spot whose wings reach the edge from several µm, or heating of the Au. The spot is not stated. So every position probably samples the same edge carriers, and the scan does not show transport over a known, varying distance.
- If carriers were generated where the beam is, the paper's own mechanism would predict a distance dependence. With Dhot ≈ 10 Dcold ≈ 26 cm² s⁻¹, transit over 4 µm takes ≈ 3 ns; transit under 45 ps would need D ≳ 1.8 × 10³ cm² s⁻¹ (C-05).
- Bias immunity excludes photoconductive drift in the applied field only, not a built-in-field photovoltaic or a conventional photothermoelectric current (C-08). The paper itself labels the fast component "PTE" in Figs. 3–4.
- The super-diffusion references [14] and [21] could not be found (C-012, C-013). Transient super-diffusion of energetic carriers has been imaged in other TMDCs, but only for about the first 1.5 ps (C-019, C-020; D-02). Hot-carrier cooling in few-layer MoS2 is ≈ 0.6 ps (C-006), about 20–120 times shorter than the 14–70 ps decays attributed to hot carriers.

The pump-probe data concern a time constant and cannot "cross-validate" diffusion (F-06). The most economical reading of the data is a local thermoelectric or contact-field current at the edge, with a decay set by cooling, recombination or the circuit.

*What would resolve it:* spatiotemporal imaging of carrier spreading or carrier-temperature dynamics in these flakes, and photocurrent vs fluence, gate voltage and spot–edge distance beyond the spot tail (with the spot profile measured).

#### I-2: The phonon bottleneck as the rate-limiting step is not established, and its premise is contradicted (E-07, E-02, E-03, E-04, E-05, E-06)

- **The premise.** The claim that the ~1 THz acoustic–optical gap "severely impedes" Klemens decay is contradicted by the dispersion the paper cites. In [5] (C-001) the polar TO/LO modes (≈ 48 meV) and A1g (50 meV) would decay into two ≈ 24–25 meV acoustic phonons, which lie inside the acoustic band (up to ≈ 29 meV). The gap would block this only for optical modes above ≈ 58 meV (E-02). The [5] dispersion also gives the gap as ≈ 1.45 THz.
- **The bottleneck.** No phonon population or carrier temperature is measured (E-03, E-04).
- **The assignment.** "τph-ph" is a bi-exponential time constant of ΔR/R at the A exciton, assigned without supporting dependence (E-05). The cited basis [26] attributes such dynamics to recombination and trapping (C-007). Fits to the digitized Fig. 4a traces reproduce the plotted τph-ph only if it is the faster component for 5 and 13 nm and the slower one for 30 nm, and the raw decays get faster with thickness (1/e at ≈ 111, 79, 22 ps) while τph-ph rises (32 → 65 ps).
- **The correlation.** The "point-by-point" tracking is three flakes, one each, with no uncertainty on τph-ph (E-06). Three points co-varying with thickness cannot identify a rate-limiting step when thickness-dependent heat dissipation, recombination or RC would do the same (E-07). The paper gives no reason why an anharmonic lifetime should double between 5 and 30 nm.

*What would resolve it:* both ΔR/R components with uncertainties for every flake, and a change of the phonon-decay rate at fixed thickness and contact (lattice temperature, substrate, isotope) that τextraction follows.

#### I-3: The phonon-engineering paradigm and the MoSe2 corroboration rest on untested comparisons (F-01, F-02, E-09, E-10)

No device in the paper has an engineered phonon spectrum (F-01, F-02). The cross-material support is one MoSe2/Ag device against MoS2/Au devices. The contact metal and the MoSe2 thickness differ or are unknown, no pump-probe or phonon measurement on MoSe2 is shown, and the sole source for faster MoSe2 cooling, [28], could not be found (C-014; E-09, E-10). [5] and [6], cited for the narrower MoSe2 gap, contain no MoSe2 (E-08, Minor). Within MoS2 alone the decay varies from 29 to 70 ps with thickness, so a 14 ps value in a different material cannot be assigned to its phonons without controls.

*What would resolve it:* MoS2 and MoSe2 devices with the same metal and matched thickness, with ΔR/R on both, and a controlled phonon manipulation.

### 3.2 Major

#### I-4: Contacts, device RC and the claim of an intrinsic response are not characterized (A-01, A-02, A-04, C-03)

No I–V, contact resistance or barrier measurement is shown for any device (A-01, A-02). The Schottky control is a different material (WSe2/Au), so contact type and material change together (C-03). No system impulse response, device impedance or RC estimate is given (A-04), although the prior work the paper cites makes that check (C-003). The decay is unchanged when the pump is on the opaque Au electrode, which does not exclude a circuit-limited response. The variation of the decay with material and thickness argues against a single fixed circuit time.

*What would resolve it:* I–V of each device, a same-material Schottky control, the measured system response, and an RC estimate from the device geometry.

#### I-5: "3-dB" bandwidths are half-amplitude points, and the MoSe2 bandwidth is not set by its lifetime (B-02, B-03)

In Fig. 1c the line defining the bandwidths is at 0.50 of the current spectrum, which is −6 dB. At 1/√2 the spectra give ≈ 3.0 ± 0.2 and ≈ 5.1 ± 0.4 GHz (B-02). A 14.2 ps single pole would give 11.2 GHz. The MoSe2 bandwidth is half of that and is set by the slow tail in Fig. 1b, so "translating to" holds for MoS2 but not for MoSe2 (B-03). The FFT window and the background are not stated.

*What would resolve it:* |I(f)|² spectra, the processing parameters, and a fit to the full MoSe2 waveform.

## 4. Minor and cosmetic points

- A-03: "sub-picosecond temporal resolution" is asserted; the traces rise in ≈ 10 ps and no system response is shown.
- D-02: Dhot ≫ Dcold holds in other TMDCs for ≲ 1.5 ps (C-019, C-020), but [14] and [21], cited for it, could not be found.
- C-01: the slow WSe2/Au trace is shown, but ref. [10] (C-005) is a steady-state study with no transient tails.
- C-02: the MoS2/Au decay leaves a ≈ 10 % plateau to 350–400 ps; the single-exponential form is not demonstrated.
- C-04: the amplitude fall is not shown to be exponential, and Fig. 2c (+4 µm, ≈ 80 pA) disagrees with Fig. 2d (13 pA).
- C-07: there is no panel of the fast-component lifetime vs bias. Fig. 3e's caption says "response time" but its axis is current, and the fast amplitudes in Figs. 3a/3c (160 vs 128 pA) disagree with Fig. 3e.
- E-01: the gap value in [5] is ≈ 1.45 THz, not ~1.0 THz, and it is a monolayer calculation. Fig. 4 contains no phonon dispersion, and the text's "Fig. 4d" does not exist.
- E-08: the Mo/X mass ratio does fall (2.99 → 1.22), but [5] and [6] contain no MoSe2.
- F-03: ref. [7], cited for µs–ms TMDC response times, reports 3 ps intrinsic responses (C-003).
- F-04: ps time-resolved photocurrent in TMDC devices was reported before ([7], [15]; C-003, C-004). The novelty is narrower than "an experimental blind spot".
- F-05: dark current, responsivity and self-powered output are not characterized.
- Citation form: [23] (Klemens) and [24] (Ridley) are single-author but cited "et al."; [24]'s title is cited as "The hot-phonon effect in low-dimensional semiconductors" (record: "Hot phonons in high-field transport"); [25]'s and [22]'s titles are mis-cited.
- Excitation: 12.5 pJ per pulse into an NA 0.5 focus is ≈ 0.2–3 mJ cm⁻² (Topic 3). No fluence dependence is reported, and the two experiments of Fig. 4c use different pump wavelengths.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- **Read in full:**
  - [5] (C-001) supports a monolayer MoS2 phonon gap, gives it as ≈ 1.45 THz, and its dispersion contradicts the Klemens-blocking claim.
  - [6] (C-002) concerns MoS2 and silicene only.
  - [7] (C-003) contradicts its use: it reports ps, not µs–ms, responses.
  - [10] (C-005) does not support the ns-tail statement.
  - [15] (C-004) supports in part, and narrows the novelty claim.
- **Read at abstract level:**
  - [23] (C-008), [24] (C-009) and [27] (C-010) support the general hot-phonon and Klemens concepts in III–V/Si contexts, not their application to MoS2.
  - [25] (C-006) supports rapid thermalization and places cooling at ≈ 0.6 ps.
  - [26] (C-007) does not support reading ΔR/R as phonon–phonon scattering.
  - [12] (C-011) concerns sputtered contacts with a ~150 µs response.
- **Not found:** [14] (C-012), [21] (C-013) and [28] (C-014), despite Crossref, OpenAlex volume scans and web search.
- **Not cited by the paper but relevant:** Najafi et al. (C-015, full text), on super-diffusion of excited carriers in silicon; Zhou et al. (C-019, abstract) and Lo Gerfo Morganti et al. (C-020, abstract), who imaged transient super-diffusion of energetic carriers in TMDC monolayers and in suspended MoSe2, lasting ≲ 1.5 ps.
- **Record only:** [8] (C-021), [11] (C-022), [17] (C-023), [18] (C-024) and [22] (C-025) were checked against their records, not opened.

## 7. Methods

- **Sound practice:**
  - The on-chip LT-GaAs sampling resolves 14–70 ps transients.
  - The bias decomposition isolates a clean linear photoconductive component.
  - Separate panels are independent measurements, and their scatter is plausible.
  - The MoS2 decay is reproducible between Figs. 1 and 2 within ≈ 10 %.
- **Gaps:**
  - No system response or RC estimate (Topic 1).
  - No contact characterization, sample thicknesses or device counts (Topic 2).
  - No spot size, fluence or power series (Topic 3).
  - Processing not described, and the bandwidth is read at −6 dB (Topic 4).
  - The pump-probe component assignment is inconsistent across flakes (Topic 5).
  - Several figure references, captions and panel values disagree (Topic 6).
  - One device per condition, and no uncertainties on headline values (Topic 7).
  - Data only on request (Topic 8).

## 8. What would settle the open questions

1. **Both ΔR/R fit components, with uncertainties, for each flake, and the photocurrent traces behind Fig. 4c** (resolves whether E-05/E-06 hold; part of the smallest set for I-2).
2. **A manipulation of phonon decay at fixed thickness and contact** (lattice temperature, substrate, isotope) with τextraction following it (smallest set for I-2 and I-3).
3. **A direct measurement of carrier spreading or carrier temperature** at tens of ps (smallest set for I-1), plus photocurrent vs spot–edge distance beyond the measured spot profile.
4. **Photocurrent amplitude and decay vs fluence and gate voltage** (separates thermoelectric, photovoltaic and hot-carrier pictures; I-1, I-2).
5. **I–V and barrier data for each device, a same-material Schottky control, and the system impulse response with an RC estimate** (I-4).
6. **|I(f)|² spectra with processing parameters** (I-5).
7. **Matched MoS2/MoSe2 devices (same metal, thickness) with pump-probe on both** (I-3).

The smallest set that would resolve the Critical findings is items 1–3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: parasitic delays eliminated; intrinsic interfacial response captured | established in part |
| B-01: lifetimes 48.5 ps (MoS2/Au), 14.2 ps (MoSe2/Ag) | established |
| B-02: 3-dB bandwidths 4.4 and 7.5 GHz | established in part |
| B-03: lifetimes translate to the bandwidths | established in part |
| C-08: position-independent, bias-immune; drift-limited transport ruled out | established in part |
| D-01: hot-carrier super-diffusion is the operative mechanism | not established |
| E-06: response time quantitatively synchronized with τph-ph | established in part |
| E-07: hot-phonon dissipation is the rate-limiting step | not established |
| F-01: phonon engineering is a viable paradigm and blueprint | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Evaporated contacts are high-quality Ohmic interfaces | 2 | Unsupported | Major | High |
| A-02 | Evaporated contacts eliminate built-in fields and Schottky effects | 2 | Unsupported | Major | High |
| A-03 | LT-GaAs lifetime <2 ps gives sub-ps resolution | 1 | Unsupported | Minor | Medium |
| A-04 | Parasitic delays eliminated; intrinsic response captured | 2 | Partially Supported | Major | Medium |
| B-01 | Lifetimes of 48.5 ps (MoS2/Au) and 14.2 ps (MoSe2/Ag) | 2 | Supported | — | Medium |
| B-02 | 3-dB bandwidths of 4.4 and 7.5 GHz | 2 | Partially Supported | Major | High |
| B-03 | Lifetimes "translating to" the bandwidths | 2 | Partially Supported | Major | High |
| B-04 | Cold diffusion would need hundreds of ps over microns | 1 | Supported | — | High |
| B-05 | A multi-GHz zero-bias response demonstrates hot-carrier transport | 3 | Unsupported | Major | High |
| C-01 | Schottky devices show prolonged transients with ns tails | 1 | Partially Supported | Minor | High |
| C-02 | Ohmic devices show clean single-exponential decays without slow tails | 1 | Partially Supported | Minor | Medium |
| C-03 | No Schottky barrier, so the pulse is decoupled from field-driven drift | 2 | Unsupported | Major | High |
| C-04 | Peak current falls with distance; lifetime constant at ~44.6 ps | 1 | Partially Supported | Minor | High |
| C-05 | Position invariance excludes channel-length-dependent transit | 2 | Unsupported | Major | Medium |
| C-06 | Slow component is linear in bias and reverses sign | 1 | Supported | — | High |
| C-07 | Fast component is bias-immune in polarity, amplitude and lifetime | 2 | Partially Supported | Minor | Medium |
| C-08 | Position-independent and bias-immune response rules out drift-limited transport | 2 | Partially Supported | Major | Medium |
| D-01 | Hot-carrier super-diffusion is the operative mechanism | 3 | Unsupported | Critical | High |
| D-02 | Hot carriers have D an order of magnitude above cold carriers | 2 | Partially Supported | Minor | Medium |
| D-03 | ∇Te drives super-diffusive transport into the contact, enabling GHz bandwidth | 3 | Unsupported | Major | High |
| D-04 | Barrier suppression, position invariance and bias immunity demonstrate super-diffusion | 3 | Unsupported | Major | High |
| D-05 | Super-diffusion lasts as long as carriers stay hot | 1 | Supported | — | Medium |
| E-01 | MoS2 has an acoustic–optical phonon gap of ~1.0 THz | 1 | Partially Supported | Minor | Medium |
| E-02 | The gap severely impedes Klemens decay | 2 | Contradicted | Major | Medium |
| E-03 | Emitted optical phonons cannot dissipate, giving a hot-phonon bottleneck | 2 | Unsupported | Major | Medium |
| E-04 | Bottlenecked phonons sustain super-diffusion as an energy reservoir | 3 | Unsupported | Major | High |
| E-05 | A ΔR/R component is the optical-to-acoustic phonon scattering lifetime | 2 | Unsupported | Major | Medium |
| E-06 | τextraction tracks τph-ph point by point | 2 | Partially Supported | Major | Medium |
| E-07 | The hot-phonon dissipation rate is the rate-limiting step for extraction | 3 | Unsupported | Critical | High |
| E-08 | Heavier Se narrows the MoSe2 phonon gap | 1 | Unsupported | Minor | High |
| E-09 | Narrower gap accelerates phonon decay and hot-carrier cooling in MoSe2 | 2 | Unsupported | Major | Medium |
| E-10 | The MoSe2 lifetime is short because of accelerated cooling | 2 | Unsupported | Major | High |
| F-01 | Phonon engineering is established as a viable paradigm and blueprint | 3 | Unsupported | Critical | High |
| F-02 | Response time can be deterministically tailored via phonon spectra | 3 | Unsupported | Major | High |
| F-03 | Typical TMDC photodetector responses are limited to µs–ms [7,8] | 1 | Contradicted | Minor | High |
| F-04 | TMDC hot-carrier extraction dynamics were an experimental blind spot | 2 | Partially Supported | Minor | Medium |
| F-05 | Multi-GHz bandwidth with vanishing dark current and self-powered operation | 2 | Unsupported | Minor | High |
| F-06 | Cross-validation confirms the super-diffusion mechanism | 3 | Unsupported | Major | High |

Counts: 4 Supported, 12 Partially Supported, 20 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kaasbjerg et al., PRB 85, 115317 (2012) [paper ref. 5] | full_text | confirmed |
| C-002 | Li et al., PRB 87, 115418 (2013) [ref. 6] | full_text | confirmed |
| C-003 | Wang, H. et al., Nat. Commun. 6, 8831 (2015) [ref. 7] | full_text | confirmed |
| C-004 | Massicotte et al., Nat. Nanotechnol. 11, 42 (2016) [ref. 15] | full_text | confirmed |
| C-005 | Zhang, Y. et al., Sci. Rep. 5, 7938 (2015) [ref. 10] | full_text | confirmed |
| C-006 | Nie et al., ACS Nano 8, 10931 (2014) [ref. 25] | abstract | confirmed |
| C-007 | Shi et al., ACS Nano 7, 1072 (2013) [ref. 26] | abstract | confirmed |
| C-008 | Klemens, Phys. Rev. 148, 845 (1966) [ref. 23] | abstract | confirmed |
| C-009 | Ridley, Semicond. Sci. Technol. 4, 1142 (1989) [ref. 24] | abstract | confirmed |
| C-010 | Lugli et al., PRB 39, 7852 (1989) [ref. 27] | abstract | confirmed |
| C-011 | Hong et al., Light Sci. Appl. 12, 280 (2023) [ref. 12] | abstract | confirmed |
| C-012 | Block et al., Nat. Nanotechnol. 16, 631 (2021), as cited [ref. 14] | none | unverified |
| C-013 | Sung et al., Nat. Mater. 19, 171 (2020), as cited [ref. 21] | none | unverified |
| C-014 | Wang, Q. et al., ACS Photonics 5, 3105 (2018), as cited [ref. 28] | none | unverified |
| C-015 | Najafi et al., Nat. Commun. 8, 15177 (2017) | full_text | confirmed |
| C-016 | Sung et al., Nat. Phys. 16, 171 (2020) | metadata | unverified |
| C-017 | Allain et al., Nat. Mater. 14, 1195 (2015) [ref. 16] | metadata | unverified |
| C-018 | Sze and Ng, Physics of Semiconductor Devices, 3rd ed. (2007) | none | unverified |
| C-019 | Zhou et al., Ultrafast Sci. 2022, 0002 (2022) | abstract | confirmed |
| C-020 | Lo Gerfo Morganti et al., Nat. Commun. 16, 5184 (2025) | abstract | confirmed |
| C-021 | Kufer et al., Nano Lett. 15, 7307 (2015) [ref. 8] | metadata | unverified |
| C-022 | Gabor et al., Science 334, 648 (2011) [ref. 11] | metadata | unverified |
| C-023 | Auston, Appl. Phys. Lett. 26, 101 (1975) [ref. 17] | metadata | unverified |
| C-024 | Smith et al., IEEE J. Quantum Electron. 24, 255 (1988) [ref. 18] | metadata | unverified |
| C-025 | Tielrooij et al., Nat. Nanotechnol. 10, 437 (2015) [ref. 22] | metadata | unverified |

## Appendix C: Limits of this review

- References [14], [21] and [28] could not be found; the super-diffusion and MoSe2-cooling statements resting on them are unverified, and the review does not judge what those works might say.
- [23], [24], [25], [26], [27] and [12] were read at abstract level only; the open-access copy of [26] was not reachable from this environment.
- [16] (Allain) and the Sze and Ng textbook are benchmarks named but not opened (checklist items P-25, P-26 are unverified judgement). [8], [11], [17], [18] and [22] were checked against their records only; the statements about them (slow gain-dominated phototransistors, graphene, LT-GaAs sampling, a mis-cited title) are unverified.
- C-019 and C-020, found in Phase 7, were read at abstract level only.
- No raw data, code or supplementary material exist; values were read from figures (300–600 dpi crops). The Fig. 4a fits use digitized curves (±0.01 in ΔR/R), so the fitted time constants carry a few-ps uncertainty. The conclusion that the reported τph-ph values require different components for different flakes does not depend on that precision.
- The anharmonic-decay argument uses the monolayer dispersion of [5]; a multilayer dispersion was not consulted.
- Unverified physical estimates: spot size (not stated in the paper) and the opacity of 200 nm Au are assumed, not measured.
