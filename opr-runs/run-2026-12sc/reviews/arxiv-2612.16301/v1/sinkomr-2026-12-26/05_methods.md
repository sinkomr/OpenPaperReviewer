# Phase 5: Methods deep-dive

## Topic 1: Samples and replication

**What the paper does.** One growth recipe on three orientations, Hall bars for transport (pp. 13–14). No number of samples, devices, lamellae or PFM locations is given.

**What standard practice requires.** A stated number of independent samples and locations (card C-STATISTICS).

**Assessment.** Sound: same growth conditions for all three, which makes (100) a useful internal comparison. Gap: nothing shows that any result was repeated; the group's earlier (111) work showed further samples [C-001].

**Claims affected.** C-03, G-02, G-03, G-04.

**What would close it.** A sample table with results per sample.

## Topic 2: SHG polarimetry

**What the paper does.** Normal-incidence reflection at 1064 nm; fit to an m tensor (SI pp. 3–4).

**What standard practice requires.** Bare-substrate reference, defined analyzer geometry, fitted coefficients, symmetry consistent with the sample face [C-012, not opened].

**Assessment.** Sound: power-law check, temperature series, orientation comparison. Gaps: no substrate control for (100), (110); Methods give two output channels fixed to a reference axis while the SI and fit use an analyzer co-rotating with the input, and Fig. 1 says "along the x and y axes"; no coefficients; no objective or numerical aperture; a polar axis along the (110) normal cannot give the observed signal (B-05); an ideal (100) interface gives none (B-08); SHG ratios differ between Fig. 1e and 1f (B-06).

**Claims affected.** B-03, B-04, B-05, B-08.

**What would close it.** State the analyzer geometry, tabulate coefficients, measure bare substrates.

## Topic 3: PFM and tip writing

**What the paper does.** DART SS-PFM in dry N2 with a 0.025 Hz triangle; written squares (pp. 6–7, 13).

**What standard practice requires.** Off-field loops, retention, electrostatic or reference-film controls, stated drive amplitude and amplitude calibration [C-010].

**Assessment.** Sound: dry N2, a (100) null under larger bias. Gaps: none of those controls; amplitudes in Å are not calibrated displacements as far as described; (110) writing at −10 V against a loop switching near −30 V (C-05); (100) amplitude ≈0.3 Å in the loop but 2–4 Å on the map colour bar.

**Claims affected.** C-02, C-04, C-05, G-01, G-02.

**What would close it.** Retention, EFM/KPFM, LaAlO3 on a non-polar substrate run under the same protocol, V_ac and calibration.

## Topic 4: Resistance under tip poling

**What the paper does.** Four-terminal R with 10 nA (high) and 100 nA (low) while or after writing (pp. 8, 13).

**What standard practice requires.** Stated delay between writing and reading, retention, and a source that does not itself bias the device.

**Assessment.** Sound: (100) control, four-terminal geometry. Gaps: at the largest (111) value, 2×10^10 Ω, 10 nA implies 200 V between the voltage contacts (about 60 V on the plateau), and neither the measured voltage nor any effect of it on the state is discussed; "during" (Methods) and "after each writing step" (Fig. 3 caption) differ, so it is unclear whether the tip was biased while reading; the (111) R(T) curves match earlier published ones (F-03); the delay before R(T) is not stated and the high state differs by 10^2–10^3 from the loop (F-02). The size of the written area relative to the 20 × 100 µm channel is not given.

**Claims affected.** F-02, F-03, F-04, G-01.

**What would close it.** Delay and retention data; compliance and measured voltage at each point; an image of the written area.

## Topic 5: iDPC-STEM and spectroscopy

**What the paper does.** Cross-sections, iDPC, EDS, EELS (pp. 8–9, 13; SI p. 2).

**What standard practice requires.** Column-position statistics, noise floor, tilt and dose checks, correct zone axes.

**Assessment.** Sound: the beam-damage limitation is stated; the SI says plainly that no interdiffusion comparison across orientations is made. Gaps: no displacement procedure; no (110) or (100) profile; Fig. 4b axes are not orthogonal; oxygen statement for (110)/(111) has no data (D-03); tdp for (100) is not reconciled with the text (D-01).

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** Profiles with uncertainties for all three orientations.

## Topic 6: DFT

**What the paper does.** Twelve slabs with imposed vacancy gradients, relaxed (pp. 10–11).

**What standard practice requires.** Code, functional, cutoff, k-mesh, charge treatment, energies, controls.

**Assessment.** Gap: none of these is given; no vacancy-free control.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Full settings, input structures, controls.

## Topic 7: Uncertainty, data reuse and availability

**What the paper does.** Error bars only in Fig. 4d; data on request; no code.

**What standard practice requires.** Uncertainties on headline quantities; sources of reused data; deposited data.

**Assessment.** Gap: the δ(N) "Expt." series and the (111) R(T) curves match published data without saying so (D-05, F-03).

**Claims affected.** D-05, F-02, F-03, G-03.

**What would close it.** Attribution, uncertainties, a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topics 3, 7 |
| P-3 | Controls where effect absent | departs | (100) internal null only; Topics 2, 3 |
| P-4 | Alternatives tested by measurement | departs | C-04, G-04 |
| P-5 | Processing described | departs | Topics 2, 5 |
| P-6 | Evidence proportional to claims | departs | G-02, G-03, F-04 |
| P-7 | Conclusions match results | departs | E-01, E-02, G-03, G-08 |
| P-8 | Values agree and recompute | departs | D-01, D-03, F-02 |
| P-9 | Separate data, reuse declared | departs | D-05, F-03 |
| P-10 | Sample numbers stated | departs | Topic 1 |
| P-11 | SHG symmetry and source separation | departs | B-05, B-08, Topic 2 |
| P-12 | PFM artefact controls | departs | Topic 3 |
| P-13 | STEM precision and geometry | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
