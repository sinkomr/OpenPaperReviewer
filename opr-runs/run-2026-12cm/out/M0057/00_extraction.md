# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A stochastic refrigerator at the human scale
- **Authors (as printed):** Marc Lagoin, Antoine Naert, Jean-Christophe Géminard
- **Venue:** arXiv preprint, cond-mat.stat-mech
- **Identifier:** arXiv:2612.36714v1 (submitted 22 Dec 2026; dated December 23, 2026 on the PDF). 6 pages, 5 figures. Public.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2612.36714v1), which also lists no ancillary files.
- Scope check: the paper reports new measurements (voltages, heats, distributions), so it is in scope.

## 2. Abstract (verbatim)

"We report the experimental realization of a stochastic refrigerator that provides direct access to thermodynamic fluctuations far from the thermodynamic limit. The working fluid is reduced to a single Brownian degree of freedom successively coupled to two thermal baths, while an electronic circuit imposes the refrigeration cycles through controlled transformations, analogous to expansions and compressions. As a result, the exchanged heat, supplied work, and cycle efficiency fluctuate strongly from one realization to the next and can be measured directly over thousands of cycles. We show that a statistical-thermodynamic description accounting for the non-Gaussian energy fluctuations of the nonequilibrium reservoirs quantitatively reproduces both the average performance of the refrigerator and the full probability distributions of its stochastic thermodynamic observables."

The listing abstract matches.

## 3. Figures, tables and equations

Marker values for Figs. 4 and 5 were taken from the vector drawing commands of the PDF page (not read by eye). Axis calibration from tick positions; uncertainty of the calibration about ±1% of full scale.

- **Fig. 1 (p. 3):** (a) blade in granular gas on a shaker; (b) circuit. Motors with series resistors R_H, R_L; capacitors C1, C2; switches s_H, s_L, s_D, s_Z, s_G; source G; discharge resistor R_Z.
- **Fig. 2 (p. 3):** cycle sketch.
- **Fig. 3 (p. 4):** V_C(t), two cycles, λ=0.5, kT_L=0.87 kT_H, kT_H=2.16e-6 J. Expansion steps about 0.058→0.029 V and 0.013→0.0065 V; compression steps about −0.07→−0.14 V and 0.097→0.194 V (±0.005 V).
- **Fig. 4a (p. 4):** ⟨Q_H⟩, ⟨Q_L⟩ (labelled Q_F), ⟨W⟩ and their sum against r = kT_L/kT_H; lines from Eqs. (3), (5), (6). Values in units of 1e-9 J:

| r | Q_H | Q_L | W |
|---|---|---|---|
| 0.044 | 9.23 | −4.53 | 0.01 |
| 0.092 | 8.10 | −3.85 | 0.64 |
| 0.167 | 4.62 | −1.27 | 3.44 |
| 0.262 | 2.50 | −1.09 | 3.55 |
| 0.40–0.44 | −4.92 (at 0.437) | 2.23 (at 0.397) | no marker |
| 0.524 | −10.46 | 5.81 | 9.90 |
| 0.548 | −13.49 | 7.44 | 10.53 |
| 0.730 | −16.96 | 9.22 | 12.74 |
| 0.873 | −25.11 | 13.39 | 16.60 |
| 0.913 (two states) | −24.99, −25.22 | 13.49, 16.11 | 15.21, 12.95 |
| 1.105 | −36.29 | 19.42 | 20.40 |
| 1.321 | −37.82 | 20.16 | 22.28 |
| 1.435 | −40.27 | 21.70 | 23.57 |

  Zero is taken from the drawn zero line; with it, Q_H + Q_L + W equals the plotted sum markers to 0.01e-9 J. The theory lines correspond to κ kT_H ≈ 9.34e-9 J (κ ≈ 4.3e-3); the paper does not state κ.
- **Fig. 4b (p. 4):** ⟨η⟩ against r with the curve of Eq. (8). Points (r, ⟨η⟩): (0.262, 0.27), (0.52, 0.60), (0.55, 0.70), (0.73, 0.71), (0.87, 0.73), (0.91, 0.77), (1.10, 0.91), (1.32, 0.90), (1.43, 0.84). Most error bars run off the top of the axis.
- **Fig. 5a (p. 5):** histograms of W, Q_H, Q_L at r=0.87 with curves (Eqs. 12, 14, 15). Vertical levels are multiples of about 1.45e5 (Q_H) and 2.37e5 (Q_L) J⁻¹, consistent with about 2.7e3 cycles (inferred by the reviewer; no number is stated).
- **Fig. 5b (p. 5):** p(η) at r=0.87; 8 points (η, p): (−1.98, 0.028), (−1.57, 0.056), (−1.17, 0.050), (−0.76, 0.094), (−0.35, 0.078), (0.05, 0.21), (0.46, 0.27), (0.87, 1.02); one solid curve; no error bars.
- **Equations:** (1) Q_H, Q_L per cycle; (2) Q_H→L; (3)–(6) averages; (7) refrigeration condition; (8) ⟨η⟩ = ⟨Q_L⟩/⟨W⟩; (9)–(10) stretched exponential for E_k; (11)–(13) work distribution; (14)–(15) heat distributions; (16) η per cycle; (17) p(η).

## 4. Methods

- Two vessels (5 cm diameter, 6 cm high), 330 steel beads of 3 mm each, shaken at 40 Hz (B&K 4809, Kepco BOP50-4M, Agilent 3352X), differing in amplitude (p. 2).
- Blade 2 cm × 2 cm × 0.4 mm on Maxon RE 10 118386 motor, r = 21.2 Ω, α = 4.27e-3 V s/rad (p. 2).
- C1 = C2 = 10 µF (λ = 0.5), R_H = R_L = 30.0 Ω, R_Z ≈ 80 Ω; RC time "approximately 1.4 ms"; NI-PXI 4462 records V_L, V_H, V_C at 16384 Hz; V_C read through a follower (p. 3).
- Cycle: 0.5 s H contact, expansion after 0.25 s, 0.5 s L contact, compression with C2 discharge and source G; about 2 s total (pp. 2–3).
- Work: W[n] = (1−λ)/λ U_L[n] (p. 3).
- **Samples/conditions:** abstract and conclusion: "thousands of cycles" / "individual thermodynamic cycles"; methods: none; results: Fig. 4 shows about 14 temperature ratios at kT_H = 2.16e-6 J; Fig. 5 shows one ratio (0.87); Fig. 3 one ratio (0.87).
- **Not stated:** how kT_H and kT_L are determined; J and κ; number of cycles per point; definition of the error bars; value of μ used in the curves and how chosen; binning of Fig. 5; bead material mass; vibration amplitudes; any measurement of the current or energy delivered by G.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Realization of a stochastic refrigerator (abstract; A-01), tier 2.
2. Heat, work and efficiency fluctuate and are measured directly (abstract, p. 2), tier 2.
3. The machine extracts heat from the cold bath for r > λ² (p. 4), tier 1.
4. Average performance agrees with Eqs. (3), (5), (8) (p. 4), tier 2.
5. Heat and work distributions agree with Eqs. (12)–(15) (p. 5), tier 2.
6. The efficiency distribution is reproduced, without adjustable parameters (pp. 5–6), tier 2.
7. A description with non-Gaussian reservoirs reproduces average and full distributions (abstract), tier 2.

## 8. Open questions

- Q-1: Is W measured, or computed from V_C by Eq. (11)? (p. 3)
- Q-2: What energy does G deliver, given that C2 is discharged before recharge? (p. 3)
- Q-3: Do the Fig. 4a values satisfy the identity ⟨Q_H⟩ = −⟨Q_L⟩/λ that follows from Eq. (1)? (p. 4)
- Q-4: Why does the Fig. 4a Q_L exceed W at r ≈ 0.91 when Q_L − W = −λU_H? (p. 4)
- Q-5: Are Fig. 4b points the ratios of the Fig. 4a points? (p. 4)
- Q-6: Is the Fig. 5b curve Eq. (17) with λ = 0.5? (p. 5)
- Q-7: Is Eq. (17) normalized? (p. 5)
- Q-8: What μ, κ and kT were used, and were any fitted? (p. 5)
- Q-9: Do references [19–25] report μ ≈ 1.5? (p. 5)
- Q-10: Is η bounded above (p. 5, second column) or can it reach +∞ (p. 5, first column)?
- Q-11: Is the RC time 1.4 ms, given 10–20 µF and about 51 Ω? (p. 3)
- Q-12: Reference [21] carries the title of reference [20]; which work is meant? (p. 6)
- Q-13: For r > 1, is the vessel labelled "low temperature" the hotter one? (pp. 2, 4)
