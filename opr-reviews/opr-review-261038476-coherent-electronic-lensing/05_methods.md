# Phase 5: Methods deep-dive

## Topic 1: Scanning gate microscopy and the tip potential

**What the paper does.** Flying-mode SGM at 300 mK, tip 100 nm above the graphene (p. 2); tip bias ±10 V; the tip potential is modelled as a Lorentzian with R = 430 nm (analytical, Fig. 2g) or 436 nm (numerical, Table S1), amplitude set by η = 0.1 V⁻¹ or β = 21.6 meV V^−1/2. The global lever arm (29%) is measured from the CNP shift (Fig. 2b).

**What standard practice requires.** The tip-induced potential seen by the carriers is not known a priori and must be evaluated, experimentally or by electrostatic calculation, for images to be interpreted; large tip biases and tip artefacts need checking [C-007].

**Assessment.** Gap. The global lever arm is measured, which is sound. The local potential width R and amplitude are fitted parameters in both models; no independent estimate is given, although the data contain one (the background profile of G vs xtip in Fig. 3a, or the CNP shift vs tip position). R ≈ 430 nm is four times the tip height; this may be right for a screened tip over a gated stack but is not argued. No tip-height or tip-bias series is used to show that fringes scale as the tip potential should (P-47). The tip work-function offset (CNP at Vtip = 0 ≈ −7.8 V vs −6.3 V without tip, C-04) is not discussed.

**Claims affected.** E-03, E-05, F-03, F-05.

**What would close it.** Extract R and the peak tip potential from the background modulation in Fig. 3a (or a dedicated CNP-vs-position scan) and use these values, unfitted, in Eqs. 2–3 and the Kwant model.

## Topic 2: Switching current and the "normal-state" conductance

**What the paper does.** V–Ibias sweeps 0–400 nA per pixel; Isw by a voltage threshold; G by a linear fit at 300–400 nA, where V ≈ 45–90 µV (Fig. 1d). Lock-in G with 100 nA AC on 2 µA DC (p. 4), described as "a bias large enough to suppress any contribution from the excess current" (Fig. 2b caption).

**What standard practice requires.** In SNS junctions, the I–V below 2Δ/e carries subharmonic gap structure from multiple Andreev reflection [C-008], and Rn is taken at eV ≫ 2Δ or above Tc, as in [C-002]. Isw extraction should state the threshold and the switching spread.

**Assessment.** Gap. With G ≈ 75–80 e²/h (R ≈ 320–345 Ω), the 2 µA DC bias gives V ≈ 0.65–0.7 mV. For Nb, Δ ≈ 1.76 kBTc ≈ 1.4 meV at Tc ≈ 9 K, so 2Δ/e ≈ 2.7 mV; even allowing a reduced gap in sputtered films, the lock-in point lies below 2Δ/e. The statement that this bias suppresses "any contribution from the excess current" is therefore not justified by the numbers given, and the Nb gap of the device is not reported. The V–I fit at 45–90 µV is far below the gap, which the paper acknowledges for the DC data (p. 4). The difference between GDC ≈ 105–113 and GLI ≈ 72–80 e²/h at the same settings (Fig. S2) shows that the extracted G depends strongly on bias. This does not affect the location of fringes, which is all that B-04, B-08 and the FP analysis need, but it means that "normal-state conductance" in the abstract and in G-10 is a sub-gap differential conductance, and it weakens any quantitative IswRn reasoning (B-05, B-06). Isw extraction details (threshold, sweep rate, number of sweeps, switching spread) are missing (P-48); the ~30 nA fringe contrast is large compared with typical switching spreads, so the fringes are not in question.

**Claims affected.** B-05, B-06, B-07, G-01, G-10.

**What would close it.** Report Δ (or Tc) of the Nb leads, the DC voltage at the lock-in operating point, and one map or back-gate sweep at eV > 2Δ or above Tc; give the Isw threshold and switching statistics at one pixel.

## Topic 3: Data processing (backgrounds, kF,eff mapping, Fourier analysis, alignment)

**What the paper does.** 1D polynomial background for Fig. 2a inset; 2D polynomial surface by linear least squares for Fig. 2c,d,g (Fig. S3); kF,eff = √(πα(VBG − VCNP,eff)) with VCNP,eff a linear fit of minima; FFT of ΔG(kF,eff) for Lc; GDC–GLI alignment by maximizing a Pearson coefficient; three-row averaging of line cuts; maps re-centred and cropped.

**What standard practice requires.** Each step with its parameters, raw data alongside processed, and robustness to processing choices (C-PROCESSING items).

**Assessment.** Sound in part, gap in disclosure. Raw G(VBG, Vtip) is shown with the fitted background (Fig. S3), and the oscillations are visible in raw Fig. 2b, so the features are not created by the subtraction. Not stated: polynomial orders, the FFT window and how ±25 nm and ±30 nm were obtained, the maximum Pearson coefficient, and whether the correlation was computed on detrended maps. The kF,eff mapping uses one average lever arm for a non-uniform gate, which is what the paper's own Eq. 1 says is only the averaged part; this matters for D-05.

**Claims affected.** C-03, D-03, D-04, B-08.

**What would close it.** State the orders and windows; give the Pearson coefficient for raw and detrended maps; show Lc(Vtip) with error bars.

## Topic 4: Model comparison and simulations

**What the paper does.** Analytical Eq. 2 with η, Lc, R chosen (Fig. 2g), normalization in arbitrary units; Kwant coarse-grained tight-binding with 13 parameters (Table S1), disorder as random Gaussian puddles; qualitative comparison by eye (Figs. 2g, 3i,j, S4).

**What standard practice requires.** Stated fitting procedure, fixed parameters justified, residuals or a goodness-of-fit measure, parameter sensitivity, and checks that the model is used in its stated regime (T-MODEL-FITTING items).

**Assessment.** Gap. No fitting procedure, residuals or uncertainty is given; Lc = 530 nm differs from the measured 460 ± 25 and 427 ± 30 nm; R differs slightly between the two models (430 vs 436 nm); the perturbative expansion is used at ηVtip up to 0.7–1. The interface reflection formula has no free sharpness parameter and does not follow from [C-001]. For the simulations, the choice of disorder realization and of β, µleads and the disorder parameters is not explained, and no simulation without the local tip term is shown. The models are a reasonable, well-motivated description; what is missing is the test that would let them discriminate between mechanisms.

**Claims affected.** E-01, E-03, E-05, F-04, F-05, F-06, G-08.

**What would close it.** Fix Lc and R from independent data; fit η only; show residuals; run the Kwant model with ⟨Vtip⟩ only and with several disorder realizations; compare line cuts quantitatively.

## Topic 5: Consistency of quantities across the paper

**What the paper does.** Reports Lc three ways (427 ± 30, 460 ± 25, 530 nm, plus l = 440 nm in Table S1), R twice (430, 436 nm), G from DC and lock-in, CNP with and without tip.

**What standard practice requires.** One value per quantity, or an explanation where two differ (C-CONSISTENCY 1).

**Assessment.** Gap, minor. The differences are explained in part (excess current for G; l vs Lc as different definitions) but not for the model's Lc = 530 nm or the CNP offset at Vtip = 0. Smaller items: Fig. S2d colour scale labelled "e²/h" for a correlation coefficient; "Fig. S2" cited for scattering modes on SI p. 12; Eq. S7 integrates from −Lc to Lc; main text and SI describe the R dependence in different words (E-05); "positive correlation between Rn and Isw" (B-05).

**Claims affected.** B-05, B-08, D-04, E-01, E-03, E-05.

**What would close it.** Reconcile or explain each value.

## Topic 6: Replication and sample size

**What the paper does.** One device; SGM maps at VBG = −20 V only; Vtip series at that VBG; one Isw map at each tip polarity; one DC–lock-in comparison.

**What standard practice requires.** The number of devices measured and showing the effect, and whether the headline result is typical (T-REPRODUCIBILITY 1, C-STATISTICS 1).

**Assessment.** Gap. The within-device consistency is good: the fringe pattern recurs across measurement modes and Vtip values, and Fig. 2 covers a range of VBG. But the generality implied by "establish" (G-08) and "a wide range of mesoscopic phenomena" (G-07) rests on a single device and density, and the paper does not say whether other devices were measured. An electron-side map, the obvious control for the FP origin (F-02), is missing.

**Claims affected.** F-02, G-07, G-08.

**What would close it.** State how many devices were measured; add maps at a second VBG in the p regime and one in the n regime.

## Topic 7: Availability of data and code

**What the paper does.** No data or code availability statement; simulations use Kwant [65]; parameters in Table S1.

**What standard practice requires.** Data for the main results in a repository, or a stated reason; code or a description precise enough to reimplement (C-AVAILABILITY).

**Assessment.** Gap. Table S1 and Eqs. S4–S11 allow a reimplementation of the models in principle, but the disorder realization, the fitting choices and the data are not available, so Figs. 2g and 3i,j cannot be reproduced.

**Claims affected.** E-03, F-05.

**What would close it.** Deposit the SGM maps, sweeps and simulation scripts with an identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code availability | departs | Topic 7 |
| P-3 | Uncertainties stated | departs | B-03, C-04, D-03; Topic 3 |
| P-4 | Uncertainty propagated to kF,eff, Lc | not enough detail to tell | Topic 3 |
| P-5 | Calibration of gates and tip | not enough detail to tell | A-02, A-03; Topic 1 |
| P-6 | Control where effect absent | departs | C-01 (back-gate sweep adequate); F-02 (no electron-side maps) |
| P-7 | Protection against expectation | not enough detail to tell | Topic 4 (parameter choice not stated) |
| P-8 | Alternatives tested by measurement | departs | D-04, D-05, F-06 |
| P-9 | Processing steps described | departs | Topic 3 |
| P-10 | Unprocessed data shown | complies | D-01; Fig. 2b, S3 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 3 |
| P-12 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence | departs | B-07, G-01 (Isw rests on co-location only) |
| P-14 | Conclusions match results | departs | G-07, G-08, G-10 |
| P-15 | Values beyond limits | complies | no value beyond established limits; ηVtip regime noted in E-01 |
| P-16 | One value per quantity | departs | Topic 5 |
| P-17 | Derived numbers recomputable | complies | A-02, B-03, B-06, C-04 recomputed |
| P-18 | Figures show what text says | departs | B-09 (Fig. S1), B-08 (Fig. S2d unit) |
| P-19 | Separate measurements show different data | complies | Fig. 1e vs S2a are the same dataset and labelled as such; Fig. 3f vs S2c likewise; Fig. 2b vs S3a labelled as zoom |
| P-20 | Number of independent samples | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | B-03 |
| P-22 | Representative choices disclosed | not enough detail to tell | Fig. 2g kF,eff values and ±7 V window; Fig. 1f row |
| P-23 | Scatter fits measurement | complies | line cuts show noise in keeping with single-pixel data |
| P-24 | Interference vs fluctuations; period vs geometry | complies | C-02, D-03 |
| P-25 | Contact configuration | complies | two-terminal junction, stated implicitly by device geometry |
| P-26 | Excitation level and independence | departs | Topic 2 (bias dependence of G not shown) |
| P-27 | Carrier density method | not enough detail to tell | A-02 |
| P-28 | Contact region vs channel | complies | C-01; Table S1 (m, µleads) |
| P-29 | Gate hysteresis, drift | not enough detail to tell | C-04 offset; S2 drift (−500, −180) nm |
| P-30 | Clean region | complies | SI p. 10 Raman/AFM selection |
| P-31 | Contacts and processing history | complies | SI p. 10, refs [43, 50, 53] |
| P-32 | Dielectric environment | departs | SiO2 thickness not stated (A-02) |
| P-33 | Model form justified, parameter count | departs | E-01, E-03 |
| P-34 | Parameter correlations | not enough detail to tell | E-03, E-05 |
| P-35 | Residuals and goodness of fit | departs | E-03, F-05 |
| P-36 | Fixed parameters and sensitivity | departs | E-03, F-05; Topic 4 |
| P-37 | How fitted uncertainties obtained | departs | C-03, D-03 |
| P-38 | Lock-in settings, phase, component | departs | not stated (Topic 2) |
| P-39 | Noise floor vs signal | not enough detail to tell | fringe amplitude ~0.5 e²/h clearly above visible noise in Fig. 2e |
| P-40 | Devices measured and showing effect | departs | Topic 6 |
| P-41 | Independent replicates | not applicable | one device; repeated maps only (B-09) |
| P-42 | Variation vs sample properties | not enough detail to tell | F-05 disorder |
| P-43 | Preparation details | complies | SI p. 10 |
| P-44 | Stability over time and cycles | not enough detail to tell | B-10 |
| P-45 | Tip potential characterized independently | departs | Topic 1; E-05 |
| P-46 | Perturbative regime of tip | departs | E-01 |
| P-47 | Tip artefacts excluded | not enough detail to tell | B-02; Topic 1 |
| P-48 | Isw extraction and statistics | departs | A-04, B-02; Topic 2 |
| P-49 | Normal-state G above 2Δ | departs | Topic 2 |

## Effect on verdicts

No verdict changed. The Phase 3 verdicts already took account of these topics.
