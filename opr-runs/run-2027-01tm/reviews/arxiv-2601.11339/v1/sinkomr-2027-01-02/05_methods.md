# Methods deep-dive

## Topic 1: Structure, order and composition

**What the paper does.** (00l) XRD, a powder refinement, SEM-EDX (p. 2-3); DFT on the ordered nonuple layer.

**What standard practice requires.** Refinement statistics and site occupancies where the calculation depends on cation order; outside work on this compound finds strong intermixing [C-002].

**Assessment.** Sound for phase and orientation. Gap for cation order.

**Claims affected.** A-01, A-03, A-04, E-05.

**What would close it.** Occupancies from single-crystal XRD or STEM, used in the calculation.

## Topic 2: Magnetotransport

**What the paper does.** Five-probe, both field polarities, (anti)symmetrized; single-band apparent n and mu with error bars (p. 2-3, Fig. 2).

**What standard practice requires.** As done. The number of crystals measured should be stated.

**Assessment.** Sound. Values recompute from the plotted data, and "apparent" is stated.

**Claims affected.** B-01 to B-05 (all Supported).

**What would close it.** Nothing essential.

## Topic 3: ARPES assignments

**What the paper does.** One photon energy (7.2 eV), one polarization, schematic guide lines (Fig. 3).

**What standard practice requires.** k_z dependence to identify surface states, and spin polarization or crossing count for topological origin [C-011].

**Assessment.** Data quality for the unoccupied crossing is good. Gap in identification: no photon-energy or spin data, no Fermi-surface map, no MDC/EDC.

**Claims affected.** C-01 to C-04, D-01, D-03, D-08, G-01.

**What would close it.** Photon-energy-dependent and spin-resolved (tr)ARPES; a Fermi-surface map.

## Topic 4: Pump-probe processing and dispersion analysis

**What the paper does.** Zero-delay spectra; velocities quoted without a described fit (p. 4).

**What standard practice requires.** Stated peak-fit method, window and errors; velocities near the node consistent with C3 symmetry [C-001]; an equilibrium energy reference.

**Assessment.** Gap.

**Claims affected.** D-02, D-04, D-05, D-06.

**What would close it.** MDC fits on both sides with errors; spectra at several delays.

## Topic 5: Theory and experiment together

**What the paper does.** Bulk bands and a surface spectral function, shown separately from the data (Fig. 4).

**What standard practice requires.** Overlay with any chemical-potential shift stated [C-002 does this].

**Assessment.** Gap: node energy, upper-branch shape and apparent gap size differ and are not reconciled. The Z2 result itself agrees with outside calculations [C-003], [C-002].

**Claims affected.** D-03, D-07, E-03, E-05.

**What would close it.** Structure-matched calculation overlaid on Fig. 3.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A repository or stated reason (card C-AVAILABILITY).

**Assessment.** Gap; it affects checkability, not a verdict by itself.

**Claims affected.** none.

**What would close it.** Deposit the ARPES arrays, transport data and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Processing and raw features | not enough detail to tell | C-02, C-03; Topic 3 |
| P-3 | Photon-energy dependence | departs | C-04, D-01; Topic 3 |
| P-4 | Spin or crossing-count test | departs | D-01, G-01 |
| P-5 | Figures, captions, text agree | departs | A-06, D-04; Topic 4 |
| P-6 | Sample number and scatter | not enough detail to tell | Topic 2 |
| P-7 | Uncertainties on quantities | departs | D-04; transport complies |
| P-8 | Conclusions matched to results | departs | G-02, G-03, F-02 |
| P-9 | Cation order established | departs | A-04; Topic 1 |
| P-10 | Calculation overlaid on data | departs | E-05, D-07; Topic 5 |
| P-11 | Fermi surface mapped and sized | departs | C-01, C-05 |
| P-12 | Pumped energy reference checked | not enough detail to tell | D-02; Topic 4 |
| P-13 | Velocities, symmetry and fit | departs | D-04, D-05; Topic 4 |

## Effect on verdicts

No verdict changed.
