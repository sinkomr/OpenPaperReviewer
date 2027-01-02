# Phase 0: Extraction

## Bibliographic header

- Title: Andreev Spectroscopy via Higher Levels of a Superconducting Gatemon Qubit
- Authors as printed: David Feldstein-Bofill, Zhenhai Sun, Ksenia Shagalov, Shikhar Singh, Jacob Hastrup, Landry Bretheau, Valla Fatemi, Svend Krøjer, Morten Kjaergaard
- Server: arXiv:2612.16620v1 [quant-ph], submitted 10 Dec 2026; PDF dated 11 Dec 2026
- Publicly available: yes. Abstract page https://arxiv.org/abs/2612.16620v1 shows no withdrawal, correction or comment notice, and lists no ancillary files. Scope check: the paper reports new spectroscopy measurements, so it is reviewed.

## Abstract (verbatim)

"The energy spectrum of a superconducting qubit carries information about the transmission channels of its Josephson junction. However, the lowest transitions provide limited information about the underlying channel distribution. Here, we use multilevel spectroscopy of a qubit with a gate-tunable semiconductor weak link to reconstruct individual channel transmissions. Transitions up to the fifth excited state reveal smoothly evolving channel trajectories and predominantly sequential channel opening under electrostatic gating. We further derive analytical relations between the qubit spectrum and the first three transmission power sums, allowing us to infer the microscopic channel structure without fitting individual transmissions. Finally, we include finite-length corrections, which do not change the qualitative channel evolution but modify the inferred transmission values."

The listing abstract is the same.

## Figures, tables and equations

- Fig. 1 (p. 2): (a,b) SEM of device; junction "∼ 270 nm". (d) potentials for τ = (0.5, 0.5) and (1, 0). (e) simulated στ/στ,f01 for one channel, τ = 1: about 1, 0.65, 0.54, 0.46, 0.38 for 1 to 5 transitions (read, ±0.03).
- Fig. 2 (p. 3): (a) two-tone maps, low and high gate regimes; insets show five peaks. Low inset (dashed line, Vg ≈ -3.46 V): peaks at about 4.11, 4.17, 4.22, 4.265, 4.31 GHz (±0.005). (b) anharmonicities α012 to α345. (c) fitted transmissions; low: 30 gates, two channels; high: 110 gates, four to six channels.
- Fig. 3 (p. 4): S1, S2, S3 against fq from perturbative formulas (diamonds) and from the fit (circles), with collective (C2 to C5) and sequential curves.
- Fig. 4 (p. 5): short-junction against finite-length reconstructions.
- Eqs. 1-2: Hamiltonian; 3-6: expansion; 7-9: power sums from f01, α012, α123.
- Fig. S1 (supp. p. 6): error of the perturbative formulas on simulated spectra.
- Fig. S2 (p. 7): peak extraction; (d,e) peak-centre uncertainties mostly 0.05-0.3 MHz; (f) RMSE against number of transitions, up to about 4 MHz with five.
- Fig. S3 (p. 9): fits at three (EC, Δ) pairs; low regime RMSE 0.1 to 3.5 MHz.
- Fig. S4 (p. 10): the same for the finite-length model; dashed mean RMSE near 1 MHz (low) and 0.3 MHz (high).
- Fig. S5 (p. 11): devices Q1-Q4: fq, α012 and S2.

Vector data: the markers of Figs. 2b, 2c, 3 and S3 are vector paths in the PDF. Their coordinates were read from an SVG export and calibrated on the axis ticks. These values are used in Phase 3 (reading uncertainty about 0.001 in transmission and 0.3 MHz in anharmonicity).

## Methods as stated

- Device: InAs nanowire with epitaxial Al, etched junction, local gate; "previously characterized in Ref.10" (p. 1, supp. p. 12). Fabrication and setup are only by reference.
- Data: two-tone spectroscopy against drive frequency and power; per-transition power window average; Lorentzian fit (p. 2, supp. p. 7).
- Low regime: 141 frequencies, 30 gates, 62 parameters (p. 2). High regime: 542 frequencies, 110 gates (p. 3); N from 4 upward to 6, smallest N with RMSE below 1.5 MHz (supp. p. 8).
- Fit: unweighted least squares on f0n/n, numerical diagonalization; EC/h = 200 MHz, Δ/h = 43 GHz (p. 2).
- Finite length: scattering model of Ref. 35 with RR = 0; common ℓ and Escale; ℓ ≃ 0.05, EJ,scale/h = 47.64 GHz (p. 5, supp. pp. 9-10).
- Samples: abstract and conclusion speak of one gatemon; results add "three additional gatemon devices" (p. 4); the supplement shows "devices Q1–Q4" and calls them additional (supp. p. 11).

Left unstated: offset charge ng or its treatment; charge basis or grid size; optimizer, bounds, initial values and how many; drive powers and power windows; readout power; temperature; how the (EC, Δ) search was done and over what range; EC and Δ used for Q1-Q4; uncertainties on any transmission, power sum or ℓ; which transitions were used at each gate.

## Supplementary material

Supplied in the same PDF. Nothing referred to is missing.

## Data and code availability

No statement.

## Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Low-regime channel trajectories (two channels) | p. 3, Fig. 2c left; conclusions | 2 |
| H2 | High-regime individual transmissions, up to six channels | p. 3, Fig. 2c right; abstract | 2 |
| H3 | Predominantly sequential opening | abstract; p. 3 | 2 |
| H4 | Analytical relations for three power sums | abstract; Eqs. 7-9 | 2 |
| H5 | They allow inference of channel structure without fitting | abstract; p. 4 | 2 |
| H6 | Finite length does not change the qualitative evolution | abstract; Fig. 4 | 2 |
| H7 | Multilevel spectroscopy reveals transport beyond what the lowest transitions give | conclusions | 2 |

## Open questions

- Q-1 (p. 3): How can up to six transmissions be determined from at most five frequencies?
- Q-2 (Fig. 2c): Why do several high-regime transmissions coincide to within plotting precision?
- Q-3 (p. 3): How does the channel count depend on the 1.5 MHz threshold and on Δ?
- Q-4 (supp. Fig. S3b): Many low-regime gates exceed 1.5 MHz; in what sense are two channels sufficient?
- Q-5 (Fig. 3a inset): Why do perturbative and fitted S1 differ at low frequency?
- Q-6 (Fig. 3c): Are the perturbative S3 values compatible with any set of transmissions?
- Q-7 (p. 2): What offset charge was used, and does it matter for the upper levels at low frequency?
- Q-8 (p. 4 against supp. p. 11): Three or four additional devices?
- Q-9 (supp. Fig. S5): Which EC and Δ were used; is Q3 compatible with about five channels?
- Q-10 (supp. Fig. S2f): Is the error on all five transitions a fair test of fits to fewer of them?
- Q-11 (p. 5): What uncertainty has ℓ, and how is it correlated with Escale?
- Q-12 (supp. p. 1): "ξ = ℏv∆F" looks like a typesetting error for ℏvF/Δ.

No text addressed to a reviewer or an AI system was found in the paper.
