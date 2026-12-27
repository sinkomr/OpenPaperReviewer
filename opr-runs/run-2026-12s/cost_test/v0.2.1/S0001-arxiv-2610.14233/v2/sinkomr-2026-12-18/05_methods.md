# Phase 5: Methods deep-dive

Sources cited as [C-0nn] are in the citations table; they were opened in Phase 4 at the access level recorded there.

## Topic 1: Film preparation and thickness

**What the paper does.** PLD from a "SnTe2.2" melt-grown target onto a 10 nm thermally evaporated Bi2Te3 buffer on annealed c-sapphire; deposition at room temperature, nominal 50 nm, annealed at 100, 150 or 200 C in argon (p. 3). Film loss at 250 C and complete loss at 300 C are reported without data.

**What standard practice requires.** A measured thickness (reflectivity, profilometry or cross-section) for each film, since n_3D, mu and rho scale with it and annealing near the sublimation limit can thin the film; a statement of the annealing time and ramp; a buffer-only control when a conducting buffer carries part of the current [C-011].

**Assessment.** Gap. The thickness is nominal and unmeasured; the annealing time is not given; the buffer is a topological-insulator-type material that is itself conducting in comparable films [C-011, C-019, C-020] and is not measured alone. The deposited films are not compared with an as-deposited film.

**Claims affected.** A-02, B-03, B-04, C-06, C-07, F-01, F-02.

**What would close it.** Thickness of each film after annealing; transport of a 10 nm buffer alone through the same annealing; an as-deposited film.

## Topic 2: Structural and compositional characterization

**What the paper does.** Out-of-plane omega-2theta XRD, Raman (532 nm), XPS and SEM-EDS (15 kV) (pp. 3-5). XRD, Raman and XPS binding energies are in the main text; EDS and XPS spectra are in the supplement (not available).

**What standard practice requires.** For a claim of epitaxy and improved crystallinity: in-plane scans, rocking-curve widths, pole figures. For phase purity in the presence of a possible elemental Te phase: a scan that includes randomly oriented grains, and a Raman or composition analysis that distinguishes SnTe from Te [C-004, C-005, C-006]. For EDS of a 50 nm film on a Te-containing buffer: a depth-aware analysis and calibrated standards.

**Assessment.** Gap. The XRD shows a (111) fibre texture at 200 C but no epitaxy evidence; the Raman peaks sit at positions that are also those of elemental Te [C-004 to C-006] and are indistinguishable between films, so they do not test phase or annealing effects; the EDS ratio Te:Sn of 2:1 for the 100 C film conflicts with the phase-pure SnTe claim and the vacancy-doping interpretation; the XPS calibration is not stated. The structural characterization is sound as a first look (phases indexed, the 200 C film clearly the most (222)-textured).

**Claims affected.** A-03 to A-11, B-03, F-01, F-02, F-03.

**What would close it.** Rocking curves and phi scans; grazing-incidence XRD; Raman or XPS depth profile with a Te reference; EDS spectra with standards.

## Topic 3: Hall and resistivity measurements

**What the paper does.** Hall-bar films in a PPMS with a 9 T magnet; single-carrier analysis n_H = 1/(e|R_H|), mu_H = |R_H|/rho (pp. 4, 6). Hall data are linear to 9 T for the 200 C film (Fig. 2d).

**What standard practice requires.** Geometry, current and contact details; a measured thickness; a statement that a single-band analysis is an effective description of a degenerate p-type, multivalley semiconductor [C-008 uses a two-carrier fit for its SnTe films; the paper cites [48] for the single-carrier approach, not opened].

**Assessment.** Mostly sound as a measurement, with a gap in thickness and in the interpretation. The recomputed rho = 1/(e n mu) agrees with Fig. 2a for all three films (Group B), so the transport data are internally consistent. The argument that the 125 K and 8 K features cannot be Drude (B-08) is circular, because mu_H is computed from rho.

**Claims affected.** B-02 to B-08, E-03.

**What would close it.** Thickness, device geometry and uncertainties on n and mu.

## Topic 4: Weak-antilocalization fitting (processing)

**What the paper does.** DeltaG = 1/R_s(B) - 1/R_s(0) fitted by Eq. (1) over |B| <= 2 T with alpha, B_phi and beta free for 11 temperatures and three films (pp. 8-10); beta_c = mu^2 B^2 subtracted to get beta_q and L_so from Eq. (2); L_e from Hall n and mu with no formula.

**What standard practice requires.** Fits in the low-field range where the HLN form holds, with the 2D/3D character tested by field tilt [C-008, C-007: <= 0.2-0.3 T, only alpha and L_phi free], parameter uncertainties, and a consistent prefactor between the equation and the figure.

**Assessment.** Gap, and the most consequential one in the paper. With Eq. (1) and the plotted DeltaG, the quoted alpha values give about twice the plotted amplitude (Group C, calculation 1; confirmed independently by a sub-agent on the same figures and by the use of the same prefactor in [C-007], [C-008], [C-009]); a refit gives 2alpha of about 1.3 and L_phi of 126 nm for the 200 C film (Phase 7 re-fit; the L_phi value agrees with the paper's 123 nm, so the factor of two is in alpha). The fit extends to 2 T with a free beta, in a regime where B_tr (4-5 T) is only twice the field and where alpha, L_phi and beta are correlated; no uncertainties are given; L_e cannot be reproduced; beta_c as printed is dimensionally incomplete. The reproducible part is the cusp shape and L_phi (rms residual 0.0025 e2/h at 2.5 K in the refit with a free quadratic term).

**Claims affected.** C-02, C-04 to C-09, D-01, D-04 to D-06, F-01, F-02.

**What would close it.** The digitized data, the fit code and the fitted parameters with covariance for |B| <= 0.3 T; angle dependence.

## Topic 5: Dephasing and spin-orbit analysis

**What the paper does.** L_phi(T) fitted to T^-p over 2.5-10 K (p = 0.70-0.72); the exponent is read as a mixture of e-e (0.5) and e-ph (1) dephasing in a 2D system (p. 10). L_so from beta and L_phi >> L_so as the strong-SOC test.

**What standard practice requires.** A fit over a wider range with both mechanisms, a dimensionality check against the film thickness (L_phi crosses 50 nm at about 8-10 K here), saturation addressed [C-018]; for L_so, the diffusive condition L_so >> L_e [recalled; [10] read at abstract level only, C-014].

**Assessment.** Gap. The power-law exponent is a fair summary of the plotted points; the mechanism claim is not tested, the dimensional crossover is not discussed and L_so is at the edge of the validity condition (L_so/L_e of 1.3-1.9).

**Claims affected.** D-01 to D-05.

**What would close it.** L_phi(T) to 20-30 K, a thickness series and fits with both terms.

## Topic 6: Magnetoresistance and Kohler analysis

**What the paper does.** MR at 20-250 K to 9 T; Kohler plot against H/rho_0; modified plot with n_Hall; extended Kohler with a per-temperature empirical n_T chosen to collapse each curve onto the 250 K curve (pp. 11-14).

**What standard practice requires.** The extended Kohler rule is applied in the source [C-016] to bulk crystals with MR of 10^3-10^5 % and by eye, with n_T tied to carrier density only for single-band or similar-band systems; a quantitative collapse criterion and the scaling factor against an independent estimate.

**Assessment.** The data and the observation (Kohler fails; approximate collapse with a free factor, best for the 150 C film) are sound. The test has little leverage here: rho_0 varies by 10-40 %, MR is 0.2-0.35 %, a single free shift per temperature collapses power laws of equal exponent by construction, and n_T has no stated physical meaning when mobilities change. The paper acknowledges the latter and words the result as approximate.

**Claims affected.** E-01 to E-08.

**What would close it.** A residual-based collapse criterion and a comparison with an exponent-matched null.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** One film per annealing condition (apparently); uncertainties only on the p exponents; none on L_phi, alpha, L_so, n_T, n, mu, rho.

**What standard practice requires.** The number of independent samples, uncertainties on the quantities that carry a comparison, and replicates where the claim is a difference between samples of 8-22 % (L_phi, 2alpha) [JCGM 100:2008, C-026, named in the core cards; recalled, not opened in this run].

**Assessment.** Gap. The conclusions that rank the films (largest L_phi, largest 2alpha, most consistent scaling) rest on three single films with no replicate and no uncertainties.

**Claims affected.** C-05, C-06, E-06, E-07, F-01, F-02.

**What would close it.** Replicate films and fit uncertainties.

## Topic 8: Controls and alternatives

**What the paper does.** No buffer-only film, no as-deposited film, no field-angle dependence, no thickness series. The text mentions that 3D bulk WAL "has also been reported" (p. 8, [57, 58]).

**What standard practice requires.** Surface versus bulk WAL is separated by field-angle dependence [C-008, C-012] and a parallel buffer channel by a buffer-only measurement [C-011, C-019, C-020].

**Assessment.** Gap. The alternatives are named but not tested, and the conclusions (number of coherent channels, lower disorder) go on to use the surface-channel reading.

**Claims affected.** C-01 (no), C-02, C-06, C-07, B-10, F-01.

**What would close it.** Field-tilt measurements, a buffer-only film and a thickness series.

## Topic 9: Availability of data, code and supplement

**What the paper does.** No data or code statement; the supplement ("URL will be inserted by the publisher") is not available.

**Assessment.** Gap. The composition and XPS evidence, the granular-transport analysis and the supplementary scaling analysis are not available, and the fits cannot be reproduced without the data or code.

**Claims affected.** A-07 (partly), A-09, A-10, B-09, B-10, E-08, F-03.

**What would close it.** The supplement, the digitized data and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 9 |
| P-2 | Analysis described well enough to repeat | departs | Topics 4, 6; C-02 |
| P-3 | Uncertainties on headline quantities | departs | Topic 7; C-05, C-06 |
| P-4 | Uncertainty propagation (thickness, L_e) | departs | Topics 1, 3; B-04, C-04 |
| P-5 | Calibration described | not enough detail to tell | Topic 2; A-09 |
| P-6 | Control where the effect should be absent | departs | Topic 8; F-01 |
| P-7 | Alternatives tested by measurement | departs | Topic 8; C-07, D-03 |
| P-8 | Processing steps described | departs | Topic 4; C-02, D-06 |
| P-9 | Raw next to processed data | not enough detail to tell | Topic 4 (raw MR in Fig. 5a, e, i; raw DeltaG not separated) |
| P-10 | Robustness to fit choices | departs | Topics 4, 6; C-02 |
| P-11 | Evidence in proportion to claim | complies | Topic 7 (claims are tier 1-2) |
| P-12 | Independent lines of evidence | departs | Topic 2; A-03, A-06 |
| P-13 | Conclusions matched to results | departs | F-01, F-02 |
| P-14 | Values beyond limits | complies | C-08, C-09 (2alpha within the literature range at 2 K) |
| P-15 | Same samples and values everywhere | departs | Q-8; D-04, C-05 (47 vs 43 nm; 16.54 vs 11-14 nm) |
| P-16 | Derived numbers recomputable | departs | C-04 (L_e), C-02 (amplitude); A-01 and B (rho from n, mu) comply |
| P-17 | Figures show what the text says | departs | A-04 (progressive (111) increase), B-01 |
| P-18 | Separate panels show different data | complies | Figs. 3-5 panels differ in noise and shape; no duplication found |
| P-19 | Number of independent samples stated | departs | Topic 7 |
| P-20 | Effect sizes with uncertainties | departs | C-05, C-06, F-02 |
| P-21 | Analysis choices disclosed | departs | Topic 6; E-04 |
| P-22 | Scatter consistent with the measurement | complies | Fig. 5 low-field noise floor is visible and unmasked; Fig. 3 residuals small |
| P-23 | XRD, Raman, EDS establish phase and composition | departs | Topic 2; A-03, A-08 |
| P-24 | Thickness measured | departs | Topic 1; B-04 |
| P-25 | Single-band Hall analysis justified | departs | Topic 3; B-04, E-03 |
| P-26 | HLN prefactor, units, reproduction, validity, uncertainties | departs | Topic 4; C-02 |
| P-27 | Bulk and buffer separated from surface contribution | departs | Topic 8; C-06, C-07 |
| P-28 | Dimensionality and exponent conventions | departs | Topic 5; D-02, D-03 |
| P-29 | L_so well constrained and diffusive validity | departs | Topic 5; D-04, D-05 |
| P-30 | Kohler analysis leverage, criterion, null test | departs | Topic 6; E-04 |
| P-31 | Resistivity minimum model comparison | not enough detail to tell | B-09, B-10 (Fig. S3a not available) |

## Effect on verdicts

No verdict changed.
