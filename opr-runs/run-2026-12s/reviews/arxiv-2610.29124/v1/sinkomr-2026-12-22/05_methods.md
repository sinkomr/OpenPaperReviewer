# Methods deep-dive

## Topic 1: Field zero and magnetic history

**What the paper does.** Sweeps Bx with a vector magnet; measures the zero-field I-V after zero-field cooling (p. 7); shows one sweep range for hysteresis (Fig. 3a).

**What standard practice requires.** A diode effect at "zero field" is defined against a calibrated field zero and the symmetry point of Ic(B), with trapped flux considered [C-001]; a comparable study held the magnet persistent and cycled it to zero [C-002].

**Assessment.** Gap. No remanence calibration or demagnetization protocol is described. The diode curve is centred near -4 G and the pattern centre moves by 28 G with sweep direction, so zero applied field is not a distinguished point.

**Claims affected.** B-03, B-04, B-05, F-01.

**What would close it.** Warm above Tc with the magnet degaussed, record Ic±(B) from small fields outward, repeat for both histories and several cooldowns.

## Topic 2: Device geometry, current injection and self-field

**What the paper does.** A lateral two-flake overlap with side contacts, 16.7 µm by about 8 µm (Supp. Fig. 4b). Flake thicknesses are not given.

**What standard practice requires.** Nonuniform bias, self-field and nonuniform Jc are excluded or modelled, since they make Ic+ and Ic- differ in a field [C-001].

**Assessment.** Gap. The pattern is far from a uniform-junction form (cusp-like centre, shoulders, minima near 3 µA), which indicates nonuniformity. No contact exchange is reported. Without thicknesses the field-to-flux scale cannot be checked: the first minimum near 78 G and 16.7 µm imply an effective magnetic thickness of about 16 nm (this review's estimate, Φ0/(B L)), which is plausible only for thin flakes; the 11 G component would correspond to about 110 nm.

**Claims affected.** B-04, B-07, E-05.

**What would close it.** Flake thicknesses; current-injection swaps; an extracted Jc(y) and its predicted Ic±(B).

## Topic 3: Switching-current statistics

**What the paper does.** 100 triangular cycles per field, 10 µV threshold held over a tenth of a branch, means and standard deviations (p. 15, Supp. Fig. 2).

**What standard practice requires.** Stated threshold, sweep count and distributions.

**Assessment.** Sound. Distributions at zero field are fully separated; the procedure is described. The number of devices and cooldowns is not stated.

**Claims affected.** B-01, B-02 (positive).

**What would close it.** A device and cooldown count.

## Topic 4: Processing: FFT filtering and bin counts

**What the paper does.** Removes a 10-15 G component from Ic(B) (Supp. Note 3A); converts I-V traces to bin counts (Methods).

**What standard practice requires.** Processing described, raw data shown, and conclusions checked against the processing.

**Assessment.** Raw data are shown beside processed data, which is good practice and allows the check in B-08. The gap is that η from the filtered data is not shown, and at zero field it is about five times smaller than the raw value.

**Claims affected.** B-08, F-01.

**What would close it.** η(B) before and after filtering, and the filtered-out component's own Ic+ - Ic-.

## Topic 5: Microwave measurements

**What the paper does.** Shapiro maps at 0 G and 75 G, four frequencies (Fig. 4, Supp. Figs. 5-7). Irf is given in relative units.

**What standard practice requires.** Half-integer steps separated from capacitive and nonuniform-junction origins [C-005]; sweep-direction check.

**Assessment.** Sound for the observation: sweep directions agree and several frequencies are shown. Gap for the interpretation: one field sign, one near-node field, no error bands on line cuts.

**Claims affected.** E-02, E-03, E-05, E-07.

**What would close it.** The same at -75 G and at fields away from the node.

## Topic 6: Model and simulation

**What the paper does.** φ0 term plus second harmonic, two-sublattice LLG, RCSJ (Supp. Notes 1, 3, 4, 6).

**What standard practice requires.** The model obeys its symmetries, uses one parameter set or says why not, and is compared quantitatively.

**Assessment.** Gap. As written it gives no zero-field diode (F-01); the simulated x pattern is off-centre without explanation (C-03); α, i2 and Γ differ between data sets; α points mainly along x in (S10) against the stated assumption; (S4) BM = 2000 G is hard to reconcile with an 82 GHz mode; part of the derivation is in unpublished work. The strength is that equations and parameter values are printed.

**Claims affected.** C-03, D-08, D-09, E-08, E-09, F-01, F-02.

**What would close it.** Released code, initial states, one parameter set, overlays on data.

## Topic 7: Data and code availability

**What the paper does.** Data on request; no code statement.

**What standard practice requires.** Archived data and code for the headline results.

**Assessment.** Gap.

**Claims affected.** All simulation claims.

**What would close it.** A repository with raw I-V data and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties and field calibration | departs | B-05; Topic 1 |
| P-3 | A control without the effect | departs | B-03, F-01 |
| P-4 | Ordinary alternatives tested | departs | B-04, E-05; Topic 2 |
| P-5 | Processing and robustness | departs | B-08; Topic 4 |
| P-6 | Evidence matches tier-3 claims | departs | D-06, D-09, F-01 |
| P-7 | Agreement across the paper | departs | B-05, B-06, E-09 |
| P-8 | Devices, sweeps, cooldowns | departs | B-03; Topic 3 |
| P-9 | Zero field versus symmetry point | departs | B-04; Topic 1 |
| P-10 | Self-field and vortices excluded | departs | B-04, B-07; Topic 2 |
| P-11 | Second harmonic versus alternatives | departs | E-05, E-07; Topic 5 |
| P-12 | Model symmetry and parameters | departs | C-03, F-01; Topic 6 |

## Effect on verdicts

No verdict changed.
