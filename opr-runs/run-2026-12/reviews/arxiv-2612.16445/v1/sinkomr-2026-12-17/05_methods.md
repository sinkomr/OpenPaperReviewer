# Phase 5: Methods deep-dive

## Topic 1: Film growth and structural characterization

**What the paper does.** PLD from a Sr2Ta2O7 target onto TiO2-terminated STO; theta-2theta, rocking curve, phi-scan, RSM, XRR, AFM (pp. 2-4; S1-S5). Thickness series at one growth condition, growth-condition series at one thickness.

**What standard practice requires.** Phase and orientation by XRD, in-plane lattice parameter by RSM for each film whose strain is claimed, thickness by XRR, roughness by AFM; an experimental bulk reference for strain. [C-001] reports a and c for every film.

**Assessment.** Sound for phase purity, orientation, in-plane alignment, roughness and rocking-curve width (A-01, A-02, A-04, A-05, A-09). Gap: one RSM for an unidentified film, a strain value referenced to a calculated lattice constant, an unsupported critical thickness citation, and no SEM or elemental data (A-06 to A-08, A-10).

**Claims affected.** A-06, A-07, A-08, A-10.

**What would close it.** An RSM of the thinnest and the thickest film, an experimental bulk lattice constant, EDX or RBS composition.

## Topic 2: XPS valence analysis

**What the paper does.** Ta 4f fits with Ta5+ and Ta4+ doublets, FWHM tied, area ratio fixed 4:3, C 1s referencing; three pO2 values at one Td (Fig. 2; S6).

**What standard practice requires.** Fit constraints and energy referencing stated (done); uncertainty on fractions; surface sensitivity addressed (ex situ, no sputtering or depth information); a quantitative link to carrier density.

**Assessment.** Gap and sound. The fit protocol is described, which is sound; no uncertainty and no depth information are given, and the 1.35-fold change between 3e-4 and 3e-5 Torr is set beside a factor of 4e4 in resistivity (B-04). The coincidence 10.7% x 1.55e22 cm^-3 = 1.7e21 cm^-3 against the Hall n of 2e21 is not used.

**Claims affected.** A-12, A-13, A-15, B-04.

**What would close it.** XPS of the Td series, angle-resolved or depth-profiled data, and n versus Ta4+ on the same films.

## Topic 3: Resistivity, controls and parallel conduction

**What the paper does.** Four-terminal rho(T) on bars or van der Pauw squares (not specified per curve); RRR; Fermi-liquid fit (Figs. 3, S7, Table S1).

**What standard practice requires.** For a film on a conducting or conductive-surface substrate, a control on an insulating substrate and of the bare substrate through the same growth atmosphere, so that the film's rho is separated from the substrate's. [C-003] shows RRR 1e4 on STO against ~1 on GdScO3, and states "the single-slab-interpretation is not valid". [C-001] used LSAT to exclude interface conduction.

**Assessment.** Gap. The paper itself argues that the substrate and interface conduct in parallel (B-07), yet it uses RRR as a defect metric (B-03), fits a Fermi-liquid form to the composite rho(T) (B-08, B-10) and gives sheet-derived resistivities (B-05) as film properties. The curves are measured and plotted clearly (B-02), but several statements in the text disagree with the figures (B-01, B-06, B-09, B-11). An alternative reading of a conducting substrate carrying the 2 K current is not excluded: a 0.5 mm substrate at n = 1e17 cm^-3 and 2e4 cm2/Vs would give ~16 S, comparable to the measured 28-34 S.

**Claims affected.** B-01, B-03, B-05 to B-12, D-08, F-02.

**What would close it.** The same films on an insulating substrate, and a bare STO substrate through the growth conditions, measured over the same range.

## Topic 4: Magnetoresistance and weak-antilocalization analysis

**What the paper does.** MR up to 9 T on four films, symmetrized; Delta sigma = sigma_xx(B) - sigma_xx(0) in S/um; HLN fit with free alpha, B_phi, B_so, D and a -D B^2 term, 0-5 T; l_phi, l_so, alpha_R (Figs. 4, 5; S8).

**What standard practice requires.** WAL appears as a low-field cusp of order e^2/(pi h) per sheet on top of the classical MR, fitted over the field range of the correction with alpha of order one, in the 2D limit, with the mechanism tested (tau_so against tau_p), and the effective mass stated. [C-004], [C-001], [C-002] do this.

**Assessment.** Gap. The fitted amplitude is 10^6 e^2/(pi h)/t; the text itself gives alpha ~ 10^6; no low-field zoom; the 2D condition fails for two films; no mass, film or temperature for alpha_R; no mechanism test; the exponent of l_phi in Fig. 5(e) is 0.75-0.9, not 0.5. The fits themselves track the data (E-02). The 11.4 nm B_so anomaly near 10 K is unexplained.

**Claims affected.** C-06, E-01 to E-10, F-01, F-03.

**What would close it.** Low-field MR on its own scale, a per-sheet analysis in units of e^2/(pi h), a tilted-field test and tau_so against tau_p.

## Topic 5: Hall effect and multi-carrier fitting

**What the paper does.** Hall on the 11.4 nm film (2-20 K) and the 32.5 nm film; three-carrier model of Eqs. 3-4 with s_2DEG = +1, s_STO = s_STA = -1, n_STA, mu_STA, mu_STO fixed (Fig. 6; S9).

**What standard practice requires.** Fits constrained to be consistent with independent data at each temperature, sign and number of carriers tested, parameter uncertainties, and the same parameters reproducing rho_xx(0), rho_xx(B) and rho_xy(B). [C-003] calls its hole-like assignment a choice and lists alternatives.

**Assessment.** Sound for observing non-linearity at low temperature (D-05). Gap for the interpretation: the fixed mu_STA = 25 cm2/Vs is 30 times below the paper's own 100 K value (D-06); the fitted channels carry ~4.5e-4 of the measured sheet conductance and cannot give the measured Hall angle of ~20 at 9 T (D-08); n_2DEG and mu_2DEG are anti-correlated and n_2DEG varies by 3-4 times (D-10); the sign of the 2DEG is imposed (D-07); the STO layer thickness is not given (D-09).

**Claims affected.** D-05 to D-11, F-02.

**What would close it.** A joint fit of rho_xx(B) and rho_xy(B) with all channel parameters free and reported with uncertainties, and a free sign.

## Topic 6: Consistency between techniques

**What the paper does.** Reports rho, n, mu, MR and Rxy for the same films from different measurements.

**What standard practice requires.** The same sample's quantities agree: mu = 1/(n e rho) matches the Hall mobility, MR magnitude fits the mobility, and the Hall angle is bounded by the channel mobilities.

**Assessment.** Gap. At 300 K the single-band set (n = 2.4e21, mu = 25, rho = 1.05e-4) is self-consistent (D-04). At 2 K, the resistivity and the Hall data imply a channel of mobility at least 2e4 cm2/Vs (single-band 7.9e4 if n stays 2.4e21), against 3000 cm2/Vs reported (D-08). n differs by 3 times between the 11.4 and 32.5 nm films (D-02). Several text-figure disagreements are listed in the Phase 3 files (B-01, B-06, B-09, B-11, A-14, C-02, D-10, E-07).

**Claims affected.** B-01, B-06, B-09, B-11, C-02, D-02, D-08, D-10, E-07.

**What would close it.** Reporting the full set of rho, n, mu, MR and Hall angle for each sample, with geometry.

## Topic 7: Uncertainty, statistics and processing

**What the paper does.** Symmetrization of rho_xx and antisymmetrization of R_xy (stated); fits drawn without uncertainties; one film per thickness and condition; four of six films in MR and WAL, two in Hall.

**What standard practice requires.** Uncertainties on fitted parameters, the number of independent samples, how films shown were chosen, and the raw data beside the processed data.

**Assessment.** Gap. No uncertainty is given on alpha_R, mu_2DEG, n_2DEG, B_phi, B_so, the Ta4+ fraction, or the exponents; the choice of films shown is not explained (the 8.3 and 56.8 nm films are missing from MR, WAL and Hall, and the 8.3 nm film is the thinnest and the one with RRR of 3897). Processing steps (symmetrization, conversion to S/um) are stated but not their parameters. Reproducibility across growths is not shown.

**Claims affected.** A-12, C-02, C-03, E-08, D-08.

**What would close it.** Uncertainties from the fits, repeats, and all six films shown.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Data "available from the corresponding author upon reasonable request"; supplement appended; no code (p. 10).

**What standard practice requires.** A repository or a stated reason; fits specified well enough to repeat. [C-003]-style reproduction needs fit parameters and bounds.

**Assessment.** Gap. No deposited data; fit bounds and the starting values of the HLN and three-carrier fits are not stated; the supplement is supplied and was read.

**Claims affected.** all quantitative claims.

**What would close it.** Deposit the raw R(B, T) curves and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 8 |
| P-2 | code or detail to redo | departs | Topic 8; D-06 |
| P-3 | uncertainty on quantities | departs | Topic 7; A-12; D-08; E-08 |
| P-4 | uncertainty carried through | departs | E-08; D-08 |
| P-5 | calibration described | not enough detail to tell | A-02; B-12 |
| P-6 | controls where the effect is absent | departs | B-07; D-07; E-09 |
| P-7 | alternatives tested, not argued | departs | B-04; D-07; E-09; C-06 |
| P-8 | every processing step described | departs | Topic 7; E-01 |
| P-9 | raw and processed data shown | departs | C-06 (no low-field MR zoom); A-10 |
| P-10 | survival under processing choices | departs | D-06; E-02 |
| P-11 | tier-3 claim evidence | departs | D-07; E-08; E-09; F-01 |
| P-12 | independent lines of evidence | departs | D-07; E-09; F-01 |
| P-13 | conclusions matched to results | departs | A-03; D-03; D-11; E-10; F-03 |
| P-14 | values beyond established limits | departs | C-06; E-01 (alpha ~ 10^6) |
| P-15 | same quantity, same value | departs | B-01; B-06; B-09; A-14; E-10 |
| P-16 | derived numbers recomputed | complies in part (l from B, strain) and departs (alpha_R mass; Hall angle) | A-08; D-08; E-05; E-08 |
| P-17 | figures show what text says | departs | B-11; C-05; D-10; E-07; A-14 |
| P-18 | separate measurements, separate data | complies | Figs. 3c, 4, 5b-c (no duplicated trace found) |
| P-19 | number of independent samples | departs | A-06; C-01 |
| P-20 | effect sizes with uncertainty | departs | E-07 |
| P-21 | analysis choices disclosed | departs | C-02; C-03; Topic 7 |
| P-22 | scatter fits the measurement | not enough detail to tell | B-08; D-10; E-02 |
| P-23 | alpha of order one; amplitude scale | departs | E-01; C-06 |
| P-24 | fit range and low-field display | departs | C-06; E-01 |
| P-25 | 2D limit satisfied | departs | E-01; E-05 |
| P-26 | Rashba origin vs Elliott-Yafet | departs | E-08; E-09 |
| P-27 | mass, film, temperature for alpha_R stated | departs | E-08 |
| P-28 | channel conductances sum to measured | departs | D-08 |
| P-29 | fixed parameters consistent with data | departs | D-06; D-09 |
| P-30 | sign determined; alternatives; uncertainties | departs | D-07 |
| P-31 | location of channel tested | departs | D-07; E-09 |
| P-32 | film rho separated from parallel channels | departs | B-03; B-07; B-10 |
| P-33 | T^2 over proper range | departs | B-08; B-10 |
| P-34 | XPS fraction linked quantitatively | departs | A-11; A-12; B-04 |
| P-35 | in-plane lattice per film; experimental reference | departs | A-06; A-07; A-08 |

## Effect on verdicts

No verdict changed.
