# Phase 5: Methods deep-dive

Eight topics, chosen because the headline claims (C-06, D-01, D-03, D-05, E-05, E-09, F-03) all pass through the same three steps: growth on an STO substrate in low pO2, a WAL fit to a multi-channel stack, and a three-carrier Hall fit with fixed parameters. Processing steps are taken together in Topics 5-7.

## Topic 1: Sample growth and the reduced-STO substrate

**What the paper does.** PLD of STA on TiO2-terminated STO(001) at 3e-5 Torr O2 and 750 C (optimum), with pO2, Td and thickness series (Sec. II; Figs. S1-S3). There is cooling in the growth atmosphere with no oxygen post-anneal, no film on an insulating substrate and no bare STO substrate taken through the same growth (Sec. II; Supplement S1).

**What standard practice requires.** Growth on STO at pO2 below ~1e-5 mbar reduces the substrate and gives a 3D high-mobility channel in STO itself, whatever oxide is grown on top [C-011, C-012]. STA studies controlled for this with insulating GdScO3 or LSAT substrates [C-002, C-001].

**Assessment.** Gap. The optimum growth pressure (3e-5 Torr = 4e-5 mbar, at 750 C, cooled in the growth atmosphere) is within a factor of four of the pressure below which [C-011] found substrate-dominated conduction, and the lowest resistivity and highest RRR are obtained at the lowest pO2 (Fig. 3(a)). Without a control, every low-temperature transport quantity (RRR, rho(2 K), MR, WAL, non-linear Hall) may belong in whole or in part to the substrate. The paper itself invokes "the oxygen-deficient STO substrate" as a third channel (Eq. 4), so the channel is acknowledged but not measured.

**Claims affected.** B-04, B-05, B-07, C-01, C-06, D-01, D-03, E-04, E-05, E-09, F-03.

**What would close it.** The same film on GdScO3, LSAT or DyScO3; a bare STO substrate heated in the growth atmosphere; or an O2 post-anneal, all with the same transport.

## Topic 2: Structure and composition (XRD, RSM, AFM, XPS)

**What the paper does.** theta-2theta, rocking curves and one RSM (Fig. 1); AFM (Fig. S5); XPS survey and Ta 4f fits giving 10.7-5.6 % Ta4+ (Fig. 2, Fig. S6).

**What standard practice requires.** Lattice parameters with uncertainty and the sample they come from; RSMs for more than one thickness when strain state is used as an argument; quantified composition (XPS sensitivity factors, RBS, EDS) before "stoichiometric" is claimed.

**Assessment.** Sound for phase purity and in-plane coherence of the mapped film (A-01, A-02 Supported). Gaps: the in-plane strain is compared with a calculated, not measured, bulk value (A-03); the critical thickness and rocking width comparisons misread [30] (A-07, A-08); SEM and elemental maps are described but not shown (A-09); the XPS survey is not quantified and the Ta valence found (~90 % Ta5+) is not what nominal SrTaO3 (Ta4+) implies, which the paper does not discuss (A-10).

**Claims affected.** A-03, A-07, A-08, A-09, A-10, A-12.

**What would close it.** RSMs across the thickness series; bulk lattice parameter from a measured reference; quantified XPS with depth or in-situ transfer; the SEM and EDS data.

## Topic 3: Zero-field transport and normalization

**What the paper does.** Four-probe rho(T) from 2 to 300 K, normalized by film thickness (Fig. 3, Table S1); Fermi-liquid fits rho = rho0 + A T^2 + B T^3 (Eq. 1, Fig. 3(e)).

**What standard practice requires.** Report sheet resistance as well as rho when the channel thickness is uncertain; state geometry factors; give fit ranges and uncertainties for A and B.

**Assessment.** Gap. Dividing by film thickness is valid only if the film carries the current; the paper's own three-channel model says it does not at low T (B-05). Table S1 values and the rho(250 K) plotted in Fig. S7 disagree for three of six films (8.3, 44.6, 56.8 nm), and A/B ratios disagree with "orders of magnitude" (B-08, B-09; recomputed in 07_verification.md). The RRR (31-3897) is measured correctly (B-03 Supported) but is not a film property (B-04).

**Claims affected.** B-01, B-04, B-05, B-06, B-08, B-09.

**What would close it.** Sheet resistance vs T; a corrected Table S1; fit ranges and uncertainties.

## Topic 4: Weak-antilocalization analysis

**What the paper does.** Symmetrized MC fitted with HLN plus D B^2 up to 5 T at 2-50 K (Eq. 2, Fig. 5(a), Fig. S8), with prefactor alpha ~1e6 (p. 8).

**What standard practice requires.** The WAL correction is of order e^2/(pi h) = 1.23e-5 S per phase-coherent 2D channel; LAO/STO corrections are -1.2 to +0.4 in those units [C-004]; STA on LSAT has coefficients "of the order of the quantum conductance" [C-001]. The diffusive regime needs B much smaller than the transport field and l_so, l_phi longer than the mean free path [C-004].

**Assessment.** Gap, decisive. alpha ~1e6 means the fitted correction is about a million times the quantum correction a single channel can give; a 22.3 nm film holds ~55 unit cells, not 1e6 channels (C-07). The cusp is real (C-05 Supported), but its size points to a classical or mobility-driven origin [C-009, C-002]. The fits run to 5 T, and the single-band mobilities at 100 K (740-1060 cm2/Vs, Fig. S9(b)) already imply elastic mean free paths of 190-270 nm, longer than the fitted l_so (~4-12 nm) and l_phi (~7-33 nm); the diffusive condition (mean free path much shorter than both) fails. With four free parameters per curve, close fits (C-08) are not evidence for the model.

**Claims affected.** C-06, C-07, C-09, C-10, C-11, D-01, D-02, D-03.

**What would close it.** Fits in units of e^2/(pi h) per sheet with alpha free and of order one; field range limited to B << B_tr; the mean free path stated; a classical two-band MR fit to the same data for comparison.

## Topic 5: Conversion of l_so to alphaR

**What the paper does.** alphaR = hbar^2/(2 m l_so) gives ~1.2e-12 eV m (p. 9, Fig. 5(f)).

**What standard practice requires.** State m* and the l_so used; establish D'yakonov-Perel (tau_so ∝ 1/tau_p) over Elliott-Yafet before reading l_so as Rashba precession [C-004, C-003]; propagate uncertainty.

**Assessment.** Gap. With m = m_e, the stated l_so (4-12 nm) gives 3.3-9.5e-12 eV m; the quoted 1.2e-12 requires m* ~2.7-7.9 m_e, never stated (D-01; 07_verification.md). No DP/EY test is made, though the thickness series and temperature range would allow one (D-02). No uncertainty.

**Claims affected.** D-01, D-02, D-03, D-05, D-06, F-03.

**What would close it.** m* and l_so stated; tau_so vs tau_p across the thickness series; an uncertainty on alphaR.

## Topic 6: Multi-carrier Hall analysis

**What the paper does.** Single-band Hall at 100-300 K (Fig. S9); three-carrier Drude fit of R_xy at 2-20 K (Eqs. 3-4, Fig. 6), with n_STA and mu_STA fixed at their room-temperature values and mu_STO fixed at 1000 cm2/Vs; the hole sign is assigned to the 2DEG.

**What standard practice requires.** Fit rho_xx(B) and rho_xy(B) together, or at least check the zero-field conductance; take fixed parameters from an independent measurement at the fit temperature (e.g. a film on an insulating substrate) [C-002]; treat hole-like fitted bands in electron-only systems as semi-qualitative [C-002].

**Assessment.** Gap. mu_STA rises 30-40 times on cooling in Fig. S9(b), so fixing it at the room-temperature value is invalid at 2 K (E-06). The fitted set gives a zero-field conductance 20-300 times smaller than measured, and the Hall angle at 9 T (~18) requires a mobility of at least 2e4 cm2/Vs, beyond the fitted maximum of ~3000 (E-09). The hole channel is assigned by elimination, with no band that could host holes (E-05, E-09).

**Claims affected.** E-05, E-06, E-07, E-08, E-09, E-10, E-12, F-03.

**What would close it.** A joint fit of rho_xx(B) and rho_xy(B) with all parameters free and uncertainties; mu_STA measured on an insulating substrate at 2 K; a gating or thickness test of the hole channel.

## Topic 7: Uncertainty, replication and analysis choices

**What the paper does.** No uncertainty on any fitted or derived quantity (n, mu, A, B, B_phi, B_SO, l, alphaR, Ta4+); one film per condition; WAL for four films and Hall fits for two "representative" films (Figs. 5, 6).

**What standard practice requires.** Uncertainties with origin; the number of samples per condition; the criteria for choosing the films analysed.

**Assessment.** Gap. Without uncertainties or repeat samples, trends of a factor of two (e.g. Ta4+ from 10.7 to 5.6 %, B-06) cannot be distinguished from sample-to-sample variation. The B_SO jump near 12 K (C-09) is consistent with an unstable fit. On the other side, the thickness series is broad and the same trends appear across several films, which helps for C-01 and E-02.

**Claims affected.** A-11, A-12, B-06, C-02, C-09, D-01, E-09.

**What would close it.** Fit uncertainties; repeat samples at the optimum condition; the selection criteria.

## Topic 8: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; no code; supplement inside the PDF (pp. 15-24) without SEM/EDS data, three-carrier fit parameters with errors, HLN fit parameters (alpha, D), or m*.

**What standard practice requires.** Data behind the figures deposited, and fit code or full fit specification.

**Assessment.** Gap. The missing items are exactly those needed to recompute D-01 and E-09.

**Claims affected.** A-09, D-01, E-09.

**What would close it.** A data deposit with the fit code and parameter tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis code or full description | departs | Topics 4-6, 8 |
| P-3 | Uncertainty on each quantity | departs | Topic 7; A-11, D-01, E-09 |
| P-4 | Uncertainty propagated to derived quantities | departs | Topic 5; D-01 |
| P-5 | Calibration of thickness, XPS, geometry | not enough detail to tell | Topic 2, 3 |
| P-6 | Null control where effect absent | departs | Topic 1; B-04, E-04 |
| P-7 | Guards against expectation bias | not enough detail to tell | Topic 7 |
| P-8 | Ordinary alternatives tested | departs | Topics 1, 4, 5; C-06, D-02 |
| P-9 | Each processing step described | departs | Topics 4, 6 (fixed values, fit ranges) |
| P-10 | Raw data shown with processed | complies | Figs. 4, 6(a), S8; C-05 |
| P-11 | Robustness to processing choices | departs | Topics 4, 6; E-06 |
| P-12 | Tier-3 evidence excludes ordinary explanations | departs | E-09; Topic 6 |
| P-13 | Independent methods per headline | departs | D-01, E-09; Topic 5 |
| P-14 | Abstract matches results | departs | D-05, F-03 |
| P-15 | Values beyond limits flagged | departs | C-07 (alpha ~1e6), B-05; Topic 4 |
| P-16 | Same value everywhere | departs | B-08, A-05; Topic 3 |
| P-17 | Derived numbers recomputable | departs | D-01, B-08; Topic 5 |
| P-18 | Figures show what text says | departs | A-05, D-05; Topic 3 |
| P-19 | Separate panels show different data | complies | A-08 (Fig. 1(f) and Fig. S4(c) replot the same series, labelled as such) |
| P-20 | Number of samples stated | departs | Topic 7 |
| P-21 | Analysis choices disclosed | departs | Topic 7 |
| P-22 | Scatter consistent with measurement | not enough detail to tell | C-08, E-07; Topic 7 |
| P-23 | Benchmarks include paper's own Fig. 5(d) | departs | D-05, D-06 |
| P-24 | WAL correction of allowed size | departs | C-06, C-07; Topic 4 |
| P-25 | Fits within diffusive regime | departs | Topic 4 |
| P-26 | Mechanism identified; m*, kF stated | departs | D-01, D-02; Topic 5 |
| P-27 | Multi-carrier fit constrained by rho_xx | departs | E-06, E-09; Topic 6 |
| P-28 | Substrate conduction quantified or excluded | departs | Topic 1; B-07, E-04 |

## Effect on verdicts

No verdict changed.
