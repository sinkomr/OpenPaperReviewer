# Phase 5: Methods deep-dive

## Topic 1: Sample provenance and characterisation

**What the paper does.** One CFGT single crystal from a chemical-vapour-transport batch, quenched in ice water; "the crystals used for the FMR measurements correspond to a Co substitution level of approximately 28%" by reference to EDS in [15] on crystals of the same batch (p. 5). No EDS, diffraction, dimensions or mass for the measured crystal.

**What standard practice requires.** Composition and homogeneity of the measured piece, and the geometry (dimensions, orientation) that enters the demagnetising factors of a Kittel analysis [C-004 for the fit; C-001 for this composition].

**Assessment.** Gap. [15] reports "significant stacking disorder" and a sqrt(3) x sqrt(3) supercell for the 28% crystal, and the crystals were quenched; [39] (abstract) reports quench-induced mesoscale phase separation in undoped crystals. Sample geometry is not stated, so the in-plane demagnetising factors in Eq. 3 cannot be assessed.

**Claims affected.** A-01, B-01, B-06, D-01, F-02, F-04.

**What would close it.** EDS maps and diffraction of the measured crystal, its dimensions and axis orientation, and a second crystal.

## Topic 2: Static magnetometry

**What the paper does.** VSM in a PPMS, in-plane field, on cooling at 4 K/min; M(T) at 200 and 1000 Oe, M(H) at 50-350 K to +-15 kOe; TC from the minimum of dM/dT (Fig. 1(b), S1).

**What standard practice requires.** Magnetisation in a saturating field for comparison with FMR; the conversion of emu/g to emu/cm^3 stated; the same crystal.

**Assessment.** Mostly sound: smooth, plausible curves and a clear TC. Gaps: the comparison with FMR in the main text uses the 200 Oe curve, which the SI describes as below saturation; the conversion to Ms (Fig. S2(a)) is not described, and with the density from [15] (7.4 g/cm^3) the value at 200 K is 5.8 rather than 4.9 kOe; the quoted uncertainties of 4 pi Ms (+-0.0006 kOe at 200 K, +-0.006 kOe at 350 K) are not credible as measurement uncertainties; only in-plane data are shown.

**Claims affected.** A-02, E-01, E-02, C-07, C-08.

**What would close it.** Ms with its basis and uncertainty, M(T) in a saturating field with its derivative, and M(H) along c.

## Topic 3: FMR measurement and line-shape fitting

**What the paper does.** Two-port CPW, NanOsc cryo-FMR, 2-17 GHz, field swept from saturation to zero in 3 Oe steps, lock-in dP/dH; derivative of symmetric plus antisymmetric Lorentzian plus a linear background (Eq. 2); fits shown for 300 K (Fig. 2(b)) and, in two components, 50 K (Fig. 4(a)).

**What standard practice requires.** Line shape appropriate to the width and the detection [C-011, record only]; a stated power and confirmation that it is in the linear regime; residuals for the fits that carry a claim.

**Assessment.** Sound at 300 K: the fit in Fig. 2(b) follows the data, the signal is plotted with its noise, and the dispersion (Fig. 2(c)) is reproduced. Gap at low T: the 50 K spectrum has at least three or four features and is fitted with two windowed single-line fits with linear backgrounds; no residuals and no other component count are shown. Power level and the dP/dH linearity are not stated.

**Claims affected.** B-01, B-03, D-01, D-03, D-04, D-09.

**What would close it.** A joint multi-component fit with residuals and component-count comparison.

## Topic 4: Kittel analysis and derived anisotropy

**What the paper does.** Eq. 3 fitted to Hr(f) at each temperature from 350 to 200 K; M_eff and g_eff extracted; K_U = (Ms/2)(4 pi Ms - 4 pi M_eff) (p. 8, 13-16).

**What standard practice requires.** Show Hr(f) with the fit and the covariance of g and M_eff, or constrain one of them; check the fit against the data at each temperature; a wide frequency range [C-004, C-002].

**Assessment.** Gap below 275 K. The paper acknowledges the correlation, and ends the fits at 200 K, but: Hr(f) is shown only at 300 K; at 200 K the fitted pair does not reproduce the 14 GHz Hr of Fig. 4(b) (1.60 against 2.01 kOe); below 275 K 4 pi M_eff is several times Hr, so g and M_eff are fixed only through their combination g^2 M_eff, and K_U at 200 K could be -0.3e6 or -2.5e6 erg/cm^3 depending on g; K_U has no error bars; it is called magnetocrystalline though it contains every non-shape term. Above 275 K the fits reproduce the 14 GHz data to +-30 Oe and are sound.

**Claims affected.** B-01, C-02, C-03, C-04, C-06, C-07, C-08, F-06.

**What would close it.** Hr(f) at 200-275 K with covariance ellipses; the fit with g fixed from 300 K or from M(H) saturation; K_U with propagated errors.

## Topic 5: Linewidth and damping analysis

**What the paper does.** Delta H against f at each T fitted with Eq. 4 for alpha and Delta H0 (Fig. 2(d), S4, 5(b)); the text says alpha is "effective", may contain extrinsic contributions, and is not the true Gilbert value near TC.

**What standard practice requires.** A wide frequency range, slope and intercept uncertainties, and the separation or acknowledgement of two-magnon and inhomogeneous terms [C-010, record only; C-002].

**Assessment.** Mixed. The linear dependence is shown only at 300 K over 3-13 GHz with scatter of about 100 Oe; no uncertainty on alpha is quoted; the plotted line gives alpha about 0.134 against the quoted 0.15 and Delta H0 about 95 against 63 Oe; at 14 GHz and 300 K Fig. 4(c) shows 1480 Oe against 1150-1190 Oe from Fig. 2(d). The paper handles the interpretation carefully (effective values, caveats). About 60% (in logarithm) of the 300-to-200 K change of alpha comes from the change in g_eff, which is poorly constrained.

**Claims affected.** B-02, B-04, C-04, C-05, C-09, D-09.

**What would close it.** Slope and intercept with uncertainties at each T; alpha re-derived with g fixed.

## Topic 6: Evidence for a second mode and the choice of T*

**What the paper does.** A colour map at 14 GHz (normalised per spectrum, interpolated), spectra at 50 K for 13-17 GHz, spectra at 14 GHz from 350 to 25 K (S3), two-window fits below T*, and a systematic estimate from window shifts of +-200 Oe; T* about 200 K is marked by a dashed line.

**What standard practice requires.** A defined criterion for the onset and for the number of components; the same analysis on a second sample or orientation to separate intrinsic modes from domain, inhomogeneity, spin-wave and set-up effects [C-002, C-012 record only].

**Assessment.** Gap. The raw spectra convincingly show extra structure at and below about 100 K, and the dispersion of the features is shown over 13-17 GHz. T* has no criterion; the mode separation at 175 K (about 340 Oe) is a quarter of the widths and non-monotonic across 13-17 GHz; a three- or four-feature structure at 50 K is described as two modes; no angular dependence, second crystal, or measurement of the number of thermal cycles is reported even though "reproducibly observed over multiple thermal cycles" is stated. Linewidths below T* are described by the paper as biased and unconstrained.

**Claims affected.** D-01, D-03, D-04, D-06, D-07, D-09, F-01, F-03.

**What would close it.** Model comparison with residuals, a defined onset temperature with an uncertainty, spectra from two cooldowns, and a measurement with the field at another in-plane angle.

## Topic 7: Comparison with magnetometry, and the "dynamical crossover" inference

**What the paper does.** M(T) at 200 Oe overlaid on Fig. 4(b,c) and the statement that no comparably pronounced anomaly is present near 200 K.

**What standard practice requires.** A comparison with probes sensitive to the proposed change (anisotropy, domains) and a quantitative measure of "pronounced".

**Assessment.** Sound for the narrow observation (smooth in-plane M(T)); gap for the inference: an in-plane saturated M(T) is not sensitive to the quantities that shape the FMR spectrum (anisotropy, domain structure).

**Claims affected.** E-01, E-02, E-03, F-07.

**What would close it.** M(H) along c, ac susceptibility, and a defined measure of anomaly size.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Five supplementary figures in the PDF; no data or code availability statement; no stated fitting software.

**What standard practice requires.** Data for the main figures with an identifier, and enough detail to repeat the analysis [P-1, P-2].

**Assessment.** Gap: no raw spectra, no fit parameters, no code. The SI figures are consistent with the main text except for Fig. S5's caption.

**Claims affected.** all quantitative claims (checkable only from the plots).

**What would close it.** A repository with the raw spectra, fit windows and parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 8 |
| P-2 | code or analysis detail | not enough detail to tell | Topic 3, 8 |
| P-3 | uncertainty on headline values | departs | B-02, B-04, C-07; Topic 4, 5 |
| P-4 | uncertainty carried into derived values | departs | C-07, C-08; Topic 4 |
| P-5 | calibration described | departs | A-01; Topic 1, 2 |
| P-6 | control where effect absent | departs | D-06, E-01; Topic 6 |
| P-7 | protection against expectation | not enough detail to tell | Topic 6 |
| P-8 | alternatives excluded by measurement | departs | B-06, C-03, E-02, F-02, F-04; Topic 6 |
| P-9 | processing steps described | complies in part | D-03; Topic 3 |
| P-10 | raw data beside processed | complies | D-02; Fig. 3(b), 4(a), S3 show raw spectra |
| P-11 | robustness to processing choices | departs | D-01, D-03, F-01; Topic 3, 6 |
| P-12 | evidence in proportion to claim size | not applicable (no tier-3 claim) | Phase 2 |
| P-13 | independent lines of evidence | departs | D-01, E-02, F-07; Topic 6, 7 |
| P-14 | conclusions traceable to results | departs | D-07, F-06, F-07; synthesis |
| P-15 | values beyond established limits | complies in part | B-01, B-05, C-02: stated as effective and caveated |
| P-16 | same values everywhere | departs | A-01, C-04, C-06, C-09, D-08, G-04; units Oe vs kOe; alpha 0.096 vs 0.091 |
| P-17 | numbers recomputable | complies in part | C-07, C-08 (K_U reproduced from inputs); C-01 (Hr at 200 K not) |
| P-18 | figures show what the text says | departs | C-01 (frequency missing), D-08 (S5 caption) |
| P-19 | separate data are separate | complies | Fig. 3(a)/S3(b)/4(a) show the same 14 GHz data in different views (stated); none shown as distinct data |
| P-20 | number of independent samples | departs | D-06; one crystal |
| P-21 | effect sizes with uncertainties | departs | D-01, D-07; T* |
| P-22 | analysis choices disclosed | complies in part | Topic 6 (window shift stated; fit windows not) |
| P-23 | scatter matches noise | complies in part | B-02, B-04 (Fig. 2(d) scatter about 65 Oe rms vs the quoted points), D-04 |
| P-24 | g-M_eff correlation handled | departs | B-01, C-02, C-07; Topic 4 |
| P-25 | linearity, extrinsic terms | complies in part | B-02, B-04, C-04; Topic 5 |
| P-26 | saturation at resonance | not enough detail to tell | B-01; Topic 4 (about 3% at 300 K; larger near TC) |
| P-27 | alternatives for multiple lines | departs | D-01, F-02, F-03; Topic 6 |
| P-28 | line-shape adequacy, residuals | departs | D-03; Topic 3 |
| P-29 | composition and structure of measured crystal | departs | A-01, G-01; Topic 1 |
| P-30 | static comparison like for like | departs | E-01, E-02; Topic 2, 7 |

## Effect on verdicts

No verdict changed between Phase 3 and this phase.
