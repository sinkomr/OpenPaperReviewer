# Phase 5: Methods

## Topic 1: ARPES measurement

**What the paper does.** In-situ ARPES on PLD films, p polarization, 70 eV (BKBO, azimuthal rotation) and 120 eV (BPBO, polar tilt, two slit directions), 30 K and 15 K (Methods; Fig. 2).

**What standard practice requires.** Stated resolutions; matrix elements tested by photon energy and polarization [C-001]; k⊥ broadening considered for three-dimensional bands [C-002].

**Assessment.** Sound: in-situ transfer of films for a compound that is hard to cleave; two slit orientations for BPBO. Gap: energy and momentum resolution, spot size and inner potential are not given in the main text; no second photon energy or polarization is shown.

**Claims affected.** A-04, C-01, C-02.

**What would close it.** Resolution figures, k_z maps, and a repeat map at a second photon energy and polarization.

## Topic 2: MDC analysis

**What the paper does.** Single-Lorentzian fits at 50 meV (±30 meV) on radial cuts; peak height and FWHM against φ (p. 3; Fig. 3).

**What standard practice requires.** Σ'' = v·FWHM/2, with resolution and background treated [C-001].

**Assessment.** Gap. Error bars are plotted on the widths but their origin is not stated; background, fit range and resolution are not described; the velocity factor is omitted. A ±30 meV window at high dispersion also adds width. This is the largest single gap: it decides what "scattering rate" means here.

**Claims affected.** B-02, B-03, C-03, D-01.

**What would close it.** Σ''(φ) with v(φ) from the same data, the fit model, and raw MDCs at several φ.

![Digitized widths against the inverse band velocity](figures/fig3_widths_vs_velocity.png)

*Top: MDC widths digitized from Fig. 3b, 3f of Pudelko et al., arXiv:2611.33422, with a curve proportional to 1/v(φ) computed from their Table II. Bottom: width × v. Redrawn by the reviewer.*

## Topic 3: Sample characterization and doping

**What the paper does.** Doping from lattice constants; Tc from resistance (Methods).

**What standard practice requires.** An uncertainty or an independent composition check, and the number of films [C-001 for ARPES context; unverified judgement for film practice].

**Assessment.** Gap: characterization data are in unsupplied supplementary material; the BPBO filling from Table II (0.24) disagrees with y = 0.13.

**Claims affected.** A-01, A-02, A-03, E-01, F-04.

**What would close it.** Transport, XRD and RHEED data; a composition measurement.

## Topic 4: Tight-binding fit and susceptibility

**What the paper does.** Seven-parameter band (Eq. 2, Table II) and static Lindhard function (Eqs. 1–5).

**What standard practice requires.** The fit shown against data, parameter uncertainties and filling [C-006].

**Assessment.** Mostly sound as calculation: Fig. 4's shape is reproduced from Table II (magnitudes differ by about ten). Gap: the fit is not shown, and the reading of Fig. 4 overstates it (E-05, E-06).

**Claims affected.** E-01, E-05, E-06, E-07.

**What would close it.** Fit overlays; the susceptibility units and normalization.

## Topic 5: Density-wave simulation

**What the paper does.** Second-order self-energy with a short-range distribution at eight wavevectors (Eqs. 6–8), Δ and Q tuned by hand, weighted neighbour sheets (p. 4).

**What standard practice requires.** A normalized distribution [C-011], [C-012], a null model and a goodness of fit (unverified judgement).

**Assessment.** Gap: Eq. 8 is not normalized as printed; Δ has unexplained units; the weighting is not stated; no search over Q is shown; no Δ = 0 comparison. An independent evaluation gives a nearly isotropic |Im Σ|, with the angle dependence in Re Σ.

**Claims affected.** D-01 to D-06.

**What would close it.** Released code; Σ(φ) plots; fit quality against Q and against Δ = 0.

## Topic 6: Availability

**What the paper does.** Data and a Julia notebook to be released on acceptance, on request until then. A Supplementary Information is cited but not on arXiv.

**What standard practice requires.** Data and code accessible with the manuscript.

**Assessment.** Gap: the results here could be checked only by digitizing figures and re-implementing equations.

**Claims affected.** A-02, A-03, A-04, C-04.

**What would close it.** Post the Supplementary Information, data and notebook.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or reproducible description | departs | Topic 6; claim D-02 |
| P-3 | Uncertainties stated | departs | claims A-01, D-03 |
| P-4 | Calibration and resolution | not enough detail to tell | Topic 1 |
| P-5 | Null comparison | departs | claims D-01, D-06 |
| P-6 | Alternatives tested | departs | claims B-02, C-02 |
| P-7 | Processing described | departs | Topic 2 |
| P-8 | Evidence for bipolaron fluid | departs | claim F-01 |
| P-9 | Conclusions match results | departs | claims C-02, E-07 |
| P-10 | Consistent values | departs | claims A-01, A-05 |
| P-11 | Numbers recomputable | departs | claims E-06, D-02 |
| P-12 | Figures match text | departs | claims B-07, E-05 |
| P-13 | Number of films stated | departs | claim B-01; Topic 3 |
| P-14 | Analysis choices disclosed | departs | claim D-05 |
| P-15 | Velocity in scattering rate | departs | claims B-02, C-03 |
| P-16 | k⊥ broadening | departs | claim B-02; Topic 1 |
| P-17 | Photon energy and polarization | not enough detail to tell | claim C-01 |
| P-18 | Fit and filling | departs | claim E-01 |
| P-19 | Normalized self-energy | departs | claim D-02 |
| P-20 | Q preferred over others | departs | claims D-03, D-04 |

## Effect on verdicts

No verdict changed.
