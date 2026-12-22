# Phase 0: Extraction

## 1. Bibliographic header

- Title: Temperature Evolution of Magnon-Polarons in the van der Waals Antiferromagnet FePS3
- Authors as printed: A. Krajewska, J. Kierdaszuk, M. Dub, E. Karpierz-Marczewska, M. Potemski
- Server: arXiv:2610.40968v1 [cond-mat.mtrl-sci], submitted 29 Oct 2026 (PDF dated 2 Nov 2026). Publicly available. 7 pages, 5 figures.
- Notices: none on the arXiv abstract page (checked 2026-12-22); v1 only.
- Scope check (batch): the paper reports new magneto-Raman measurements, so it is in scope.

## 2. Abstract (verbatim)

"Magnon polarons, hybrid excitations arising from magnon–phonon coupling, were investigated in the van der Waals antiferromagnet FePS3 using magneto-Raman scattering measurements at temperatures ranging from 4 K to the vicinity of the Néel temperature (TN = 118 K). The lower Zeeman-split component of the magnon-like mode, tuned by the magnetic field toward the lower-energy phonon mode, exhibits an avoided crossing. The corresponding magnetic field decreases from approximately 13 T at 4 K to 5.6 T at 85 K, bringing the effect within reach of a standard laboratory magnet. A model of three coupled bosonic modes shows that the magnon–phonon coupling constant, approximately 2.7 cm−1 at low temperatures, decreases significantly with increasing temperature, following a trend similar to the temperature-induced softening of the magnon mode. This decrease in magnon–phonon coupling is discussed in terms of a possible reduction in sublattice magnetization due to thermal fluctuations."

The arXiv listing abstract has the same wording.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): magnetic structure schematic.
- Fig. 2 (p. 3): zero-field spectra, 4, 30, 50, 75, 85, 100, 115, 125 K. P1 ≈ 89, P2 ≈ 94, P3 ≈ 107, M ≈ 121 cm−1 at 4 K.
- Eq. 1–2 (p. 3): three-mode Hamiltonian with F and counter-rotating G blocks; bare magnon E0M ± gµB B.
- Fig. 3 (p. 4): field maps (0–9 T), 4, 50, 75, 80, 85 K, with white line spectra at 0, 3, 6 T and dashed model lines. At 85 K, 6 T: one broad peak near 108 cm−1.
- Fig. 4 (p. 4): 75 K peak energies and model to 12 T. M+ points from about 3 T; minimum model separation ≈ 4.6 cm−1 at ≈ 7.9 T (text).
- Fig. 5 (p. 5): parameters at 4, 30, 50, 70, 75, 80, 85 K, no error bars. Read at 300 dpi:

| T (K) | E0M (±0.2) | E0P3 (±0.2) | Δ1=Δ2 (±0.01) | λ (±0.02) | g (±0.005) |
|---|---|---|---|---|---|
| 4 | 121.5 | 108.5 | 1.01 | 2.66 | 2.117 |
| 30 | 120.8 | 108.2 | 1.01 | 2.62 | 2.118 |
| 50 | 119.85 | 108.85 | 1.20 | 2.70 | 2.143 |
| 70 | 116.4 | 108.1 | 1.21 | 2.40 | 2.117 |
| 75 | 115.85 | 108.35 | 1.27 | 2.345 | 2.101 |
| 80 | 115.15 | 108.1 | 1.25 | 2.27 | 2.015 |
| 85 | 113.9 | 108.4 | 1.40 | 2.19 | 2.083 |

(energies and λ in cm−1; the ± values are reading uncertainties, not the paper's uncertainties.)

- Eq. 3 (p. 5): a tanh[1.82 (1.018 (TN/T − 1))^0.5] + c. For E0M: a = 40.63, c = 80.26 cm−1. For λ (p. 6): a = 2.75, c = −0.06 cm−1.
- Fig. S1 (SI p. 2): field maps 90–125 K; no visible field dependence.

## 4. Methods (pp. 2–3)

- Samples: "commercially available synthetic FePS3 single crystals"; "Thin flakes, a few micrometers thick, were exfoliated from the bulk crystals and deposited on Si/SiO2". Introduction: "We study bulk FePS3 crystals". The number of flakes measured is not stated. Abstract and conclusion name only "FePS3".
- Magneto-Raman, Faraday geometry, B ∥ c*, 0–9 T, 4–125 K, static He exchange gas; sensor on the sample holder.
- 633 nm, 1 mW, NA 0.81, 10 × 60 s; 400 mm spectrometer, 1200 gr/mm, "≈ 0.5 cm−1 per pixel".
- Heating: anti-Stokes "showed no heating"; no data shown.
- Analysis: least-squares fit of the Bogoliubov-diagonalised three-mode model; same λ for M+ and M−.

Unstated: how peak energies were extracted (line shape, background, peak count), weighting and uncertainties of the fit, parameter uncertainties and correlations, linewidths, polarisation, number of spots/flakes, field step.

## 5. Supplementary material

Ancillary file Supplemental_Material_FePS3.pdf (2 pages, Fig. S1) obtained from arXiv and read. No other supplementary item is referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The lower Zeeman branch shows an avoided crossing (abstract) — tier 1.
2. Crossing field falls from ≈13 T (4 K) to 5.6 T (85 K), within laboratory reach (abstract) — tier 2.
3. λ ≈ 2.7 cm−1 at low T (abstract) — tier 1.
4. λ decreases significantly with T (abstract, conclusion) — tier 2.
5. λ(T) follows a trend similar to the magnon softening (abstract) — tier 2.
6. The decrease is attributable to reduced sublattice magnetisation (abstract, Results, conclusion) — tier 2.
7. Coupled excitations resolved up to 85 K and their field evolution traced (conclusion) — tier 1.

## 8. Open questions

- Q-1: What are the uncertainties on λ, g, E0M, E0P3? (p. 5)
- Q-2: Does the stated Bogoliubov model produce Δ1 = Δ2 exactly, as Fig. 5b shows? (p. 5)
- Q-3: How can the model "reproduce" a zero-field splitting that the paper says is unresolved? (pp. 2, 4)
- Q-4: Are the two branches resolved at the crossing at 80 and 85 K? (Fig. 3)
- Q-5: Does linewidth broadening change the apparent splitting, and hence λ(T)? (Fig. 3)
- Q-6: Do the neglected P1 and P2 couplings change λ3(T)? (p. 3)
- Q-7: Is the 124 T spin-flop estimate consistent with high-field magnetisation data? (p. 1)
- Q-8: What M(T) does the sublattice-magnetisation argument use? (p. 6)
- Q-9: Can anti-Stokes spectra rule out heating of a few kelvin? (p. 2)
- No text addressed to a reviewer or an AI system was found.
