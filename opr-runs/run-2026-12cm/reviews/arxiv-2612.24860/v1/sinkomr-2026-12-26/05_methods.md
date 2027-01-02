# Phase 5: Methods

The reviewer's re-analysis used the public Zenodo record [C-013] with independently written Python (NumPy); no code from the record was executed. Checksums of the archives used in the re-analysis matched the record's list.

## Topic 1: Response measurement and reciprocity calibration

**What the paper does.** Excites each cavity in turn, records at all sites, shifts each source column in frequency and multiplies it by a complex factor, both fitted from reciprocity (pp. 6-7).

**What standard practice requires.** A response normalised well enough for inversion [C-004].

**Assessment.** Sound for phases and signs: the raw-to-result chain reproduces, and the fits are heavily overdetermined. The column factors are indispensable because source phases are arbitrary. Gaps: the column shifts reach 17 Hz (columns acquired in April against July 2026), which the main text calls only zero-mean shifts; the windings survive without them. The reciprocity residual after calibration (0.09, 0.19) is not stated in the main text.

**Claims affected.** B-01, B-02.

**What would close it.** Report the shifts, the residual and the acquisition dates; repeat one chain in a single session.

## Topic 2: Processing robustness

**What the paper does.** Time gate, frequency window, alignment, Gaussian Wigner window, frequency chosen by projecting the response onto simulated modes (p. 6).

**What standard practice requires.** Results stable under reasonable choices [C-013 used to test it].

**Assessment.** Sound. Windings and traces are stable with no gate, no shifts, window widths from 1 cell to none, and over a wide frequency band, so the simulation-guided frequency choice does not decide them.

**Claims affected.** B-05, B-08, B-09.

**What would close it.** Nothing needed.

## Topic 3: Imposed chiral symmetry and independence of the two sides

**What the paper does.** Discards diagonal sublattice blocks and Hermitianises before computing modes (p. 7).

**What standard practice requires.** The shell invariant and the mode index should be shown with the size of what the symmetrisation removes [C-001].

**Assessment.** Gap. The strong isolation of the near-zero cluster is a property of H_ch; in the unprojected inverse response the cluster persists, with similar traces, but is weakly isolated (B-07). Agreement of winding and trace of one chiral matrix is expected from the theorem (B-11). The sublattice-selective unprojected response (C-01) is the stronger mode-side evidence and is only mentioned briefly.

**Claims affected.** B-07, B-11, B-03.

**What would close it.** Lead with unprojected spectra and contrasts; state the non-chiral fraction.

## Topic 4: Fidelity of the printed samples

**What the paper does.** Designs couplings from a dimer simulation (pp. 3-4).

**What standard practice requires.** A check of the realised couplings and on-site detuning (ad hoc, P-13) [C-006].

**Assessment.** Gap. Simulated couplings match the design to 3 %; measured ones match in sign but not magnitude (B-02).

**Claims affected.** B-02, A-04.

**What would close it.** A measured-against-designed coupling table.

## Topic 5: Two-dimensional lattice

**What the paper does.** Measures four central sources at 100 receivers and shows same-chirality intensities; windings come from simulation (pp. 9-10).

**What standard practice requires.** Evidence in proportion to the claim.

**Assessment.** The simulated windings reproduce. The experiment is consistent but cannot test topology or chirality (D-04).

**Claims affected.** D-01 to D-04.

**What would close it.** A measured response matrix; a control lattice without the sign change.

## Topic 6: Uncertainty, replication, presentation

**What the paper does.** Quotes values to three digits with no uncertainty; one sample per design.

**What standard practice requires.** Uncertainties or a statement of repeatability.

**Assessment.** Gap, without effect on the integer windings or contrast signs. The deposit includes synthetic-noise trials for Case 1 (small trace changes), which are not repeat measurements. Two presentation points: the Fig. 3 caption calls cell 8 the midpoint of the plotted axis while the coupling zero lies at cell 7.5; the data statement says data will be released on publication, though the record is already open.

**Claims affected.** B-08, C-02.

**What would close it.** A remeasurement of one chain and quoted spreads.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | Topic 6 |
| P-2 | Uncertainties stated | departs | B-08; Topic 6 |
| P-3 | Calibration described, validated | not enough detail to tell | Topic 1 |
| P-4 | Null or control measurement | departs | Topic 5; B-06 |
| P-5 | Alternatives tested | complies | C-01 |
| P-6 | Processing described, robust | complies | Topic 2 |
| P-7 | Independent lines of evidence | departs | B-11, D-04 |
| P-8 | Conclusions matched to results | complies | A-02, E-01 |
| P-9 | Values agree across paper | complies | B-08, B-10 |
| P-10 | Samples and repeats | departs | Topic 6 |
| P-11 | Couplings against expectation | departs | B-02; Topic 4 |
| P-12 | Independent mode side, open gap | departs | B-07, B-11; Topic 3 |
| P-13 | Coupling verified on sample | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
