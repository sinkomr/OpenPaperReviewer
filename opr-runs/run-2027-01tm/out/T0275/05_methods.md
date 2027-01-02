# Methods deep-dive

## Topic 1: He implantation and lab diffraction

**What the paper does.** 5 keV He at graded doses; c and a from 0002 and 10-12 (Fig. 2, Methods A, B).

**What standard practice requires.** Dose calibration, fringes, both lattice parameters, and the depth profile of the implant.

**Assessment.** Sound for the dose series: monotonic c expansion, fringes, RSMs. Gap: a has no uncertainty; v1 does not mention a cap or a depth profile (the published version adds both, with SRIM showing a depth-dependent He profile in uncapped films) [C-014].

**Claims affected.** B-02, B-03, B-04, C-03, C-04.

**What would close it.** Error bars, SRIM profile and cap information for each film.

## Topic 2: nanobeam diffraction and the quoted gradient

**What the paper does.** 40 nm beam, 100 nm steps, single-Gaussian peak position per pixel; two peaks at boundaries (Methods D, Fig. 3).

**What standard practice requires.** Resolution from the measured probe; no single-peak fit where the signal is bimodal.

**Assessment.** Sound as a map of which regions are strained. Gap: at boundaries the single-peak or weighted value is an area average, so the 750 nm ramp and Fig. 5h are not a resolved gradient; the 10^6 m^-1 figure is from simulation. Fig. 3e plateaus read 2.5 %, the map scale ends at 2.3 % and the text says 2 %.

**Claims affected.** C-05, C-08, E-08.

**What would close it.** Probe deconvolution or TEM strain mapping of an edge.

## Topic 3: magnetometry, subtraction and normalisation

**What the paper does.** MPMS3, holder and substrate background subtracted, normalised by volume (Methods C); Fig. 4.

**What standard practice requires.** Stated volume, raw moments, agreement of M(T) with M(H), Curie-law check for the known ion [C-015], controls for processing contamination [C-016].

**Assessment.** Gap. M(T) at 100 Oe is consistent with Gd3+ paramagnetism in the control; M(H) at 150 K is about ten times larger than M(T) and the Curie value in both films, and the y and z curves are not reconcilable with a mostly paramagnetic film. The published Fig. S6 (ZFC/FCW) is a useful addition but does not address the scale [C-014]. The control did not demonstrably share the lithography.

**Claims affected.** D-02, D-03, D-04, D-07, D-08, D-10, D-11.

**What would close it.** Film area and thickness, raw emu, subtraction curves, processed control, several films.

## Topic 4: magnetic force microscopy

**What the paper does.** Co tip, 300 nm lift, constant height, DC bias, 20 K, 0-7 T (Methods E).

**What standard practice requires.** Artefact checks and, for quantitative statements, tip calibration [C-017].

**Assessment.** Sound: field series with many periods and a clear, repeatable alternating contrast. Gap: one temperature, no reference structure, no calibration, zero-field null not reconciled with SQUID remanence.

**Claims affected.** E-01, E-03, E-04, E-09, E-10.

**What would close it.** Temperature series to above 318 K, patterned non-magnetic reference, calibrated tip or NV magnetometry.

## Topic 5: forward models (elasticity and MFM)

**What the paper does.** 2D elastic model with stress-free faces; MuMax3 image of a prescribed M_z (Methods G, H).

**What standard practice requires.** Boundary conditions matching the sample; inputs independent of the data to be explained, within physical limits.

**Assessment.** Gap. The plotted midplane forces eps_zx = 0 by symmetry; the MFM input is the observed pattern with magnitudes above Gd saturation, and a lift of 1 um against 300 nm.

**Claims affected.** C-07, E-06, E-07.

**What would close it.** Off-plane strain maps with substrate conditions; forward model with independent inputs compared in Hz.

## Topic 6: replication, availability and presentation

**What the paper does.** One patterned and one uniform film in the magnetic comparison; data "available in the main text and in the Supplementary materials".

**What standard practice requires.** Numbers of samples, uncertainties, numerical data, complete supplement.

**Assessment.** Gap. No replicate or uncertainty on headline values; v1 has no supplement and unresolved "??" references; no numerical data or processing code. Presentation errors: Fig. 5h has no unit and cites Fig. 3(b) instead of 3(e); Fig. 3 caption lists the panels in reverse order; Eq. 11 calls mu_0 a permittivity; "RRKY"; "Fig. 4" title says ferro/ferrimagnetism without a test distinguishing them.

**Claims affected.** D-01, D-02, F-07.

**What would close it.** Data deposit, sample list with doses and areas, the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6; B-07 |
| P-2 | Uncertainties | departs | Topic 1, 6; E-04 |
| P-3 | Volume and calibration | not enough detail to tell | D-04; Topic 3 |
| P-4 | Control differing only in cause | departs | D-02, D-08 |
| P-5 | Alternatives measured | departs | D-02, E-09 |
| P-6 | Processing described, robust | departs | C-05; Topic 3 |
| P-7 | Tier-3 evidence in proportion | departs | D-02, F-05 |
| P-8 | Values within limits | departs | D-04, E-07 |
| P-9 | Internal consistency | departs | D-05, D-09; Topic 6 |
| P-10 | Independent samples | departs | D-02, F-07 |
| P-11 | Curie-law consistency | departs | D-04, D-10 |
| P-12 | Contamination and substrate | departs | D-02, D-08 |
| P-13 | MFM artefacts | not enough detail to tell | E-01, E-03 |
| P-14 | Gradient versus resolution | departs | C-05, C-08 |
| P-15 | Registration of maps | departs | E-08 |

## Effect on verdicts

No verdict changed.
