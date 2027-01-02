# Extraction

## 1. Bibliographic header

- Title: SuMAC: On-sky demonstration of multi-pixel on-chip millimeter-wave spectroscopy at the Large Millimeter Telescope
- Authors: M. Becerril-Tapia, P. S. Barry, C. S. Benson, C. M. Bradford, T. L. R. Brien, S. C. Chapman, S. Doyle, V. Gómez-Rivera, S. Hailey-Dunsheath, J. Hernández-Aguilar, J. L. Hernández-Rebollar, D. H. Hughes, E. Kane, K. S. Karkare, A. M. Lapuente, R. McGeehan, R. Naranjo-Romero, A. Papageorgiou, J. Redford, I. Rodríguez-Montoya, S. Rowe, D. O. Sánchez-Argüelles, S. Savorgnano, A. Tan, J. Vega-Méndez
- Venue: arXiv astro-ph.IM; comments say submitted to SPIE Astronomical Telescopes + Instrumentation 2026 proceedings
- Identifier: arXiv:2608.03789; version reviewed v1 (4 Aug 2026); publicly available
- Notices: none found on the arXiv abstract page (v1 only, no withdrawal, no journal reference, no ancillary files)

## 2. Abstract

"The SuperSpec-MUSCAT Collaboration (SuMAC) is an effort to operate SuperSpec spectrometers in the MUS- CAT instrument at the Large Millimeter Telescope (LMT). SuperSpec is an on-chip filterbank spectrometer using kinetic inductance detectors (KIDs), with moderate R ∼ 200 spectral resolution for observing in the 1 mm atmospheric window (190-300 GHz). While nominally a continuum camera operating a 1.1 mm, MUSCAT was also designed to operate as a testbed for pioneering detection technologies. In July 2025, three SuperSpec devices were installed and commissioned in the MUSCAT cryostat with minimal modifications to the system. This work presents an overview of SuperSpec’s deployment and performance in MUSCAT along with the main results from the Summer 2025 observation campaign. Highlights include the detection of CO emission line in the galaxy NGC253, mapping the Orion KL region, and preliminary line intensity mapping scans."

The arXiv listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p.3): cryostat, focal plane, three-pixel array (devE central and devB: 110 channels; devA: 50).
- Fig. 2-4 (pp.4-5): optics, cold electronics (30 dB input attenuation), readout.
- Fig. 5 (p.6): installation photographs.
- Fig. 6 (p.7): S21 sweeps, window closed, 90 mK. Caption: devA 49 resonators 84-119 MHz (text: 84-149 MHz); devE 122, 114-440 MHz; devB 122, 114-424 MHz. Deepest dips read from the panel: about 17-20 dB (±1 dB); text says ∼6 to ∼15 dB. devA panel shows narrow dips up to about 190 MHz.
- Eq. for R_k (p.7): (f_hot - f_cold)/210 K. Loads 287 K and ∼77 K (conclusions say 300 K).
- Fig. 7 (p.8): load sweeps (devE) and responsivities. |df/dT| up to about 7700 Hz/K (devE) and about 2300 Hz/K (devB).
- Eq. 1 (p.8): NET_k = sqrt(S_k,ff)/R_k.
- Fig. 8 (p.9): lab NET. Histogram modes: cold 10 and 32 mK/√Hz (10 Hz, 0.1 Hz); hot 20 and 93 mK/√Hz. Panel a x axis is labelled MHz; the markers in it are labelled in Hz.
- Fig. 9 (p.11): beam maps of four channels (four maps at 220.9-280.4 GHz, printed fit widths 9.0-10.65 arcsec) and FWHM against frequency for 77 devE channels, with a line labelled 1.22 λ/D. From the embedded image: major axis 7.0-9.8 arcsec (median 8.6), minor 4.4-7.7 (median 6.6); power-law fits FWHM ∝ ν^(-0.34±0.07) (major) and ν^(-0.32±0.10) (minor), fit errors only.
- Fig. 10 (p.12): on-sky NET per detector from timestreams (a) and maps (b), coloured by 1-exp(-τX) from 0.1 to 0.5. Panel a has a sharp lower edge near 70 mK√s; panel b extends to about 35 mK√s. Text: medians 106 (range ∼80-318) and 115 (∼70-360) mK√s.
- Fig. 11 (p.13): NGC 253 spectrum, about 26 channels, 205-287 GHz. One channel at 230.0 GHz reads T_b = 12.8 ± 1.4 K (±0.2 K reading); other channels are between -3 and +1 K with error bars 1.4-5.5 K. Integration time, channel width and error-bar definition are not given.
- Fig. 12 (p.14): Orion KL maps at 199.25, 230.02, 249.70, 292.92 GHz in Jy/beam, spanning about 4 arcmin in Dec ticks (-5°21' to -5°25'), with SCUBA-2 850 µm contours.

## 4. Methods

- Three SuperSpec pixels in the MUSCAT cryostat, base temperature 90 mK (window closed), ∼95 mK on sky (p.5-6).
- Added metal-mesh high-pass filter and polariser; new LNAs; hybrid MUSCAT/SuperSpec readout; chopper wheel (5 Hz rotation, 10 Hz modulation) (pp.3-5).
- Hot/cold load test: 5 min of timestream per load, devE and devB (pp.7-8).
- Campaign 18 July to 29 August 2025, 16 nights (p.9).
- Observation types: raster maps, skydips, position switching, azimuth scans (pp.9-10).
- Beam fits: 2D Gaussian, 10 observations (text) or "a dozen" (Fig. 9 caption), Neptune, 3C84, 3C454.3; selection SNR > 5, 5 line-width separation, not overdriven, known response: 77 of 122 (p.10). Maps smoothed with a 1.88 arcsec Gaussian (Fig. 9).
- On-sky NET: gains from Neptune (companion paper), 5-10 Hz average; map method: σ in a 40-160 arcsec annulus times sqrt(t_int) (pp.10-11).
- NGC 253: central pixel, "pointing-switching" (p.11). Orion: 12 raster maps (p.12).

Left unstated: filter resolving power as measured; calibration uncertainty and beam-dilution correction; number of observations in Fig. 10; integration times; error-bar definitions in Figs. 9 and 11; which observations used the chopper; atmospheric correction applied to the NET; NET of devB on sky.

Samples: abstract and title speak of three devices / multi-pixel; Sec. 2 says results focus on the central pixel; on-sky figures (9-12) show devE only; lab figures 6-8 show devE and devB (devA in Fig. 6 only).

## 5. Supplementary material

None supplied; arXiv lists no ancillary files. The text relies on four companion proceedings (refs 6-9). Ref 7 was found as arXiv:2608.03790 and read. Refs 6, 8 and 9 were not found by the searches run.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Title: multi-pixel on-chip spectroscopy demonstrated on sky (tier 2).
2. Abstract: three devices installed and commissioned (tier 2).
3. Conclusions: lab NET of 10 and 20 mK/√Hz (tier 2).
4. Sec. 4.2 and conclusions: on-sky NET 106 mK√s (tier 2).
5. Abstract: CO detection in NGC 253 (tier 2).
6. Abstract: Orion KL mapping (tier 2).
7. Abstract: preliminary LIM scans (tier 1).

## 8. Open questions

- Q-1 (p.13): Is a 12.8 K channel-averaged brightness temperature possible for NGC 253 at R ∼ 200?
- Q-2 (p.11): Do the fitted beam widths scale as λ/D?
- Q-3 (p.11): Is 1.22 λ/D the right limit for a FWHM?
- Q-4 (p.10): Do the planet-based gains include a beam-dilution correction?
- Q-5 (p.1, p.3): What on-sky result uses more than one pixel?
- Q-6 (p.7): How linear is the responsivity between 77 and 287 K?
- Q-7 (p.12): Is "6” × 6”" meant to be arcminutes?
- Q-8 (p.8, p.17): Ref [10] is cited for noise correlations; should it be [8]? Do refs 8 and 11 have correct title and pages?
- Q-9 (p.12): Why does Fig. 10a stop sharply near 70 mK√s?
- Q-10 (p.13): What supports lower intrinsic noise at 95 mK?

No text addressed to a reviewer or an AI system was found.
