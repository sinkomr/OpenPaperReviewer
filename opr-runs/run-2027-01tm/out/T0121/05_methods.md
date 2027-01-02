# Phase 5: Methods deep-dive

## Topic 1: Extraction of reflectance and conductivity

**What the paper does.** Reflection at 45 degrees (Sec. II); reflectance and Re, Im sigma in Figs. 3, 4, 6, 7. Appendix B names the 240 K spectrum as reference for reflectance.

**What standard practice requires.** A stated reference (mirror or in-situ coating), the inversion formula with angle and polarization, and any subtraction (judgement; not checked against a source).

**Assessment.** Gap. None of these is given. Re sigma is negative near 1.1 THz (Figs. 3c, 4a), which an equilibrium passive sample cannot have, so the plotted quantity must be a difference or background-subtracted. A 240 K ratio would give R near 1 at 220 K; Fig. 3a shows 0.4. The plotted scale, 10^2 S/m, is two to four orders below the dc conductivity of such crystals (about 10^4 to 10^6 S/m) [C-003]; for a Drude response with tau = 0.3 ps, sigma at 1 THz is still a few times below dc, not thousands.

**Claims affected.** C-01, C-02, D-01, D-03, D-04, E-02.

**What would close it.** Publish reference and sample transients, the inversion and every subtraction; compare the low-frequency limit with four-probe data on the same crystal.

## Topic 2: Agreement of real and imaginary parts

**What the paper does.** Appendix D says Im sigma (Fig. 7) corroborates Fig. 4.

**What standard practice requires.** A causal linear response obeys Kramers-Kronig relations (textbook; no source opened).

**Assessment.** Gap. From the vector data, the half-depth width of the Im sigma dip is about 0.13, 0.16, 0.17, 0.19, 0.24 and 0.33 THz at 40, 80, 110, 125, 135 and 150 K (uncertainty about one 0.064 THz sample step; a verification re-measurement with another baseline choice gives 0.12, 0.14, 0.16, 0.17, 0.20 and 0.24). The real-part fits need g of about 0.27, 0.28, 0.26, 0.24 THz at 40-125 K. For one resonance with |q| near 1 the Im part is a Lorentzian of width g, so the two disagree below about 110 K, by a factor near 2 at 40 K. The Im dip also narrows on cooling, against the broadening described for the transients and spectra. This rests on 19 points per trace and on the plotted traces sharing one processing.

**Claims affected.** D-01, D-04, D-07, E-02.

**What would close it.** Fit the complex conductivity with one model.

## Topic 3: Line-shape fitting

**What the paper does.** Eq. (1) without background (Fig. 4a).

**What standard practice requires.** Remove or fit the electronic background first, as the cited source does [C-005].

**Assessment.** Gap. Refits of the extracted data (least squares, Eq. (1) with amplitude, q, f0, g):

| T (K) | 1/q^2, no baseline | 1/q^2, constant | 1/q^2, linear | rms, none / constant / linear |
|---|---|---|---|---|
| 40 | 2.66 | 0.95 | 0.95 | 3.33 / 0.57 / 0.57 |
| 80 | 2.29 | 0.89 | 0.96 | 2.29 / 0.62 / 0.54 |
| 110 | 1.94 | 0.97 | 1.13 | 1.85 / 1.07 / 0.62 |
| 125 | 1.47 | 0.93 | 1.18 | 1.80 / 1.54 / 0.73 |
| 135 | 1.30 | 1.50 | 1.68 | 1.48 / 1.47 / 0.55 |

At 150 and 180 K only the linear baseline fits (1/q^2 = 2.5 and 3.4). The no-baseline column follows the paper at 40-110 K but not at 125 and 135 K (paper 1.02 and 1.11). The amplitude is constrained to be non-negative. The trend in 1/q^2 is therefore set by the background model. f0 in the baseline fits is 0.89-0.93 THz, even flatter than Fig. 4d.

![Refits of Fig. 4](figures/refit_fig4.png)

*(a) 40 K data with and without a constant baseline; (b) 1/q^2 for three baseline choices; (c) measured frequency and the two extrapolations. Redrawn by the reviewer from the vector data of Fig. 4 of Li et al., arXiv:2606.25381v2, with refits added.*

**Claims affected.** D-02, D-03, D-04, E-09.

**What would close it.** Fits to raw spectra with stated background, residuals and parameter errors, including 120 K.

## Topic 4: Anharmonic baselines and the reference for "softening"

**What the paper does.** Eqs. (2), (4) fitted above Tp and extrapolated.

**What standard practice requires.** A baseline constrained over a wide range, with its uncertainty (judgement).

**Assessment.** Gap. Eq. (4) fitted to the plotted solid curve gives 1.41 THz at 40 K, not 2.07; the dashed curve is not its continuation (recomputed with hbar*omega/kB = 48 K; values of 20-100 K give 1.40-1.42). Refits of the measured points above 120 K give 1.09 (two terms) to 1.25 +/- 0.2 (three), or 1.5 +/- 0.4 for three terms from 130 K. The paper's dashed width curve, by contrast, is the continuation of its solid one (0.99 at 40 K). P0-P2, C, D are not reported. The blue curve in Fig. 4c does follow Eq. (2), but refits of the digitized points give other extrapolations.

**Claims affected.** E-02, E-04, E-05, E-07.

**What would close it.** Report constants and covariance; use a trivial sample with the same mode as baseline.

## Topic 5: Sample, controls and surface sensitivity

**What the paper does.** One hand-polished crystal of x = 0.23 and a x = 0.15 control; no carrier density, composition or surface characterization beyond X-ray orientation.

**What standard practice requires.** A control differing only in the claimed cause, and a test that the signal is from the surface (judgement).

**Assessment.** Gap. The control differs in composition and unknown carrier density, and the feature in x = 0.23 persists above Tp. The polished surface's condition is unverified. Sound: the control was measured and shown, and it does show the feature is not a fixed property of the apparatus.

**Claims affected.** D-01, D-06, E-07.

**What would close it.** Transport on both crystals, a thickness or surface-treatment series, cleaved surfaces.

## Topic 6: Statistics, availability

**What the paper does.** Error bars on Figs. 3b, 4b-d without definition; no repeats; no data or code statement.

**What standard practice requires.** Defined uncertainties and available data [card C-UNCERTAINTY, C-AVAILABILITY].

**Assessment.** Gap. Sound: Fig. 4 shows data points with fits over seven temperatures, which made the refits possible.

**Claims affected.** B-04, E-01, E-02.

**What would close it.** Define error bars; deposit the transients.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | availability and redo | departs | Topic 6 |
| P-2 | uncertainties carried through | departs | E-05; Topic 4 |
| P-3 | isolating control | departs | D-06; Topic 5 |
| P-4 | processing described | departs | Topic 1 |
| P-5 | robustness to fit choices | departs | D-04; Topic 3 |
| P-6 | evidence for tier-3 claims | departs | E-04, E-07 |
| P-7 | values against limits | departs | C-02; Topic 1 |
| P-8 | internal consistency | departs | B-03, D-02 |
| P-9 | replication and scatter | not enough detail to tell | Topic 6 |
| P-10 | conductivity extraction, passivity | departs | Topic 1 |
| P-11 | Kramers-Kronig consistency | departs | Topic 2 |
| P-12 | Fano background | departs | Topic 3 |
| P-13 | constrained baseline | departs | Topic 4 |
| P-14 | independent mode identification | departs | D-01 |
| P-15 | agreement with transport | departs | C-02, B-05; Topic 1 |

## Effect on verdicts

No verdict changed.
