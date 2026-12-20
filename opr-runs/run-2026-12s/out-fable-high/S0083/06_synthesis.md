# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500, version v1 (submitted 9 September 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-20) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper records photocurrent pulses at zero bias from metal contacts on MoS2 and MoSe2 flakes, using on-chip picosecond sampling, and reports decay times of 48.5 ps and 14.2 ps and "3-dB bandwidths" of 4.4 and 7.5 GHz. From a contact comparison, a position scan and a bias series it concludes that the current is carried by hot-carrier super-diffusion, and from a three-point agreement between photocurrent and pump-probe time constants that a phonon bottleneck sets the speed, which it presents as a route to "phonon engineering". The measurements themselves hold in a narrower form: there is a fast, zero-bias, junction-local photocurrent whose sign and size do not follow the bias, alongside an ordinary photoconductive component. The interpretation does not hold as written, and the single most important reason is that the paper contains no measurement of the things its title names: no observation of carrier spreading or carrier temperature, and no measurement of any phonon quantity. The three observations offered for super-diffusion are equally expected for a built-in field at the contact or a thermoelectric current. The link to a phonon lifetime rests on three pairs of numbers whose optical member cannot be derived consistently from the paper's own Fig. 4a. Three references, including the one cited eight times for super-diffusion, do not exist as cited.

**In plain language.** The authors shine short laser pulses at the edge of a metal contact on a thin crystal and watch the electrical pulse that comes out, which lasts a few tens of trillionths of a second. That measurement appears sound, though some of the numbers attached to it are less certain than stated. The paper then explains the pulse by a specific picture: energetic electrons racing into the metal, kept energetic by trapped lattice vibrations. Nothing in the paper measures the electrons' motion or the vibrations directly, and simpler explanations fit the same data, so the picture remains a hypothesis.

## 2. What the paper establishes

- **Zero-bias picosecond photocurrents are recorded on-chip** (A-01, A-02, B-01; A-05 in part). The sampling scheme is standard and described; both devices give a pulse with a rise of several picoseconds and a decay of tens of picoseconds.
- **Decay times of the right order** (B-02, B-03 in part). For one MoS2/Au device the decay is about 40 to 55 ps once a constant level is removed; for one MoSe2/Ag device the initial 1/e time is about 14 ps.
- **Two components under bias** (C-07, C-08). The raw traces at ±0.3 V show a positive early peak at both polarities and a late signal that reverses sign. The slow component is linear in bias through zero over ±1 V and decays in roughly a nanosecond: ordinary photoconduction.
- **A fast component that does not follow the bias** (C-09 in part). Its sign is fixed and its amplitude constant to within about ±6% over ±1 V. This excludes bias-driven channel photoconduction as its origin (D-01 in part), which is a real and useful result.
- **A decay time that is not a channel transit time** (B-07, C-06 in part). The pulse is shorter than a micron-scale transit of cold carriers, for which the paper's estimate is correct as a lower bound (B-06).
- **Thickness-dependent transient reflectance** (E-05). Clean ΔR/R traces for three flake thicknesses are shown.
- **Background statements that hold**: hot carriers in MoS2 normally cool in under a picosecond (E-01); a gap of about 1 to 1.5 THz separates acoustic and optical phonons in MoS2 (E-02 in part).

## 3. Main problems

### 3.1 Critical

#### I-1: Nothing in the paper observes super-diffusion, and the ordinary alternatives are not excluded (D-02, D-01, D-04, C-03, C-06)

The mechanism claim (D-02) rests on three observations. Each is narrower than stated.

- *Barrier suppression* (C-03). No current-voltage curve or barrier measurement is shown for any contact (see I-4). The comparison device differs in semiconductor (WSe2 against MoS2) as well as in contact, is not described in the Methods, and rises as fast as the MoS2 device (Fig. 2b).
- *Spatial invariance* (C-06). Half of the signal profile in Fig. 2d lies on the 210 nm thick metal electrode (200, 180, 68, 98 pA at 1 to 4 µm from the edge), with the same decay time and time of peak as at the junction. The profile is about 4.9 µm wide, against about 0.7 µm for a diffraction-limited spot; the spot size is not stated. Heat cannot cross 2 to 4 µm of gold within the 10 ps rise: with measured diffusivities in a gold film [C-016] it spreads less than 0.5 µm. So the excitation reaching the junction is not localized by the scan, and a position-independent decay time follows for any mechanism that acts at the junction.
- *Bias immunity* (D-01). It excludes drift along the channel under the applied bias. It does not exclude drift in a built-in field at the contact, which also keeps its sign when the bias drops along a resistive channel, as Fig. 3f indicates it does. Zero-bias contact photocurrents in MoS2 have been attributed to such fields and to thermoelectric effects before [C-001, C-003].

What is absent is any direct sign of the named effect: no measurement of carrier spreading, diffusivity, transport length or carrier temperature, and no dependence on fluence or photon energy. The figures themselves label the fast signal "PTE" (Fig. 3e axis, Fig. 4c legend, titles of Figs. 3 and 4); a thermoelectric current does not imply super-diffusive transport. The detailed picture of an electron-temperature gradient and extraction "prior to energy relaxation" (D-04) is asserted without any measurement of carrier temperature, and a prompt extraction fits poorly with a 6 to 9 ps rise if the resolution is sub-picosecond as stated. The reference cited for the mechanism, [14], does not exist as cited (section 6). Transient super-diffusion is a real, published effect in silicon [C-014] and in TMDC monolayers [C-015], established there by imaging the carriers, so the hypothesis is not unreasonable; it is untested here.

**What would resolve it.** Time- and space-resolved imaging of the carriers next to the contact; the dependence of the fast component on fluence, photon energy and gate voltage; and a measured contact barrier.

#### I-2: The link between the photocurrent and a phonon lifetime is not established (E-07, E-08, E-06, E-03, E-04)

The quantitative link (E-07) is Fig. 4c: three thicknesses, τPTE = 29, 45, 70 ps and τph-ph = 32, 45, 65 ps.

- The photocurrent transients behind τPTE are not shown, and the text cites a "Fig. 4d" and a phonon dispersion in "Fig. 4a" that the figure does not contain.
- The optical values do not follow from Fig. 4a under one rule (E-06; `05_methods.md`, Topic 6). As labelled, the 5 nm curve is the slowest (1/e at about 100 ps) and the 30 nm curve the fastest (about 16 ps), the opposite order to Fig. 4c. Bi-exponential fits over 150 ps are not unique; the Fig. 4c values fit the curves only if τph-ph is the faster component for 5 nm and the slower one for 30 nm. No error bars are given for τph-ph.
- Nothing ties the fitted optical time to phonon decay. The paper's own reference for the measurement assigns such decays to excitons, recombination and surface trapping [C-009], and thickness-dependent lifetimes in few-layer MoS2 have been assigned to surface recombination [C-008]. An intrinsic phonon-decay time has no evident reason to double between 5 and 30 nm.
- The physical argument for a bottleneck (E-03) does not survive the paper's own reference [6]: with zone-centre optical phonons at 48.6 to 50.9 meV and LA phonons up to 29.2 meV [C-005], two acoustic phonons can carry the energy of one optical phonon, so a 1 THz gap between branches does not close the decay channel. A published calculation gives finite optical-phonon lifetimes of 5 to 38 ps for monolayer MoS2 [C-006]; so tens of picoseconds are conceivable for one mode, but for a different reason from the one given, and not shown for these flakes.
- The causal step (E-08) has no intervention behind it: no temperature, fluence or isotope dependence, and no measurement of phonon population (E-04 is a schematic). If the agreement is real, a shared dependence on carrier lifetime near the surface would produce it as well.

**What would resolve it.** The photocurrent and ΔR/R traces for every device with full fit results and a stated rule for the component compared; more thicknesses with repeats; the temperature dependence of both time constants against the anharmonic-decay prediction; time-resolved Raman of the optical phonons.

#### I-3: "Phonon engineering" has no experiment behind it (F-05, E-09, E-10)

The design claim (F-05) rests on the cross-thickness result (I-2) and on a cross-material comparison. The latter (E-10) is one MoSe2/Ag device against one MoS2/Au device, with neither thickness stated, although thickness alone moves the MoS2 lifetime from 29 to 70 ps, and with a different contact metal. No pump-probe data on MoSe2 are shown. The supporting statements about MoSe2 phonons and cooling (E-09) cite [5] and [6], which do not mention MoSe2, and [28], which does not exist as cited. No experiment in the paper changes a phonon property and observes the response time follow.

**What would resolve it.** Devices of matched thickness and contact metal in both materials, each with photocurrent and pump-probe traces, and a series in which a phonon property is varied and measured.

### 3.2 Major

#### I-4: "Intrinsic", "Ohmic" and "circumvents mobility limits" lack the characterization they need (A-04, A-05, B-07)

No instrument response is shown, the deconvolution is not described, and no circuit or device parameters are given, so "eliminate external parasitic delays" and "intrinsic" (A-05) are not demonstrated; the traces also sit on an unexplained constant level of about 0.12 of the peak. The contacts are called Ohmic and field-free (A-04) with no transport data, and the paper's own references [12] and [20] describe deposited-metal contacts on MoS2 as pinned Schottky junctions [C-011, C-012]. The step from a short pulse to carriers that outrun the mobility limit (B-07) does not follow: cold carriers diffuse about 0.11 µm in 48.5 ps, so carriers created near the contact edge suffice, and the paper reports no collected charge or efficiency. Earlier work on the same kind of junction attributed fast response to short carrier lifetimes at the cost of efficiency [C-001].

**What would resolve it.** The response function and circuit description; dark current-voltage curves with barrier heights; collected charge per absorbed photon against distance from the contact.

#### I-5: The headline lifetimes and bandwidths are less certain than stated, and do not agree with each other (B-02, B-03, B-04, B-05)

- 48.5 ps (B-02): no uncertainty, one device of unstated thickness. The same trace is given 48.5 ps in Fig. 1b and 38 ps in the inset of Fig. 2c; reviewer fits give 54 ± 5 ps with a constant and 72 to 79 ps without.
- 14.2 ps (B-03): the trace has a slower tail of about 15% of the peak and a rise of 6 to 7 ps.
- 4.4 and 7.5 GHz (B-04): read at half amplitude, which is -6 dB electrical if the plotted quantity is current (3.1 and 5.1 GHz at 0.707), with no convention stated; from records about 165 ps and 80 to 90 ps long, whose resolution is about 6 and 12 GHz; after removal of a baseline that may be a slow photoresponse.
- The abstract's "translating to" (B-05) is contradicted by arithmetic: 14.2 ps corresponds to 11.2 GHz (or 19.4 GHz at half amplitude), not 7.5 GHz; the lifetime ratio is 3.4 and the bandwidth ratio 1.7.

**What would resolve it.** Fits drawn on the raw traces with model, window and uncertainty; spectra from long records with a stated convention; several devices of stated thickness.

#### I-6: Position independence and bias immunity are narrower than stated (C-05, C-09)

The inset lifetimes span 38 to 50 ps without error bars, the plotted traces suggest a wider spread (about 41 to 68 ps by reviewer fits, ±10 ps), and Figs. 2c and 2d differ sixfold in the +4 µm peak (C-05). The fast component's lifetime against bias is not plotted: the panel captioned "Extracted response time" plots current (Fig. 3e). The fast components drawn at +0.3 V and -0.3 V decay with about 46 ps and 25 ps (Fig. 3a, 3c), and the Fig. 3e amplitudes step by about 9 pA between negative and positive bias (C-09).

**What would resolve it.** Tabulated fit results with uncertainties at every position and bias, including the fast lifetime against bias.

## 4. Minor and cosmetic points

- A-03: "sub-picosecond temporal resolution" is asserted from a "<2 ps" switch lifetime; the traces rise over 6 to 9 ps.
- C-01: the Schottky comparison shows one WSe2/Au trace to 350 ps; "nanosecond tails" and their trap origin are not shown, and [10] is a steady-state study.
- C-02: "clean single-exponential ... free of slow drift tails" omits the constant level of about 0.12 of the peak.
- C-04: the fall-off into the channel is a plateau and a drop, not exponential; text gives ±4 µm, Fig. 2d ±6 µm.
- D-03, D-05: the general statements on hot-carrier diffusion are true of the literature, but the references given are a perovskite study [13] and references that do not resolve ([14], [21]).
- E-02: the phonon gap is cited to "Fig. 4a", which shows reflectance; the value is not in the text of [5] or [6].
- F-01: [5] and [6] give intrinsic mobilities of 130 to 410 cm²/Vs, not 10 to 100.
- F-02: [7] is cited for microsecond-to-millisecond response and reports 3 ps.
- F-03: the "experimental blind spot" is contradicted by electrical picosecond studies of 2015, 2016 and 2017 [C-001, C-002, C-003].
- F-04: no responsivity, efficiency or noise is reported; the speed is below that of [7].
- Cosmetic: Fig. 3e caption and axis disagree; Fig. 3e and 3f values at ±0.3 V differ from the components drawn in Fig. 3a-d; text call-outs to Fig. 4 do not match its panels; [17] [C-028], [23] and [24] are single-author works cited "et al."; titles of [22] [C-027], [24] and [25] differ from the records; "PTE" in the figures against "super-diffusion" in the text; the WSe2 device is missing from the Methods.

## 5. Concerns raised at intake

Not applicable: this is a standard review, and the intake question was not asked because the run was automated.

## 6. References

All 30 reference records were checked against Crossref and OpenAlex. No record carries a correction or retraction notice.

- **Do not exist as cited:** [14] (cited eight times as the support for super-diffusion): no record with this title, and Nature Nanotechnology 16, 630-643 is another article [C-020]; the nearest record by author, journal and year is a graphene study [C-023]. [28] (sole support for faster cooling in MoSe2): no record, and the cited page lies inside another article [C-022]. [21]: no record in Nature Materials [C-021]; a record with the same first author, year and pages exists in Nature Physics on perovskite films [C-013].
- **Titles differ from the record:** [22] [C-027], [24] [C-018], [25] [C-010].
- **Contradicts its use:** [7] [C-001], cited for slow response, reports 3 ps and 300 GHz.
- **Do not support their use:** [12] [C-011] and, at abstract level, [20] [C-012], cited for Ohmic contacts, describe pinned Schottky junctions and a lamination method; [5] and [6] [C-004, C-005], cited for MoSe2 phonons and for a mobility of 10 to 100, contain neither; [13] [C-025], cited for TMDCs, is a perovskite study.
- **Support in part:** [23] [C-017] defines the decay channel; [26] [C-009] supports the pump-probe method and assigns the decays to excitons and trapping; [15] [C-002] is itself a time-domain electrical measurement; [24] supports the hot-phonon concept in general; [8] [C-026] and [10] [C-019] are consistent with their background use.
- **Relevant work not cited:** an on-chip sampling study of MoS2 contact photocurrents [C-003]; thickness-dependent carrier lifetimes [C-008]; calculated MoS2 phonon lifetimes [C-006]; observations of transient super-diffusion [C-014, C-015].

Read at abstract level only: [C-009], [C-010], [C-012], [C-013], [C-014], [C-015], [C-017], [C-018], [C-019], [C-020] to [C-028]. No Critical or Contradicted finding rests on an abstract alone, except that the bibliographic findings on [14], [21] and [28] rest on registry records.

## 7. Methods

Nine topics are assessed in `05_methods.md`. In brief: the on-chip sampling and the pump-probe measurement are appropriate techniques and the laser and detection chain are specified, the main traces have good signal-to-noise, and the bias series is dense. The gaps are common to most claims: no instrument response or circuit description (Topic 1); no contact characterization, device thicknesses or device count (Topic 2); lifetimes and bandwidths without fits, uncertainties or a stated convention (Topic 3); a position scan without a spot size, with half its signal on the electrode (Topic 4); fits whose function is not stated and a caption that does not match its panel (Topic 5); an optical time constant that cannot be derived consistently from the plotted curves (Topic 6); no test that separates the claimed mechanism from its alternatives (Topic 7); unstated fluence, uncertain by a factor of ten around 0.05 to 0.6 mJ/cm² (Topic 8); data available on request only (Topic 9). Of 32 checklist items, 2 comply, 2 cannot be judged and 28 depart.

## 8. What would settle the open questions

Most decisive first. Items 1 to 4 are the smallest set that would resolve the Critical findings.

1. **Raw data for Fig. 4c**: the photocurrent and ΔR/R traces of each device, both fitted time constants and amplitudes with uncertainties, and the rule for which optical component is compared (I-2).
2. **Temperature dependence** of the photocurrent decay and of the optical time constant, compared with the anharmonic-decay prediction; ideally time-resolved Raman of the optical phonons (I-2, I-3).
3. **A direct transport observation**: space- and time-resolved imaging of carriers near the contact, with the dependence of the fast photocurrent on fluence, photon energy and gate voltage (I-1).
4. **Matched MoS2 and MoSe2 devices** (same thickness, same contact metal), each with both measurements (I-3).
5. Contact characterization: dark current-voltage curves and barrier heights for every device (I-4, I-1).
6. Spot size, and a table of peak, onset delay and lifetime with uncertainties at each scan position; an account of the signal on the electrode (I-1, I-6).
7. Instrument response and circuit description; identification of the constant level (I-4).
8. Fits with uncertainties for the headline lifetimes on several devices of stated thickness; spectra from long records with a stated convention (I-5).
9. The fast lifetime against bias (I-6).
10. Corrected references for [14], [21] and [28].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: parasitic delays eliminated; intrinsic interfacial response captured at zero bias | established in part |
| B-02: relaxation lifetime of 48.5 ps for MoS2/Au | established in part |
| B-03: relaxation lifetime of 14.2 ps for MoSe2/Ag | established in part |
| B-04: 3-dB bandwidths of 4.4 and 7.5 GHz | established in part |
| B-07: extraction circumvents band-edge drift limits | established in part |
| C-05: lifetime constant across the spatial profile (position-independent) | established in part |
| C-09: fast component immune to bias in polarity, amplitude and lifetime | established in part |
| D-01: drift-limited transport ruled out | established in part |
| D-02: charge transfer driven by hot-carrier super-diffusion | not established |
| E-07: extraction lifetime tracks the phonon lifetime point by point | not established |
| E-08: phonon-bottleneck dissipation is the rate-limiting step | not established |
| F-05: phonon engineering established as a paradigm | not established |

Verdict counts over all 41 claims: 8 Supported, 18 Partially Supported, 13 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | On-chip THz sampling platform implemented | 1 | Supported | none | High |
| A-02 | Exfoliated flakes, evaporated contacts | 1 | Supported | none | High |
| A-03 | Sub-picosecond temporal resolution | 2 | Unsupported | Minor | Medium |
| A-04 | Evaporated contacts eliminate barriers and built-in fields | 2 | Unsupported | Major | Medium |
| A-05 | Parasitic delays eliminated; intrinsic response captured | 2 | Partially Supported | Major | Medium |
| B-01 | Pulse with fast rise and exponential decay | 1 | Supported | none | High |
| B-02 | 48.5 ps for MoS2/Au | 2 | Partially Supported | Major | High |
| B-03 | 14.2 ps for MoSe2/Ag | 2 | Partially Supported | Major | High |
| B-04 | 3-dB bandwidths 4.4 and 7.5 GHz | 2 | Partially Supported | Major | Medium |
| B-05 | Lifetimes translate to the bandwidths | 2 | Contradicted | Major | High |
| B-06 | Cold diffusion needs hundreds of ps per micron | 1 | Supported | none | High |
| B-07 | Extraction circumvents band-edge drift limits | 2 | Partially Supported | Major | Medium |
| C-01 | Schottky devices show nanosecond tails | 1 | Partially Supported | Minor | Medium |
| C-02 | Ohmic devices: clean single exponential, no slow tail | 1 | Partially Supported | Minor | High |
| C-03 | Absence of barrier verifies decoupling from drift | 2 | Unsupported | Major | Medium |
| C-04 | Peak photocurrent decreases exponentially | 1 | Partially Supported | Minor | High |
| C-05 | Lifetime constant at ~44.6 ps across positions | 2 | Partially Supported | Major | Medium |
| C-06 | Spatial invariance excludes channel transit | 2 | Partially Supported | Major | Medium |
| C-07 | Fast and slow components separated | 1 | Supported | none | High |
| C-08 | Slow component linear and odd in bias | 1 | Supported | none | High |
| C-09 | Fast component bias-immune | 2 | Partially Supported | Major | High |
| D-01 | Drift-limited transport ruled out | 2 | Partially Supported | Major | Medium |
| D-02 | Driven by hot-carrier super-diffusion | 3 | Unsupported | Critical | Medium |
| D-03 | D_hot much larger than D_cold | 2 | Partially Supported | Minor | Medium |
| D-04 | Electron-temperature gradient; extraction before relaxation | 3 | Unsupported | Major | Medium |
| D-05 | Prior pump-probe work showed super-diffusion in TMDCs | 1 | Partially Supported | Minor | Medium |
| E-01 | Hot carriers cool in hundreds of femtoseconds | 1 | Supported | none | Medium |
| E-02 | Mass disparity opens a ~1.0 THz phonon gap | 1 | Partially Supported | Minor | Medium |
| E-03 | Gap severely impedes the Klemens channel | 2 | Unsupported | Major | Medium |
| E-04 | Bottlenecked phonons sustain hot carriers | 3 | Unsupported | Major | Medium |
| E-05 | Thickness-dependent ΔR/R measured | 1 | Supported | none | High |
| E-06 | Phonon-phonon lifetime varies with thickness | 2 | Unsupported | Major | Medium |
| E-07 | Extraction lifetime tracks phonon lifetime | 3 | Unsupported | Critical | Medium |
| E-08 | Bottleneck is the rate-limiting step | 3 | Unsupported | Critical | Medium |
| E-09 | MoSe2: narrower gap, faster decay and cooling | 2 | Unsupported | Major | High |
| E-10 | MoSe2 corroborates the framework | 2 | Unsupported | Major | High |
| F-01 | Intrinsic mobility 10 to 100 cm²/Vs | 1 | Partially Supported | Minor | High |
| F-02 | TMDC detectors respond in µs to ms | 1 | Partially Supported | Minor | Medium |
| F-03 | Experimental blind spot | 2 | Contradicted | Minor | High |
| F-04 | Multi-GHz, vanishing dark current, self-powered | 2 | Partially Supported | Minor | High |
| F-05 | Phonon engineering established as a paradigm | 2 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Wang et al., Nat. Commun. 6, 8831 (2015) (paper's [7]) | full text | confirmed |
| C-002 | M. Massicotte et al., Nat. Nanotechnol. 11, 42 (2016) (paper's [15]) | full text | confirmed |
| C-003 | E. Parzinger et al., npj 2D Mater. Appl. 1, 40 (2017) | full text | confirmed |
| C-004 | K. Kaasbjerg et al., PRB 85, 115317 (2012) (paper's [5]) | full text | confirmed |
| C-005 | X. Li et al., PRB 87, 115418 (2013) (paper's [6]) | full text | confirmed |
| C-006 | Y. Cai et al., PRB 89, 035438 (2014) | full text | confirmed |
| C-007 | M. Buscema et al., Nano Lett. 13, 358 (2013) (paper's [9]) | full text | confirmed |
| C-008 | H. Wang, C. Zhang, F. Rana, Nano Lett. 15, 8204 (2015) | full text | confirmed |
| C-009 | H. Shi et al., ACS Nano 7, 1072 (2013) (paper's [26]) | abstract | confirmed |
| C-010 | Z. Nie et al., ACS Nano 8, 10931 (2014) (paper's [25]) | abstract | confirmed |
| C-011 | C. Hong et al., Light Sci. Appl. 12, 280 (2023) (paper's [12]) | full text | confirmed |
| C-012 | Y. Liu et al., Nature 557, 696 (2018) (paper's [20]) | abstract | confirmed |
| C-013 | J. Sung et al., Nat. Phys. 16, 171 (2020) (nearest record to [21]) | abstract | confirmed |
| C-014 | E. Najafi et al., Nat. Commun. 8, 15177 (2017) | abstract | confirmed |
| C-015 | Y.-K. Zhou et al., Ultrafast Science 2022, 0002 (2022) | abstract | confirmed |
| C-016 | A. Block et al., Sci. Adv. 5, eaav8965 (2019) | full text | confirmed |
| C-017 | P. G. Klemens, Phys. Rev. 148, 845 (1966) (paper's [23]) | abstract | confirmed |
| C-018 | B. K. Ridley, Semicond. Sci. Technol. 4, 1142 (1989) (paper's [24]) | abstract | confirmed |
| C-019 | Y. Zhang et al., Sci. Rep. 5, 7938 (2015) (paper's [10]) | abstract | confirmed |
| C-020 | J. A. Kulkarni et al., Nat. Nanotechnol. 16, 630 (2021) (occupies the pages cited for [14]) | abstract | confirmed |
| C-021 | L. A. Benítez et al., Nat. Mater. 19, 170 (2020) (occupies the pages cited for [21]) | abstract | confirmed |
| C-022 | D. F. Swearer et al., ACS Photonics 5, 3097 (2018) (occupies the page cited for [28]) | abstract | confirmed |
| C-023 | A. Block et al., Nat. Nanotechnol. 16, 1195 (2021) (nearest record to [14]) | abstract | confirmed |
| C-024 | A. Allain et al., Nat. Mater. 14, 1195 (2015) (paper's [16]) | abstract | confirmed |
| C-025 | Z. Guo et al., Science 356, 59 (2017) (paper's [13]) | abstract | confirmed |
| C-026 | D. Kufer et al., Nano Lett. 15, 7307 (2015) (paper's [8]) | abstract | confirmed |
| C-027 | K. J. Tielrooij et al., Nat. Nanotechnol. 10, 437 (2015) (paper's [22]) | abstract | confirmed |
| C-028 | D. H. Auston, Appl. Phys. Lett. 26, 101 (1975) (paper's [17]) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data were available; values were read from raster figures of about 200 to 240 ppi, and all fits by the reviewer are to digitized curves. Overlapping traces in Fig. 2c limit that reading to about ±10 ps.
- The paper has no supplementary material, so nothing was missing on that account.
- Eighteen of the 28 sources were read as abstracts only, in most cases because the publishers' pages were paywalled or refused automated requests; the citation verdicts on [20], [23], [24], [25] and [26] are made at abstract level and say so.
- The non-existence of [14], [21] and [28] as cited is established from Crossref and OpenAlex records on 2026-12-20; a record missing from both registries cannot be excluded with certainty.
- References [1] to [4], [11], [18], [19], [29] and [30] were checked as records only and not read; [17] and [22] were read as abstracts, for their records only.
- Standard values used without a source opened in this run: atomic weights of Mo, S and Se; kT/e at 300 K; the Airy-disc formulas; the reading of a half-current point as 3 dB of optical power. Illustrative device numbers in D-01 and A-05 (channel length, barrier width, resistance, capacitance) are assumptions, marked as such, and no verdict rests on them.
- The review did not examine whether the device or the contact was altered by the pump during measurement; [C-003] reports that this can happen.
- This is an AI-assisted draft. A person qualified in ultrafast optoelectronics of two-dimensional materials should check the figure readings and the physical arguments before the review is relied on.
