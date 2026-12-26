# Phase 5: Methods deep-dive

## Topic 1: Growth and structural characterization

**What the paper does.** MBE growth of GaAs buffer (200 nm), Fe (5 nm, 150 °C), MCA (3 nm, 280 °C) and Pt (3 nm); RHEED as an in-situ check (p. 3, Fig. S1). No ex-situ structural data.

**What standard practice requires.** For a claim about the anisotropy and coupling of two adjacent layers, thickness calibration, composition of the Heusler layer and a structural check of the interface are normal; the paper does not rely on them for any headline claim.

**Assessment.** Sound for what is claimed (A-01). A gap for the composition of "Mn2CoAl" (cited work [42] uses Mn1+xCo2−xAl), the interface and the Pt layer.

**Claims affected.** A-01, A-02.

**What would close it.** X-ray diffraction and reflectivity of the stack, and a composition value.

## Topic 2: Magnetometry and anisotropy analysis

**What the paper does.** SQUID loops of the whole stack in two directions (Fig. 1b), Hall loops with the field out of plane for four bar orientations (Fig. 1c), the PHE versus in-plane field angle with a fit of HK(φH) (Fig. 1d, S3).

**What standard practice requires.** Anisotropy fields from torque-balance fits of PHE or AMR are standard; layer-resolved properties of a bilayer need layer-resolved samples or an element-selective technique.

**Assessment.** Sound for the Fe in-plane anisotropy fit (A-03), with the caveat that the uncertainties are a constant 4% of the value with no stated basis and the energy form in SI Eq. (4) is non-standard. A gap for the MCA layer: Fig. 1(b) is dominated by Fe and the MCA anisotropy field and Ms are not measured (A-02, D-01). The ordering of easy axes (A-04) is not supported by the fit parameters.

**Claims affected.** A-02, A-03, A-04, D-01.

**What would close it.** An MCA/Pt reference film, or a minor-loop analysis, and the fit covariance.

## Topic 3: Pulsed switching and Hall readout

**What the paper does.** Pulses of 50 μs and up to ±40 mA, read after a 5 s delay; loops (Fig. 2b,c,e), pulse trains of 4 to 6 cycles per condition (Fig. 2f, S7).

**What standard practice requires.** Switching is shown by loops and by pulse trains, with the fraction of the perpendicular magnetization switched, and the Hall readout is separated into AHE, planar Hall and thermoelectric terms [C-007, C-008].

**Assessment.** Sound in design (the pulse trains test the polarity asymmetry directly and the delay before readout limits thermal artefacts). A gap: the signal is 16 mΩ, about 1.2% of the saturated AHE and about a third of the low-field step, of the same order as the Fe planar Hall signal (±28 mΩ), and the switched fraction is not stated. Transitions are gradual over 10 to 20 mA, which is not what a macrospin gives.

**Claims affected.** B-01, B-02, B-08, B-09.

**What would close it.** The switched fraction from the AHE loop; a field sweep after pulses; Rxy with the Fe preset along ⟨100⟩ parallel to the current.

## Topic 4: Current density and device geometry

**What the paper does.** Converts 30 and 40 mA to 3.09 and 4.13×10^6 A/cm² (p. 7). No width, thickness or layer assumption is given.

**What standard practice requires.** A stated cross-section and a statement of which layers carry the current, with a correction for shunting if the comparison is across stacks [C-010 for the standard definition of switching current density; record only: unverified judgement].

**Assessment.** Gap. The implied cross-section is 0.97 μm² (B-03). The comparison with [42] (F-01) and the model scale (D-02) both rest on it.

**Claims affected.** B-03, F-01, D-02.

**What would close it.** The device dimensions and the definition used.

## Topic 5: Alternatives and controls

**What the paper does.** Heating is dealt with by the S5 argument; DMI is excluded in one sentence; a field-compensation test (S6) and fields along four in-plane directions (S4) are the tests of the field picture. No control sample is shown (no sample without Fe, without Pt, or with a spacer).

**What standard practice requires.** A control in which the effect should vanish (for example a spacer between Fe and MCA, or a stack without the in-plane layer) and measurements that separate candidate mechanisms [P-6, P-8].

**Assessment.** Mixed. S6 is a direct intervention (an applied y-field of about 12 Oe removes the offset), which is sound and the strongest evidence for C-01. S5 is sound for polarity asymmetry. S4 gives an argument (C-07) that the data do not support. The DMI alternative and the origin of the coupling are not tested (C-04, C-08).

**Claims affected.** C-01, C-04, C-05, C-07, C-08, F-05.

**What would close it.** A spacer or Fe-free control; a measurement of the coupling and of the DMI field.

## Topic 6: Macrospin simulation

**What the paper does.** LLG with α = 0.015 and Hk = 4 kOe, fields (±500, ±500, 0) Oe in place of the Fe layer, λ = HFL/HDL of 0 to 0.9; zero temperature (p. 3, 8, Figs. 3, 4).

**What standard practice requires.** Inputs from measurement, a stated current scale (Ms, spin Hall angle, thickness), and the model's scaling checked against the standard macrospin threshold result for a field along the current [C-006, abstract; a transverse field is not treated there].

**Assessment.** Gap. The sign structure is right (D-02), but the field is 50 times and the current density 35 to 85 times the measured values, λ is not measured and the modelled asymmetry depends on it strongly (Fig. 4f).

**Claims affected.** C-01, D-01, D-02, D-03, D-04, F-05.

**What would close it.** A simulation at the measured Hy with measured Hk, Ms and λ, or a domain-wall model.

## Topic 7: Logic demonstration

**What the paper does.** Two encodings with summed inputs (Fig. 5, 6), a ±40 mA reset before every evaluation, two passes per gate, readout by Rxy (levels ±5 to ±10 mΩ).

**What standard practice requires.** Truth tables from repeated runs with error counts, physically separate inputs, and a statement of what the output can drive [C-001 for how a comparable single-device scheme is reported].

**Assessment.** Sound in logic: the truth tables follow from the four switching types (E-05). A gap: only two passes per gate; one summed input; NOT only derived; no cascading or timing; and the labels of Types II and III are exchanged in Fig. 6 relative to Fig. 5 (E-04).

**Claims affected.** E-01 to E-06, F-06, F-07.

**What would close it.** Repeated runs with error counts, a measured NOT, correct labels, and a gate-to-gate demonstration.

## Topic 8: Statistics and replication

**What the paper does.** One stack, one Hall bar, 4 to 6 cycles per pulse condition, one loop per preset (Fig. 2e). No uncertainty is given for thresholds, Hy or the logic margins.

**What standard practice requires.** Repeats across loops and devices with scatter given.

**Assessment.** Gap. The conclusions about reliability and generality (B-07, F-05, F-07) go beyond one device. The data shown have the internal repeat that the pulse trains give.

**Claims affected.** B-07, C-06, F-05, F-07.

**What would close it.** A second device and a statistical summary of thresholds.

## Topic 9: Availability

**What the paper does.** No data or code statement; the SI is included in the PDF.

**What standard practice requires.** A data statement and the deposit of the data for the main figures [P-1].

**Assessment.** Gap (no statement). The SI is complete for the main text's references to it.

**Claims affected.** none directly.

**What would close it.** A repository with the Rxy loops and pulse trains, and the simulation script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topics 4, 6; B-03, D-01 |
| P-3 | Uncertainties stated | departs | A-03, C-06, B-03; Topic 8 |
| P-4 | Uncertainty carried through | departs | B-03, F-01; Topic 4 |
| P-5 | Calibration described | not enough detail to tell | B-08; Topic 3 |
| P-6 | Control where effect absent | departs | B-09; Topic 5 |
| P-7 | Protection against expectation | not enough detail to tell | B-04; Topic 8 |
| P-8 | Alternatives tested | departs | C-04, C-05, C-08; Topic 5 |
| P-9 | Processing steps described | departs | A-03, B-03; Topic 2 |
| P-10 | Raw next to processed | complies | B-01, C-06 |
| P-11 | Robustness to processing | not enough detail to tell | C-06; Topic 3 |
| P-12 | Evidence matched to tier | departs | A-02, B-01, C-01 |
| P-13 | Independent lines | complies | C-01, C-03 (symmetry, S6, four-state table) |
| P-14 | Conclusions matched | departs | B-07, E-06, F-02, F-04, F-05, F-07 |
| P-15 | Values beyond limits | complies | F-01 (no value exceeds an established limit; the comparison is covered in F-01) |
| P-16 | Same values everywhere | departs | A-04, B-03, E-02, E-04; Q-14 |
| P-17 | Numbers recomputable | not enough detail to tell | B-03, F-01 |
| P-18 | Figures show what the text says | departs | A-03, C-06, C-07, E-04 |
| P-19 | Separate panels, separate data | complies | B-01, B-04 (Figs. 2b,c, 5, 6, S7 show different traces) |
| P-20 | Sample size stated | departs | B-02, B-07; Topic 8 |
| P-21 | Effect sizes with uncertainty | departs | B-07, C-06 |
| P-22 | Analysis choices disclosed | departs | B-03 (threshold criterion) |
| P-23 | Scatter fits the measurement | not enough detail to tell | A-03; Topic 2 |
| P-24 | AHE, PHE, thermoelectric separated | departs | B-08; Topic 3 |
| P-25 | Current density defined | departs | B-03, F-01; Topic 4 |
| P-26 | Model scale matches measurement | departs | C-01, D-01, D-02; Topic 6 |
| P-27 | λ measured | departs | D-02, D-03; Topic 6 |
| P-28 | Logic inputs and margins | departs | E-01, E-02, E-03; Topic 7 |
| P-29 | Logic figures of merit | departs | F-07; Topic 7 |

## Effect on verdicts

No verdict changed.
