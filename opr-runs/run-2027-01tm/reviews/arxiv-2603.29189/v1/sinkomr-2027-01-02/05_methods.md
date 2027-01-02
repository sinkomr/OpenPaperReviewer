# Methods deep-dive

## Topic 1: Sample identity and characterization

**What the paper does.** CVT growth; EDS (S4); DSC; SCXRD of one crystal at 135 and 302 K; HRTEM (Sec. 2.1, Sec. 4).

**What standard practice requires.** Structure confirmation that separates the polymorphs, and composition with values.

**Assessment.** Sound for DSC and SCXRD, which are direct and agree with the literature. Gap: EDS values are only in the supplement, and the [001] TEM images do not separate the phases.

**Claims affected.** A-02, A-05.

**What would close it.** Composition with uncertainty; TEM from a zone containing c*.

## Topic 2: Angle-resolved polarimetry and tensor fits

**What the paper does.** Sample rotated in 10 degree steps with an analyzer in the collection path; each mode and geometry normalized separately; complex-tensor curves overlaid; no fit parameters (Figs. 3, 4; Table 1).

**What standard practice requires.** Report fitted magnitudes and phase differences and compare with the real tensor [C-009, C-010]; bound leakage (unverified judgement).

**Assessment.** Sound: the four-lobe patterns separate Ag from Bg. Gap: the need for a complex tensor is not isolated.

Review's own analysis (calculation; redone in Phase 7, whose values replace the Phase 5 ones). Marker positions in Figs. 3b,c and 4a-d were located from the 300 dpi figure images along each 10 degree ray, radius taken as proportional to intensity (zero at the centre), and fitted by least squares with I = (b cos^2 + c sin^2)^2 + bg (real, either sign of c/b, bg = 0 or free) and I = A cos^4 + B sin^4 + 2C cos^2 sin^2 with |C| <= sqrt(AB) (complex form). RMS residuals in units of the largest point:

| Panel | Points | Real, no background | Complex form | Real plus flat background |
|---|---|---|---|---|
| 3b (633 nm, 100) | 32 | 0.083 | 0.047 | 0.047 |
| 3c (633 nm, 115) | 33 | 0.198 | 0.083 | 0.083 |
| 4a (488 nm, 45) | 31 | 0.104 | 0.092 | 0.092 |
| 4b (488 nm, 55) | 34 | 0.110 | 0.093 | 0.093 |
| 4c (488 nm, 100) | 34 | 0.089 | 0.073 | 0.073 |
| 4d (488 nm, 115) | 27 | 0.088 | 0.085 | 0.085 |

Assumptions and sensitivity: some overlapping markers near the centre of the plots were not recovered. Figs. 3b,c and 4b,c have a blank inner circle; taking zero intensity at its edge gives real/complex residuals of 0.081/0.052 (3b), 0.174/0.092 (3c), 0.120/0.102 (4b) and 0.085/0.081 (4c), with the same reading. Marker errors are not plotted, so no significance test is possible. The real tensor without background fails clearly for 3c, less strongly for 3b, and differs little from the complex form at 488 nm. The background needed in 3c is about a third of the maximum, which is large for polarization leakage or depolarization (unverified judgement). The test that would separate phase from background is the cross-polarized amplitude on a common intensity scale, which separate normalization removes.

**Claims affected.** B-03, B-04, B-06, B-07.

**What would close it.** Unnormalized parallel and cross intensities fitted jointly, with leakage measured on a reference.

## Topic 3: Temperature series and peak fitting

**What the paper does.** 488 nm, parallel, below 150 uW, Linkam stage, 2 K steps near the transition, Lorentzian fits with linear background; error bars from fits (Figs. 5, 6).

**What standard practice requires.** Frequency reference across a long series; uncertainties that cover sweep-to-sweep scatter; stated number of crystals and cycles.

**Assessment.** Sound: low power, both sweep directions, raw spectra shown, transition temperatures agree with DSC. Gap: sweeps differ by up to about 1.2 cm-1 in the alpha phase, no calibration or resolution is stated, and one cycle is shown.

**Claims affected.** C-04, C-05, C-08.

**What would close it.** Repeated cycles with a calibration line.

## Topic 4: Excitation power and phase assignment

**What the paper does.** 633 nm angle data at about 800 uW without cryostat; 488 nm below 150 uW (p. 18).

**What standard practice requires.** A power series or a temperature estimate before assigning a phase or claiming laser switching (unverified judgement).

**Assessment.** Gap.

**Claims affected.** C-12, C-13.

**What would close it.** A power series at 633 nm.

## Topic 5: DFT phonons and comparison with experiment

**What the paper does.** PBE+D3 relaxation, finite displacements, 2x2x2 supercells (Sec. 4); Figs. 7, 8.

**What standard practice requires.** Comparison of measured with calculated values by an explicit matching rule; for Bi compounds, a statement on spin-orbit coupling (unverified judgement).

**Assessment.** Sound: settings are described in useful detail and no imaginary modes appear. Gap: the Fig. 7 markers are not at measured frequencies, the mode pairing is not justified, spin-orbit coupling is not mentioned, and relaxed lattice parameters are not compared with experiment.

**Claims affected.** D-01 to D-05, D-09.

**What would close it.** A table of calculated and measured modes, lattice parameters, and a spin-orbit check.

## Topic 6: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited spectra and structure files.

**Assessment.** Gap; the supplement was also not obtainable in this run.

**Claims affected.** A-02, B-03, C-12, D-08.

**What would close it.** Deposit spectra, fit results and relaxed structures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis detail | departs | Topics 2, 5, 6 |
| P-3 | Uncertainties stated | departs | A-02, Topic 2 |
| P-4 | Uncertainty propagation | complies | C-07 |
| P-5 | Calibration described | departs | Topic 3 |
| P-6 | Null comparison | not enough detail to tell | C-13 |
| P-7 | Alternatives tested | departs | B-04, C-13 |
| P-8 | Processing described | not enough detail to tell | Topics 2, 3 |
| P-9 | Unprocessed data shown | complies | C-01 |
| P-10 | Robustness to fit choices | not enough detail to tell | C-09 |
| P-11 | Independent lines | complies | A-04, C-10 |
| P-12 | Conclusions matched | departs | B-06, C-13, D-03 |
| P-13 | Same values everywhere | departs | D-01, D-07 |
| P-14 | Internal agreement | departs | B-05, C-08, E-03 |
| P-15 | Numbers recomputable | departs | C-04 |
| P-16 | Figures match text | departs | D-01 |
| P-17 | Separate data | complies | no repeated panel noticed |
| P-18 | Number of samples | departs | C-05 |
| P-19 | Effect sizes | complies | C-03, C-04 |
| P-20 | Choices disclosed | not enough detail to tell | B-01 |
| P-21 | Scatter against errors | departs | C-05 |
| P-22 | Tensor parameters reported | departs | Topic 2 |
| P-23 | Heating bounded | departs | Topic 4 |
| P-24 | Leakage measured | departs | Topic 2 |
| P-25 | Mode matching rule | departs | Topic 5 |
| P-26 | TEM discrimination | departs | A-05 |

## Effect on verdicts

No verdict changed.
