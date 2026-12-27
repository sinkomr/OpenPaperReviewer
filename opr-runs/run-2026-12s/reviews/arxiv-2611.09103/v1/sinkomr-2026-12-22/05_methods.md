# Phase 5: Methods deep-dive

## Topic 1: Raman mapping and analysis

**What the paper does.** 64×64 maps at 532 nm, 10 mW, 0.5 µm spot, 2 s per pixel; line cuts; A1g converted to density (pp. 6–7, 10).

**What standard practice requires.** Power low enough not to alter the sample; a frequency reference; use of both modes to separate strain and doping [C-001][C-002]. The cited studies used below 1 mW and below 0.7 mW.

**Assessment.** Sound: the maps show a clear A1g trend and the mode separation, which is immune to a common offset, also varies. Gap: perturbing power, no Si reference, no strain separation, slopes misstated by a factor 2.2. At 2 s per pixel a 64×64 map takes at least 2.3 h, so drift is possible and is not addressed.

**Claims affected.** C-01, D-04, D-06, D-09, E-04.

**What would close it.** Low-power maps with a Si reference, a repeat with rotated scan direction, and a two-variable decomposition.

## Topic 2: PL mapping and peak deconvolution

**What the paper does.** Three-component fits (A, A−, B) of 4096-pixel maps (pp. 4–5).

**What standard practice requires.** Stated line shapes, constraints and background; uncertainties; example spectra that match the maps [C-003].

**Assessment.** Sound: raw data and fit components are shown for two spectra and the intensity gradient is visible. Gap: no constraints or line shapes stated; example spectra disagree with the maps in ratio and in the sign of the energy shift.

**Claims affected.** B-02, B-03, B-04, F-02.

**What would close it.** Fit specification, region-averaged spectra and parameter maps with uncertainties.

## Topic 3: Excitation-power series

**What the paper does.** One sweep, 0.3–20 mW, one spot per region (pp. 7–9).

**What standard practice requires.** Positions, up and down sweeps, and separation of heating from photodoping using both modes' temperature coefficients [C-007].

**Assessment.** Gap. The series is informative because it shows the two spots coinciding at low power, but the absolute Raman positions differ from Fig. 3 by about 4 cm⁻¹, the Fig. 4b axis is unreadable and the spots are not located.

**Claims affected.** E-01 to E-07, D-06.

**What would close it.** Located, repeated, reversible sweeps with readable axes and a calibrated spectrometer.

## Topic 4: Defect identification

**What the paper does.** Infers sulfur vacancies from PL and Raman (pp. 7–10).

**What standard practice requires.** A defect-sensitive probe; for example XPS stoichiometry [C-005]. Donor character is disputed [C-006].

**Assessment.** Gap: the quantity in the title is not measured.

**Claims affected.** F-01, F-03, E-07, G-02, G-03.

**What would close it.** STEM, XPS with adequate spatial resolution, low-temperature defect PL or LA(M) Raman at both ends.

## Topic 5: Sample number, controls and morphology

**What the paper does.** AFM, SEM and OM establish a uniform monolayer triangle; data maps are for one flake (pp. 3–8).

**What standard practice requires.** Several flakes and growths, and a flake expected to be uniform as a control.

**Assessment.** Sound for thickness. Gap: one flake, no control flake; orientation to the flow is stated in the SI caption but not shown.

**Claims affected.** F-04, F-05, F-06, G-03.

**What would close it.** Statistics over flakes with their orientation to the flow.

## Topic 6: Data availability

**What the paper does.** Names a Zenodo record (p. 11).

**What standard practice requires.** A reachable deposit with raw spectra and fit results (card C-AVAILABILITY).

**Assessment.** Not checked: the host was blocked for this session [C-011]. No code statement.

**Claims affected.** G-05.

**What would close it.** Opening the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data reachable | not enough detail to tell | G-05; Topic 6 |
| P-2 | Analysis reproducible | departs | Topic 2 |
| P-3 | Uncertainties stated | departs | B-03, D-09, E-01 |
| P-4 | Uncertainty carried into density | departs | D-09 |
| P-5 | Spectrometer calibration | departs | E-04; Topic 1 |
| P-6 | Control comparison | departs | F-05; Topic 5 |
| P-7 | Alternatives measured | departs | C-01, F-04 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Fit robustness, raw data | departs | F-02; Topic 2 |
| P-10 | Independent lines of evidence | departs | F-01, F-03 |
| P-11 | Conclusions within results | departs | G-02, G-03, G-04 |
| P-12 | Values beyond limits | departs | B-06 |
| P-13 | Consistency across paper | departs | B-04, D-04, E-04 |
| P-14 | Numbers recomputable | departs | D-03, D-04 |
| P-15 | Figures show what text says | departs | B-02, E-03 |
| P-16 | Separate panels, separate data | complies | Figs. 2-4 show distinct noise; no duplication seen |
| P-17 | Number of flakes and growths | departs | F-01, G-03 |
| P-18 | Example choice and scatter | departs | B-04, E-02 |
| P-19 | Strain-doping separation | departs | C-01, D-07 |
| P-20 | A1g coefficient, E2g check | departs | C-01, D-09 |
| P-21 | Splitting against density | departs | D-09, B-04 |
| P-22 | Heating against photodoping | departs | E-06 |
| P-23 | Defect-specific probe | departs | F-01, F-03; Topic 4 |

## Effect on verdicts

No verdict changed.
