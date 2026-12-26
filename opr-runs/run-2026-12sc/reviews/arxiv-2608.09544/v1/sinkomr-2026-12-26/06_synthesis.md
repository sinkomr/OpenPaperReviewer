# Review of "Optimization studies of silicon remoTES cryogenic calorimeters"

| | |
|---|---|
| Paper | arXiv:2608.09544v1 |
| Notices on the paper | none found on the arXiv page; a journal version (doi:10.1007/s10909-026-03485-6) exists with no listed correction |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two hardware changes to silicon remoTES calorimeters: a Au port placed wholly on the tungsten film ("island"), and three phonon collectors (Au, Cu, Al/Au). The measured outcomes stand as reported: the island traces decay faster than the bridge traces, and the Al/Au detector reached a baseline resolution of (21.5 ± 0.3) eV, the best of the three. The attribution of the resolution differences to the collector material is not established. Each design is one device, the noise differs by up to three orders of magnitude, the collectors differ in geometry as well as material, and the Au reference is three times worse than earlier Au-collector results. The noise spectra and pulse templates, read in the captioned units, do not reproduce the ratios of the resolutions. The quoted Au and Al/Au line widths also do not match the plotted spectra, though no conclusion rests on them.

**In plain language.** The authors built three versions of a very sensitive particle detector and one of them measured energy much more precisely than the others. That result is reported clearly. But the three were not tested under the same conditions, so it is not yet known whether the material made the difference.

## 2. What the paper establishes

- The remoTES design reads out absorbers without fabricating the sensor on them, and has been used with several targets (A-01, A-02).
- Pulse shapes differ clearly between collectors: Cu is slowest in decay, Al/Au lies between, Au is fastest (D-03).
- One Al/Au detector reached a baseline resolution of about 22 eV, and the reported ordering of the three is as stated (E-05, E-06, E-07). The resolution procedure is a documented one (superimposing the template on empty baselines, [9]).
- The background statements on NaI, Al at millikelvin, coupling constant of Al and the benchmark resolutions are sound (A-04, A-07 to A-09, C-02).
- The paper states openly that noise conditions differ (F-01) and that the shoulder's origin is under study (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The material effect on resolution is not isolated (D-01, F-03, F-04)

The text says only the collector was varied, but the collector changes in material, area (3, 3, 2.13 mm²), thickness and layout together, and the noise differs greatly (Fig. 5). Operating points are not given. The Au assembly reaches 267 eV, against 89 eV cited by the paper for Au collectors and 87.8 eV in [9], so the Cu value (94.6 eV) does not show Cu to be better than Au. What holds: the three assemblies gave different pulse shapes and resolutions.

#### I-2: Noise spectra, templates and resolutions do not close (F-04, F-02)

The caption of Fig. 5 gives eV²/Hz and the axis V²/Hz. Taken as eV²/Hz, an optimal-filter estimate puts Cu about 1.3 times worse than Au (reported: 2.8 times better) and Al/Au about 26 times better than Au (reported: 12). Taken as V²/Hz, the detectors cannot be compared without signal height per keV, which is not given. Either way the figure does not show how much of the resolution differences comes from the collector. The estimate rests on digitised curves and an inferred sampling grid; it is a consistency check, not a re-analysis (methods Topic 1).

#### I-3: The Au-port comparison lacks its control description and resolution data (B-03, B-04, B-05)

The bridge detector's absorber, collector, chip and operating point are not described, so the faster decay cannot be assigned to the port alone, and the conclusion that conductance wins over heat capacity has no estimate behind it. No baseline resolution is reported for the bridge design, although the conclusion speaks of an effect on resolution.

#### I-4: The proposed mechanism of the gain is not backed (F-05)

The gain with Al/Au is said to be "consistent with" heat capacity, coupling and pair breaking. The lower heat capacity is in the right direction, but heat capacity does not even order Au against Cu (Cu has about twice as much and resolves better), the normal-state coupling of Al does not describe a superconducting film, and no signal height, collection efficiency or thermal estimate is given.

## 4. Minor and cosmetic points

- The quoted Au and Al/Au line widths do not match the spectra (E-02). Fig. 6 shows about 1.9 keV (Au) and 0.33 keV (Al/Au) at half maximum; the text gives 1.37 and 0.109 keV. The Cu value agrees with the same reading method (1.31 against 1.28 keV). The conclusions rest on the baseline resolutions, not on these widths.

![Fig. 6 with measured half-maximum widths and the quoted widths](figures/fig6_widths.png)

*Black bars: half-maximum width read from the plot; orange bars: width quoted in the text, centred on the same point. From Fig. 6 of Angloher et al., arXiv:2608.09544v1; cropped and overlaid.*

- "Slightly worse" Cu noise holds only at low frequency: the plotted Cu/Au noise power is 1.4 to 3 below about 30 Hz, but about 40 at 1 kHz and 250 at 10 kHz (F-02).
- The cited work gives nearly equal electron-phonon coupling constants for Cu and Au (λ 0.20 and 0.18 calculated, 0.14 and 0.15 experimental), for bulk normal metals, so it does not show that Cu is weaker (D-05).
- Table 1 heat capacities fit about 18-20 mK, but the Al/Au value needs 0.17 mm² of Au, not the printed 0.13 mm², and the Cu/Au ratio (1.95) differs from the 1.7 expected from volumes at one temperature (D-02).
- Quasiparticle diffusion over 1 mm should take about 10 µs to 1 ms for diffusivities of 10⁻³ to 10⁻¹ m²/s (assumed), shorter than the observed rise (D-07).
- Kβ in the Al/Au spectrum is a weak, irregular feature, not clearly resolved (E-01). The shoulder's origin is untested (E-04).
- Reproducible, scalable production is asserted without data (A-05).
- Higher heat capacity as the cause of slow Cu pulses is plausible but not estimated (D-04).
- The collection-efficiency limit suggested by the TES-on-absorber benchmarks compares detectors of different mass, sensor and noise (C-03).
- ±0.3 eV is statistical only; no baseline distribution or calibration systematics are shown (E-05).
- References [25], [29] and [35] are the same paper; [16] has "???" for a place of publication.
- Cannot be evaluated: statements resting on [12] and [31] (B-02, B-07, C-01).

## 6. References

[9], [6] and [34] support their use. [15] supports diffusion with trapping but not the proposed millisecond effect. [35]/[29] supports the statement on Al but not the one on Cu against Au. [12] and [31] could not be read.

## 7. Methods

Sound: a common absorber size, wire and TES design; a documented resolution procedure; templates and noise spectra shown. Gaps: the noise, template and resolution figures do not close (Topic 1); no fit or linearity information (Topic 2); one device per design with unstated operating points (Topic 3); no thermal estimates (Topic 4); no data statement (Topic 5).

## 8. What would settle the open questions

1. Publish the noise spectra, templates, signal height per keV and baseline amplitude distributions used for Table 1. **(smallest set, with item 2)**
2. State the units of the Fig. 5 noise spectra and show the line fits on Fig. 6, correcting the widths or the figure. **(smallest set)**
3. Give Tc, bias, bath temperature and run for each detector, and describe the bridge detector.
4. Move one TES chip between collectors, or measure several devices per design at matched noise.
5. Measure the fraction of deposited energy reaching the TES for each collector.
6. Fit a thermal model with stated heat capacities and conductances.

There are no Critical findings; items 1 and 2 address the numerical disagreements.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: more absorber materials usable | established |
| A-02: tested on various targets | established |
| A-10: measurements aimed at interface transmission | established |
| B-03: island decays faster than bridge | established in part |
| B-05: port and collector effects on transmission and resolution studied | established in part |
| E-05: 21.5 eV with Al/Au | established |
| E-07: Al/Au best of three | established |
| F-04: collector material plays a significant role | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | More absorber materials | 1 | Supported | none | High |
| A-02 | Tested on various targets | 1 | Supported | none | High |
| A-03 | TES resolution and deployments | 1 | Supported | none | Medium |
| A-04 | NaI incompatible with W deposition | 1 | Supported | none | High |
| A-05 | Reproducible, scalable TES production | 2 | Unsupported | Minor | Medium |
| A-06 | Initial phonon timescales | 1 | Supported | none | Medium |
| A-07 | What sets boundary resistance | 1 | Supported | none | Medium |
| A-08 | Al heat capacity negligible | 1 | Supported | none | High |
| A-09 | Al coupling larger than Au, Cu | 1 | Supported | none | Medium |
| A-10 | Aim of the work | 1 | Supported | none | Medium |
| B-01 | Bridge as bottleneck | 1 | Supported | none | Medium |
| B-02 | Earlier island results | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Island decays faster | 2 | Partially Supported | Major | Medium |
| B-04 | Conductance dominates heat capacity | 2 | Unsupported | Major | Medium |
| B-05 | Effect of port geometry and collector on resolution | 2 | Partially Supported | Major | High |
| B-06 | Island adopted | 1 | Supported | none | Medium |
| B-07 | Ball versus wedge bonding | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Best earlier Au-collector result | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | Directly deposited TES benchmarks | 1 | Supported | none | High |
| C-03 | Collection efficiency as limit | 2 | Partially Supported | Minor | Medium |
| D-01 | Only the collector varied | 2 | Partially Supported | Major | High |
| D-02 | Collector heat capacities | 1 | Partially Supported | Minor | Medium |
| D-03 | Pulse shapes of the three detectors | 1 | Supported | none | High |
| D-04 | Cu slow because of heat capacity | 2 | Partially Supported | Minor | Medium |
| D-05 | Cu coupling weaker than Au | 2 | Unsupported | Minor | Medium |
| D-06 | Al/Au slowness not from heat capacity | 1 | Supported | none | Medium |
| D-07 | Quasiparticle diffusion timescale | 2 | Unsupported | Minor | Medium |
| E-01 | Which lines are resolved | 1 | Partially Supported | Minor | Medium |
| E-02 | Au and Al/Au line widths | 1 | Contradicted | Minor | Medium |
| E-03 | Cu line width | 1 | Supported | none | Medium |
| E-04 | Low-energy shoulder | 2 | Unsupported | Minor | Medium |
| E-05 | 21.5 eV with Al/Au | 2 | Supported | none | Medium |
| E-06 | Au and Cu resolutions | 1 | Supported | none | Medium |
| E-07 | Al/Au best of three | 1 | Supported | none | High |
| E-08 | Not previously demonstrated | 2 | Supported | none | Low |
| F-01 | Noise conditions differ | 1 | Supported | none | High |
| F-02 | Cu noise slightly worse | 1 | Partially Supported | Minor | Medium |
| F-03 | Cu gain due to collector | 2 | Unsupported | Major | High |
| F-04 | Collector choice matters | 2 | Partially Supported | Major | Medium |
| F-05 | Mechanisms behind the improvement | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [9] Angloher et al. 2023, arXiv:2111.00349v2 | full_text | confirmed |
| C-002 | [35] Tong et al. 2019, arXiv:1907.01364v1 | full_text | confirmed |
| C-003 | [15] Yen et al. 2014, arXiv:1406.7308v1 | full_text | confirmed |
| C-004 | [6] Chang et al. 2025, arXiv:2503.03683v2 | full_text | confirmed |
| C-005 | [34] Angloher et al. 2023, arXiv:2212.12513v2 | full_text | confirmed |
| C-006 | [13] Angloher et al. 2024, arXiv:2307.11139v1 | abstract | confirmed |
| C-007 | [14] Angloher et al. 2025, arXiv:2507.02429v1 | full_text | confirmed |
| C-008 | [1] Angloher et al. | metadata | unverified |
| C-009 | [2] Billard et al. | metadata | unverified |
| C-010 | [11] Artuso et al. | metadata | unverified |
| C-011 | [12] Zema et al. | metadata | unverified |
| C-012 | [17] Klemens | metadata | unverified |
| C-013 | [18] Usher and Srivastava | metadata | unverified |
| C-014 | [20] Kapitza | metadata | unverified |
| C-015 | [22] Swartz and Pohl | metadata | unverified |
| C-016 | [23] Raya-Moreno et al. | metadata | unverified |
| C-017 | [31] Shera | none | unverified |
| C-018 | [32] Kellermann | none | unverified |
| C-019 | [33] Wagner | none | unverified |
| C-020 | [36] Gatti and Manfredi | none | unverified |
| C-021 | [38] Braun | none | unverified |
| C-022 | Journal version of the reviewed paper (2026) | metadata | unverified |

## Appendix C: Limits of this review

- [12] (publisher returned 503; repository host blocked; no arXiv copy) and the theses [31], [32], [33], [38] (hosts blocked) were not read. Sources listed as unverified in Appendix B were checked as records at most; the standard-background verdicts that mention them rest on established knowledge, not on reading them.
- Other background references were checked as records only, or not at all (see the Phase 1 file); none carries a negative finding.
- Preprint versions were read for [9], [15], [34], [35] and [13].
- Plot values come from digitised figures; no raw data are available.
- The journal version was not reviewed or compared with the preprint.
- C-006 and C-007 were searched for the relevant passages rather than read in full.
- The heat-capacity constants and the optimal-filter expression used in the checks are textbook values recalled, not taken from an opened source.
