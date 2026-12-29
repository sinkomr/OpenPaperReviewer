# Methods deep-dive

## Topic 1: Gate-dependent reflectance and PL

**What the paper does.** Dual-gated device, resonant reflectance with nW probe at 1.6 and 3.2 K, PL at 3.2 K with 9.5 uW (App. 2); density and D maps (Figs. 1-3, 7).

**What standard practice requires.** Low probe power, a background reference, and agreement between absorption-like and emission probes.

**Assessment.** Sound. Power is stated, R0 is taken off the flake at matching field and polarization, and reflectance and PL reproduce the same branches. Gap: one natural bilayer device, with no statement of other devices or spots.

**Claims affected.** C-01, A-03.

**What would close it.** A second device or spot.

## Topic 2: Calibration of n and D

**What the paper does.** Parallel-plate model, tb/tt fixed from the charge-neutral band and checked against optical-contrast thicknesses (App. 3).

**Assessment.** Sound for what is claimed; recomputed 1.63e12 cm^-2/V. Gap: no uncertainty on thickness, eps_hBN or thresholds, and quantum capacitance and layer screening are not discussed.

**Claims affected.** A-05, B-05, D-04.

**What would close it.** Stated uncertainties, or calibration from Landau levels.

## Topic 3: Controls

**What the paper does.** Monolayer reference (Fig. 6), hole side as internal comparison (Fig. 2), twisted bilayer (Fig. 8).

**What standard practice requires.** A comparison where the effect should be absent.

**Assessment.** A strength: the twisted bilayer and the hole side are informative. The twist control changes all interlayer band couplings, so it cannot single out conduction-band hybridization.

**Claims affected.** E-04, E-02.

**What would close it.** Theory or a measurement separating K and Q valley effects.

## Topic 4: Magneto-optics and g-factors

**What the paper does.** Helicity-resolved spectra at 1-8 T, linear fits of splittings (Fig. 4, Supp. Figs. 1-3).

**What standard practice requires.** Stated fit method and uncertainties, and a known degree of carrier polarization where it enters an argument [C-005].

**Assessment.** Gap. The helicity selection is clear. Polarization is not measured (HB helicity indicates it is large); many-body renormalization of g is not considered; the data and analysis behind Fig. 4e are not described, and Supp. Fig. 3 gives a smaller |g| at high density.

**Claims affected.** D-04, D-05, D-06, D-07, D-08.

**What would close it.** Polarization measurement; tabulated fitted energies with uncertainties.

## Topic 5: Line-shape fitting

**What the paper does.** One dispersive Lorentzian per resonance with a quadratic-or-lower background in a window (App. 4).

**Assessment.** Reasonable and described. Windows, fit examples and parameter uncertainties are not given; the weak, broad HB shoulder on the flank of HT is the case most sensitive to them, and it enters Supp. Fig. 2 and D-08.

**Claims affected.** C-04, D-08, D-09.

**What would close it.** Two-line fits of HB and HT with residuals, and window dependence.

## Topic 6: Modelling and electronic structure

**What the paper does.** DFT bands near K and band g-factors (App. 8). Cartoons for HB and HT; the coupling strength is cited to unpublished work [50]. The author contributions mention a theoretical model that the text does not present.

**What standard practice requires.** For a new few-body complex, a calculation of its energy and wavefunction, or a statement that the assignment is phenomenological; a band calculation covering the valleys the argument excludes [C-006, C-003].

**Assessment.** Gap, and the main one: no quantitative test of the proposed complexes, and Q is not shown.

**Claims affected.** A-04, C-03, E-01, E-02, E-03.

**What would close it.** Few-body calculation and full-zone layer-resolved bands.

## Topic 7: Data availability

**What the paper does.** No data or code statement.

**Assessment.** Gap: raw spectra would let readers refit HB and the Zeeman shifts.

**Claims affected.** C-04, D-03, D-06, D-08.

**What would close it.** A repository with spectra and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 4, 5 |
| P-3 | Uncertainties carried through | departs | D-06, D-08 |
| P-4 | Gate calibration | complies | A-05; Topic 2 |
| P-5 | Control without effect | complies | E-04; Topic 3 |
| P-6 | Alternatives tested | departs | C-02, C-03 |
| P-7 | Processing described | complies | Topic 5 |
| P-8 | Evidence for tier-3 claims | departs | C-03, E-02 |
| P-9 | Conclusions match results | departs | E-02, E-05 |
| P-10 | Values consistent | departs | B-05, C-04, D-03, D-06 |
| P-11 | Device number and replication | departs | Topic 1 |
| P-12 | Polarization measured | departs | D-04 |
| P-13 | Many-body g renormalization | departs | D-07 |
| P-14 | Optical versus electronic gap | departs | A-01, A-04 |
| P-15 | Shift scheme applied | not enough detail to tell | C-05, D-09 |
| P-16 | Valleys consistent with band input | departs | A-04, E-03 |

## Effect on verdicts

No verdict changed.
