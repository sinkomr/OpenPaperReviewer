# Phase 5: Methods deep-dive

## Topic 1: Room-temperature Hall and van der Pauw transport

**What the paper does.** In-dot contacts, room temperature (p. 2); Fig. 2 gives sheet resistance and the Hall sign as symbol shape.

**What standard practice requires.** Contact linearity, how the contacts reach the conducting layer, carrier density and mobility, field reversal (recalled; unverified judgement).

**Assessment.** Gap. The top layer is AlN; the contact path to a channel below it is not described. No densities or mobilities, although they would separate a thin interface channel from a diffused one.

**Claims affected.** C-04, C-09, C-12.

**What would close it.** A per-sample table with contact I-V, density, mobility and field sweep.

## Topic 2: Controls for the origin of conduction

**What the paper does.** Compares stacks with the as-received substrate specification (> 667 kΩ/sq, p. 1).

**What standard practice requires.** Depth profiling of the dopant and carriers, as in [C-004] (SIMS + Hall) and [C-007] (SIMS, C-V, scanning probe).

**Assessment.** Gap. No substrate after deoxidation and thermal cycle, no depth profile, no removal experiment. Acceptors at the interface from other sources [C-008] and polarization charge are not considered.

**Claims affected.** C-08 (stands as 'consistent'), C-09, C-12.

**What would close it.** Substrate control; SIMS and C-V on one N-rich and one Al-rich stack at 575 and 775 °C.

## Topic 3: Excess Al and surface condition

**What the paper does.** Grows up to fAl/fN = 1.9 (8.5/4.5); says nothing about droplets or their removal.

**What standard practice requires.** Account for the floating Al or Al-Si layer under Al-rich PAMBE [C-006].

**Assessment.** Gap. Calculation: excess supplied = (fAl - fN) x (75 nm / 4.5 nm/min) = 8.3, 25, 67 nm AlN-equivalent for fAl = 5, 6, 8.5; in metallic Al multiply by 4.79/6.02 = 0.80 (atomic densities, recalled): 6.6, 20, 53 nm. Estimate: Al desorption is of order 1 nm/min at 775 °C and about 0.01 nm/min at 675 °C (recalled vapour pressure; uncertain to a factor of several), so most excess should remain at 575 and 675 °C. A continuous 6.6 nm film with bulk resistivity 2.65e-8 Ω·m would give about 4 Ω/sq, far below the data, so no continuous film was present; isolated droplets or alloy spots are not excluded.

**Claims affected.** C-09, D-08.

**What would close it.** State the surface condition; HCl etch and re-measure.

## Topic 4: Polarity determination

**What the paper does.** RHEED reconstructions and KOH + SEM (Fig. 1), representative samples at 775 °C.

**What standard practice requires.** KOH recipe and unetched reference, or CBED/STEM; comparison of both polarities as in [C-005].

**Assessment.** Sound in method choice; gap in coverage. No result is attributed to the 575 °C samples, whose RHEED was spotty.

**Claims affected.** B-04, B-05, B-06, C-05.

**What would close it.** Per-sample polarity table.

## Topic 5: XRD, microscopy and structure

**What the paper does.** ω-scan FWHM of 0002 and 10-12 for 12 samples; AFM at two conditions; one STEM lamella.

**What standard practice requires.** The same, plus defect identification if a defect type is named.

**Assessment.** Sound for the trends (large effects, two reflections). Gap for attributing broadening to dislocations (D-07).

**Claims affected.** D-07.

**What would close it.** g·b imaging or a tilt/twist/coherence-length analysis.

## Topic 6: Replication, uncertainty and data presentation

**What the paper does.** One point per condition, no error bars, smooth guide lines.

**What standard practice requires.** Stated number of samples and positions; lines that follow the data or are omitted.

**Assessment.** Gap. Scatter within a flux series (675 °C: 9.1, 51, 25 kΩ/sq; 775 °C 10-12: 0.50, 0.78, 0.55°) shows that steps smaller than about a factor of 5 in Rsh are not established by single samples. The 675 °C guide line in Fig. 2 misses its points by up to a factor of 4. The orders-of-magnitude contrasts survive.

**Claims affected.** C-03, C-05.

**What would close it.** Repeat growths at three or four corners; remove or redraw guide lines.

## Topic 7: Availability

**What the paper does.** "available from the corresponding authors upon reasonable request"; EDX line scans and reaction images not shown.

**What standard practice requires.** Deposited data.

**Assessment.** Gap.

**Claims affected.** D-06, D-08.

**What would close it.** Show line scans and reacted regions; deposit transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | Topic 6 |
| P-3 | Flux and temperature calibration | not enough detail to tell | A-02, A-03 |
| P-4 | Substrate control | departs | Topic 2 |
| P-5 | Alternatives for conduction tested | departs | Topic 2; C-09 |
| P-6 | Guide lines and images faithful | departs | Topic 6; C-03 |
| P-7 | Evidence in proportion | departs | C-05, C-09 |
| P-8 | Conclusions match results | departs | E-07, E-08 |
| P-9 | Consistency of samples and values | departs | B-04, C-06 |
| P-10 | Numbers recomputable | departs | A-07, C-02, C-06 |
| P-11 | Replication | departs | Topic 6 |
| P-12 | Polarity per sample | departs | Topic 4 |
| P-13 | KOH recipe and reference | departs | B-05, B-06 |
| P-14 | Excess Al addressed | departs | Topic 3 |
| P-15 | Conducting layer located | departs | Topic 2 |
| P-16 | Hall density, mobility, contacts | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
