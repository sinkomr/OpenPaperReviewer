# Methods

## Topic 1: samples and phase purity
**What the paper does.** Floating-zone crystals checked by XRD, magnetization, resistivity (Secs. II, III A; Fig. 2).
**What standard practice requires.** Phase-purity limits and transport quality, as given.
**Assessment.** Sound; the powder-XRD limit of about 2 % and the SrRuO3 check are stated.
**Claims affected.** A-01, A-02, A-05.
**What would close it.** Nothing needed.

## Topic 2: nuclear structure refinements
**What the paper does.** SCX (250, 90 K), SCN (110 K), PND (1.5-300 K), Table I, Fig. 7.
**What standard practice requires.** Coordinates consistent with the space group, propagated errors on derived distances, comparison between probes [C-005].
**Assessment.** Gaps. (i) PND columns give Sr1, Sr2 z = 0.06959, 0.20458 at (0,0,z); O3 sits at (0,0,0.06866), 0.03 A away, so these are presumably 0.5 - z or a different x, y (X-ray column: 0.430, 0.296). (ii) SCN angle errors 0.01-0.02 deg should be about 1 deg. (iii) Fig. 7b error bars are smaller than Table I errors suggest: for Ru1-O3, set by O3 z alone, Table I gives +-0.0034 A; for the Ru1-O1 splitting independent errors give +-0.011 A, which correlation between x and y (not reported) could reduce. (iv) X-ray and powder disagree on the Ru1-O1 splitting at 85-90 K. (v) Sec. III A gives room-temperature PXD a = 5.50198, b = 5.50763, c = 28.53017 A, against Table I 250 K a = 5.51341, b = 5.51284, c = 28.581: the a-b splitting is about ten times larger and reversed. (vi) SCN atomic displacement parameters are about ten times the X-ray values. Sound: the rotation angles recompute from the coordinates and agree between probes to about 1 deg.
**Claims affected.** B-02, B-07, B-08, B-09, B-10.
**What would close it.** Corrected Table I; single-crystal refinements below T*; errors on bond lengths.

## Topic 3: magnetic refinement and intensity analysis
**What the paper does.** Difference intensities (60 K minus 110 K) with a sin(theta)/lambda cut and a structural correction from PND; Rwp comparison of models; Ru1+ form factor (Sec. III D).
**What standard practice requires.** Reflection and parameter counts, significance of R ratios [C-004], refinement at each temperature where a structure is claimed, separation of extinction and structural changes (unverified judgement).
**Assessment.** Gaps: no counts; only 60 K single-crystal models; the Ru1-only and both-sites models differ by Rwp 7.1 against 7.8 %; the Ru1+ form factor is a stand-in for Ru4+ whose effect on moments is not estimated. Sound: several rival models are fitted and large in-plane and antiferromagnetic ones fail clearly; the structural correction was checked by refitting without it.
**Claims affected.** D-01, D-02, D-03, D-04, E-05.
**What would close it.** Reflection table, 2 K refinement, significance test.

## Topic 4: temperature dependence of Bragg intensities
**What the paper does.** (1,1,1) and (0,0,2) on ThALES, IN12, Zebra, HRPT (Fig. 11).
**What standard practice requires.** The trend of the magnetically sensitive reflection should match the proposed order parameter.
**Assessment.** The data are of good statistics and agree between instruments, but (0,0,2) rises monotonically to low T, contrary to a canting that is removed below T*. The Fig. 11 caption lists IN12 for (1,1,1) while panel (a) has no IN12 entry; Sec. II gives 2.305 A, the legend 2.315 A.
**Claims affected.** D-03, D-06, E-02.
**What would close it.** Low-temperature refinement with in-plane components.

## Topic 5: magnetization and transport
**What the paper does.** SQUID M(T), M(H), second-derivative kink analysis, resistivity (Figs. 2, 8-10, 14).
**What standard practice requires.** Derivative and kink criteria stated, demagnetization considered, hysteresis shown for transition order.
**Assessment.** Kink criterion stated (minimum of second derivative) and two samples compared; demagnetization and hysteresis at intermediate T are not shown.
**Claims affected.** A-03, A-04, A-06, C-04, C-05.
**What would close it.** Field sweeps in both directions; derivative smoothing details.

## Topic 6: availability
**What the paper does.** States data and codes are on Zenodo [109].
**What standard practice requires.** A resolvable repository record.
**Assessment.** Could not be checked: zenodo.org was not reachable and the DOI lookup found no record.
**Claims affected.** None.
**What would close it.** Publish the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | not enough detail to tell | Topic 6 |
| P-2 | Uncertainties and propagation | departs | Topic 2; B-08, B-10 |
| P-3 | Agreement across paper | departs | Topic 2; D-08, C-05 |
| P-4 | Numbers recomputable | departs | B-06 |
| P-5 | Ordinary alternatives tested | departs | D-02, D-03 |
| P-6 | Processing described | departs | B-04; Topic 5 |
| P-7 | Evidence proportional | departs | E-01, B-08 |
| P-8 | Samples and scatter | complies | Fig. 11; Topic 4 |
| P-9 | Significance of model preference | not enough detail to tell | D-02 |
| P-10 | Refinement uncertainties reported | departs | Topic 2 |
| P-11 | Magnetic separated from extinction | not enough detail to tell | Topic 3; D-07 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed several (07_verification.md).
