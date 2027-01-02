# Phase 5: Methods deep-dive

## Topic 1: Damping analysis and spin-mixing conductance

**What the paper does.** Linear ΔH(f) fits and Eq. 3 against a Si-based reference, with one Co thickness (Sec. 2–3).

**What standard practice requires.** All extra damping may be assigned to spin pumping only after two-magnon scattering, inhomogeneity and spin memory loss are addressed, for example by a Co-thickness series [C-003]; the result is then compared with the interface limit [C-001, C-002].

**Assessment.** Gap. One Co thickness, in-plane only; apparent g about 6 (Sharvin-corrected) to 13 (bare) times the Au interface value. Sound: broadband measurement over about 5–21 GHz with matched Au-cap references.

**Claims affected.** C-02, C-03, C-07, D-02, E-04, F-02

**What would close it.** Co-thickness series, out-of-plane FMR, and a stated linewidth definition (FWHM, half width or peak-to-peak), which the paper does not give and which enters α and g by a factor of up to 2 or √3.

## Topic 2: Controls and substrates

**What the paper does.** References are written "Si/..." while MoTe2 films are on SiO2(50 nm)/Si after CVD.

**What standard practice requires.** The reference should differ from the sample only in the layer under test [C-003 shows how strongly the underlayer changes Co damping].

**Assessment.** Gap. The underlayer surface, and hence Co morphology, may differ; Meff differs between every pair of stacks.

**Claims affected.** C-01, C-02, E-02

**What would close it.** References on SiO2/Si that went through the growth furnace without Mo source.

## Topic 3: SP-FMR voltage and θ

**What the paper does.** One frequency (10 GHz), one power (122 mW), one thickness, ±H; Eq. 5 and Eq. 6; h_RF = 0.9 Oe stated.

**What standard practice requires.** Control subtraction where the control gives a signal, angle and power dependence, calibrated h_RF (unverified judgement of field practice, apart from the theory in [C-002]).

**Assessment.** Gap. Reference signal not subtracted; no V_sym/V_asym table; h_RF calibration not described; recomputed θ differs from the quoted one. Sound: both field polarities and a reference device measured.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-06

**What would close it.** Angle-, power- and thickness-dependent voltage, with the calibration of h_RF.

## Topic 4: Fitting, uncertainties and scatter

**What the paper does.** Uncertainties quoted on Meff, α, ΔH0, g and J_c; none on λ or θ.

**What standard practice requires.** Uncertainties from the fit covariance, carried into derived values.

**Assessment.** Gap. δα of 0.1–1·10⁻³ is incompatible with the quoted intercept errors and scatter; one α in Table 2 is wrong; Fig. 2A and Table 1 disagree. Sound: linewidth data and error bars are shown for each frequency.

**Claims affected.** B-02, B-04, B-06, D-01, D-02

**What would close it.** Corrected tables, raw linewidths, weights and covariances.

## Topic 5: Growth and structural characterization

**What the paper does.** TEM, EDX, AFM and Raman on as-grown film; recipe in Methods and by citation.

**What standard practice requires.** One complete recipe and characterization of the films that carry the transport data; mode labels consistent with symmetry [C-004].

**Assessment.** Gap for the device films and the recipe; labels partly wrong. Sound: TEM and EDX cross-sections show a layered, continuous film.

**Claims affected.** A-01 to A-08

**What would close it.** Per-device characterization and a single recipe.

## Topic 6: Consistency between sections

**What the paper does.** θ is 1.7% (abstract) and 1.6% (text); α enhancement 66%; g ten times (p. 2) or twice (p. 7) the value of Ref. 15.

**What standard practice requires.** One value per quantity throughout.

**Assessment.** Gap.

**Claims affected.** C-04, E-05, F-04

**What would close it.** A corrected text.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results, or a statement of where to obtain them.

**Assessment.** Gap.

**Claims affected.** none directly

**What would close it.** Deposit raw FMR spectra and voltage traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability stated | departs | Topic 7 |
| P-2 | analysis repeatable | departs | Topic 1, 4; linewidth definition |
| P-3 | uncertainties carried through | departs | B-04, D-02, E-04 |
| P-4 | h_RF and instruments calibrated | not enough detail to tell | Topic 3 |
| P-5 | matched control | departs | Topic 2 |
| P-6 | alternatives measured | departs | C-02, E-01 |
| P-7 | fit choices disclosed | departs | D-02, B-04 |
| P-8 | values within known limits | departs | C-02 |
| P-9 | internal agreement | departs | B-02, B-06, C-04, F-04 |
| P-10 | separate panels, separate data | complies | Figs. 2 and 3 repeat two datasets and the paper says so (p. 6) |
| P-11 | number of samples stated | departs | A-01, A-06, E-02 |
| P-12 | scatter fits quoted errors | departs | B-03, B-04, D-01 |
| P-13 | two-magnon separated | departs | C-02 |
| P-14 | Sharvin limit checked | departs | C-02 |
| P-15 | rectification and heating separated | departs | E-01 |
| P-16 | Raman labels allowed | departs | A-03 |

## Effect on verdicts

No verdict changed.
