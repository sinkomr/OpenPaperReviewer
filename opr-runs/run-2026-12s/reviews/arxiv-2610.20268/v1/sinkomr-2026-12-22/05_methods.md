# Phase 5: Methods assessment

## Methods topics

### Matched references and sample count
One junction per type is shown; no number of devices, spread or uncertainty is given (P-9, P-10). The Nb reference differs from B and C in RN·A and area (A-01). Gap: substantial for the 30 % reduction, small for the 25-fold one.

### Magnetic state
No field, shielding or magnetization history is stated and no Ic(H) is shown (P-11). The order-of-magnitude flux of a uniformly magnetized 3 nm Py layer (assumed mu0 M = 1 T) is about 3e-14 Wb across 10 µm, about 14 flux quanta, and about 3 across 2 µm. A multidomain layer gives less. [34] shows temperature-dependent pattern shifts in related junctions (C-001).

### Thermal fluctuations
EJ/kB = hbar Ic/(2 e kB) = 2.4e7 K/A x Ic (P-12). Sample C (RN = 414 ohm): 2.5 K at 10 mK, 1.6 K at 1 K, 0.8 K at 2 K, 0.16 K at 4 K, so EJ/kBT passes below 1 between 1 and 2 K. Sample A: 0.9 K at 10 mK. Sample B stays above 1 up to about 7.5 K. Electronic noise temperature and capacitance are not given, so the size of the Ic reduction cannot be calculated here.

### Model identifiability
Four parameters (dF/xi, heff, gammaB, zetaI) are fitted per Nb sample to one curve; Tc,s, xi_s = 10.7 nm, gamma and dR are fixed. The origin of xi_s is given only as "defined by the Sample-B thickness ratio". No fit procedure or code is given.

## The reviewer's recomputation

Method, sufficient to repeat it: Eqs. (1)-(6) and (8) of the paper solved in the theta parametrization by a finite-volume Newton iteration over all positive Matsubara frequencies, with the pair potential of s and SR iterated to self-consistency, pi Tc units, Tc = 8 K, gamma_sF = gamma_FS = 1, right electrode length 10 xi with its bulk value at the far end. The tunnel current is I1 RN from Eq. (8) multiplied by zetaI. Changing grid, frequency cutoff and electrode length changed results by less than 3 %. These are the reviewer's calculations, not the authors' code.

| Test | Result |
|---|---|
| B, Table S1 parameters | 1151, 1008, 497, 200, 51, 15 µV at 0.3, 3, 5, 6, 7, 7.5 K; follows Fig. S1; RMSE on 14 points 26 µV (ζI = 0.73), 14 µV (ζI = 0.71) |
| C, Table S1 parameters | 47, 35, 17, 8, 3.5 µV at 0.5-4 K; paper curve about 40, 28, 14, 7, 3; RMSE 3.9 µV (2.1 with ζI = 0.52) |
| Thickness swap (ζI = 1, |I1|RN) | B set, ds/ξ 2.80 to 0.935: 1554 to 1333 µV at 0.5 K, 1101 to 797 at 4 K. C set: 1435 to 79 at 0.5 K, 750 to 6 at 4 K |
| C set at ds/ξ = 2.80 against Sample B (ζI = 0.73) | 1.05, 0.86, 0.55 mV at 0.3, 3, 4 K, then near zero from 5 K; RMSE about 190 µV |
| B with Tc,s = 8 K | dF/ξ = 0.25, heff = 5.8, γB = 0.40, ζI = 0.73: RMSE 7 µV (unrounded parameters), 12 µV (rounded as listed) |
| C on the 0 branch | dF/ξ = 0.10 (lower bound), heff = 29.7, γB = 4.5, ζI = 0.31: RMSE 1.2 µV |
| C, one parameter changed (0.5 K, base 47 µV) | heff 6.0 / 7.6: 29 / 59; γB 3.6 / 4.4: 29 / 105; dF/ξ 0.45 / 0.55: 23 / 67 |
| Reduced model, ETh = 71.5 µeV, η = 0.278 | RMSE 1.5 µV (published 1.59) |

The equations have more than one self-consistent solution. For a thick interlayer, a start from a small negative pair potential can converge to a nearly normal one; the values above start from the bulk pair potential (corrected in Phase 7).

Data points for the fits were read from Figs. S1 and 3b (about ±5 µV for B and ±1 µV for C). The alternative fits show that other parameter sets exist; they are not proposed as the right ones.

## Other checks
jc·RN·A = IcRN holds for all five rows of Table I. ds/xi arithmetic, xi_D,F, D_F and the bare exchange estimate in SM V recompute. Eqs. (2)-(4), (8), (12), (13) are dimensionally and algebraically consistent. No image-integrity concern was seen in the figures as printed; no forensic analysis was done.

## Overall methodological assessment
The measurements show three clearly different junction types and the modelling is a standard framework applied consistently. What is missing for the interpretation is control of the magnetic state, a matched Nb reference, replicates and uncertainties, a fluctuation analysis, and a demonstration that the fitted parameters are constrained.
