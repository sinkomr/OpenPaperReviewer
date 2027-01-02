# 00 Extraction

## 1. Bibliographic header

- Title: Direct tracking finds no light-induced slowing of carbon nanotube diffusion in water
- Authors: Yining Gan, Qi Pan, Steve Granick
- Venue: arXiv preprint, cond-mat.soft; arXiv:2612.02339v1, submitted 1 Dec 2026; 9 pages, 3 figures; publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.02339v1), read in this run; no ancillary files.
- Scope check: the paper reports new tracking measurements, so it is in scope.

## 2. Abstract (verbatim)

"Light has been reported to slow the diffusion of single-walled carbon nanotubes in water by up to 50%, an effect attributed to quantum friction between excitons and water. The main evidence came from fluorescence correlation spectroscopy. Here we track nanotubes of the same product directly, both shorter nanotubes (∼1 µm long, whose orientations are blurred at our frame rate) and longer nanotubes (∼2 µm long, whose orientations are resolvable). For the shorter nanotubes, after removing the bias from intensity-dependent detection, the diffusion coefficient changes over a twentyfold range of intensity are zero within the statistical uncertainty, 0.2 ± 0.5% per kW cm-2 (estimate ± SE). This is inconsistent with the decrease of at least 1.6% per kW cm-2 implied by the reported dependence. For the longer nanotubes, tracked over a two-fold range of intensity, we find no significant change in translational or rotational diffusion when the intensity is increased or decreased."

The listing abstract differs only in typography (ca., micrometer, plus/minus).

## 3. Figures, tables and equations

- Fig. 1a (p. 8): violins of per-trajectory D, brightest 600, seven intensities. Means about 2.35-2.55 µm²/s; s.d. bar about ±0.85 µm²/s (read ±0.1).
- Fig. 1b (p. 8): N per video, about 50 to 70, with wide bars. Text: 621 trajectories analysed at 0.25, 834 at 5.1 kW/cm² (p. 3).
- Fig. 1c (p. 8): ensemble MSD, 0.25, 2.0, 5.1 kW/cm²; about 0.75 µm² at 0.1 s and 10 µm² at 1 s.
- Fig. 2a,b (p. 8): MSD parallel/perpendicular and MSAD of longer tubes; legend 1.3, 2.5, 3.8 kW/cm²; caption says 2.5, 3.8, 5.1.
- Fig. 2c (p. 8): group means at 1.3/2.5/3.8: D∥ ≈ 1.63/1.62/1.64, D⊥ ≈ 0.76/0.75/0.77, Dr ≈ 1.86/1.96/1.98 (read ±0.02); s.d. about 0.25, 0.22, 1.2.
- Fig. 3 (p. 9): per-nanotube D∥, D⊥, Dr by intensity and order; schedule of the two protocols.
- Equation (p. 5): MSD(t) = 4Dt + 4σ² − (4/3)DΔt.
- Text values: s = +(1.3 ± 0.6)%/(kW cm⁻²) all trajectories, +(0.2 ± 0.5)% brightest 600 (p. 3); D = 2.45 µm²/s at lowest and highest intensity (p. 3); D∥ = 1.63, D⊥ = 0.76 µm²/s, Dr = 1.93 rad²/s (p. 3); predicted slope −1.6 to −2.0% at 561 nm (p. 4, 6).

## 4. Methods

- Samples: Signis SG65i CoMoCAT (Sigma-Aldrich 773735), 1% sodium deoxycholate, bath sonication, centrifugation, further sonication; shorter-tube sample filtered twice through 0.45 µm PTFE; diluted 100-fold, longer-tube sample a further threefold; sealed layer about 3.5 µm; 22 °C (p. 5).
- Imaging: 561 nm, epi, 100×/1.47 oil; qCMOS, 92 nm/pixel; dichroic Di02-R561; 605/70 nm bandpass for short tubes, 700 nm long pass for long tubes; 10 frames/s (100 ms) short, 100.5 frames/s (9.9 ms) long; 1,000 frames (p. 5).
- Intensity: output power × 50% (estimated) / area of a 50 µm disc (FWHM of Gaussian fit); 0.25 to 5.1 kW/cm² (p. 5).
- Tracking: mean-frame subtraction, LoG maxima, Hungarian linking, ≥25 frames (short), log-log MSD slope in 1.0-1.4 (about 23% excluded), ellipse fit for orientation, ≥5 frames (long) (p. 5-6).
- Analysis: two-lag D; σ = 0.12 µm on immobilised tubes; MSAD = 2Dr t; brightest 600 per intensity; OLS of ln D against I, trajectories independent (p. 6).
- Sample lists: abstract (shorter ~1 µm, longer ~2 µm); results (brightest 600 of the shorter at seven intensities; 13 longer tubes, twice at three intensities); methods (same); discussion ("shorter" 0.8-1.8 µm, longer ~2.0 µm; deoxycholate only). All have data shown.
- Not stated: number of videos, drops or preparations per intensity and their order for the shorter tubes; trajectory length distribution; where in the 50 µm field tracks were; whether the 23% cut precedes the brightness ranking; how brightness was defined; uncertainty on the longer-tube comparison; what optical signal the 605/70 filter passes; sample-plane power measurement.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"Raw data are at 10.5281/zenodo.24654164." No code statement. On 2026-12-26 doi.org reported the handle as not found (responseCode 100) and the Zenodo API returned "The persistent identifier is not registered".

## 7. Headline claims

| Claim | Where | Tier |
|---|---|---|
| Direct tracking finds no light-induced slowing | Title | 2 |
| Nanotubes of the same product are tracked directly | Abstract | 1 |
| Shorter tubes: slope 0.2 ± 0.5% per kW cm⁻², zero within uncertainty | Abstract, p. 3 | 2 |
| This excludes the decrease of at least 1.6% implied by ref. 1 | Abstract, p. 4 | 2 |
| Longer tubes: no significant change in translation or rotation | Abstract, p. 3 | 2 |

## 8. Open questions

- Q-1 (p. 5): What signal is imaged through a 605/70 nm filter, when (6,5) E11 emission is near 985 nm?
- Q-2 (p. 5): Is disc-average over a FWHM disc the intensity the tracked tubes see?
- Q-3 (p. 6): Is A561/A485 about 1 in ref. 1's spectrum?
- Q-4 (p. 6): What is the between-video scatter; does the SE include it?
- Q-5 (p. 3): What uncertainty applies to the 1% change of the longer tubes?
- Q-6 (p. 1, 8): Is the longer-tube intensity range two-fold or 2.9-fold?
- Q-7 (p. 6): Why does one Methods paragraph say all trajectories were averaged and another the brightest 600?
- Q-8 (p. 8, 9): Why is Dr given in µm² s⁻¹?
- Q-9 (p. 6): "D = 0.96 kW cm-2" has the wrong unit?
- Q-10 (p. 4): Does ref. 10 compute an axial drag?
- Q-11 (p. 4): Does ref. 1's FCS range reach low enough to test saturation below 0.25 kW cm⁻²?
- Q-12 (p. 7): Do these D values agree with ref. 1's for the same dispersant?
- Q-13: Does the data DOI resolve?

No text addressed to a reviewer or AI system was found.
