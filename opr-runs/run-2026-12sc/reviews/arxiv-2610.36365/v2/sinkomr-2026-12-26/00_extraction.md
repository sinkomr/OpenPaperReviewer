# Phase 0: Extraction

## 1. Bibliographic header

- Title: Suppressing microwave crosstalk in superconducting quantum processors by designing parasitic drive capacitances
- Authors as printed: Anuj Aggarwal, Jorge Fernández-Pendás, Simon Pettersson Fors, Zakaria Mohamed, Halldór Jakobsson, Amr Osman, Janka Biznárová, Andreas Nylander, Anita Fadavi Roudsari, Marcus Rommel, Anton Frisk Kockum, Giovanna Tancredi
- Server: arXiv:2610.36365v2 [quant-ph]; v1 26 Oct 2026, v2 2 Nov 2026 (reviewed). Publicly available.
- Landing page (https://arxiv.org/abs/2610.36365v2): no withdrawal, correction or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim; the listing matches)

"As superconducting quantum processors scale to large qubit counts, unwanted microwave drive crosstalk becomes an important source of coherent errors. Here, we investigate the role of parasitic coupling paths in the suppression of drive crosstalk in a processor with two fixed-frequency transmon qubits and a tunable coupler. To account for the many different coupling paths, we develop a detailed circuit model to capture the dependence of crosstalk on the coupler frequency. We experimentally demonstrate suppression of crosstalk, finding that the suppression does not originate solely from cancellation of the effective qubit-qubit coupling, but also is a result of interference between other coupling paths. Building on these insights, we show that drive crosstalk can be suppressed with the right choice of parasitic capacitances, which otherwise often are treated as unwanted design imperfections. Our results provide practical guidance for low-crosstalk device design of superconducting quantum processors and point toward a broader strategy in which parasitic coupling paths are engineered rather than simply minimized."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): micrograph. Fig. 2 (p. 3): circuit. Eqs. 1–20 (pp. 2–5): Lagrangian, couplings (Eq. 7), drive (Eq. 8), ratios (Eq. 9), effective Hamiltonian (Eqs. 12–16), dressed drive Θ_m (Eq. 17), Rabi rates (Eqs. 18–20), crosstalk in dB (Eq. 21), J_eff (Eqs. 22–24).
- Fig. 3 (p. 6): self- and cross-Rabi vs coupler frequency with fits. Read at 300 dpi (±3 % in rate, ±0.03 GHz): (b) XY1→Q2 cross 4.1 MHz at 0.58 GHz, minimum 1.5 MHz at 3.91 GHz; fit curve reaches <0.1 MHz at 3.94 GHz. (d) XY2→Q1 cross 3.6 MHz at 0.58 GHz, minimum point 0.29 MHz at 4.02 GHz; fit null 4.08 GHz. (a) Q1 self 19.9 MHz, falling to 9.5 MHz at 4.68 GHz. (c) Q2 self 20.3 MHz rising to 44 MHz at 4.5 GHz.
- Table I (p. 7): drive capacitances, design → fit (aF). XY1: target 80,157 → 96.6,145.4; coupler 19 → 18.4; victim 6,5 → 2.3,7.7; k = 1.911. XY2: target 152,68 → 122.1,105.6; coupler 30 → 29.5; victim 11,7 → 2.5,10.3; k = 0.420.
- Fig. 4 (p. 7): Λ in dB. Λ1,2 minimum measured ≈ −22 dB at 3.9 GHz; Λ2,1 minimum ≈ −40 dB at 4.0 GHz; low-frequency values ≈ −14 and −15 dB.
- Fig. 5 (p. 8): model null frequency vs drive-to-coupler and drive-to-victim capacitance, floating and grounded.
- Fig. 6 (p. 9): computed off-resonant victim population; ≈2×10⁻³ far detuned, <10⁻⁶ at the model nulls.
- Table II (p. 11): ω/2π 4.752, 4.658, 4.93 GHz; EJ 14.473, 13.944, 23.9 GHz; EC 0.214, 0.214, 0.135 GHz; g12, g1c, g2c = −0.0039, 0.077, 0.080 GHz. Table III (p. 11): designed and extracted fF capacitances. Table IV (p. 15): grounded example. Table V (p. 19): reduced-model fits, XY1 only.
- Fig. 7: wiring. Fig. 8: grounded circuit. Fig. 9: grounded nulls. Fig. 10 (p. 19): reduced-model fits (target only; target + coupler). Fig. 11: null vs common-mode victim capacitance. Fig. 12: spectroscopy. Fig. 13 (p. 20): ZZ; minima ≈1 kHz at 3.55 and 3.81 GHz; ≈40 kHz at 3.94 GHz, ≈170 kHz at 4.07 GHz. Fig. 14: J_eff, zero at 3.665 GHz. Fig. 15 (p. 21): analytic vs numerical cross-Rabi; panel (a) at 0.6 GHz: numerical ≈4.85 MHz, analytic ≈4.45 MHz. Fig. 16 (p. 22): measured and simulated Rabi chevrons.

## 4. Methods

- One sample: two floating fixed-frequency transmons, grounded tunable coupler, direct capacitor, one XY line per qubit; Al on Si (App. A). No second device or cooldown is mentioned anywhere.
- Bluefors LD250, 10 mK; Qblox QCM-RF/QRM-RF/QCM.
- Calibration: drive power set on each line for 20 MHz target self-Rabi with the coupler far detuned; same source settings for self and cross of a given qubit, with only the drive line changed (App. A).
- g_ij from fits to spectroscopy and ZZ; J_AZZ for ZZ.
- Drive capacitances and one scale factor k per line from a simultaneous fit of self and cross data, design values as initial values (Sec. III).
- Numerics: Floquet simulation, four levels per mode, at most three excitations (App. K).
- Not stated: fit objective, weights, bounds, excluded points, parameter uncertainties, correlations; Rabi-fit uncertainties (no error bars visible); number of repetitions; source amplitudes; frequency response of the drive lines; how coupler frequency is mapped from flux beyond Fig. 12.

## 5. Supplementary material

Appendices A–L are in the PDF. The Zenodo deposit [24] (doi:10.5281/zenodo.23668686, one 489 MB zip) was opened in part: the analysis notebook with saved outputs and two numerical-input files.

## 6. Data and code availability

"All relevant data and figures supporting the main conclusions of the document are available on Zenodo [24]."

## 7. Headline claims

| # | Claim | Where | Tier |
|---|---|---|---|
| H1 | Crosstalk suppression demonstrated experimentally | Abstract, Sec. III | 1 |
| H2 | Suppression not solely from J_eff = 0 | Abstract, Sec. III, V | 2 |
| H3 | Suppression also results from interference of other paths | Abstract, Sec. V | 2 |
| H4 | The model accurately predicts the measured crosstalk | Sec. IV | 2 |
| H5 | Crosstalk can be suppressed with the right choice of parasitic capacitances | Abstract, Sec. V | 2 |

## 8. Open questions

- Q-1: Are five drive capacitances per line determinable from two curves, given that they enter Eq. 8 only through three effective values? (pp. 3, 7)
- Q-2: Do the designed capacitances of Table I predict the measured nulls? (p. 7)
- Q-3: Why does a fitted k (1.911, 0.420) appear when source settings are the same for self and cross? (pp. 7, 11)
- Q-4: What limits the XY1→Q2 minimum at 1.5 MHz? (p. 6)
- Q-5: Why was a victim-without-coupler model not tried? (p. 19)
- Q-6: Does Fig. 3 plot exactly the Table I parameters? (p. 6)
- Q-7: Do Fig. 4's caption labels Λ2,1/Λ1,2 agree with Eq. 20? (p. 7)
- Q-8: Do Table II's coupling signs follow Eq. 7? (pp. 2, 11)
- Q-9: Does App. L's "excellent agreement" hold given Fig. 15(a)? (pp. 21, 22)
- Q-10: Does "several orders of magnitude" (Fig. 6) apply to the measured XY1 case? (p. 9)
