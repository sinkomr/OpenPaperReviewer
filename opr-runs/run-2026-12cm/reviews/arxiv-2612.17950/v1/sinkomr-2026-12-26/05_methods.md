# Phase 5: Methods deep-dive

## Topic 1: Device set and controls

**What the paper does.** Two slot devices and one bow-tie device, same material type, lens and housing (p. 2).
**What standard practice requires.** A comparison that holds the rectifier fixed, with replicates (C-CONTROLS, C-STATISTICS).
**Assessment.** Sound: identical optical chain and housing. Gap: rectifier geometry, resistance, gate voltage and oxide state differ; one bow-tie device; no repeat sweep. The two slot devices differ by 3–6× from each other.
**Claims affected.** A-04, D-01, D-02, D-03.
**What would close it.** Nominally identical rectifiers, several per antenna, at matched resistance.

## Topic 2: Photovoltage spectroscopy

**What the paper does.** BWO sweep, chopper and lock-in, Golay reference, ratio of photovoltages (p. 3).
**What standard practice requires.** Responsivity referenced to a stated power and area definition [C-008].
**Assessment.** Sound: taking ratios at equal illumination removes the source spectrum from the comparison, and the plotted ratios agree with the plotted traces. Gap: no responsivity or power spectrum shown, no noise floor, no uncertainty, spot size and alignment unstated; a common 5 GHz ripple is not traced to its cause.
**Claims affected.** B-04, B-07, B-08, B-09.
**What would close it.** Publish P(f), RV(f) and repeat sweeps.

## Topic 3: Electromagnetic model and its comparison with data

**What the paper does.** Z_A and D from a current-source simulation on an infinite substrate; F = q·D (p. 3–4).
**What standard practice requires.** Lens-coupled antennas modelled with the lens in the analysis [C-009], and model and data compared at equal frequency.
**Assessment.** Sound: reciprocity-based factorization into mismatch and directivity is correct in form. Gap: D is taken in one direction only; lens, finite substrate, doped Si, readout line and contact capacitance are not shown to be included or harmless; model and data disagree at equal frequency by up to about 40×; the text misreads the reactance zero.
**Claims affected.** C-03, C-07, C-09, D-02.
**What would close it.** A full structure simulation integrating the pattern over the lens illumination.

## Topic 4: Mechanism

**What the paper does.** States PTE with geometric asymmetry (p. 1–2).
**What standard practice requires.** A discriminating gate or power dependence [C-007].
**Assessment.** Gap: untested. It matters for comparing devices whose rectifiers differ.
**Claims affected.** D-04.
**What would close it.** Vph against Vg and power for each device.

## Topic 5: Consistency and availability

**What the paper does.** Data "in the article and its Supplementary Information or ... upon reasonable request".
**What standard practice requires.** Deposited data and a described simulation (C-AVAILABILITY).
**Assessment.** Gap: supplement absent from the arXiv listing; simulation setup not described. Scan-map amplitudes and one sign differ from the spectra without explanation; the resonance is given as 160, 170 and 175 GHz.
**Claims affected.** B-04, B-09, C-03.
**What would close it.** Supplement, simulation files, map conditions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Simulation and analysis detail | departs | Topics 3, 5 |
| P-3 | Uncertainties on values | departs | B-03; Topic 2 |
| P-4 | Calibration of power and frequency | not enough detail to tell | B-08, B-09 |
| P-5 | Control isolating the antenna | departs | A-04; Topic 1 |
| P-6 | Alternatives tested | departs | A-01, D-02, D-04 |
| P-7 | Independent lines of support | departs | D-02, D-03 |
| P-8 | Conclusions against results | departs | C-09, D-02 |
| P-9 | Consistent samples and values | departs | B-04, C-03, A-03 |
| P-10 | Numbers recomputable | departs | C-05 (C-04 complies) |
| P-11 | Figures match text | departs | C-03, C-09 |
| P-12 | Devices and reproducibility | departs | B-07; Topic 1 |
| P-13 | Gate-voltage choice disclosed | not enough detail to tell | B-03 |
| P-14 | Responsivity definition | not enough detail to tell | B-09 |
| P-15 | Lens in antenna model | departs | C-07, C-09 |
| P-16 | Mechanism discriminated | departs | D-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed A-04 and E-03 (see the verification log).
