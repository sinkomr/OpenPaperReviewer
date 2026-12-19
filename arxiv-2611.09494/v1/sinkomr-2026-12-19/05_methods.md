# Phase 5: Methods deep-dive

## Topic 1: Susceptibility measurement and Curie–Weiss analysis

**What the paper does.** MPMS3 VSM, 2–300 K, 0.1 T, H ∥ ab and H ∥ c, crystals of 0.4–3 mg on quartz paddles with GE-7031 varnish (Sec. II). Eq. (1) is fitted above 200 K with three free parameters (Cmol, θCW, χ0). Several crystals per batch; the error bars are standard errors of the mean (Sec. III.C, Fig. 4). Table 1 gives µeff, θCW, χ0.

**What standard practice requires.** The fitting range should be chosen from where χ⁻¹ deviates from Curie–Weiss behaviour; χ0 should be checked for a physically consistent sign and magnitude; and for a metal, µeff and θCW "do not retain the same meaning" as for local moments [C-006]. A fit with three parameters over 200–300 K, with |θCW| up to 400 K, has strongly correlated parameters (reviewer's calculation (a): correlation coefficient of C and χ0 of −0.99 to −1.00; µeff scatter ±0.1 to ±0.35 µB at 0.2 % noise for the ordered and the dilute samples).

**Assessment.** Gap. The measurement itself is standard and the data are shown in full (Fig. 3). Missing: holder and varnish background and its subtraction, how the mass was determined and its uncertainty, the number of crystals, the dependence on fit window, a fit of χ⁻¹, and a composition term in the µeff uncertainty. The quoted error bars therefore understate the uncertainty of the headline moment values, most for x ≤ 0.18 and x ≥ 0.37.

**Claims affected.** C-01, C-02, C-03, C-05, C-07, D-03, D-05, E-01.

**What would close it.** µeff, θCW and χ0 as functions of the fit window (for example 150–300 K to 250–300 K), a joint fit with χ0 fixed at a stated value from the parent compound, and an uncertainty that adds composition and mass.

## Topic 2: Composition by EDX

**What the paper does.** EDX maps of about 100×100 µm² at 20 kV, at least two spots per crystal, AZtec quantification; "estimated uncertainty of 2 at%"; sulfur "consistently underestimated" (Sec. II, III.A, Fig. 1).

**What standard practice requires.** Standard-based quantification and an uncertainty budget; standardless analysis gives quantitative results that "do not have sufficient accuracy to solve critical problems, e.g. determining the formula of a compound" [C-007].

**Assessment.** Gap. The definition of x is not given, whether standards were used is not stated, the meaning of "2 at%" is not stated, and the low-x composition (x = 0.10, 3 at% Ni) is near the limit of such quantification. The companion paper reports Rietveld Ni contents above the EDX values by up to 0.045 at x = 0.18 [C-001]. µeff² is inversely proportional to x, so an error of ±0.03 in x means −12 % to +20 % (x = 0.10), about ±6 % (x = 0.25) and ±3 % (x = 0.46) in µeff (calculation); none of this enters the error bars. The agreement between nominal and measured values is good in the middle of the range, and the observation that x = 0.10 was obtained from a 1 % nominal charge is reported plainly.

**Claims affected.** A-01, A-07, C-01, C-02, C-03, F-05.

**What would close it.** The definition of x and the uncertainty on Ni/Nb, with an independent check at x = 0.10 and 0.16.

## Topic 3: Structure and Ni order from powder XRD

**What the paper does.** Synchrotron powder XRD on ground crystals of the same batches (CRISTAL, λ = 0.6779 Å, LaB6 calibration), Rietveld with Profex; the detailed analysis is in [44].

**What standard practice requires.** A sensitive search for superlattice and diffuse scattering; separation of order from composition.

**Assessment.** Sound for what it shows, with limits: superlattice peaks are resolved clearly at 0.25, 0.33 and 0.57 (Fig. 2), and the companion paper quantifies them. The companion paper states that powder data "determine the Ni content but not the degree of Ni order" [C-001], so randomness at x = 0.18 is inferred from absence. The diffraction is on ground powders (which [C-001] reports degrade the stacking of Ni layers) and not on the crystals measured magnetically. Three samples (x = 0.10, 0.16, 0.30) have no structural data. Detection limits for minority phases are not given.

**Claims affected.** A-02, A-03, A-04, A-05, A-07, B-07, E-08, F-02, F-05.

**What would close it.** Patterns for the three missing samples and a diffuse-scattering check on a low-x crystal.

## Topic 4: Identification of the magnetic states (TN, AFM, SRO, annealing)

**What the paper does.** The states are identified from χ(T) at 0.1 T, from FC–ZFC splitting and from one 1 T curve (Fig. B1, x = 0.46). Annealing is shown for one crystal (Fig. A1). No magnetic structure, magnetization isotherms, ac susceptibility, specific heat, neutron or µSR data are shown.

**What standard practice requires.** TN fixed by a stated criterion and cross-checked with the specific heat; long-range order established by a probe sensitive to the correlation length; spin-glass or cluster freezing separated from short-range order by ac χ(f) and ageing or memory protocols (benchmarks B-3, B-4 of Phase 1, records only, not opened: unverified).

**Assessment.** Gap. The data show clear anomalies, but the assignment of "long-range antiferromagnetic" and "short-range ordered" states is inferential, and the annealing experiment lacks structure and composition after annealing.

**Claims affected.** B-04, B-06, B-07, B-08, B-09, B-10, B-11, E-08.

**What would close it.** Neutron or µSR on x = 0.25, 0.30, 0.37 (as grown and annealed); ac χ and memory tests on x = 0.46; M(H) loops.

## Topic 5: DFT+U

**What the paper does.** Quantum ESPRESSO, PBEsol, ultrasoft pseudopotentials, Dudarev U = 7.0 eV, 100–110/900 Ry cutoffs, stated k meshes, full relaxation; ordered supercells for x = 1/9, 1/4, 1/3, 1/2; FM in-plane, AFM interlayer; Löwdin projections (Sec. II, III.D, Tables 2).

**What standard practice requires.** Stated parameters (provided); U tested against linear response (7.7 eV quoted); sensitivity of the key results to U and projector; the magnetic configuration of the observed order; calculations on the kind of disorder invoked.

**Assessment.** Sound in documentation and internal arithmetic (all µeff, Pauli and lattice numbers recomputed and agree). Gap in scope: a single U, one magnetic configuration (the experimental one is not verified to be the same), ordered arrangements only, and a Löwdin partitioning with no second scheme. The comparison with experiment uses g = 2.2 from an insulator and the NiS6 cluster, two choices that decide the agreement (D-03).

**Claims affected.** D-01, D-02, D-03, D-05, D-07, E-01, E-02, E-03.

**What would close it.** Moments against U (3–8 eV), a second partitioning, the experimental magnetic structure, and random or clustered Ni supercells.

## Topic 6: Samples, replication and selection

**What the paper does.** Nine compositions, one batch each, except x = 0.25 and 0.33 where several batches were grown and "those with the highest TN are reported" (Sec. II). Two samples (nominal 0.37 and 0.46, EDX 0.30 and 0.37) came from a different furnace and conditions (Sec. III.A).

**What standard practice requires.** Independent growths for each point of a trend, a statement of the number of crystals, and disclosure of the selection.

**Assessment.** Gap. The trend with x and the boundaries of the three regimes rest on single batches; the regime 0.25 ≤ x ≤ 0.33 is three samples, two of which are best-batch selections; the SEM error bars reflect crystals from one growth. The disclosure of the selection is itself clear. The batch-to-batch spread at x = 0.25 and 0.33 would be a direct test of whether order controls the magnetism (E-08).

**Claims affected.** B-06, B-07, E-08, F-01.

**What would close it.** TN and µeff for the other batches at x = 0.25 and 0.33.

## Topic 7: Consistency of numbers and figures

**What the paper does.** Table 1, Figs. 3 and 4 and the text give the same quantities.

**What standard practice requires.** The same value in table and figure; one normalization in a comparison.

**Assessment.** Mostly sound, with exceptions: µeff at x = 0.37 is 1.13(5)/1.09(3) in Table 1 and about 1.22/1.21 in Fig. 4(b) (read at 300 dpi, ±0.03), and for x = 0.46 H ∥ c, 0.59(5) against 0.66; χ0 at x = 0.46 H ∥ c, 2.46(2), has an unusually small error bar; Fig. 4(e) shades the AFM region to x ≈ 0.38 while the text limits it to 0.33; the "order of magnitude" statement compares a per-Ni with a per-Nb value (B-02). Values such as µeff in Table 2, Pauli estimates and lattice parameters were recomputed and agree. Figs. 3 and 4(a) share data by design (4(a) is the ZFC H ∥ ab data of Fig. 3); no unintended repeated panels were found.

**Claims affected.** B-02, C-03, C-04, B-07.

**What would close it.** One table of fit values, regenerated from the figures' data.

## Topic 8: Alternatives and independent lines of evidence

**What the paper does.** The mechanism (reduced charge transfer) is supported by the exclusion of concentration (DFT on ordered arrangements) and by an argument against Kondo screening; outside ARPES is invoked.

**What standard practice requires.** For a tier-3 interpretation, a measurement that separates it from the ordinary alternatives (P-8, P-12, P-13).

**Assessment.** Gap. Susceptibility, diffraction and DFT are three methods but only susceptibility addresses the moment; no probe addresses the charge transfer, the Kondo alternative, a composition error or a non-Curie–Weiss host contribution. The paper itself says ARPES across the series would be a direct test.

**Claims affected.** E-01, E-04, E-06, E-08.

**What would close it.** ARPES, XPS or XAS across the series, with the Hall coefficient and specific heat.

## Topic 9: Availability

**What the paper does.** No data or code availability statement. The DFT inputs are described in full; the fits are described by an equation.

**Assessment.** Gap (minor): raw χ(T) files, the fit script and DFT input files are not offered.

**Claims affected.** none directly.

**What would close it.** A repository with the χ(T) data, fit script and DFT inputs and outputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 9 |
| P-2 | analysis detail (fits, TN, DFT) | departs | Topics 1, 4, 5 |
| P-3 | uncertainty stated | complies | Topic 1; Table 1 |
| P-4 | uncertainty propagated | departs | Topics 1, 2 |
| P-5 | calibration described | departs | Topics 1, 2 |
| P-6 | control comparison | departs | Topic 4; B-11 |
| P-7 | expectation protection | not applicable | Topic 6 |
| P-8 | alternatives tested | departs | Topic 8; E-01 |
| P-9 | processing steps described | not enough detail to tell | Topic 1 |
| P-10 | unprocessed data shown | complies | Fig. 3; Topic 1 |
| P-11 | robustness to fit window | departs | Topic 1; C-05 |
| P-12 | evidence matches tier-3 size | departs | Topic 8; E-01, E-08 |
| P-13 | independent lines of evidence | departs | Topic 8 |
| P-14 | conclusions traced to results | departs | E-01, E-06, B-07 |
| P-15 | values beyond limits | departs | C-03 (µeff below S = 1/2) |
| P-16 | same values everywhere | departs | Topic 7; C-03, A-07 |
| P-17 | numbers recomputable | complies | Group D; Topic 5 |
| P-18 | figures show what text says | departs | B-02; Fig. 4(e) |
| P-19 | separate panels, different data | complies | Topic 7 |
| P-20 | sample size, unit of replication | departs | Topic 6 |
| P-21 | effect sizes with uncertainties | departs | Topic 6; B-07 |
| P-22 | selection and analysis choices disclosed | departs | Topic 6 |
| P-23 | scatter fits the measurement | not enough detail to tell | Topic 7; C-04 |
| P-24 | CW fit window and conditioning | departs | Topic 1; C-01, C-02, C-07 |
| P-25 | χ0 estimated consistently, incl. parent | departs | D-05; Topic 1 |
| P-26 | TN criterion; AFM beyond χ(T) | departs | Topic 4; B-06, B-07 |
| P-27 | SRO against spin glass | departs | Topic 4; B-10 |
| P-28 | EDX uncertainty and x definition | departs | Topic 2; A-01 |
| P-29 | composition in µeff | departs | Topic 2; C-01 |
| P-30 | randomness from XRD | departs | Topic 3; A-02 |
| P-31 | DFT against U and projector | departs | Topic 5; D-01, D-02 |
| P-32 | magnetic configuration; disordered supercells | departs | Topic 5; E-02 |
| P-33 | DFT–experiment comparison parameters | departs | Topic 5; D-03 |

## Effect on verdicts

No verdict changed.
