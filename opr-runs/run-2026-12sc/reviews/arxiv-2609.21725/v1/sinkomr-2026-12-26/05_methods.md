# Phase 5: Methods deep-dive

## Topic 1: Spectroscopy with a gapped tip

**What the paper does.** Uses a flashed Nb tip at 1.2 K (p. 4) and assigns every peak separation to the sample.

**What standard practice requires.** With a superconducting tip the spectrum is a convolution of tip and sample densities of states [C-010], with thresholds at sums and, when quasiparticles are populated, differences of gaps [C-006]. In-situ Nb tips carry about 1.5 meV [C-004].

**Assessment.** Gap. The tip gap is visible in Fig. S3 and is not stated, deconvolved or considered for the 3 meV splitting.

**Claims affected.** A-05, B-03, F-01, F-03, E-04.

**What would close it.** Normal-metal tip; or tip gap tracked against field and temperature and included in a double-junction model.

## Topic 2: Coulomb-blockade analysis

**What the paper does.** Reads E_C from peak separations; treats equally spaced repeats as a mechanical boson.

**What standard practice requires.** Orthodox double-junction analysis: gap width, step period, lever arm and residual charge [C-001, C-005].

**Assessment.** Gap. The step period is not compared with the gap (Fig. 3a, S5a agree with a staircase), no lever arm is given, and E_C in Fig. 2d uses, for odd thickness, a different peak pair from the one that defines E_C.

**Claims affected.** C-04, C-05, D-02, D-04, D-07, E-08.

**What would close it.** A fit of each spectrum with one double-junction model.

## Topic 3: Sample selection, size and statistics

**What the paper does.** One island per thickness in Fig. 2; areas not given; 14, 24 and 5 stacks quoted or shown.

**What standard practice requires.** Charging energy against measured area over many islands [C-001, C-002].

**Assessment.** Gap. Two 15 ML stacks give E_C of 64 and 27 mV.

**Claims affected.** C-04, C-05, C-06, C-07, C-08.

**What would close it.** A table of all islands with thickness, area, set point, α and β positions.

## Topic 4: Peak fitting, uncertainties and LDOS extrapolation

**What the paper does.** Gaussian fits (bands in Fig. 1e); linear extrapolation of quantum-well states.

**Assessment.** Partly sound. Fits of well-separated peaks are adequate and Fig. 1e shows uncertainty bands. No E_C errors, no fit windows, no LDOS uncertainty; the S6 example does not match Fig. 2a.

**Claims affected.** C-03.

**What would close it.** Fit table and extrapolation uncertainty.

## Topic 5: Magnetic field

**What the paper does.** Compares 0 and 2 T, with a return to 0 T for the Coulomb peaks (Fig. 4c-d), which is good practice.

**Assessment.** Gap. Quenching of tip, island and film is assumed; published small-island critical fields exceed 2 T [C-003].

**Claims affected.** E-01, E-02, E-04, E-05, E-08.

**What would close it.** Field series with underlayer spectra taken with the same tip.

## Topic 6: Mechanical model

**What the paper does.** Fits Ω = A V^(-1/2) with A free (Supp. Note 2), and states it is phenomenological.

**Assessment.** Gap. A one-parameter size fit cannot separate a vibration from a charging energy, and the implied stiffness (≈ 10⁷ N/m) is not plausible.

**Claims affected.** D-04.

**What would close it.** Per-island comparison of Ω with the gap; a gate-like test by changing residual charge.

## Topic 7: Availability and internal consistency

**What the paper does.** Supplies supplementary notes and figures; no data or code statement.

**Assessment.** Gap. Inconsistencies: "odd" for "even" (p. 7); 14 against 24 stacks; S6 label; Fig. S1b axis unit; Γ in Fig. 4 against the stated currents.

**Claims affected.** C-03, C-07.

**What would close it.** A data deposit and corrected labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 7 |
| P-2 | uncertainties on energies | departs | Topic 4 |
| P-3 | control without the mode | departs | Topic 1; F-01 |
| P-4 | alternatives tested by measurement | departs | F-01, D-04 |
| P-5 | fits and extrapolation reproducible | not enough detail to tell | C-03; Topic 4 |
| P-6 | conclusions match results | departs | F-02, F-03 |
| P-7 | second independent technique | departs | F-01 |
| P-8 | consistency of samples and values | departs | Topic 7; C-04 |
| P-9 | independent islands per trend | departs | Topic 3 |
| P-10 | tip density of states handled | departs | Topic 1 |
| P-11 | double-junction comparison | departs | Topic 2 |
| P-12 | island size controlled | departs | Topic 3; C-04 |
| P-13 | quench shown, not assumed | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
