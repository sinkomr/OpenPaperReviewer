# Phase 5: Methods deep-dive

## Topic 1: Flip-chip sensing and participation analysis

**What the paper does.** Sensor on SU-8 pillars; excess loss over a vacuum baseline divided by simulated participation (Sec. II, App. F).

**What standard practice requires.** A reference, a participation model, and uncertainty on the geometry that sets participation [C-007].

**Assessment.** Sound: vacuum and Nb-on-Si references agree (1.499 and 1.505e-6). Gap: participation uncertainty from pillar height, permittivity and seating is not carried into δ_material, and the vacuum case is used as baseline although inserting a substrate changes the field distribution slightly.

**Claims affected.** A-04, A-07, B-01, B-03.

**What would close it.** A participation uncertainty budget; data at two pillar heights.

## Topic 2: Number of resonators, central values and chips

**What the paper does.** Box plots with one point per resonator; "average" values with standard deviations (Figs. 2, 4).

**What standard practice requires.** Several resonators and a stated statistic; one resonator can be far from typical [C-007].

**Assessment.** Sound for most conditions (three to nine resonators, all points shown). Gaps: quoted central values are medians, not averages (recomputed [C-008]); the aged PtSiGe value and the on-chip check are one resonator each with ± taken from drive-power scatter; the number of chips and the reason resonators are missing are not stated.

**Claims affected.** B-04, B-05, B-07, B-08, D-04, D-07.

**What would close it.** A table of chips, resonators, statistic and exclusions.

## Topic 3: Cross-check by on-chip resonator

**What the paper does.** One coplanar-strip resonator on the etched stack (App. B 4).

**What standard practice requires.** Matched surface history between the methods compared.

**Assessment.** Gap: different etches (BOE and chlorine plasma on the resonator chip only) on a surface whose loss changes by about two with HF.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Matched chips and several resonators.

## Topic 4: Temperature sweep and quasiparticle model

**What the paper does.** Five temperatures, one plotted resonator per film, model of [34] (Fig. 4b); the deposit holds Nb-PtSiGe sweeps of further resonators.

**What standard practice requires.** A fit with stated free parameters and uncertainties, a physically bounded amplitude, and ideally frequency-shift data [C-001].

**Assessment.** Gap: amplitude, Tc and background are constants in the released notebook; amplitude 1/A_QP = 10 is far above the Mattis-Bardeen value (at most 4α/π for hf much below the gap, and under 2 at these parameters); Tc and amplitude are degenerate [C-001]; sweeps are of aged chips.

**Claims affected.** E-01, E-02.

**What would close it.** Fit Qi(T) and frequency shift together with α fixed from the measured shift, on as-grown films.

## Topic 5: Kinetic inductance

**What the paper does.** Compares frequency shift with a Sonnet curve (Fig. 5) and with a BCS estimate (App. E).

**What standard practice requires.** Calibration near the measured range and propagated geometric uncertainty.

**Assessment.** Sound: NbN reference agrees. Gap: 38 to 46 % difference for the two Pt films is not discussed.

**Claims affected.** E-03, E-04.

**What would close it.** A resonator of each film, or R just above Tc on the measured pieces.

## Topic 6: Structural, surface and transport characterization

**What the paper does.** STEM-EELS, XPS, R(T).

**What standard practice requires.** Method and criterion for each derived number.

**Assessment.** Sound: images and XPS tables support the qualitative statements. Gaps: roughness method not stated, Ar map not shown, two Tc criteria, Hall-bar data not given.

**Claims affected.** B-09, C-02, C-05, C-06.

**What would close it.** State methods and show the data.

## Topic 7: Data and code availability

**What the paper does.** Zenodo deposit with CSV tables, temperature tables, raw traces and a plotting notebook [C-008].

**What standard practice requires.** Data and analysis sufficient to reproduce the main numbers.

**Assessment.** Sound: the loss medians in Figs. 2 and 4 were reproduced from the CSV tables in this run. Gap: no fitting step for the temperature-sweep parameters was found.

**Claims affected.** E-01.

**What would close it.** Add the temperature fit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | Topic 7 |
| P-2 | Uncertainties carried through | departs | Topic 1; A-04, E-03 |
| P-3 | Calibration reference | complies | Fig. 9; E-04 |
| P-4 | Control with loss absent | complies | vacuum, Nb/Si; none in temperature sweep, E-02 |
| P-5 | Alternatives tested by measurement | departs | B-06, B-13, D-10, E-02 |
| P-6 | Processing steps described | departs | C-02, C-05; Topic 2 |
| P-7 | Mean against median | departs | B-08 changes; others within uncertainty |
| P-8 | Independent support for headlines | departs | B-05 |
| P-9 | Conclusions no stronger than results | departs | B-03, B-14, D-13 |
| P-10 | Internal consistency | departs | A-04, D-03, D-11 |
| P-11 | Number of resonators and chips | not enough detail to tell | Topic 2 |
| P-12 | Analysis choices disclosed | not enough detail to tell | Topic 2 |
| P-13 | Several resonators per value | departs | B-05, D-04 |
| P-14 | Tc and amplitude separated | departs | E-01 |
| P-15 | Amplitude physically allowed | departs | E-01 |

## Effect on verdicts

No verdict changed.
