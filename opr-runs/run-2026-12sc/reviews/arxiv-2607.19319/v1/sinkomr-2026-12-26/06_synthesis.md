# Review of "Dark matter searches with a 13 meV threshold superconducting sensor array"

| | |
|---|---|
| Paper | arXiv:2607.19319, v1 (v2 is a withdrawal notice with no text) |
| Notices on the paper | **Withdrawn**, v2, 23 Jul 2026, https://arxiv.org/abs/2607.19319v2 : "The authors identified a numerical problem in efficiency estimation, which may potentially impact the conclusion of this paper. The manuscript is being revised" [C-015] |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**The paper has been withdrawn.** This review covers the v1 text. The notice does not say which efficiency is affected, so every efficiency estimate, and every limit computed from one, is treated here as not established. That is a choice of this review.

## 1. Summary

The paper reports a 22-hour dark-matter search with an array of 41 aluminum kinetic inductance detectors at the focus of a dish: no excess, hidden-photon limits from 13 to 500 meV, nucleon and electron scattering limits, and an axion projection. The detector concept, the simultaneous off-focus background sample, the blinding and the null result hold up. The numerical limits do not: the authors' notice reports an efficiency problem, and, separately, this review finds that v1 applies a lens coupling factor measured for near-normal light to light arriving at up to 55.8° (I-1). An estimate from étendue conservation suggests the optical efficiency could be overstated about 5 to 10 times; this has not been checked by simulation or measurement and may or may not be the problem the notice refers to.

**In plain language.** The team built a very sensitive light and vibration sensor and looked for signs of dark matter; they saw none. How strongly that rules anything out depends on what fraction of a signal the sensor would have caught, and that fraction is in doubt. The authors have withdrawn the paper to fix a problem of this general kind.

## 2. What the paper establishes

- A blinded comparison of four on-focus channels with off-focus channels shows no localized excess (D-01, D-08, C-04). This does not depend on the efficiency.
- The off-focus spectra agree in shape at about the level stated (C-01).
- The readout-noise figure and the finding that resolution is far from the Fano limit are consistent with the earlier calibration of this array (A-05, A-08).
- A steeply rising population of events is recorded down to about 13 meV, which makes the array usable for studying near-threshold backgrounds (F-02), and permits, without showing, single-phonon sensitivity (A-04).
- The dish geometry and readout stability are as described (B-07, A-09).
- Methods done well: simultaneous off-focus control; selection tuned with on-focus pixels blinded; toy-based intervals with the power-constrained and unconstrained curves both plotted; analysis and inference code cited with DOIs.

## 3. Main problems

### 3.1 Critical

#### I-1: Hidden-photon limits rest on an efficiency that is not established (D-03, D-04, B-01, B-02, B-03, D-05)

The notice reports a numerical problem in efficiency estimation. Independently, the v1 efficiency has no term for angle of incidence. The coupling factor 0.46 was fitted to a blackbody seen through a 200 µm aperture [C-001], while the dish illuminates the four central lenses over a half-angle of 55.8° (p.11). The thin-film transmission is also computed at normal incidence.

*Estimate by this review.* Étendue conservation for a lens of 870 µm over an absorber of 70 µm in silicon (n = 3.42) gives sin²θ ≤ 11.7 × (70/870)² = 0.076, θ ≈ 16°, which holds about 9% of the dish light (18% if the absorber acts as 100 µm). χ limits scale as η^-1/2, so they would be about 2 to 3 times weaker. On those numbers 1.5e-12 at 50 meV would become roughly 3 to 5e-12, and the lead over the solar-dark-photon line above about 70 meV would be lost. The estimate fails if the absorber collects light well beyond its physical outline or if there is another coupling path. A simulation or measurement of response against angle would settle it.

#### I-2: Scattering limits (E-01, E-03, E-04, A-02)

The recoil limits use efficiency estimates the notice puts in doubt. They also use an energy response extrapolated below the lowest calibration line, and fixed cross-section ceilings (1e-25 and 1e-23 cm²) with no attenuation calculation. The two works cited for the ceilings treat super-heavy dark matter [C-008] and higher masses and thresholds [C-007]. A rough estimate gives of order 260 atmospheric scatters for a 5 MeV particle at σ_n = 3e-26 cm², where the maximum free recoil (13.6 meV) barely exceeds threshold; on a straight path such a particle would still keep about 82% of its energy, so the estimate shows that attenuation has to be computed, not that it removes the signal. The recoil limits do not use the optical efficiency. If the notice's problem is confined to the optical factors, these two entries rest on the energy extrapolation and the attenuation question alone. Transport simulation and corrected efficiencies are needed.

### 3.2 Major

#### I-3: Threshold and resolution below the calibrated range (A-01, A-07)

13 meV is the lower edge of the assumed absorber band, not a measured threshold. The lowest calibration is at 22.5 meV, and the resolution model has two parameters fit to two points, then used from 13 to 70 meV. A third line below 20 meV, or limits under other functional forms, would show how much this matters.

#### I-4: The low-energy population is not shown to be the low-energy excess (F-01)

Average pulse shapes are not shown, another housing is said to lower the signal-like rate about tenfold, and the rate below 40 meV is bursty. A near-threshold spectrum is shown; its origin is open.

#### I-5: Axion projection cannot be reproduced and lacks an exposure (F-03)

*Estimate by this review.* At 50 meV with 10 m², 10 T, η = 0.22 and the Fig. 3 background, KSVZ gives about 0.27 signal events on 380 background in 22 h; a 3σ excess would need of order 100 years (about 10 years with ten times less background), and the plotted curve longer still. No exposure is stated. A dish in a magnetic field remains a valid axion technique [C-009, C-010]; the plotted reach is not supported as described.

## 4. Minor and cosmetic points

- Eq. 1 prefactor: the stated inputs give 7.4 photons/h at η = 0.22, not 4; Fig. 2 appears to use the correct value (B-06).
- "First terrestrial experiment with discovery potential" below a keV is contradicted by the cited 2023 search (D-06).
- Exposure of 1.33 ng·day against about 1.12 from the array's published Al volume (E-02).
- On-focus channels differ by 25–40% from the median, and the unconstrained limit falls below the −1σ band from 13 to about 40 meV; not discussed (D-02).
- Unlensed pixels are in the background median and are not shown separately (C-03).
- Not shown: calibration spectra (A-06), pulse shapes (A-10), geometric filling ray trace (B-04), hourly rates (C-02), window scan (C-05), other-housing data (C-06), coverage (D-07), method comparison (E-05), rate cross-check (E-06).
- Coating validation: text and caption disagree on whether the added oscillators used a measurement (B-05).
- "Lowest threshold" needs its class of experiment stated (A-03). "Approaching the fundamental limit" is unquantified (F-04). "Tens of meV" deposits does not hold over 1e-3 to 1e5 eV (F-05).
- Cosmetic: Ref. [45] is a phonon-burst study, not a limit, where Ref. [9] appears meant [C-003]; Refs. [21]/[25] and [22]/[26] are duplicates; "SENSI" in Fig. 5 and "QUALPHIDE" in Fig. S2; missing film thickness and energy unit (p.15, p.14); stated dish area differs by 3% from the radius and angle given.

## 6. References

Supports: [10] [C-006], [36] [C-005], [47] parameters [C-010], [12] as cited [C-002]. Supports in part: [11], different illumination [C-001]; [15], not the prefactor [C-009]; [43], not these masses [C-007]. Does not support: [42] for these ceilings [C-008]; [45] as a limit [C-003]. All were read as arXiv versions; published versions were not opened.

## 7. Methods

Sound: off-focus control, blinding, likelihood construction and power constraint. Gaps: angular optical efficiency; energy calibration near threshold; attenuation modelling; closure tests of the background model. Data are on request; code is public but was not run here.

## 8. What would settle the open questions

The first two are the smallest set that addresses the Critical findings.

1. Corrected efficiency including response against incidence angle (simulation, or a source at the dish position), and recomputed limits.
2. A transport calculation for the excluded cross sections.
3. Calibration below 20 meV with per-channel energy scales.
4. Off-focus four-channel closure tests of the limit.
5. Pulse-shape averages and noise-trigger controls below 40 meV.
6. Stated exposure and script for the axion projection.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 13 meV threshold | established in part |
| D-01: no significant excess | established |
| D-08: on/off design gives data-driven background | established |
| D-03: strongest χ limits, 13–90 meV | not established |
| D-04: 1.5e-12 at 50 meV | not established |
| E-01: scattering limits to 5 MeV and 20 keV | not established |
| F-02: enables LEE study | established |
| F-03: will allow an axion search | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 13 meV threshold | 2 | Partially Supported | Major | Medium |
| A-02 | 65% analysis efficiency at 13 meV | 1 | Unsupported | Major | Medium |
| A-03 | lowest threshold in direct detection | 2 | Partially Supported | Minor | Medium |
| A-04 | single-phonon sensitivity suggested | 1 | Supported | none | Medium |
| A-05 | readout noise 2.8 meV | 1 | Supported | none | Medium |
| A-06 | intrinsic resolutions | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | two-point resolution model | 2 | Partially Supported | Major | High |
| A-08 | not Fano-limited | 1 | Supported | none | High |
| A-09 | no readout drift | 1 | Supported | none | Medium |
| A-10 | pulse shape down to 7 | 1 | Cannot Evaluate | Minor | High |
| B-01 | lens coupling 0.46 taken from a pinhole calibration | 2 | Unsupported | Major | Medium |
| B-02 | total efficiency 1–23% | 2 | Unsupported | Major | High |
| B-03 | 18% efficiency uncertainty | 2 | Unsupported | Major | Medium |
| B-04 | geometric filling 0.82 ± 0.06 | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | coating model validated | 1 | Partially Supported | Minor | Medium |
| B-06 | Eq. 1 prefactor | 1 | Contradicted | Minor | High |
| B-07 | conversion photons converge at the focus | 1 | Supported | none | High |
| C-01 | off-focus shape agreement | 1 | Supported | none | Medium |
| C-02 | Fano factor 12 below 40 meV | 1 | Cannot Evaluate | Minor | High |
| C-03 | unlensed pixels see only out-of-cone background | 2 | Unsupported | Minor | Medium |
| C-04 | blinding of on-focus channels | 1 | Supported | none | Medium |
| C-05 | coincidence window 0.2 ms | 1 | Cannot Evaluate | Minor | Medium |
| C-06 | other housing reduces rate tenfold | 2 | Cannot Evaluate | Minor | High |
| D-01 | no significant excess | 1 | Supported | none | Medium |
| D-02 | on-focus spectra agree with background model | 1 | Partially Supported | Minor | Medium |
| D-03 | strongest χ constraints 13–90 meV | 2 | Unsupported | Critical | High |
| D-04 | χ = 1.5e-12 at 50 meV | 2 | Unsupported | Critical | High |
| D-05 | more than 20× above 90 meV | 2 | Unsupported | Major | Medium |
| D-06 | first with discovery potential below keV | 2 | Contradicted | Minor | High |
| D-07 | coverage verified | 1 | Cannot Evaluate | Minor | Medium |
| D-08 | on/off design gives data-driven background | 1 | Supported | none | Medium |
| E-01 | recoil limits to 5 MeV and 20 keV | 2 | Unsupported | Critical | Medium |
| E-02 | exposure 1.33 ng·day | 1 | Partially Supported | Minor | Medium |
| E-03 | new parameter space below overburden limits | 2 | Unsupported | Major | Medium |
| E-04 | record lowest mass | 2 | Unsupported | Major | Medium |
| E-05 | optimum interval up to 5× stronger | 1 | Cannot Evaluate | Minor | High |
| E-06 | rate calculation agrees within factor two | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | lowest-energy LEE spectrum | 2 | Partially Supported | Major | Medium |
| F-02 | enables future LEE study | 1 | Supported | none | Medium |
| F-03 | axion search projection | 2 | Partially Supported | Major | High |
| F-04 | approaching the fundamental Al limit | 1 | Partially Supported | Minor | Medium |
| F-05 | tens of meV deposits | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Day et al., Phys. Rev. X 14, 041005 | full_text | confirmed |
| C-002 | Ramanathan et al., Phys. Rev. Lett. 130, 231001 | full_text | confirmed |
| C-003 | Chang et al., Appl. Phys. Lett. 127, 263502 | full_text | confirmed |
| C-004 | An et al., arXiv:2006.13929 | full_text | confirmed |
| C-005 | Aprile et al., Phys. Rev. D 106, 022001 | full_text | confirmed |
| C-006 | Baudis et al., Phys. Rev. Lett. 135, 081002 | full_text | confirmed |
| C-007 | Emken et al., JCAP 09, 070 | full_text | confirmed |
| C-008 | Kavanagh, Phys. Rev. D 97, 123013 | full_text | confirmed |
| C-009 | Horns et al., JCAP 04, 016 | full_text | confirmed |
| C-010 | Liu et al., Phys. Rev. Lett. 128, 131801 | full_text | confirmed |
| C-011 | Dahal et al., arXiv:2511.10773 | full_text | confirmed |
| C-012 | Anthony-Petersen et al., Appl. Phys. Lett. 126, 102601 | full_text | confirmed |
| C-013 | Griffin et al., Phys. Rev. Lett. 135, 141803 | full_text | confirmed |
| C-014 | Baxter et al., Eur. Phys. J. C 81, 907 | full_text | confirmed |
| C-015 | Withdrawal notice, arXiv:2607.19319v2 | full_text | confirmed |

The core checklist cards' own benchmark sources are not relied on by any finding and are not listed.

## Appendix C: Limits of this review

- v1 of a withdrawn paper; what the revision changes is unknown.
- Sources were read as arXiv copies, in the passages bearing on this review; published versions were not opened.
- The angular-acceptance, overburden and axion estimates are this review's own order-of-magnitude calculations and were not checked by simulation.
- No data were available, and no code was run.
- Values read from plots carry reading uncertainties of roughly 10 to 20%.
- Some references without identifiers were not record-checked; refs [3], [7], [8] and others cited as background were not opened.
- The search for lower-threshold experiments was a single web search and is not exhaustive.
