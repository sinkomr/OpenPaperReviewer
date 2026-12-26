# Phase 5: methods

## Topic 1: Low-temperature transport and the critical temperature

**What the paper does.** Four-terminal lock-in dV/dI versus dc current and perpendicular field, at 8 mK base (Hall bars, field sweeps at 50 mK) and 40 mK base (loops) (pp. 8, 20). No resistance-versus-temperature data. Tc is quoted as 350 mK (pp. 3–4), 100–200 mK (p. 14) and about 200 mK (p. 15).

**What standard practice requires.** A transition curve with a stated criterion, as in the In-doped SnTe literature the paper compares with [C-003] [C-001].

**Assessment.** Gap for Tc; sound for showing that the devices superconduct (zero differential resistance, field suppression, fluxoid periodicity).

**Claims affected.** A-03, B-07, B-08, C-02, C-04; A-01 is unaffected.

**What would close it.** R(T) for each device with the criterion used.

## Topic 2: Composition by STEM-EDX

**What the paper does.** HAADF-STEM with EDX maps and line profiles on FIB cross-sections; error-function fits to In-L and P-K profiles; states that In is not detected above "a few percent" and explains the In-L/Sn-L overlap (pp. 4, 16–17).

**What standard practice requires.** A stated detection limit below the concentration the argument needs; here about 1.7 % [C-001].

**Assessment.** The reporting of the null is sound and cautious. The technique cannot show or exclude the doping level the explanation needs, and the limit is not derived.

**Claims affected.** C-03 (stands), C-04, C-05, C-07, E-07.

**What would close it.** Atom-probe tomography, SIMS with adequate depth resolution, or EELS with a derived limit near 1 %.

## Topic 3: Origin of superconductivity: controls and elimination

**What the paper does.** Argues by exclusion: contacts, Sn vacancies, an interface mechanism; then assigns the effect to substrate In (pp. 3–4). Two contact stacks, both containing Ti. No growth variation and no In-free substrate.

**What standard practice requires.** A sample in which the proposed cause is removed, or direct detection of it.

**Assessment.** Gap. The contact exclusion is strong on length grounds: with D = vF·l/3 = 1.8e-3 m²/s from the paper's numbers, ħD/(kB L²) is about 0.5 mK at L = 5 µm, far below the measurement temperature (B-01). The remaining elimination does not identify In: the comparison with In-doped SnTe disagrees in Tc by a factor of 2 to 8 [C-001] [C-005] (C-02).

**Claims affected.** B-01 to B-08, C-02, C-04, C-05.

**What would close it.** The same growth and processing on an In-free (111) substrate, measured to the same base temperature.

## Topic 4: Current-driven resonances and their interpretation

**What the paper does.** Reads the sharp dV/dI peaks at zero field as vortex flux flow and the sequential opening of vortex channels; compares integrated peak voltages with multiple Andreev reflection; shows field maps and ac-excitation dependence (pp. 4–5, 19–20).

**What standard practice requires.** A geometry check on whether vortices can cross a strip this narrow [C-018] [C-006] and a test against phase-slip centres, the usual source of current-driven steps in narrow wires [C-007]; inverse proximity effects of leads are a further known source of peaks [C-012].

**Assessment.** The multiple-Andreev-reflection test and the display of raw maps are sound. The vortex reading is not shown for w = 120 nm (about 0.75–2.3 ξ) at zero field. The two coherence lengths implied by the data also differ: 160 nm from Eqs. 2–5 (using Tc = 200 mK) against roughly 50–80 nm from Hc2 ≈ 0.12 T; the paper does not compare them.

**Claims affected.** D-01, D-03, D-04.

**What would close it.** Temperature, length and width dependence of the peak positions against phase-slip-centre and vortex predictions.

## Topic 5: Little-Parks data processing and field zero

**What the paper does.** Peak finder for Ic, Savitzky–Golay background removal (parameters not given), FFT for periods; all seven loops shown with both current directions and raw maps (pp. 22–26). Field zero is argued from the symmetry of the data (p. 6).

**What standard practice requires.** Field zero known to much better than a quarter period, with remanence controlled, for example by zero-field cooling and a reference ring [C-008].

**Assessment.** Periodicity analysis is sound and unusually well documented per device. The phase analysis has a gap: a re-fit of the plotted traces gives mean offsets of +1.3 to +2.5 mT, which is 0.03 period for the 250 nm loops and 0.16 to 0.25 period for the 500 nm loops (E-04). The re-fit uses rendered figures; its reading uncertainty is about ±1 mT, and it cannot separate remanence from a true phase shift.

**Claims affected.** E-04, E-08; E-01 and E-03 stand.

**What would close it.** A stated zero-field uncertainty from a co-measured s-wave reference, the sweep history, and the raw Ic(B) arrays with the filter settings.

## Topic 6: What the π-shift test can distinguish

**What the paper does.** Takes a π shift as the signature of a sign-changing or topological order parameter and reads its absence as dominance of trivial channels (p. 6).

**What standard practice requires.** A statement of the grain structure and order-parameter classes for which the shift is predicted [C-008] [C-009].

**Assessment.** Gap. The grain-boundary mechanism needs an odd number of π junctions round the loop; in single-crystal rings a shift needs further conditions [C-009]. The grain structure at the loop corners is not examined. A null is therefore expected in several cases, topological ones included.

**Claims affected.** E-05, E-06, E-07.

**What would close it.** Crystallographic characterization of complete loops and a prediction for them, or a probe that does not depend on junction statistics (tunnelling, gate or field-angle dependence).

## Topic 7: Reporting, uncertainty, replication and availability

**What the paper does.** Seven loops and two Hall bars appear; counts of 7, 8 and 12 devices are stated. Loop areas carry uncertainties; Tc, carrier density, periods and field zero do not. Carrier density depends on a thickness (60 nm in Supp. C; about 40 nm in Fig. 2) that is not stated for Fig. 6. No data or code availability statement.

**What standard practice requires.** One device table, uncertainties on the quantities used in arguments, and a data statement.

**Assessment.** Replication of the basic observations over several loops is sound. Bookkeeping has gaps.

**Claims affected.** A-02, A-04, E-02.

**What would close it.** A device table (geometry, contacts, Tc, Ic, Hc2, n), corrected counts and units, and deposited raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data behind results available | departs | Topic 7 |
| P-2 | Analysis detail sufficient | departs | Topic 5 (filter settings) |
| P-3 | Uncertainties stated | departs | Topic 7 |
| P-4 | Uncertainties propagated | departs | claims B-04, E-02 |
| P-5 | Field and rf calibrations described | departs | Topic 5; claim B-03 |
| P-6 | Control with effect absent | departs | Topic 3 |
| P-7 | Exclusion rule for data | complies | p. 6 (750 nm loops excluded with a reason); claim E-04 |
| P-8 | Alternatives tested by measurement | departs | Topics 3, 4 |
| P-9 | Processing described, raw data shown | complies | Topic 5 (raw maps shown; filter settings missing) |
| P-10 | Evidence in proportion | departs | claims C-04, C-05, E-06 |
| P-11 | Conclusions within results | departs | claims E-06, E-07 |
| P-12 | Values beyond established limits | departs | claims B-05, D-03 |
| P-13 | Same samples and values throughout | departs | claims A-02, A-03, B-07 |
| P-14 | Numbers reproducible, figures match text | departs | claims B-03, C-01, D-04, E-02 |
| P-15 | Independent devices per result | not enough detail to tell | Topic 7 |
| P-16 | Separate panels show separate data | complies | pp. 24–26 traces differ between devices; claim E-03 |
| P-17 | Phase-slip centres considered | departs | Topic 4 |
| P-18 | Geometry permits vortices | departs | Topic 4; claim D-03 |
| P-19 | Transition shown versus temperature | departs | Topic 1 |
| P-20 | π-shift test can discriminate | departs | Topic 6 |
| P-21 | Field zero within a quarter period | not enough detail to tell | Topic 5 |
| P-22 | EDX limit below needed level | departs | Topic 2 |

## Effect on verdicts

No verdict changed. The methods pass refined the numbers in E-04 and E-08 (re-fit repeated with each panel's own gridlines) and lowered the confidence of D-03 from High to Medium after comparing the two coherence-length estimates.
