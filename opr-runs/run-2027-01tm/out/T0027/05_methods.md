# Phase 5: Methods deep-dive

## Topic 1: Substrate and interface conduction

**What the paper does.** Grows on SrTiO3 at 4×10⁻⁶ Torr, measures van der Waals pads on 5×5 mm² pieces and converts sheet values to 3D using film thickness (p. 13-14). Notes an interface 2DEG as possible (p. 7).

**What standard practice requires.** Oxide growth at low pressure can dope SrTiO3 through its full depth [C-001]; a substrate control, thickness series, re-oxidation or film removal is needed. A homoepitaxial SrTiO3 control was insulating in a related SrNbO3 study [C-004].

**Assessment.** Gap, and the most consequential one. No control on these samples.

**Claims affected.** B-05, B-06, B-07, C-09, E-01 to E-06

**What would close it.** A substrate processed identically, and re-oxidation or removal of conduction.

## Topic 2: Quantum-oscillation analysis

**What the paper does.** Background subtraction (procedure not stated), one-band LK fit, second derivative, Fig. 3c-d.

**What standard practice requires.** State background, fit range and parameters; extract masses from temperature dependence; check that the fitted damping reproduces the data [C-002].

**Assessment.** Gap for ST. With m* = 0.70 m0 and T_D = 3.0 K the Dingle factor exp(-30.8 T/B) and a B⁻⁴ second-derivative weight predict a -d2ρ/dB2 swing near 1/B = 0.62 T⁻¹ of about 10⁻⁴ to 10⁻³ of that near 0.26 T⁻¹; Fig. 3c shows about 0.7. The structure indexed N = 3-5 is therefore not described by the fitted parameters (unless the derivative trace was rescaled in a way not stated). The same estimate for RO, comparing near 1/B = 0.34 T⁻¹ with near 0.13 T⁻¹, gives 0.2-0.4, against about 0.1 observed: agreement within a factor of a few, unlike ST. No frequency spectrum or uncertainty on F is given.

**Claims affected.** C-01, C-03, C-04, C-05

**What would close it.** Raw traces, background, FFT, temperature series, and a fit of the derivative with the same parameters.

## Topic 3: Landau-fan indexing

**What the paper does.** Indexes minima of -d2ρ/dB2 as integers; gives intercepts without uncertainty (p. 8).

**What standard practice requires.** State convention and compare with trivial and non-trivial values, with uncertainty [C-005].

**Assessment.** Gap: the plotted minima do not give the quoted intercepts. Maxima-indexed values with the two films exchanged come close to them (C-05). For damping this strong, extrema of a second derivative are also shifted from those of the oscillation (C-06), which the text does not address.

**Claims affected.** C-05, C-06, E-04

**What would close it.** Tabulated minima and the S5 fits.

## Topic 4: Hall and resistivity analysis

**What the paper does.** Two-carrier fit with Eq. (1), (2).

**What standard practice requires.** Show data with fit, parameter uncertainties and correlations, and check ρ(0).

**Assessment.** Gap: Eq. (1) lacks B; RO parameters give ρ ≈ 0.027 against 0.0127 µΩ·cm; ST text density 2.6×10²¹ is not the plotted 1.75×10²¹; RO zero-field ρ differs between Figs. 2c and 3b.

**Claims affected.** B-04, B-05, C-08, D-04

**What would close it.** Fig. S2 with fits; consistent sample identification.

## Topic 5: Sample preparation and structure

**What the paper does.** PLD, RHEED, STEM, XRD around 001; structures from Ref. [28].

**What standard practice requires.** Structure verified on measured samples.

**Assessment.** Sound as to epitaxial growth and distinct c-axis parameters; the rotation patterns and phase purity are not shown here.

**Claims affected.** A-02, A-03

**What would close it.** Full-range XRD and half-order reflections.

## Topic 6: First-principles calculations

**What the paper does.** VASP PBE+SOC, 22×22×26 mesh, 0.1 eV smearing; chemical potential shifted by +220 meV for ST.

**What standard practice requires.** Report structures; justify shifts; predict angle dependence and masses.

**Assessment.** Sound as to SOC and stated convergence settings; gap in structures and the free shift.

**Claims affected.** C-09, D-02, D-03

**What would close it.** Structures, F(θ), independent chemical potential.

## Topic 7: Uncertainty, replication and availability

**What the paper does.** Uncertainties only on T_D; replicates asserted; data on request.

**What standard practice requires.** Uncertainties on headline values, sample counts, deposited data.

**Assessment.** Gap.

**Claims affected.** C-08

**What would close it.** Uncertainties, sample list, repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and supplement available | departs | Topic 7 |
| P-2 | uncertainties on headline values | departs | Topic 7; C-05 |
| P-3 | control without film signal | departs | Topic 1 |
| P-4 | alternatives tested by measurement | departs | Topic 1; B-06 |
| P-5 | processing described, raw shown | departs | Topic 2 |
| P-6 | evidence matches claim | departs | E-01 |
| P-7 | values agree and recompute | departs | Topic 4; C-05 |
| P-8 | extreme values addressed | departs | B-05 (mean free path) |
| P-9 | sample number and replication | not enough detail to tell | C-08 |
| P-10 | substrate conduction excluded | departs | Topic 1 |
| P-11 | damping, temperature, fit consistent | departs | Topic 2; C-03 |
| P-12 | fan convention and expected values | departs | Topic 3 |
| P-13 | fit reproduces resistivity | departs | Topic 4; B-04 |
| P-14 | Fermi-level shift justified | departs | Topic 6; C-09 |

## Effect on verdicts

No verdict changed.
