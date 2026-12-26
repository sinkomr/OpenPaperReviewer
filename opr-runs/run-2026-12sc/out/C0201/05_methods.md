# Methods deep-dive

## Topic 1: preparation, tip and tip-height tuning

**What the paper does.** MBE monolayer FeSe on Nb-doped SrTiO3 (Sec. 5.1); PtIr tip calibrated on Ag; current at V = 30 mV sets the height (Sec. 5.2); height changes given in Fig. 1(i).

**What standard practice requires.** For a tip-load experiment: reversibility, repetition with other tips and samples, and a test separating force from electric field and matrix-element effects (unverified judgement).

**Assessment.** Sound for reproducibility: approach and retract (fig. S16), second sample and tip (fig. S3), several locations (fig. S20), topography unchanged (fig. S17). Gap: force, strain and field all change together, and none is measured or separated. The strain value of Note I is a linear extrapolation far beyond its data [C-006].

**Claims affected.** A-02, A-03, F-01, F-06.

**What would close it.** Fixed-height bias series, force measurement (combined AFM), or an independent strain knob.

## Topic 2: STS processing and feature tracking

**What the paper does.** Waterfalls with hand-drawn dashed guides and second-derivative maps (Fig. 1(h)-(k); figs. S3, S4).

**What standard practice requires.** Stated smoothing and derivative procedure, fitted peak positions with uncertainties, and an objective criterion for onsets (unverified judgement).

**Assessment.** Gap: the derivative procedure and smoothing are not described; no fitted band positions; kink onsets and slope breaks are judged by eye. Features in −d2(dI/dV)/dV2 near −9.5 and −12 mV persist far below the currents at which they are said to appear.

**Claims affected.** B-02, B-05, B-06, F-04.

**What would close it.** Peak fits of all band features and gaps against current, with the processing parameters and raw spectra.

## Topic 3: normal-state QPI fitting

**What the paper does.** Parabolic fits to q/2 against E within ±30 meV at 11 currents (Fig. 2(e), (f); figs. S8, S9).

**What standard practice requires.** Fit window away from the gap, or a Bogoliubov form; uncertainties; window-sensitivity test (unverified judgement).

**Assessment.** The window test of fig. S9 is good practice and is credited. Gap: the window includes in-gap points, there are no error bars, and the step at I4 does not survive the wider window.

**Claims affected.** C-02, C-03, C-04, C-08.

**What would close it.** Fits restricted to |E| above Δ2 with uncertainties.

## Topic 4: BQPI extraction and gap-function reconstruction

**What the paper does.** Circles for q1 and q2 overlaid on FFT cuts (Fig. 3(d)-(f); fig. S12); conversion θ = arcsin[(q/2)/kF] with a circular Fermi surface (Note III); harmonic fit, Eq. (1).

**What standard practice requires.** A stated peak-finding rule applied to measured intensity at the measured energies, as in the intraband BQPI precedent [C-009], with uncertainties.

**Assessment.** Gap, and the most consequential one. No extraction rule is given. Points are spaced more finely than the FFT bin of a 30 nm field and outnumber the map energies. In two panels the two energy signs of the overlay are exact mirrors although the maps are not, and parts of the lower branch lie over dark regions, although a broad envelope is visible at positive energy. q2 extends to 0.51 Å⁻¹ although 2kF from the paper's fits is about 0.46 Å⁻¹. Note III describes the dispersion as constructed from ARPES inputs and does not say how the plotted points come from data.

**Claims affected.** D-02, D-03, D-05, D-06, D-09, D-10, C-08, E-04.

**What would close it.** Release of dI/dV(r,E) and the extraction script; line cuts with fitted maxima; the kF used.

## Topic 5: temperature and magnetic-field tests

**What the paper does.** 77 K against 0.4 K, and 11 T against 0 T (Fig. 4).

**What standard practice requires.** Intermediate temperatures; in a field, spectra located relative to vortices [C-003].

**Assessment.** The 77 K null is a real control. Gap: one warm point, no vortex positions, no quantification of the map changes.

**Claims affected.** E-02, E-04, E-05, D-07.

**What would close it.** A temperature series at high current and vortex-resolved spectra.

## Topic 6: calculations and simulation

**What the paper does.** Bulk FeSe DFT with renormalization (Sec. 5.3; figs. S13-S15); JDOS from a two-component BdG model with inputs chosen from the experiment (Note IV).

**What standard practice requires.** A model of the measured system with stated parameters (unverified judgement).

**Assessment.** The paper says the DFT is qualitative. Gap: bulk rather than monolayer on SrTiO3, renormalization factor not stated, and fig. S15(c) does not bring dz2 to the electron bands at M. The JDOS takes the extracted gap as input, so it is a consistency check.

**Claims affected.** F-05, D-11.

**What would close it.** Slab calculation with substrate and doping; simulation from independent inputs.

## Topic 7: uncertainty, consistency and availability

**What the paper does.** No error bars on any fitted or extracted quantity; data on request.

**What standard practice requires.** Uncertainties on extracted values and agreement between datasets within them (unverified judgement).

**Assessment.** Gap. Δ2 at 4 nA differs between datasets by several meV (read from Fig. 3(b), figs. S3(c) and S19); the comparison with ARPES is inconsistent with the cited fit [C-001]; 13 currents are stated and 11 shown; the Fig. 4 caption's panel assignment disagrees with the panel labels.

**Claims affected.** D-05, D-09, D-12, E-04.

**What would close it.** Error bars, a table of values, and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement availability | departs (data on request only; supplement available) | Topic 7; D-12 |
| P-2 | Uncertainties carried through | departs | Topics 3, 4, 7 |
| P-3 | Null comparisons and alternatives | complies in part, departs for field and matrix elements | Topic 1; F-06 |
| P-4 | Processing described and robust | departs | Topics 2, 3, 4 |
| P-5 | Evidence matches tier-3 claims | departs | B-02, C-08, F-01, F-02 |
| P-6 | Text, figures, supplement agree | departs | D-05, D-10, B-06, E-04 |
| P-7 | Replication and data scatter | departs for BQPI points; complies for STS replication | Topics 2, 4; B-04 |
| P-8 | BQPI points extracted by rule | departs | Topic 4; D-02 |
| P-9 | Field and temperature quantified | departs | Topic 5 |
| P-10 | Tip perturbation calibrated | complies in part (reversibility, distance); strain not measured | Topic 1; A-02 |
| P-11 | Avoided crossing shown | departs | B-02, C-08 |
| P-12 | Calculation models the system | departs | Topic 6; F-05 |

## Effect on verdicts

No verdict changed.
