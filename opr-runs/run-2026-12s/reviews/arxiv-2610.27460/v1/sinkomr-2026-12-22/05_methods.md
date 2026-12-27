# Phase 5: Methods deep-dive

## Topic 1: XPS composition

**What the paper does.** B/As against growth temperature, calibrated to a single crystal, before and after oxide removal (Fig. 1, Fig. S3).
**What standard practice requires.** Stated sensitivity factors, fit windows, backgrounds and uncertainty [C-005, unverified].
**Assessment.** Sound: showing a reference crystal measured the same way, and reporting that it reads 1.1–1.2, is a useful check. Gap: the calibration procedure, the error bars and the number of samples are not given; the text's 1.2 and "near stoichiometry" do not match Fig. 1a.
**Claims affected.** A-02 to A-06.
**What would close it.** Calibration procedure and an ion-beam composition measurement.

## Topic 2: X-ray diffraction and texture

**What the paper does.** Coplanar grazing-incidence 2θ scans, one β scan, one χ scan (Figs. 2c,d, S1b).
**What standard practice requires.** Phase identification from more than one reflection and orientation from pole figures or maps (unverified judgement).
**Assessment.** Sound: the incidence-angle series separates a shallow from a deep component. Gap: one film reflection; substrate reflection expected 1.3° off Bragg; one azimuth where surface symmetry implies a repeat at 180°; no bare-substrate scan; no instrument resolution.
**Claims affected.** C-04 to C-10, E-01.
**What would close it.** BAs(111), (220), (311) pole figures; bare GaAs control; aligned substrate reference.

## Topic 3: Reflectivity

**What the paper does.** Three models compared (Fig. S1a).
**What standard practice requires.** Fitted thickness, density and roughness with uncertainties (unverified judgement).
**Assessment.** Sound: thickness from the fringes agrees with TEM, and competing models are shown. Gap: densities are not reported, and the fringes are incompatible with the two-layer structure at dense c-BAs density (C-03).
**Reviewer's calculation.** Parratt recursion, λ = 1.5406 Å, layers B2O3 (2.46 g/cm³, 0.72 e/Å³) / film / GaAs, δ = r_e λ² ρ_e / 2π, β = 0.02 δ, no roughness. Electron densities include anomalous f′ recalled as −1.3 (Ga), −0.9 (As), giving 1.368 (GaAs) and 1.361 (c-BAs) e/Å³; without f′ they are 1.42 and 1.39. Grid: film density 0.3–1.8 of c-BAs, thickness 13–18 nm, oxide 0.5–4 nm; scored on minima positions and, after removing a scale and a Gaussian roughness factor, on four peak heights read from the figure. Best: 0.75–0.85 (minima rms 0.01–0.03°); 0.95–1.05: rms 0.37–0.43°; 1.15: 0.11°; 1.2: 0.11°. Sensitivity (Phase 7): a least-squares fit to the digitised Model 1 curve with free scale, damping and roughness gives 0.78 (rms 0.03 decades) for two layers and 0.22 decades at 1.0; dense material over a 3–6 nm sublayer at 0.75–0.84 next to GaAs also fits (0.03–0.06 decades). The conclusion therefore depends on the assumed structure.
**Claims affected.** C-02, C-03, E-01.
**What would close it.** The fit files with densities.

## Topic 4: Electron microscopy and spectroscopy

**What the paper does.** HAADF, EDS, EELS (Figs. 3, S5).
**What standard practice requires.** Lattice images, FFT or diffraction for phase; quantified EELS with detection limit (unverified judgement).
**Assessment.** Sound: three signals agree that a continuous layer with little or no Ga lies on GaAs, and the authors state that interface structures are unidentified. Gap: no film lattice or diffraction; EELS in arbitrary units.
**Claims affected.** D-01 to D-07, E-01.
**What would close it.** Plan-view TEM with diffraction.

## Topic 5: Growth-mode evidence

**What the paper does.** RHEED frames and final-surface AFM/SEM.
**What standard practice requires.** A time or coverage series (unverified judgement).
**Assessment.** Gap: no nuclei on GaAs are imaged; RHEED fades to diffuse.
**Claims affected.** B-03, B-04, E-06.
**What would close it.** Interrupted growths.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Temperature series for XPS; structure from one recipe; data on request.
**What standard practice requires.** Stated numbers of samples and accessible data.
**Assessment.** Gap: sample numbers and uncertainties are mostly absent; data only on request.
**Claims affected.** A-02, A-03, C-04.
**What would close it.** A sample table and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 6 |
| P-3 | Bare-substrate controls | departs | C-06, C-08 |
| P-4 | Alternatives tested | departs | E-01 |
| P-5 | Processing described | not enough detail to tell | Topics 1, 3 |
| P-6 | Number of samples | departs | Topic 6 |
| P-7 | Independent methods agree | departs | E-01 |
| P-8 | Abstract matches results | departs | A-03, B-04, C-09 |
| P-9 | Values agree across paper | departs | A-05, C-04, B-07 |
| P-10 | Derived numbers recomputable | complies | B-06, C-07 |
| P-11 | Figures show what text says | departs | B-03 |
| P-12 | More than one reflection | departs | Topic 2 |
| P-13 | Orientation distribution measured | departs | C-07 to C-10 |
| P-14 | XRR density reported | departs | Topic 3 |
| P-15 | Film lattice or diffraction | departs | D-02, E-01 |
| P-16 | XPS quantification described | departs | Topic 1 |

## Effect on verdicts

Phase 5 changed no verdict. Phase 7 changes are logged in 07_verification.md.
