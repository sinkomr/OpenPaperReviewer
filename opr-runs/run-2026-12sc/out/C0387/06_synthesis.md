# Review of "SuMAC: On-sky demonstration of multi-pixel on-chip millimeter-wave spectroscopy at the Large Millimeter Telescope"

| | |
|---|---|
| Paper | arXiv:2608.03789v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports installing three SuperSpec on-chip filter-bank spectrometers in the MUSCAT cryostat on the 50 m Large Millimeter Telescope, laboratory load tests, and first sky results: beam fits, sensitivity, a CO line in NGC 253 and maps of Orion KL. Installation, cold operation, a CO detection and continuum-like maps stand. The on-sky results are all from one pixel, so "multi-pixel" spectroscopy is not shown. The most important quantitative problem is the temperature scale: the NGC 253 channel reads 12.8 K, several times more than published CO data allow for a channel 1500 km/s wide. The same planet-based gains set the on-sky sensitivity, whose reference, beam-dilution correction and uncertainty are not given.

**In plain language.** The team put a new kind of chip-sized spectrometer on a large telescope and saw real signals from the sky. Only one of its three sensors is shown doing so. The brightness scale on the galaxy spectrum looks too high, so the sensitivity numbers should be treated as provisional.

## 2. What the paper establishes

- Three devices were installed and read out cold at about 90-95 mK (A-01, A-03); load changes move the resonances (B-01).
- A stated selection gives 77 usable central-pixel channels, 198-296 GHz (C-01), with beams of about 4-10 arcsec (C-02) and weak lobes near 10% (C-05).
- On sky, two noise estimators give similar median values in one common calibration scale (D-02), and noise is higher at higher extinction (D-03).
- A line at the CO(2-1) frequency is detected in NGC 253 at about 9 error bars, with other channels consistent with zero (E-01).
- Orion KL is mapped in four channels, matching SCUBA-2 structure (E-04, E-07).
- Methods done well: per-detector PSDs across five decades of frequency under two loads; explicit channel-selection criteria; a line-free-channel null in the spectrum.
- To the extent searched, no earlier on-chip spectrometer deployment on a larger dish was found (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Multi-pixel" on-sky spectroscopy rests on one pixel (F-01)

Figs. 9-12 show the central pixel (devE). Sec. 2 says the other pixels will be presented later, and the companion pipeline paper also uses only devE [C-003]. What stands is single-pixel on-sky spectroscopy with a three-pixel array installed. Any sky result from devB would settle it; otherwise the title should be narrowed.

#### I-2: The temperature scale of the spectrum is implausibly high (E-02)

Fig. 11 shows 12.8 K at 230.0 GHz. For R ∼ 200 the channel is c/R = 1500 km/s wide, so a 12.8 K channel mean needs 1.9e4 K km/s of CO(2-1). SMA data give 1.0e3 K km/s in a 20 arcsec beam and at most 6.5e3 K km/s at the five brightest positions at about 1 arcsec [C-001]; a single dish gives 1.06e3 K km/s at 23 arcsec [C-002]. These are channel means of 0.7-4 K. The interferometer misses 21% of the flux; even scaling the 1 arcsec peak up for this leaves a factor of 2.3 (1.6 if R = 300), and SuMAC’s 8 arcsec beam should read well below that peak. The paper calls the spectrum preliminary but gives no hint of an uncertainty this large.

*Hypothesis, not established:* the planet-based gains may lack a beam-dilution correction. The companion's gain is model brightness temperature over fitted amplitude [C-003]; if that amplitude is the observed peak rather than the planet's surface value, temperatures are too high by about 8-18 for an 8 arcsec beam and assumed planet diameters of 2.3-3.6 arcsec. The companion's Gaussian-times-disc fit may already handle this. The gain code, or recovering Neptune's model temperature after correction, would decide. A plotted line-peak temperature, if that is what was meant, would be another explanation and should be stated.

#### I-3: Sensitivity values lack a defined reference (B-03, D-01)

*Laboratory (B-03).* 10 and 20 mK/√Hz use one responsivity, the average slope from 77 to 287 K. SuperSpec load curves are not straight [C-004]. If frequency shift went as -T^p (assumed), the values would be 6.8 and 26 (p = 0.5), 8.2 and 23 (p = 0.75), or 10 and 20 (p = 1); published curves do not fix the shape. A small load step at each temperature settles p.

*On sky (D-01).* 106 mK√s is the central-pixel median at 5-10 Hz in the pipeline's scale. The footnote says a dilution correction must be applied without saying whether it was, no calibration uncertainty is quoted, and position switching at 10-15 s samples far lower frequencies. The gain equation and its error budget would settle it.

## 4. Minor and cosmetic points

- C-03: the beam narrows with frequency but not as λ/D. Fits to the Fig. 9 points give FWHM ∝ ν^(-0.34±0.07) (major) and ν^(-0.32±0.10) (minor), fit errors only; λ/D falls by 0.67 from 198 to 296 GHz, the widths by about 0.88. Fit unsmoothed single observations to test a constant blur.
- A-04: lower intrinsic noise at 95 mK than at 250 mK is stated with a citation to a study made at 230 mK only [C-004]; it should read as an expectation.
- D-05: the factor of 15 between window and sky values is assigned to a list of causes with no estimate of any; a budget and dark noise at two temperatures would settle it.
- B-07 (also): Sec. 4.2 says the sky loading is “much higher than the cold load”, Secs. 3.1 and 5 that it is closer to the cold load.
- C-04: the 1.22 λ/D line is a first-null radius; the FWHM limit is 1.03 λ/D, so beams are 1.2-1.55 times the limit, and width does not show good coupling.
- A-02: R ∼ 200 is deferred to a companion that was not found.
- A-07: dev B responds about three times less than dev E (Fig. 7c); no dev B noise or sky data are identified.
- B-02: two-load secant; 287 K in Sec. 3.1, 300 K in Sec. 5.
- B-04: 93/20 = 4.7, above "up to four times".
- B-05, D-04: the causes given (photon, recombination, wave noise) are not separated from responsivity change or the atmosphere correction, which alone raises NET by about 1.45 between extinction 0.2 and 0.45.
- B-06: "Redford et al. (2026)10" should presumably be ref 8. B-07: sky loading relative to the loads is not shown.
- D-06: no value or citation for "other LMT instruments".
- E-03: outflow statement not found in the part of ref 17 read. E-06: CO share of the 230 GHz excess not quantified. E-08: no LIM data shown.
- F-02: no chopped/unchopped comparison.
- A-05: dev A range 84-149 MHz (text) against 84-119 MHz (caption). A-06: dips reach about 17-20 dB.
- E-05: "6″ × 6″" must be arcminutes (inferred from Fig. 12).
- Fig. 8a axis reads MHz for Hz; Fig. 10a has an unexplained sharp floor near 70 mK√s; "mean" (Sec. 5) against "median" (Sec. 4.2); 10 observations (text) against "a dozen" (Fig. 9).
- References: ref 8 carries ref 6's title; ref 11 is printed with ref 4's page range and year 2022, the record being JATIS 10, 045003 (2024).
- No data or code availability statement.

## 6. References

Ref 16 and ref 18 support their use. Ref 7 (read on arXiv) supports the reduction method but contains no dilution factor or loss budget. Ref 21 (arXiv) does not support the 95 against 250 mK comparison. Ref 17 supports the earlier CO detections; the outflow statement was not found in the part read. Refs 10 and 11 could not be read. Refs 6, 8 and 9 were not found.

## 7. Methods

Sound: direct window-load measurements with full noise spectra; stated channel selection; two noise estimators; line-free channels as a null. Gaps: responsivity linearity; calibration reference, source-size correction and uncertainty; diffraction limit definition and scaling fit; integration times and channel widths for the spectrum; data availability.

## 8. What would settle the open questions

1. Publish the gain equation with numbers for one detector, including the planet's beam filling; compare the integrated NGC 253 line with single-dish data at matched beam. (Smallest set for I-2 and the on-sky part of I-3.)
2. Show one devB sky result, or narrow the title (I-1).
3. Measure responsivity by small load steps near 77 and 287 K (I-3).
4. Fit the beam exponent on unsmoothed data (C-03).
5. Give a sensitivity budget and dark noise at two temperatures (A-04, D-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: multi-pixel on-sky spectroscopy | established in part |
| A-01: three devices installed and commissioned | established |
| B-03: laboratory NET 10 and 20 mK/√Hz | established in part |
| D-01: on-sky NET 106 mK√s | established in part |
| E-01: CO detection in NGC 253 | established |
| E-04: Orion KL mapping | established |
| E-08: preliminary LIM scans | not established (no data in this paper; cannot be evaluated) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | three devices installed | 2 | Supported | none | High |
| A-02 | resolving power | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | operating temperature | 1 | Supported | none | Medium |
| A-04 | lower intrinsic noise | 2 | Unsupported | Minor | Medium |
| A-05 | resonator counts | 1 | Partially Supported | Cosmetic | High |
| A-06 | dip depths | 1 | Partially Supported | Cosmetic | Medium |
| A-07 | two devices performed well | 2 | Partially Supported | Minor | Medium |
| B-01 | load response visible | 1 | Supported | none | High |
| B-02 | responsivity from two loads | 2 | Partially Supported | Minor | Medium |
| B-03 | laboratory NET | 2 | Partially Supported | Major | Medium |
| B-04 | 1/f degradation factors | 1 | Partially Supported | Cosmetic | High |
| B-05 | cause of higher hot-load NET | 2 | Unsupported | Minor | Medium |
| B-06 | correlated noise | 2 | Cannot Evaluate | Minor | Medium |
| B-07 | sky loading | 2 | Unsupported | Minor | Low |
| C-01 | channel selection | 1 | Supported | none | High |
| C-02 | beam size | 1 | Supported | none | Medium |
| C-03 | beam follows λ/D | 2 | Partially Supported | Minor | Medium |
| C-04 | diffraction limit and coupling | 2 | Unsupported | Minor | High |
| C-05 | sidelobes | 1 | Supported | none | Medium |
| D-01 | on-sky NET | 2 | Partially Supported | Major | Medium |
| D-02 | two NET methods agree | 2 | Supported | none | Medium |
| D-03 | NET rises with loading | 1 | Supported | none | Medium |
| D-04 | wave noise as cause | 2 | Unsupported | Minor | Medium |
| D-05 | reasons for lower on-sky sensitivity | 2 | Unsupported | Minor | Medium |
| D-06 | consistency with other LMT instruments | 2 | Unsupported | Minor | High |
| E-01 | CO detection | 2 | Supported | none | Medium |
| E-02 | spectrum amplitude | 2 | Contradicted | Major | Medium |
| E-03 | earlier CO observations | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Orion KL maps | 2 | Supported | none | High |
| E-05 | mapped area | 1 | Contradicted | Cosmetic | High |
| E-06 | 230 GHz excess from CO | 2 | Partially Supported | Minor | Medium |
| E-07 | morphological agreement | 1 | Supported | none | High |
| E-08 | LIM scans | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | multi-pixel on-sky spectroscopy | 2 | Partially Supported | Major | High |
| F-02 | missing chopper offsets gains | 2 | Unsupported | Minor | Medium |
| F-03 | first on a large telescope | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sakamoto et al. 2011, NGC 253 CMZ | full text (arXiv) | confirmed |
| C-002 | Harrison et al. 1999 | abstract, part of text | confirmed |
| C-003 | Lapuente et al. 2026 | full text (arXiv) | confirmed |
| C-004 | Karkare et al. 2020 | full text (arXiv) | confirmed |
| C-005 | Kumar et al. 2008 | full text (arXiv) | confirmed |
| C-006 | Zapata et al. 2011 | abstract (arXiv) | confirmed |
| C-007 | Becerril-Tapia et al., MUSCAT focal-plane verification 2020 | abstract (arXiv) | confirmed |
| C-008 | Becerril Tapia et al., JATIS 2024 | metadata | unverified |
| C-009 | Benson et al., SPT-SLIM spectral characterization | abstract and introduction (arXiv) | confirmed |
| C-010 | Redford et al. 2022 | metadata | unverified |
| C-011 | Endo et al. 2019, DESHIMA first light | full text searched (arXiv) | confirmed |
| C-012 | Carlstrom et al., 10 m South Pole Telescope | abstract (arXiv) | confirmed |

## Appendix C: Limits of this review

- Refs 6, 8 and 9 (companion papers) were not found by web search; claims resting on them could not be evaluated.
- Refs 10 and 11 were not read (publisher pages not reachable; repository hosts refused by the session network policy).
- Ref 17 was read only in part. Several sources were read as arXiv versions.
- Values read from figures carry the uncertainties stated; the beam exponent and Fig. 10 ratios come from colour segmentation of embedded images and are approximate.
- Background references without identifiers (5, 12-15, 20) were not checked.
- No raw data were available.
