# Phase 5: Methods deep-dive

## Topic 1: Growth and composition

**What the paper does.** Sn-flux growth, HCl removal of flux, (h00) diffraction from a crystal face, EDX on one crystal (Sec. II, Fig. 1).

**What standard practice requires.** Composition with uncertainties, a check for flux inclusions or substitution, and a count of crystals (unverified judgement; no source opened).

**Assessment.** Sound for identifying the phase: (h00) reflections and a single-crystal cell agree. Gap: Sn is neither quantified nor discussed, and Fig. 1(c) has unlabelled intensity near 3.44 keV that exceeds the drawn model. Sn Lα lies near that energy (recalled; not checked in this run), so this is a lead and not a finding of contamination. Sn on Sb sites is also hard to see with X-rays because the atomic numbers are 50 and 51.

**Claims affected.** A-09, A-10.

**What would close it.** EPMA/WDS with Sn included, on the crystals used for transport.

## Topic 2: Single-crystal structure determination

**What the paper does.** Mo Kα data, SHELXS and SHELXL, Tables I and II.

**What standard practice requires.** A deposited CIF and a stated displacement model (unverified judgement).

**Assessment.** Sound: the space group and coordinates give a sensible structure, and volume, density and La environments recompute. Gap: 25 parameters imply an isotropic refinement; z = 0.0001 on a 4c site, an uncertainty of (0), and a θ range labelled 2θ.

**Claims affected.** A-02, A-03, A-08.

**What would close it.** The CIF and checkCIF report.

## Topic 3: Resistivity and its fits

**What the paper does.** Two zero-field ρ(T) curves, field sweeps in temperature, Bloch-Grüneisen and power-law fits (Fig. 2).

**What standard practice requires.** Consistent values between runs, parameters in the units of the data, a stated fit range.

**Assessment.** Sound: metallic behaviour is clear and the fit curves follow the data above 40 K. Gaps: the two zero-field curves differ by 8 to 12%; RRR is 3.3, not 5; the fits were made to resistance in ohms and the prefactor printed in µΩ cm; the exponent depends on the window; in Fig. 2(b) the 5 T curve falls below zero field.

**Claims affected.** B-01 to B-08.

**What would close it.** One named crystal per panel, its geometric factor, and refits in resistivity units.

## Topic 4: Magnetoresistance, Kohler scaling and angular dependence

**What the paper does.** Field sweeps for H along a, b, c; Kohler plots; rotations at 9 T (Figs. 3, 4).

**What standard practice requires.** Symmetrisation in field, a crossover shown by derivative analysis [C-005], Kohler departures larger than the scatter.

**Assessment.** Sound: the anisotropy is large compared with the noise, and the angular amplitudes agree quantitatively with the field sweeps (5.7% and 4.6%), an independent check that the data pass. Gaps: no symmetrisation is described; Figs. 2(b) and 3(b) disagree at 100 K; Kohler axes are mislabelled; the schematic and text mis-assign the rotation planes.

**Claims affected.** C-01 to C-17.

**What would close it.** Description of symmetrisation, dMR/dH plots, and repeat of the 75–100 K isotherms.

## Topic 5: Hall analysis and the two-band model

**What the paper does.** Fits ρxy(H) with Eq. (4) and plots four parameters against temperature (Fig. 5).

**What standard practice requires.** Constraint by ρxx, preferably a simultaneous fit [C-009], with uncertainties, and parameters that regenerate the data.

**Assessment.** Gap, and the most serious one. ρxy fixes at most three combinations of four parameters, and in the weak-field regime here essentially two. The Fig. 5(c) values regenerate the plotted curve at 3 K only; they miss the 10–300 K curves, ρ(T) at 15–300 K (by up to a factor 2.4) and the MR's size and exponent. The Hall field direction and current direction ("in the ab plane") are not specified precisely, although the MR is strongly anisotropic.

**Claims affected.** D-04 to D-09, E-03.

**What would close it.** Simultaneous ρxx and ρxy fits from one crystal and contact set, with the parameter files.

## Topic 6: Data availability

**What the paper does.** No data or code statement; magnetization is listed as measured but not shown.

**What standard practice requires.** Data and analysis available or described well enough to repeat (checklist card C-AVAILABILITY).

**Assessment.** Gap. The figures are vector graphics, which allowed this review to recover the plotted points; raw voltages, geometry and fit settings remain unavailable.

**Claims affected.** E-05, D-05.

**What would close it.** Deposit raw data, CIF and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter against measurement noise | complies | Topic 4 |
| P-2 | Data available and reported | departs | Topic 6 |
| P-3 | Analysis repeatable | departs | Topics 5, 6 |
| P-4 | Separate measurements agree | departs | B-08; Topic 3 |
| P-5 | Crystals counted and assigned | departs | B-01 |
| P-6 | Processing steps described | departs | Topic 4, 5 |
| P-7 | Numbers and units recompute | departs | C-02, B-02, B-06 |
| P-8 | Uncertainties stated | departs | B-07, D-05 |
| P-9 | Fits robust to range | departs | B-04, B-05 |
| P-10 | Crossover properly shown | departs | C-04 |
| P-11 | Alternatives tested | departs | C-09, E-02 |
| P-12 | Kohler departure above scatter | departs | C-08 |
| P-13 | Geometry and labels consistent | departs | C-12, C-16 |
| P-14 | Citations report what cited for | departs | C-07, D-10 |
| P-15 | Two-band fit constrained | not enough detail to tell | Topic 5 |
| P-16 | Parameters regenerate data | departs | D-04, D-07 |
| P-17 | Structural numbers follow | departs | A-06 |
| P-18 | One lattice cell throughout | departs | A-03 |
| P-19 | Displacement model and CIF | departs | A-08 |
| P-20 | Flux incorporation checked | departs | Topic 1 |
| P-21 | Evidence for topology proportionate | departs | E-02 |
| P-22 | Dimensions and geometric factor | departs | Topic 3 |
| P-23 | Values beyond established limits | complies | no such value found |

## Effect on verdicts

No verdict changed.
