# Group B: Long-range magnetic order under pressure (powder neutron diffraction)

### B-01: pressure uncertainty below 0.3 GPa

**Claim (verbatim).** "The pressure uncertainty for each data point is smaller than 0.3 GPa" (Results p. 2; SI Note 2: 2 ± 0.3, 5.5 ± 0.3, 7.7 ± 0.2, 9.9 ± 0.2 GPa)

**Internal evidence.** Pressure comes from the refined lattice parameter of a co-loaded Pb marker and the equation of state of ref 40; Pb data are not shown. The neutron cell parameters can be compared with the single-crystal XRD values (Table S1, helium medium, ruby and gold gauges, 15 K) at nominal equal pressure (my arithmetic; neutron values with their quoted errors, XRD at the same nominal pressure, linear interpolation only where no XRD point exists):

| Nominal P (GPa) | a (neutron / XRD) | b (neutron / XRD) | c (neutron / XRD) | c difference |
|---|---|---|---|---|
| 5.5 | 8.564(43) / 8.4867(12) | 10.537(28) / 10.399(3) | 5.190(28) / 5.1102(7) | +1.6% (2.9 sigma) |
| 7.7 | 8.4609(2) / about 8.453 | 10.2587(4) / about 10.286 | 5.1595(1) / about 5.074 | +1.7% |
| 9.9 (XRD at 10) | 8.3903(2) / 8.4178(15) | 10.0105(3) / 10.168(19) | 5.1176(1) / 5.0366(11) | +1.6% |

The b difference at 5.5 GPa is +1.3% (4.9 sigma) and at 9.9 GPa -1.6%. A shift of 0.1 GPa cannot account for a 1.6% change in c (c shrinks by only about 0.3% per GPa between 5.5 and 10 GPa in Table S1). The volumes imply different pressures: the neutron "5.5 GPa" cell volume (468.3 Å^3) corresponds to about 3.9 GPa and the "7.7 GPa" volume (447.8 Å^3) to about 6.2 GPa on the XRD volume curve (linear interpolation, so these are rough; the true XRD curve is convex, which would raise the implied pressures somewhat but not remove a 1-2 GPa offset at 5.5-7.7 GPa). At 9.9 GPa the volumes agree (429.8 against 431 Å^3).

**Literature.** The Pb equation of state of ref 40 covers up to 8.9 GPa and 80-298 K [C-013, abstract], while the paper's points are at 10 K and the highest is 9.9 GPa. Ruby has a 2020 scale [C-014]. The Mossbauer study also placed the loss of order at 9.9 GPa [C-006], so the pressure scales at 9.9 GPa are not obviously inconsistent between laboratories.

**Alternatives.** Non-hydrostatic stress in a frozen ethanol-methanol medium at 10 K (uniaxial stress along the anvil axis would stretch c and compress b, as seen); different pressure between the Pb grains and the sample; sample difference (powder of ground crystals against single crystals). None is tested; no pressure-gradient estimate is given.

**Standard practice.** State the gauge range, temperature of calibration and the gradient (P-25, P-5, P-4). Done only as a fit error.

**Strongest reading.** The quoted values are gauge-fit uncertainties; the systematic uncertainty between the neutron and XRD scales at 5.5-7.7 GPa appears to be 1-2 GPa, which matters because the order and superconductivity are compared inside a 1-2 GPa window.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S1 and S2 (lattice parameters at equal nominal pressure); C-013
- **Would settle it:** Pb and ruby readings in the neutron cell at low temperature, with a statement of the pressure spread, or a neutron measurement on a sample whose volume can be tied to the XRD curve.

### B-02: stripe order persists to 7.7 GPa

**Claim (verbatim).** "Our results show that the stripe-type AFM structure remains remarkably robust up to 7.7 GPa (Fig. 2)." (Results p. 2)

**Internal evidence.** Fig. 2 and Fig. S2 show a peak near 2theta = 30 deg, indexed (1/2,1/2,1), at 2, 5.5 and 7.7 GPa and none at 9.9 GPa (same instrument D20 for 7.7 and 9.9). Table S2 gives refined moments of 1.4(2), 1.4(2) and 1.3(2) mu_B and R(mag) of 46.3%, 9.3% and 11.44%. The magnetic structure is identified from one reflection in a window of 2theta <= 35 deg, with atomic positions fixed and the "same stripe model as at ambient pressure"; other magnetic reflections in the plotted range are weak. The 2 GPa fit is poor (R(mag) 46.3%), and the peak there is smaller than at 5.5 GPa.

**Literature.** A synchrotron Mossbauer study on BaFe2S3 found static magnetic order up to 9.1 GPa and none at 9.9 GPa, with TN rising to 185 K at 7.5 GPa [C-006, full text]. That independently supports persistent order to about 9 GPa and a collapse near 9.9 GPa in a similar pressure range. Ref 24 and the 2018 study reached about 2 GPa [C-003, C-004].

**Alternatives.** A different magnetic structure that also puts intensity at 30 deg (not tested because there is one peak); a contribution from the pressure cell or the Pb marker (not at this angle for lambda 2.52 Å); misindexing. None is plausible enough to remove support given the independent Mossbauer result.

**Standard practice.** More than one magnetic reflection, T dependence of the peak at one high pressure, and a common intensity scale (P-27, P-9, P-3). Partly done: several pressures, no T scan.

**Strongest reading.** A magnetic Bragg peak consistent with the stripe order is present at 2, 5.5 and 7.7 GPa at 10-20 K and absent at 9.9 GPa. Whether the paper's quoted moment values are reliable is judged in B-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: constant ordered moment, abruptly suppressed

**Claim (verbatim).** "the long-range ordered moment, µord , remains nearly constant at 1.4 ± 0.2 µB until it is abruptly suppressed between 7.7 and 9.9 GPa." (Results p. 2)

**Internal evidence.** Table S2: 1.4(2), 1.4(2), 1.3(2), and a dash at 9.9 GPa; no upper limit for 9.9 GPa. The error of 0.2 mu_B (15%) comes from refinement of one peak; its derivation is not described and instrument-to-instrument scale factors (D1B at 2 and 5.5 GPa, D20 at 7.7 and 9.9) are not described. The 2 GPa point has a magnetic R factor of 46.3%. Nothing about the ambient value is measured here: Fig. 3b plots a 0 GPa point of 1.3 mu_B for which no source is given. "Abruptly" rests on two points 2.2 GPa apart; the paper gives no T_N under pressure. The moments are within 0.1 mu_B of each other but any change of about 0.3 mu_B (20%) is within 1.5 sigma.

**Literature.** The Mossbauer hyperfine field, a measure of the ordered moment, fell by about 20% between 1.4 and 9.1 GPa (12.9 to 10.3 T) and then dropped to zero at 9.9 GPa, a first-order transition [C-006]. This agrees with "nearly constant, then abrupt loss" and shows that a 20% decline is not excluded by the neutron errors. A 2018 study reports no change of the moment to 2.6 GPa [C-004].

**Alternatives.** Moment varying at the 20% level (not resolved); a moment lowered by a distribution of pressures with a mixed state (the Mossbauer study saw 28% magnetic fraction in one measurement near the transition) [C-006].

**Standard practice.** Several magnetic reflections, a temperature scan, a stated uncertainty method (P-3, P-4, P-21, P-27). Not all done.

**Strongest reading.** At 2, 5.5 and 7.7 GPa the refined moment is 1.3-1.4 mu_B with an error of 0.2 mu_B; no static order was seen at 9.9 GPa. "Abruptly" is consistent with, but not shown by, these four pressures.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S2 (error 0.2 mu_B; R(mag) 46.3% at 2 GPa; no value at 9.9 GPa); C-006
- **Would settle it:** neutron patterns at 8.2, 8.8 and 9.4 GPa with T_N, and a stated upper limit for the moment at 9.9 GPa.

### B-04: no broadening or gradual intensity loss

**Claim (verbatim).** "Surprisingly, the magnetic reflections do not show significant broadening or a gradual decrease in intensity that would suggest simple melting of the magnetic order." (Results p. 2)

**Internal evidence.** Fig. 2 shows the peak at 30 deg without visible large widening; patterns are rescaled to a common wavelength (2.52 Å), offset, and in arbitrary units with no stated normalisation, and two instruments of different resolution are compared. Widths and integrated intensities are not tabulated. The 5.5 GPa peak looks broader than that at 7.7 GPa in the figure. SI states the intensity is "nearly constant" but the refinement R factors (46.3%, 9.3%, 11.44%) show differences in quality.

**Literature.** The Mossbauer study sees a smooth reduction of the hyperfine field and a growing three-dimensional character up to 7.5 GPa [C-006], and a first-order drop between 9.1 and 9.9 GPa; no broadening claim there.

**Alternatives.** Instrument resolution differences; counting statistics; a mixed pressure sample in which part of the sample has lost order (the intensity at 7.7 GPa could then be the sum of ordered and unordered regions).

**Standard practice.** Widths and integrated intensities against a common reference peak (P-9, P-23).

**Strongest reading.** No gross broadening is visible in Fig. 2 at the resolution shown; the claim cannot be quantified from the data supplied.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. S2 (no tabulated widths or integrated intensities)
- **Would settle it:** a table of peak width and integrated intensity of (1/2,1/2,1) and (1,1,0) at each pressure.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03 (for E-01, E-02, E-03, E-04)
- Registry changes made in this phase: none
