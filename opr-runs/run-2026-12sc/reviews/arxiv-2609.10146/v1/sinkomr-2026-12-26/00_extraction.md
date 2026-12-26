# Phase 0: Extraction

## 1. Bibliographic header
- Title: Post-fabrication trimming of a 1024-pixel, single-photon counting, Microwave Kinetic Inductance Detector array with a pixel pitch of 150 micron
- Authors as printed: Wilbert Ras-Vinke, Hessel Schulte, David J. Thoen, Kevin Kouwenhoven, Steven A.H. de Rooij, Tonny A.H.M. Coppens, Jochem J.A. Baselmans, Pieter J. de Visser
- Server: arXiv:2609.10146v1 [physics.ins-det], submitted 9 Sep 2026; 11 pages, 6 figures; publicly available.
- Notices: none found on the abstract page (https://arxiv.org/abs/2609.10146v1); no ancillary files.

## 2. Abstract (verbatim)
"Microwave Kinetic Inductance Detectors are superconducting resonators capable of single-photon counting with energy resolving capability at visible and near-infrared wavelengths. Their zero read noise, extremely low dark counts, and compatibility with frequency-division multiplexing make them well suited for large imaging arrays. The detector yield of these arrays is often limited by the fabrication-induced frequency scatter leading to resonator collisions. We find that the tight packing of the pixels can add significant frequency scatter as well. We developed a post-fabrication correction method that is suitable for tightly packed arrays with a pixel pitch of 150 µm. We demonstrate this method on a 1024-pixel array multiplexed on a single octave of readout bandwidth and show a reduction in frequency scatter from 1.1 × 10−2 to 3.5 × 10−4 and an increase in yield from 76 % to 94 %."
The listing abstract agrees.

## 3. Figures, tables, equations
- Eq. (1), p.2: yield P0 as a squared product of 1 − [erf((nλD+λmin)/(√2σ)) − erf((nλD−λmin)/(√2σ))]/2, cited to [22]. σ is defined (p.2) as the fractional standard deviation of each FM[n] about FD[n].
- Fig. 1, p.2: P0 vs σ for N = 1000, 2000, 4000; λD = 35, 17, 9 dF; 95 % at σ = 3.5e-4, 1.4e-4, 4.6e-5 (text: 0.5e-4). Top axis "σ × Ql (MHz)".
- Fig. 2, p.3: device A photographs; mapping setup.
- Fig. 3, p.5: trimming method (new frequencies, finger lengths by 6th-degree fit, one pixel during trimming).
- Fig. 4, p.6: (a) |S21|² before and after (after trace drawn near −35 dB); (c,d) spacing histograms in units "λ×Ql (MHz)"; (e) yield vs λmin: 76 % and 94 % at λmin = 4dF.
- Fig. 5, p.8: (a,b) εM, ε, εtrim; σM = 1.6e-2, σ = 1.1e-2, σtrim = 3.5e-4; (c) map of ε; (d) εtrim vs FDtrim, values between about −2.3e-3 and +0.3e-3, centred near −0.8e-3 (read, ±0.1e-3); (f) map of εtrim.
- Fig. 6, p.9: device B (150 µm) σM = 9.4e-3, σ = 4.4e-3; device C (450 µm) σM = 4.5e-3, σ = 1.1e-3; (b,f) fit of εM vs FD rises from about 14e-3 to 42e-3 (B) and 10e-3 to 25e-3 (C) over 4.1–7.8 GHz (read, ±2e-3); (d,h) maps.
- Table I, p.7: fabricated 1023; mapped 1012 / 1008 and then 1020 (layout as printed: before 1012, 1.1e-2, 782; after 1008, 3.5e-4, 962). λmin = 8.0e-5.

## 4. Methods as stated
- Samples: A (32×32, 150 µm, trimmed; tapered 4 µm inductor, 1 µm gaps; symmetric finger cuts; holes in surrounding ground plane; β-Ta 41 nm, Lk 71 pH/□), B (32×32, 150 µm) and C (every third row and detector of B, 450 µm), β-Ta 47 nm, Lk 56 pH/□, same wafer, similar off-centre position (p.3–4). The abstract names only the 1024-pixel array; the conclusions name a 150 µm and a 450 µm array. Figures show A (2–5) and B, C (6).
- Fabrication (p.4): NbTiN on C-plane sapphire, EB lithography (10 nm step), RIE; trimming by the same EB process with 1 nm step.
- Measurement (p.4): dilution refrigerator, 25–100 mK; Nb and Cryophy shields; VNA S21; resonances at S21 minima; room-temperature optical line-scan mapping with a smartphone.
- Trimming (p.5): order-preserving target comb with constant λDtrim per band; three outlier pixels not trimmed; unmapped resonators trimmed to ~9 GHz.
- Analysis: σ after quadratic-fit removal (before), no removal (after); σlim from a KDE "width" of the lower-band spacing distribution; Ql from Lorentzian fits [37,38]; noise PSD of "two random sets of 10 detectors", phase sampled at 1 MHz.
- Left unstated: which chips and cooldowns the noise data come from; readout power and temperature for noise; number of resonators entering the Ql averages; how σlim's width is defined; uncertainties on yield and σ.

## 5. Supplementary material
None referred to. The paper points to a Zenodo reproduction package (doi:10.5281/zenodo.22675240; MIT licence; code zip and 1.76 GB data zip), which this review opened in part.

## 6. Data and code availability
"The raw data and code are made available on Zenodo to reproduce all the results in this work."

## 7. Headline claims
| Claim | Location | Tier |
|---|---|---|
| Tight packing can add significant frequency scatter | Abstract | 2 |
| Trimming method suits arrays at 150 µm pitch | Abstract, Concl. | 2 |
| Scatter 1.1e-2 → 3.5e-4 (factor > 30) | Abstract, Sec. III A | 2 |
| Yield 76 % → 94 % | Abstract, Concl. | 2 |
| Trimming has no effect on noise or Q | Concl. | 2 |

## 8. Open questions
- Q-1 (p.2): With σ as defined, is the erf argument in Eq. (1) correct?
- Q-2 (p.7): Does std(λtrim)/√2 equal 4.9e-5 for the distribution in Fig. 4d?
- Q-3 (p.7, p.10): Which detectors, chip and cooldown give the noise comparison, and where is it shown?
- Q-4 (p.7): The body says yield "76 % to 95 %"; abstract, Fig. 4e and Table I give 94 %. Which?
- Q-5 (p.4): Can B and C have "approximately the same" frequency spacing with 1024 and ~121 resonators?
- Q-6 (p.9–10): Is the slope of εM vs FD the same in B and C, as stated?
- Q-7 (p.3–4): Which of "spatial neighbors" and "frequency neighbors" is 2.7 mm and which 88 MHz?
- Q-8 (p.1): Does [18] report a multiplexing factor of 4000?
- Q-9 (p.6): Is the −35 dB offset of the after-trimming trace disclosed?
- Q-10 (p.2, p.6): Are the "MHz" units of σ×Ql and λ×Ql correct?
- Q-11 (p.5): Which of [22] or [24] is the laser-writing trimming method?
- Q-12 (p.8): What is the meaning of the −0.8e-3 mean offset after trimming?
