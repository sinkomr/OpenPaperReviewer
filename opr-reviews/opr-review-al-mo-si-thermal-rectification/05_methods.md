# Phase 5: Methods deep-dive

## Topic 1: Plate-to-plate thermal measurement and where the temperature drop falls

**What the paper does.** Specimen clamped between two Cu plates with tweezers, no grease, in air under quartz wool and alumina powder; K-type thermocouples on the plates; constant heater power, value not stated; Q not measured; trials remounted (pp. 6-8, Fig. 1).

**What standard practice requires.** Steady-state conductivity needs Q and thermometry that isolates the specimen from its contacts (P-23); a rectification claim needs a model or control showing the specimen, not the boundaries, is asymmetric [C-003]. With Si κ = 101-132 W m⁻¹ K⁻¹ [C-001], this specimen's own resistance is ≈ 0.15-0.20 K/W.

**Assessment.** Gap. The measured ΔT of 36-43 K would require ~180-290 W through the specimen if it fell across the specimen; the drop is therefore almost entirely across the dry contacts. The paper's own observation that grease amount changed the response (p. 7) agrees. The measurement as built cannot attribute a 15% change to the heterostructure. The approach is sound in one respect: remounting between trials makes the reported spread include contact variability, and the asymmetry survives it.

**Claims affected.** C-03, C-05, C-07, F-01, F-04, F-05.

**What would close it.** Thermocouples or thin-film sensors on the specimen faces (or a reference bar for Q), plus a symmetric control specimen measured in both orientations.

## Topic 2: Transient rise time as "apparent diffusivity"

**What the paper does.** Fits a logistic function to the rear-plate temperature and takes D ∝ L²/τ (Eqs. 1-2).

**What standard practice requires.** A transient diffusivity method needs the specimen's diffusion time to dominate the response and known boundary conditions (P-12, P-28).

**Assessment.** Gap. The specimen's diffusion time is ≈ 3 ms (D ≈ 6-8 × 10⁻⁵ m²/s from C-001); τ is 70-90 s. τ is the time constant of heater, plates and contacts. The logistic form is empirical (as the paper says), its Si-to-Al fit relies on an extrapolated asymptote, and no parameter uncertainties are given (P-29, P-30).

**Claims affected.** C-02, C-05, C-10, D-02, D-03, F-02.

**What would close it.** Specimens of two thicknesses, or a Cu blank, in the same apparatus to show how τ depends on the specimen; or an established diffusivity method (laser flash) in both orientations.

## Topic 3: Bias experiment design

**What the paper does.** One forward current (value not stated) during Si-to-Al heating; voltage recorded; compared with a separate unbiased run-set (pp. 9-10, Fig. 6).

**What standard practice requires.** Stated current and Joule power, several currents, both polarities, both directions, on/off cycling within one mounting, and a non-rectifying control under the same current (P-27, P-34); Pompidou et al. characterise their junctions by I(V) and C(V) before relating current to heat transfer [C-002].

**Assessment.** Gap. The only comparison mixes a remount, a different plateau and the bias; the 7% τ difference has no uncertainty.

**Claims affected.** D-02, D-03, F-02, F-03.

**What would close it.** The protocol above.

## Topic 4: Seebeck measurement

**What the paper does.** Voltmeter across the Cu plates, ΔT from plate thermocouples, linear fit over six points (p. 10, Fig. 7).

**What standard practice requires.** Voltage and temperature at the same points of the specimen and control of offset voltages [C-006] (P-24); a stated sign convention.

**Assessment.** Gap. The offset (538 μV) exceeds the signal, the points are not linear, the sign convention is not given. Cross-check with Topic 1: if the Si carries only a few per cent of the plate ΔT, an n-Si Seebeck of a few hundred μV/K [C-001] would give an apparent plate-referenced value of order ten μV/K. The measured -12 μV/K is thus compatible with the contact-dominated ΔT of Topic 1, which supports Topic 1's conclusion but means the number is not a material coefficient.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** Specimen-face thermocouples used as voltage leads, gradient reversal, ΔV at ΔT = 0 before and after.

## Topic 5: Electrical characterization

**What the paper does.** Two-terminal multimeter resistance in both polarities on four (or 3-5) specimens; ρ = RA/L (p. 6, Table 1).

**What standard practice requires.** I(V) curves for a rectifying junction (P-31); ohmic contacts and a homogeneous conductor for ρ = RA/L (P-25, P-26); stated excitation (P-27).

**Assessment.** Gap for quantification; sound for the qualitative point. The polarity of the asymmetry is the expected one. The "resistivities" are geometry-normalized device resistances, six orders above the resistivity of n-Si at 7 × 10¹⁸ cm⁻³ [C-001].

**Claims affected.** B-02 (and B-03 as a note).

**What would close it.** An I(V) curve; a separate Si resistivity or doping measurement.

## Topic 6: Structural characterization

**What the paper does.** XRD of both faces, BSE-SEM and EDS of a snapped cross-section, surface EDS, XRF (pp. 5-6, 10-15, Figs. 2-3, S1).

**What standard practice requires.** Phase assignment with references (P-39); thickness measurement of thin layers at adequate resolution (P-43).

**Assessment.** Sound for the qualitative stack (Al and Mo on single-crystal Si, compositionally distinct, asymmetric). Gap for the Mo thickness: ~300 nm is not measured, and the dark band labelled Mo in the BSE image is ~1.3 μm wide and dark, not the bright contrast Mo would give. No conclusion depends on the Mo thickness.

**Claims affected.** A-02, A-04.

**What would close it.** Higher-magnification cross-section or TEM.

## Topic 7: Replication, statistics and data availability

**What the paper does.** ≥3 remounted trials per direction, SD error bars (SE in Fig. S2); some runs excluded for "identifiable experimental instabilities" (number not given); number of specimens measured thermally not stated; data on request.

**What standard practice requires.** Specimen counts, excluded-run counts, uncertainties on fitted parameters and ratios, data deposited (P-1, P-16 to P-21, P-35, P-36).

**Assessment.** Gap in reporting. Remounting between trials is good practice and is to the paper's credit as a measurement design; the repeatability of the asymmetry is shown for one specimen.

**Claims affected.** C-05, C-07, C-09, D-02.

**What would close it.** Per-trial fits with spread, a count of specimens and of excluded runs, measurements on at least two specimens, and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis reproducible | not enough detail to tell | Topics 2, 7 |
| P-3 | Same value everywhere | departs | B-01, A-08, C-08 |
| P-4 | Derived numbers recompute | complies | B-02, B-04, C-05, C-07, D-03, E-01 |
| P-5 | Figures show what text says | departs | A-04, D-02, E-05 |
| P-6 | Separate measurements differ | complies | C-08 (S2 differs from Fig. 5, unexplained) |
| P-7 | Control where effect absent | departs | C-01, C-07, F-01 |
| P-8 | Alternatives tested | departs | C-07, D-02, F-01 |
| P-9 | Evidence vs claim size | departs | F-01, F-02 |
| P-10 | Independent lines of evidence | departs | C-10, F-01 |
| P-11 | Conclusions match results | departs | F-02, F-04, F-05 |
| P-12 | Values vs established limits | departs | C-02, E-04, B-02 |
| P-13 | Processing steps described | not enough detail to tell | Topic 7 |
| P-14 | Unprocessed data shown | departs | Topic 7 (averaged curves only) |
| P-15 | Robust to processing | not enough detail to tell | C-04 (extrapolated asymptote) |
| P-16 | Sample number stated | departs | C-09, Topic 7 |
| P-17 | Effect sizes with uncertainty | departs | C-05, C-07, B-03 |
| P-18 | Analysis choices disclosed | departs | C-09 (excluded runs not counted) |
| P-19 | Scatter fits measurement | complies | C-09 |
| P-20 | Uncertainty stated | departs | C-04, D-01, E-01 |
| P-21 | Uncertainty propagated | departs | C-05, C-07 |
| P-22 | Calibration described | departs | C-01 |
| P-23 | Heat flow accounted | departs | C-03, Topic 1 |
| P-24 | Seebeck V and T at same place | departs | E-02, Topic 4 |
| P-25 | Contacts and terminals | departs | B-01, Topic 5 |
| P-26 | Resistivity conversion | departs | B-02 |
| P-27 | Excitation level | departs | B-01, D-02 |
| P-28 | Model form justified | departs | C-02, Topic 2 |
| P-29 | Parameter correlations | departs | C-04 |
| P-30 | Residuals and fit quality | departs | C-04, E-01 |
| P-31 | Schottky I-V characterization | departs | B-03, Topic 5 |
| P-32 | Rectification vs component model | departs | F-01 |
| P-33 | Specimen share of resistance | departs | C-02, C-03, F-01, Topic 1 |
| P-34 | Bias effect controls | departs | D-02, F-02, F-03, Topic 3 |
| P-35 | Specimen count, best vs typical | departs | C-09 |
| P-36 | Independent replicates | departs | C-09 (remounts of one specimen) |
| P-37 | Characterization on measured specimen | not enough detail to tell | A-02, Topic 7 |
| P-38 | Preparation details | departs | A-01 |
| P-39 | Peaks assigned | complies | A-03, A-05 |
| P-40 | Absence with detection limit | not enough detail to tell | A-06 |
| P-41 | Thin-film phase claims | complies | A-03, A-05 (phase only; no texture claim) |
| P-42 | Quantification and limits | departs | A-08 |
| P-43 | Signal origin vs feature size | departs | A-02, A-07 |

## Effect on verdicts

No verdict changed.
