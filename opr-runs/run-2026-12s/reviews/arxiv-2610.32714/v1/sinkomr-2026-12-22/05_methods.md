# Methods deep-dive

## Topic 1: Sample preparation and twist-angle metrology

**What the paper does.** Tear-and-stack on h-BN on Au; AFM between steps; 150 °C anneal; c-AFM with FFT (p. 2–4).

**What standard practice requires.** Average of the moiré wavelength over three directions [C-006].

**Assessment.** Gap. Preparation is described well. The wavelength from the plotted spots under the hexagonal relation (about 6.4 nm) differs from the quoted 5.8 nm; the three wavelengths, scan calibration and measurement location are not given; the h-BN angle is not given.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** Fitted peak positions, the formula, and the h-BN orientation.

## Topic 2: Nano-ARPES, spot location and twist at the spot

**What the paper does.** 600 nm spot, 100 eV, 70 meV, 0.5° (p. 3). Cuts along Γ̄–K̄, Γ̄–M̄ and "Ā–K̄–Ā".

**What standard practice requires.** A spatial photoemission map locating the spot, and constant-energy maps showing the two Dirac points that fix the twist angle where the spectra are taken [C-001], [C-003].

**Assessment.** Gap. Neither is shown. Fig. S1 shows band pairs centred on one momentum. Resolution is sufficient: 0.5° at 95 eV kinetic energy is about 0.044 Å⁻¹, below the 0.07 Å⁻¹ separation, and the band widths in Fig. S1 are narrower still. The spectra themselves are of good quality at K̄.

**Claims affected.** A-04, B-02, E-04.

**What would close it.** Spot map and K̄ constant-energy maps.

## Topic 3: Controls and substrate

**What the paper does.** Argues against an h-BN moiré from c-AFM; allows an h-BN contribution (p. 7).

**What standard practice requires.** Identification of substrate bands in the window, for example on bare h-BN [C-005], [C-014].

**Assessment.** Gap. h-BN π states fall in the same energy range as the ridge and are visible through graphene.

**Claims affected.** B-05, D-03, E-02.

**What would close it.** The same cut on bare h-BN, the h-BN azimuth, and a photon-energy series.

## Topic 4: Data processing and quantification

**What the paper does.** 2D curvature (p. 5); a bandwidth and two velocities.

**What standard practice requires.** Curvature parameters stated [C-007]; EDC/MDC fits with uncertainties.

**Assessment.** Gap. No parameters, fits, ranges or uncertainties. The raw spectrum is shown, which is good practice and allows the ridge to be seen independently of processing. The velocity ratio is misstated.

**Claims affected.** B-05, B-06, B-07, B-10.

**What would close it.** Peak positions against momentum, with fits and parameters.

## Topic 5: Calculations

**What the paper does.** Rigid π-orbital TB at 2.4° (6892 atoms), unfolded; relaxed DFT at "2.31°" (390 atoms) (p. 3).

**What standard practice requires.** A cell containing the moiré period with small strain.

**Assessment.** TB: sound for its purpose and reproducible from the parameters given; the reviewer's rebuild at 2.45° agrees on the K̄ splitting and the absence of a flat branch. With the stated cutoff the model also gives an effective Bernal dimer coupling of about 0.175 eV (reviewer calculation), below the measured 0.42 eV [C-004], so its interlayer strength is approximate. DFT: gap; the cell is about one sixth of the moiré cell and strained by 3.8%. Fig. 4 does not plot the momenta beyond M̄ where the ridge is.

**Claims affected.** C-02, C-03, D-02.

**What would close it.** A relaxed full moiré cell and a plot along Γ̄–M̄ extended past M̄.

## Topic 6: Replication and availability

**What the paper does.** One device; number of spots and repeats not stated. No data or code availability statement.

**What standard practice requires.** Statement of how many regions were measured and where data can be obtained.

**Assessment.** Gap.

**Claims affected.** B-03, E-02.

**What would close it.** Deposit of spectra; a second spot or device.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topic 4 |
| P-3 | Uncertainties on headline numbers | departs | B-06, B-07 |
| P-4 | Calibrations stated | not enough detail to tell | Topics 1, 4 |
| P-5 | Control for flat feature | departs | Topic 3 |
| P-6 | Alternatives measured | departs | B-04, B-05, D-03 |
| P-7 | Feature survives processing | complies | B-03 (visible in raw data) |
| P-8 | Novelty evidence | departs | E-01, E-02 |
| P-9 | Independent support | departs | B-03, Topic 6 |
| P-10 | Conclusions match results | departs | E-04 |
| P-11 | Consistency of samples and values | complies | 00_extraction, Sec. 4 |
| P-12 | Numbers recompute | departs | A-02, B-07 (B-06 agrees) |
| P-13 | Figures show what text says | departs | C-02, C-03, B-06 |
| P-14 | Separate panels separate data | complies | Fig. 3 is stated to be a transform of Fig. 2 |
| P-15 | Devices, spots, repeats | departs | Topic 6 |
| P-16 | Selection disclosed | departs | Topic 2 |
| P-17 | Spot located on twisted region | departs | A-04 |
| P-18 | Two Dirac cones at K̄ | departs | A-04 |
| P-19 | h-BN bands identified | departs | Topic 3 |
| P-20 | Hexagonal wavelength conversion | not enough detail to tell | A-02 |
| P-21 | Curvature parameters | departs | Topic 4 |
| P-22 | Cell holds moiré period | departs | C-03 (DFT); TB complies |

## Effect on verdicts

No verdict changed.
