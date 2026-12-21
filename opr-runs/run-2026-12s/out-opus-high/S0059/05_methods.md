# Phase 5: Methods deep-dive

## Topic 1: Angular-dependent transverse MR as used

**What the paper does.** Hall bars (6 µm bar, 2 µm arms) along a CoO hard axis; in-plane rotation at 11 T and 200 K; DC current reversal at 105 µA with 100-fold averaging; error bars = standard deviation (SI-1, pp. 16–17). Rxy traces for eight thicknesses (Fig. S1).

**What standard practice requires.** Current reversal to remove thermoelectric signals (done); field above the spin-flop to set the Néel vector (done, following [21] [C-008]); field-dependence of each component and the other rotation planes to separate SMR-type from ordinary MR [C-002].

**Assessment.** Sound for the raw data: the traces are clean, the hysteretic jumps sit at the expected hard-axis angles, and the polarity method is standard. Gap: only one field (11 T), one temperature (200 K) and one rotation plane, so the field-dependent (non-magnetic) and the Néel-vector-related parts cannot be separated other than by the hysteresis, and nothing is measured at ambient temperature (E-01).

**Claims affected.** B-05, D-05, E-01.

**What would close it.** Angular scans at several fields (below and above the spin-flop), in xz/yz planes, and at T above the CoO ordering temperature.

## Topic 2: Samples and structural characterisation

**What the paper does.** Reactive sputtering of CoO at 573 °C, Cu/Pt at room temperature in situ; XRR for 4 and 25 nm; HAADF/FFT/GPA and EELS on one sample of unstated tCu (pp. 4–5, 16, 19–20).

**What standard practice requires.** Structure (at least XRR thickness/roughness or sheet resistance) for every sample in a thickness series; identification of the imaged sample.

**Assessment.** Sound where shown: epitaxy and misfit-dislocation spacing are convincing (A-03–A-05). Gap: six of eight transport samples have no structural data, including the 1–3 nm Cu layers where continuity is doubtful (the Cu(3) calibration bilayer has 5× the model resistivity); the Cu/Pt interface is intermixed over ≈ 2 nm (Fig. S2(b)), which bears on "continuous Pt" and on the Cu/Pt interface as a possible source.

**Claims affected.** A-02, A-06, C-03, D-07.

**What would close it.** XRR fits and sheet resistance for all samples; state tCu of the TEM lamella.

## Topic 3: Controls and nulls

**What the paper does.** CoO/Pt (tCu = 0) as the spin reference; comparison with the CoO/Cu* bilayer of [21]. No sample without CoO, no measurement above the CoO ordering temperature, no non-oxide spacer at the CoO/Cu interface.

**What standard practice requires.** A metal-only control on the bare substrate to remove ordinary MR (MgO//Pt in [C-002], which found ≈ 27 % of the xy signal non-AFM); a non-orbital magnet control (α-Fe2O3/Cu* in [C-008]); an insertion or termination test to locate an interface source.

**Assessment.** Gap, and the central one. The sinusoid — the component carrying the abstract's "sign inversion" and the largest Fig. 3 amplitudes — has no control, and the authors' own earlier work calls it a Cu-layer artefact [C-008]. The interface attribution has no discriminating measurement (D-07). The hysteretic component is better anchored: its spin-flop-linked angular positions tie it to CoO, and its 6 nm size equals the CoO/Cu* OMR.

**Claims affected.** D-01, D-05, D-07, D-08, D-11, D-12.

**What would close it.** MgO//Cu(t)/Pt(2) series; the same series above TN of 5 nm CoO; CoO/X(0.5–1 nm)/Cu/Pt with a non-oxide, non-magnetic X.

## Topic 4: Data processing — amplitude extraction and normalisation

**What the paper does.** Fig. 3 plots ΔRxy/R̄xx for a "sin2" component and a "hysteresis signal" (p. 8). Neither the separation procedure nor R̄xx is given.

**What standard practice requires.** The fitting function and separation step (as in [21] S5 [C-008]), R̄xx per sample, and fit uncertainties.

**Assessment.** Gap. For 1–4 nm and 25 nm, the Fig. 3 values reproduce from the raw traces with R̄xx close to the parallel-resistor estimate; at 6 nm they imply an R̄xx about 2.5–3× lower than the paper's own resistances give (B-08; the earlier ratio argument assumed a half-swing sinusoid amplitude and was corrected in Phase 7). The 5 nm point is omitted. The separation of a small sinusoid from a ±30–45 mΩ hysteresis at 1–2 nm is sensitive to the procedure (P-9).

**Claims affected.** B-06, B-08, B-10, C-04, C-05, D-02, D-03.

**What would close it.** Tabulate R̄xx and fitted amplitudes for all eight samples; describe the fit; include 5 nm.

## Topic 5: Current-split model

**What the paper does.** Simplified FS resistivities with bulk room-temperature inputs; parallel-resistor split; comparison with uncapped bilayer resistivities (SI-3).

**What standard practice requires.** Use measured sheet resistances where available (the trilayer R̄xx was measured for Fig. 3), the full FS (or Mayadas–Shatzkes) form, and temperature-consistent inputs [C-003, C-004, not opened].

**Assessment.** Arithmetic sound and reproducible (C-01). The full p = 0 FS form changes the fractions by ≤ 1.5 pp; 200 K inputs change little (ρ0ℓ is temperature-independent). Gap: the model is not tested against the samples, and, more importantly, the current fractions do not explain the thickness dependence they are invoked for (C-04).

**Claims affected.** C-01–C-06, D-01.

**What would close it.** Compare predicted and measured R̄xx; fit Fig. 3 with an explicit model.

## Topic 6: Interface chemistry

**What the paper does.** STEM-EELS elemental maps and profiles (Fig. S2), conclusion "no significant oxidation" within resolution (SI-4).

**What standard practice requires.** Stated spatial/energy resolution; fine-structure analysis (O-K, Cu-L2,3) or XPS to identify bonding states; this is how [C-011] identified the oxygen gradient at Cu/CoO.

**Assessment.** Sound for the qualified negative claim (A-07). Gap for the mechanism: no measurement addresses Cu–O bonding at the interface (D-09), and the transition width (≈ 1–1.5 nm) is comparable to what a monolayer-scale effect would require resolving.

**Claims affected.** A-07, D-08, D-09.

**What would close it.** Atomic-resolution EELS fine structure or depth-resolved XPS of the CoO/Cu interface.

## Topic 7: Replication and statistics

**What the paper does.** One sample (and apparently one device) per thickness; error bars from 100 repeat readings.

**What standard practice requires.** Repeat devices/growths per thickness to show sample-to-sample scatter, especially where the conclusion rests on two points (6, 25 nm).

**Assessment.** Gap. Error bars reflect instrument noise, not sample variation; the abrupt 4→6 nm jump and the 6/25 nm comparison rest on single samples. "Reproducible" (E-01) is not tested.

**Claims affected.** C-05, E-01, B-06.

**What would close it.** Two or more samples at 4, 6 and 25 nm, and a thickness between 6 and 25 nm.

## Topic 8: Availability

**What the paper does.** No data- or code-availability statement; SI in the same PDF.

**What standard practice requires.** Data for the main results in a repository or a stated reason [C-AVAILABILITY].

**Assessment.** Gap: Fig. 3's inputs (R̄xx, fits) are neither shown nor available.

**Claims affected.** B-08.

**What would close it.** Deposit the raw Rxy/Rxx traces and the fitting script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | B-08; Topic 4 |
| P-3 | Uncertainties on amplitudes and fractions | departs | C-01; Topic 4 |
| P-4 | FS input uncertainties propagated | departs | C-01; Topic 5 |
| P-5 | Control where effect absent | departs | D-01, D-05; Topic 3 |
| P-6 | Alternatives tested by measurement | departs | D-07; Topic 3 |
| P-7 | Normalisation and extraction stated | departs | B-08; Topic 4 |
| P-8 | Raw traces shown | complies | Fig. S1; B-05 |
| P-9 | Robust to separation choice | not enough detail to tell | B-06; Topic 4 |
| P-10 | Evidence proportionate to "solely" | departs | D-07, D-08 |
| P-11 | Independent lines for mechanism | departs | D-09; Topic 6 |
| P-12 | Abstract matched to results | departs | B-09, E-01–E-03 |
| P-13 | Samples consistent throughout | departs | B-06 (5 nm missing), A-06 |
| P-14 | Derived numbers recompute | departs | C-01 (complies), B-08 (departs) |
| P-15 | Figures show what text says | departs | A-06, Q-17, Q-18 (labels, imaged sample unstated) |
| P-16 | Separate panels are separate data | complies | B-05 (Fig. 2 traces reused in S1 for same samples) |
| P-17 | Replication per thickness | departs | Topic 7 |
| P-18 | Choice of shown data disclosed | departs | B-06 (5 nm omitted) |
| P-19 | Scatter fits sample variation | not enough detail to tell | Topic 7 |
| P-20 | Thickness model applied | departs | C-04; Topic 5 |
| P-21 | Ordinary/metal MR separated | departs | D-05; Topic 3 |
| P-22 | Full FS or measured resistance | departs | C-01–C-03; Topic 5 |
| P-23 | Pt and bulk-Cu orbital currents considered | departs | B-02, D-07 |
| P-24 | Direct evidence of Cu–O bonding | departs | D-09; Topic 6 |

## Effect on verdicts

No verdict changed.
