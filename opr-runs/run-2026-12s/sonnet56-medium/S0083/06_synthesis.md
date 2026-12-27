# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports picosecond zero-bias photocurrents from metal-contacted MoS2 and MoSe2 recorded by on-chip sampling, attributes them to hot-carrier super-diffusion, and says their decay time equals a phonon-phonon scattering lifetime set by a hot-phonon bottleneck. The transients and a bias-linear photoconductive component are credible observations. The mechanism and the phonon link are not established. The most important reason: the plotted pump-probe curves (Fig. 4a) decay faster for thicker flakes, while the lifetimes said to come from them (Fig. 4c) increase with thickness. In addition, no measurement distinguishes super-diffusion from recombination, built-in-field drift or circuit response.

**In plain language.** The authors built a very fast electrical stopwatch and saw that light on a thin semiconductor next to a metal makes a brief current pulse. They say fast-moving "hot" electrons cause it and that lattice vibrations set how long it lasts. The data shown do not demonstrate either statement, and one key graph disagrees with another.

## 2. What the paper establishes

- Picosecond-resolved photocurrent transients were recorded at zero applied bias with on-chip sampling (A-01, in part); they decay over tens of picoseconds in MoS2 and about ten in MoSe2 (B-01, B-03, in part), with GHz-scale bandwidth (B-02, in part).
- Cold-carrier diffusion over micrometres would be far slower (B-04).
- A second current component is linear and odd in bias, as photoconduction should be (C-07).
- A fitted fast component keeps its sign across ±1 V (C-08, in part), and the zero-bias signal is not ordinary applied-field drift (C-09, in part).
- The decay time shows no monotonic change with spot position (C-05, C-06, in part).

The bias sweep, the position scan and the combination of electrical sampling with optical pump-probe on one material system are sensible experimental design.

## 3. Main problems

### 3.1 Critical

#### I-1: The phonon-lifetime correlation conflicts with the paper's own kinetics (D-05, D-06, D-07)

At 100 ps Fig. 4a reads 0.36, 0.20 and 0.045 for 5, 13 and 30 nm. Fig. 4c gives phonon-phonon lifetimes of 32, 45 and 65 ps, rising with thickness. The thicker flake's curve lies lower at all later times, and reviewer fits of the digitized curves give slow times of about 165, 100 and 62 ps (bi-exponential) or 91, 62 and 42 ps (exponential plus offset): the opposite order. A swapped legend would restore the order (and, for the offset fit, a rough proportionality), so the authors should check it; as published the figures disagree. No fit parameters are given, no component is shown to be phonon-phonon scattering (ref. 26 describes exciton relaxation, trapping and recombination [C-009]), and the photocurrent traces for 5 and 30 nm are absent. Even a true equality of two decay times would not show which process limits extraction. Resolution: release the data and fits, correct the figure or the values, and test the assignment.

#### I-2: Super-diffusion is not tested (C-10, C-11, B-05)

A fast, position-independent, weakly bias-dependent photocurrent does not identify diffusion, and position independence is not what transport from a distant spot predicts. No diffusivity, electron temperature, carrier spreading, fluence dependence or contact-polarity test is reported. With cold D of about 1.3 cm2/s (assumed mobility 50 cm2/Vs), the 45 ps diffusion length is about 80 nm; 100 times that D gives 0.8 µm, while signal appears 4 µm from the edge. The two sources for a large hot-carrier diffusivity, refs 14 and 21, were not found as cited (their pages hold unrelated articles [C-019, C-020]), and ref. 13 concerns a perovskite [C-012]. Monolayer MoS2 has shown about 3 ps intrinsic photoresponse from recombination [C-005]. Resolution: image carrier spreading, measure power dependence and contact polarity, and separate recombination.

#### I-3: The hot-phonon bottleneck as speed limit, and "phonon engineering" (D-02, D-03, D-04, D-08, D-09, E-05)

No phonon population is measured. The argument that a ~1 THz gap blocks Klemens decay does not follow: with the phonon energies of ref. 6 [C-002] two acoustic phonons can sum to about 58 meV, above the 49-51 meV optical modes, so the gap does not forbid the channel; no decay rate is shown either way. Reported carrier cooling in few-layer MoS2, with hot phonons involved, takes about 0.6 ps [C-008]. The MoSe2 comparison changes the metal and possibly the thickness, has no MoSe2 cooling measurement, and ref. 28 was not found. No phonon property was varied, so no engineering route is demonstrated.

### 3.2 Major

#### I-4: Bandwidths and lifetimes (B-01, B-02)

Fig. 1c reads 4.4 and 7.5 GHz at half amplitude, not at the 3-dB level of 0.707. An exponential decay with 48.5 or 14.2 ps has f3dB = 3.3 or 11.2 GHz. Lifetimes have no uncertainty, depend on baseline subtraction, and the same device gives 44.6 ps elsewhere. Resolution: define level, window and baseline; give uncertainties.

#### I-5: Time resolution and intrinsic response (A-01)

No impulse response or deconvolution is shown; rises of several picoseconds are comparable to the 14.2 ps lifetime.

#### I-6: Contacts (A-02, A-03, C-03)

No I-V or barrier data. Refs 12 and 20 report that deposited metals give defective, pinned interfaces, including for thermally evaporated Au at a slow rate [C-004, C-003]. The Schottky control uses a different semiconductor.

#### I-7: Spatial data (C-04, C-05)

Fig. 2d is not exponential on the channel side. In Fig. 2c the +4 µm trace peaks near 82 pA, while Fig. 2d gives 12 pA there. Decay times (38-50 ps) lack uncertainties.

#### I-8: Bias immunity (C-08, C-09, C-12)

The fast components drawn at +0.3 and -0.3 V peak at 161 and 126 pA with tail times of about 38 and 23 ps, and Fig. 3e gives about 160 pA at -0.3 V. Fig. 3e is captioned as a response time but plots current. No lifetime-versus-bias data appear. Built-in-field drift is not excluded.

## 4. Minor and cosmetic points

- E-01: refs 5 and 6 give intrinsic mobilities of about 410 and 130 cm2/Vs, not 10-100 [C-001, C-002].
- E-02, E-03: picosecond TMDC photoresponse, measured by photocurrent or photovoltage correlation, is prior work [C-005, C-006].
- E-04: the Introduction's TMDC super-diffusion statement is not borne out by the sources that could be opened [C-012].
- A-04: a gate lifetime under 2 ps does not show sub-picosecond resolution.
- E-06: dark current is never measured.
- B-03: the MoS2 decay is not a clean single exponential.
- C-01: a plateau of about 10% persists to 350-400 ps.
- C-02: no nanosecond tail is measured; ref. 10 is a steady-state study [C-011].
- C-06: invariance speaks to the decay constant only; channel length was not varied.
- C-07: slow amplitudes differ between Fig. 3a,c and 3f.
- D-01: "Fig. 4a" (dispersion) and "Fig. 4d" do not exist.
- The MoS2 contact metal at the interface is Ni (10 nm), although labelled MoS2/Au.
- Titles of refs 22, 24 and 25 differ from the records.

## 6. References

Supports in part: 8, 15, 25. Does not support the use made: 6 (mobility range, MoSe2), 7 (slow response of typical detectors), 10, 13, 20, 26 (phonon-lifetime assignment). Contradicts: 5 (mobility range), 12 (defect-free deposited contacts). Not found as cited, so not assessable: 14, 21, 28. Ref. 14 carries much of the mechanism. A 2019 paper in Science Advances by an author named Block studies hot electrons in gold films [C-010]; it is not the cited work.

## 7. Methods

Sound in outline: on-chip sampling, a wide bias sweep, a fine position scan, a second optical technique. Gaps: no instrument response; no contact characterization; undocumented fits and FFT; no spot size; three thicknesses with no fit parameters; mismatched excitation wavelengths (400 vs 680 nm); no device count, uncertainties on headline values, code or deposited data.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3):

1. Raw ΔR/R and photocurrent traces for all three thicknesses, with fit functions and every parameter.
2. A direct measurement of carrier spreading or contact-distance-dependent arrival, plus fluence and polarity tests.
3. Time-resolved phonon (for example Raman) data, or a controlled change of a phonon property at fixed contacts.

Then: 4. impulse response of the chip; 5. I-V and barrier heights; 6. odd and even bias combinations of the raw traces; 7. corrected references 14, 21 and 28; 8. several devices with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: parasitics eliminated, intrinsic response captured | established in part |
| B-01: lifetimes 48.5 and 14.2 ps | established in part |
| B-02: 3-dB bandwidths 4.4 and 7.5 GHz | established in part |
| C-05: position-independent lifetime | established in part |
| C-08: bias-immune fast component | established in part |
| C-09: drift-limited transport ruled out | established in part |
| C-10: hot-carrier super-diffusion is the mechanism | not established |
| D-04: hot-phonon bottleneck sets the speed limit | not established |
| D-06: response time synchronized with phonon lifetime | contradicted |
| E-05: phonon engineering established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Parasitics eliminated, intrinsic response captured | 2 | Partially Supported | Major | Medium |
| A-02 | Evaporated contacts remove built-in fields | 2 | Contradicted | Major | Medium |
| A-03 | Contacts are Ohmic | 1 | Unsupported | Major | High |
| A-04 | Sub-picosecond resolution | 2 | Unsupported | Minor | Medium |
| B-01 | Lifetimes of 48.5 and 14.2 ps | 2 | Partially Supported | Major | Medium |
| B-02 | 3-dB bandwidths 4.4 and 7.5 GHz | 2 | Partially Supported | Major | High |
| B-03 | Fast rise then exponential decay | 1 | Partially Supported | Minor | High |
| B-04 | Cold diffusion is too slow | 1 | Supported | none | High |
| B-05 | GHz response proves hot-carrier transport | 3 | Unsupported | Major | High |
| C-01 | Clean single exponential, no slow tail | 1 | Partially Supported | Minor | Medium |
| C-02 | Schottky devices show nanosecond tails | 2 | Unsupported | Minor | High |
| C-03 | No barrier, therefore no drift | 2 | Unsupported | Major | High |
| C-04 | Exponential spatial fall-off into the channel | 1 | Partially Supported | Major | High |
| C-05 | Lifetime independent of position | 2 | Partially Supported | Major | Medium |
| C-06 | No channel-length-dependent transit | 2 | Partially Supported | Minor | Medium |
| C-07 | Slow component is photoconductive | 1 | Partially Supported | Minor | High |
| C-08 | Fast component keeps polarity and amplitude | 2 | Partially Supported | Major | Medium |
| C-09 | Drift-limited transport ruled out | 2 | Partially Supported | Major | Medium |
| C-10 | Super-diffusion driven by electron temperature gradient | 3 | Unsupported | Critical | High |
| C-11 | Hot-carrier diffusivity tenfold higher | 2 | Unsupported | Major | Medium |
| C-12 | Fast lifetime does not change with bias | 2 | Contradicted | Major | High |
| D-01 | Phonon gap of about 1.0 THz shown in Fig. 4a | 1 | Partially Supported | Minor | Medium |
| D-02 | Gap impedes Klemens decay | 2 | Unsupported | Major | Medium |
| D-03 | Re-absorbed hot phonons sustain super-diffusion | 3 | Unsupported | Major | High |
| D-04 | Hot-phonon bottleneck sets the speed limit | 3 | Unsupported | Critical | High |
| D-05 | Phonon lifetime varies with thickness | 2 | Partially Supported | Major | High |
| D-06 | Response time synchronized with phonon lifetime | 3 | Contradicted | Critical | High |
| D-07 | Bottleneck is the rate-limiting step | 3 | Unsupported | Major | High |
| D-08 | MoSe2 has narrower gap and faster cooling | 2 | Unsupported | Major | Medium |
| D-09 | Faster cooling compresses MoSe2 lifetime to 14.2 ps | 2 | Unsupported | Major | High |
| E-01 | Mobility modest, 10-100 cm2/Vs intrinsic | 1 | Contradicted | Minor | High |
| E-02 | Typical TMDC photodetectors are microsecond to millisecond | 1 | Partially Supported | Minor | High |
| E-03 | Extraction dynamics elusive for lack of time-domain measurement | 2 | Partially Supported | Minor | High |
| E-04 | Optical work showed super-diffusion within TMDCs | 2 | Unsupported | Minor | Medium |
| E-05 | Phonon engineering established as a paradigm | 2 | Unsupported | Critical | High |
| E-06 | Ultrafast, vanishing dark current, self-powered together | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kaasbjerg et al. 2012 (ref. 5) | full_text | confirmed |
| C-002 | Li et al. 2013 (ref. 6) | full_text | confirmed |
| C-003 | Liu et al. 2018 (ref. 20) | abstract | confirmed |
| C-004 | Hong et al. 2023 (ref. 12) | full_text | confirmed |
| C-005 | Wang et al. 2015 (ref. 7) | full_text | confirmed |
| C-006 | Massicotte et al. 2016 (ref. 15) | full_text | confirmed |
| C-007 | Kufer and Konstantatos 2015 (ref. 8) | abstract | confirmed |
| C-008 | Nie et al. 2014 (ref. 25) | abstract | confirmed |
| C-009 | Shi et al. 2013 (ref. 26) | abstract | confirmed |
| C-010 | Block et al., Sci. Adv. 2019 | full_text | confirmed |
| C-011 | Zhang et al. 2015 (ref. 10) | full_text | confirmed |
| C-012 | Guo et al. 2017 (ref. 13) | abstract | confirmed |
| C-013 | Klemens 1966 (ref. 23) | abstract | confirmed |
| C-014 | ref. 14 as cited | none | unverified |
| C-015 | ref. 21 as cited | none | unverified |
| C-016 | ref. 28 as cited | none | unverified |
| C-017 | Sung et al., Nat. Phys. 16, 171 (2020) | metadata | unverified |
| C-018 | Allain et al. 2015 (ref. 16) | abstract | confirmed |
| C-019 | Kulkarni et al. 2021 (at ref. 14's pages) | abstract | confirmed |
| C-020 | Benítez et al. 2020 (at ref. 21's pages) | abstract | confirmed |
| C-021 | Emelianov et al. 2018 (at ref. 28's pages) | abstract | confirmed |
| C-022 | Smith et al. 1988 (ref. 18) | metadata | unverified |
| C-023 | Preu et al. 2011 (ref. 19) | metadata | unverified |
| C-024 | Tielrooij et al. 2015 (ref. 22) | metadata | unverified |
| C-025 | Ridley 1989 (ref. 24) | metadata | unverified |
| C-026 | Lugli et al. 1989 (ref. 27) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values were read and digitized from raster figures (about ±2% of axis range, more for overlapping traces), and fits are the reviewer's own.
- No supplementary material exists for this version.
- Refs 14, 21 and 28 could not be found by title, journal and page in Crossref or web search; they may exist under other details.
- Refs 8, 13, 20, 25 and 26 were read as abstracts only. Refs 18, 19, 22, 24, 27 and the other background references were checked as records only; Klemens (1966) and ref. 16 were read as abstracts.
- No direct measurement of the MoS2 optical-phonon population lifetime was verified, so the plausibility of tens of picoseconds for it is not judged from literature.
- The Klemens argument uses calculated monolayer phonon energies; multilayer values differ slightly.
