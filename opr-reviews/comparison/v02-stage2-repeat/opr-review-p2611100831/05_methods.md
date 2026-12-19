# Phase 5: Methods deep-dive

## Topic 1: Design of the series, replication and uncontrolled covariates

**What the paper does.** One mixed batch, seven pellets (one per pressure, 174-1131 MPa), the same schedule: 550 C for 8 h, regrind and re-press at the same pressure, 950 C for 12 h in Ta tubes inside evacuated quartz (pp. 5-6). A reproducibility check is mentioned only as normalised resistance curves of S5 and S7 in Supplementary Fig. Z8 (p. 17, not supplied). Data are "available upon request".

**What standard practice requires.** A study that claims a parameter matters reports replicates at some settings and a reference condition, and measures quantities that change with the parameter (P-19, P-29). Here the pressure changes green density, pellet thickness, sealed surface area and perhaps fluorine loss in the tube; none is measured. The same group's earlier x = 0.30 sample (Ref. [6], C-001) used about 20 MPa, a shorter mix (10-15 min against about 45 min) and an 11 mm die, and has a higher Tc,onset (48.3 K) than every sample here; the differences in mixing and die mean it cannot isolate pressure.

**Assessment.** Gap. Without replicates the 4.6 K gain from S1 to S5 cannot be separated from preparation-to-preparation variation, which the comparison with Ref. [6] may suggest is of at least that size (the comparison is confounded by mixing time and die size). The second pressing at the same pressure means the pressure before the final 950 C step is that of the second pellet, not an initial one; this is stated in the Methods but not carried into the interpretation ("initial pelletization condition", p. 28).

**Claims affected.** A-05, B-07, D-01, D-02, D-06, E-02, G-03, G-04.

**What would close it.** Independent pellets (and at least two batches) at several pressures, including about 20 MPa; green and post-anneal density, mass loss and sealed-tube data for each.

## Topic 2: Density and microstructure

**What the paper does.** Bulk density from mass and geometric volume of rectangular pieces measured after heat treatment, divided by the theoretical density from each sample's refinement (pp. 7, 12; Fig. 1; Table ZT3 not supplied). Qualitative BSE images of S1, S5, S7 (Fig. 3); others in Fig. Z6.

**What standard practice requires.** A stated uncertainty on the dimensions and mass, a check by a second method for porous pieces, and quantified porosity (P-3, P-4, P-21).

**Assessment.** Gap, mild. The rise from 38 % to 54 % is large and plausible; the S5 versus S6 ordering (3.5 points) is not given an uncertainty. A relative density of 38-54 % means every sample is about half void, which limits every transport and Jc comparison (the Jc figure, F-05, divided by density, makes S5 equal to S1 and S3).

**Claims affected.** B-05, B-06, B-08, F-05.

**What would close it.** Density with uncertainty and an independent measurement on the pieces used for transport and magnetization, and image-based porosity.

## Topic 3: XRD and Rietveld lattice parameters

**What the paper does.** Laboratory Cu K-alpha scans (about 63 min, 10-90 deg), GSAS refinement with PrOF and FeAs as secondary phases (pp. 7, 9); a refinement for S5 only is in the main text (Fig. 2b); the Rp, Rwp, chi^2 and phase fractions are in Table ZT2, not supplied. Lattice parameters are given with error bars on a (about +-0.0004 A) and none visible on c or V (Fig. 2c-e).

**What standard practice requires.** Realistic esd values, a known zero-error correction or an internal standard when 0.04 % changes in a are interpreted, and refinement details (McCusker et al. [C-014]; abstract read, which discusses esd calculation and R values).

**Assessment.** Gap. The change in a (0.0016-0.0021 A between S1 and S5-S6) is about 3-4 times its formal esd, and the zigzag in V between neighbouring samples (about 0.2 A^3) is about five times its propagated esd, so formal esd values understate sample-to-sample scatter. The XRD patterns in Fig. 2a are consistent with the expected phase.

**Claims affected.** B-01 (sound), B-02, B-03, B-04, C-04.

**What would close it.** Replicate refinements with a common internal standard; Table ZT2 and Fig. Z1.

## Topic 4: EDX fluorine content

**What the paper does.** Bruker Quantax, 15 kV, polished (emery paper) porous surfaces; xact is shown with error bars; the paper calls it a comparative indicator, not an absolute F content, and says EDX cannot separate F in Pr1111 from F in PrOF (pp. 7, 10, 26).

**What standard practice requires.** Standards or a validated standardless correction, peak-overlap treatment for F K-alpha with Fe L lines, flat polished surfaces and several areas, and an independent method (Newbury and Ritchie [C-013]; abstract read: with standards and a k-ratio protocol SEM/EDS can match WDS accuracy even with severe peak overlaps, standardless analysis is not accurate enough to fix a compound formula, and complex topography can give systematic errors of a factor of ten or more. Ref. [7], C-002, used WDS).

**Assessment.** Gap. xact values at S1-S3 (0.11-0.13) lie where a sample in Ref. [6] is barely superconducting, yet S1-S3 have Tc,onset about 40 K; xact correlates with density across S1-S5 (r about 0.96), which an analytical artefact on porous surfaces would reproduce. The paper acknowledges most of these limits, so the finding is that the EDX numbers are of limited use as evidence of F incorporation, while the observation of a rise remains valid.

**Claims affected.** C-01, C-04, F-04, G-01, G-05.

**What would close it.** WDS or XPS (scraped surface) F determination for S1, S5, S7; a mass balance.

## Topic 5: Raman

**What the paper does.** 632.8 nm, about 140 uW, 300 s, at least five locations, Lorentzian fits (pp. 7-8); frequencies with error bars in Fig. 4b; intensities not interpreted because of random orientation.

**What standard practice requires.** Fit uncertainties from the spread over locations and a statement of the number of spectra fitted.

**Assessment.** Sound for what is claimed (modest variation); the frequency shifts of about 1 cm^-1 are close to the size of the plotted error bars and include a step between S1 and S2 rather than a trend (C-03), so they are too small to carry the fluorine interpretation; the paper itself calls the variation modest.

**Claims affected.** C-02 (sound), C-03, G-01.

**What would close it.** A table of fitted positions and widths with uncertainties.

## Topic 6: Resistivity, Hc2, Hirr and TAFF analysis

**What the paper does.** Four-probe, Ag paste, two different cryostats not assigned to samples; Tc,onset and Tc,offset defined in Fig. Z7 (not supplied); RRR = rho(280 K)/rho(50 K) (pp. 8-9, 16); magnetoresistance of S5 and S6 only; Hc2 and Hirr from 90 % and 10 % of rho55K; Arrhenius fits shown for 9 T only (Figs 6, 7).

**What standard practice requires.** A stated criterion for each transition parameter, geometric uncertainty on absolute resistivity, and for TAFF a linear regime over a clear range at low resistivity with fit uncertainties (P-3, P-10, P-27; Palstra et al. [C-004, C-005], records only).

**Assessment.** Mixed. Zero-field curves are shown in full and the onset and width values read from them are consistent with the text. Gaps: the Hc2 criterion (90 % of rho55K) follows the upper tail of the transition, the slopes of near-vertical curves carry about 20 % reading uncertainty, and applied to the quoted 14.9 T/K the WHH formula would give about 456 T, five times the Pauli limit, so the paper wisely gives no Hc2(0). The Arrhenius windows shown cover 20-60 % of the normal-state resistivity, near the onset and not in the TAFF regime, and U0 carries no uncertainty. Only S5 and S6 were analysed.

**Claims affected.** D-01, D-03, D-04, D-05, E-01, E-02, E-03, E-04, E-05, E-07.

**What would close it.** Fit windows, points and uncertainties for U0 across all seven samples; the Hc2 criterion also at 50 %.

## Topic 7: Magnetization, ZFC/FC and Bean Jc

**What the paper does.** VSM; ZFC/FC at 20 Oe normalised to M5K; "no quantitative bulk superconducting volume fraction" determined; M-H at 5 K with a 60 K loop subtracted, Jc from the Bean formula for a rectangular sample (pp. 8, 21-24; Fig. 8). Sample dimensions and masses are not in the main text.

**What standard practice requires.** Absolute magnetization with volume fractions, a criterion for Tc,mag, loop analysis valid for full penetration, a justified background and Jc per superconducting volume (P-8, P-10, P-26, P-28; Bean [C-015], record only; Iida et al. [C-016], abstract only).

**Assessment.** Gap. Normalisation to M5K hides the large differences in FC response (S2 about -0.40, S7 about -0.57, S3-S6 close to zero) and the positive normal-state signal of S7; the text does not discuss them. The ordering of Tc,mag depends on the onset criterion (S6 and S3 rank above S5 by the ZFC mid-point, F-01). The plateau of about 100 A/cm^2 above 4 T is comparable to residual background, which the paper concedes. The paper labels Jc as effective and does not claim pinning.

**Claims affected.** F-01, F-02, F-03, F-04, F-05, F-06, F-07, D-06.

**What would close it.** Absolute M with masses, a stated Tc,mag criterion applied to all, loops of S1-S7 with the background correction shown, and Jc per solid volume.

## Topic 8: Consistency between techniques and with the literature

**What the paper does.** The Discussion (pp. 25-29) joins density, EDX F, lattice, Raman, Tc, dT, RRR, Hc2, U0 and Jc into one story with S5 as optimum, and compares with Refs [6] and [7] (Supplementary Figs Z13, Z14).

**What standard practice requires.** Quantities from different techniques agree in scale and in trend, and the comparison with benchmark values is stated with those values (P-12, P-15, P-17, P-30).

**Assessment.** Mixed. The paper is open about what cannot be separated (p. 26: density, microstructure, phase composition and xact "cannot be separated in the present study"), and the in-paper disclaimers are sound. Over the full series Tc,onset and xact do not correlate (r about 0.06), and the same-composition value of Ref. [6] (Tc,onset 48.3 K, Hc2 slope 6.3 T/K, RRR about 6) is not discussed beside S5 even though the Introduction cites the same reference for "~45 K". Text and figure disagree in places (Tc gain 5-6 K against 4.6 K; "an order of magnitude" in Jc; the sharpest ZFC transition is S6, not S5).

**Claims affected.** A-04, D-06, F-03, F-06, G-01, G-03.

**What would close it.** A table of S5 beside the Ref. [6] sample for Tc, dT, RRR, Hc2 slope and Jc, with the differences in preparation stated.

## Topic 9: Availability of data and supplementary material

**What the paper does.** Data "cannot be shared at this time due to technical or time limitations ... available upon request"; the Supplement carries about 14 figures and three tables and was not supplied.

**What standard practice requires.** Data for the main results in a repository or a stated reason (Wilkinson et al. [C-020]; Munafo et al. [C-021]; both in the core cards, abstracts read).

**Assessment.** Gap. Evidence for B-02, B-03 (phase fractions), the onset definition, the reproducibility check and the M-H loops lies only in the Supplement. Two claims are Cannot Evaluate for that reason.

**Claims affected.** B-02, B-03, B-06, D-01, G-03.

**What would close it.** The Supplement, or a repository with the values behind Figs 1, 2, 5, 8.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; "upon request" |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 4, 6 (Rietveld, EDX, onset, TAFF windows) |
| P-3 | Uncertainty on headline quantities | departs | D-01, B-05, E-04; Topics 2, 3, 6 |
| P-4 | Uncertainty carried through | departs | B-05, E-04, F-05 |
| P-5 | Calibration described | departs | Topic 4 (EDX), Topic 7 (VSM, dimensions) |
| P-6 | Control or reference condition | departs | G-03; Topic 1 (no reference sample; Ref. [6] differs) |
| P-7 | Alternatives tested by measurement | departs | G-01, F-04; Topic 4 |
| P-8 | Processing steps described | departs | F-05, E-07; Topics 6, 7 |
| P-9 | Raw data available | departs | Topic 9 |
| P-10 | Robust to processing choices | departs | E-04, F-01, F-05 |
| P-11 | Evidence in proportion | departs | G-01, D-06, G-03 |
| P-12 | Independent lines of evidence | departs | C-04, G-01; Topic 8 |
| P-13 | Conclusions matched to results | departs | D-06, G-03, G-04 |
| P-14 | Values beyond limits | departs | E-01 (WHH extrapolation beyond the Pauli limit, not computed by the paper) |
| P-15 | Same value everywhere | departs | D-01 (5-6 K against 4.6 K), F-06 |
| P-16 | Derived numbers recomputed | complies | D-01, D-05 (RRR from Fig. 5a agrees with Fig. 5e) |
| P-17 | Figures show what text says | departs | F-02, F-03, F-06 |
| P-18 | Separate data are separate | complies | Figs 5, 6, 8: no repeated traces seen; S3 and S6 in Fig. 5a nearly coincide in the 100-280 K range, which is not a repeat of the same trace since their transitions differ |
| P-19 | Number of independent samples | departs | G-03; one pellet per pressure |
| P-20 | Effect size with uncertainties | departs | D-06, D-01 |
| P-21 | Analysis choices disclosed | departs | B-06, C-03, E-07 |
| P-22 | Scatter fits the measurement | departs | B-04 (V zigzag above esd), D-04, D-05, E-05 |
| P-23 | EDX of F | departs | C-01; Topic 4 |
| P-24 | F content against the literature | departs | C-01, C-04; Topic 4 |
| P-25 | Rietveld esd realistic | departs | B-04; Topic 3 |
| P-26 | Bean Jc of porous polycrystals | departs | F-05; Topic 7 |
| P-27 | TAFF regime | departs | E-07, E-04 |
| P-28 | ZFC/FC criterion and fractions | departs | F-01, F-02, F-03; Topic 7 |
| P-29 | Replicates and covariates | departs | G-03; Topic 1 |
| P-30 | Earlier values as reported | complies for Hc2 slope (E-02), departs for Tc (A-04, G-03) | A-04, E-02, G-03 |

## Effect on verdicts

No verdict changed. (Topic 7's finding on the FC curves and Topic 8's finding on the Ref. [6] comparison were already reflected in F-02, F-03 and G-03.)
