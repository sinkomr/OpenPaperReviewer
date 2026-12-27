# Methods deep-dive

## Topic 1: TDTR thermal conductivity

**What the paper does.** Fits -Vin/Vout with a diffusion model (Sec. 2, Fig. 6); Eq. (3) for error.

**What standard practice requires.** Stated frequency, spot size, layer properties, fitted parameters and sensitivities; transducer thickness and heat capacity and spot size dominate the error, and the tutorial's benchmark samples agree with literature within about +/-8% [C-004].

**Assessment.** Gap. Good fits for the thick films are a strength. None of the inputs is given; the Al thickness (83-142 nm) comes from SEM labels that conflict with scale bars in places (A-01). If the Al thickness entered the model is wrong by x%, kappa shifts by an amount of order x% (speculation: exact factor needs the sensitivity curves).

**Claims affected.** A-04, D-01, D-03, E-06.

**What would close it.** Parameter table, sensitivity plots, fitted interface conductances, independent transducer thickness.

## Topic 2: Direction of transport and the figure of merit

**What the paper does.** S and sigma by ZEM-3 with probes on the film; kappa by TDTR; combined into ZT (Fig. 8).

**What standard practice requires.** All three along one direction, or measured isotropy. TDTR with the usual large spot measures mainly through-plane kappa [C-004]; SnS lattice kappa differs by 40-60% between directions [C-003]. ZEM-3 on a film measures along the film.

**Assessment.** Gap, the most consequential one. Calculation: ZT(in-plane) = ZT(reported) x kappa_through/kappa_in. If in-plane kappa were 1.5 times through-plane (speculation; assumes strong texture), 1.01 becomes 0.67; if the film is isotropic (random grains), no change. Sensitivity is linear in the ratio. Falsifier: an in-plane kappa equal to the through-plane value.

**Claims affected.** E-05, E-06, E-10, D-03, E-03.

**What would close it.** Beam-offset TDTR or 3-omega for in-plane kappa; XRD texture.

## Topic 3: Sample preparation and characterisation

**What the paper does.** Sputtering; SEM thickness; EDS maps of one film.

**What standard practice requires.** Recipe, substrate, phase identification, composition, grain size for each film.

**Assessment.** Gap. Scale bars and labels disagree in Fig. 1(a)-(c); labels agree with each other within a panel.

**Claims affected.** A-01, A-02, A-03, B-05, D-04.

**What would close it.** XRD or Raman, quantified EDS, original SEM data.

## Topic 4: Electrical transport

**What the paper does.** ZEM-3 S and sigma, 300-600 K. PF recomputes correctly from them.

**What standard practice requires.** Substrate blank, Al removal, reference film, repeats, Hall n and mobility before mechanisms are assigned.

**Assessment.** Internally consistent (PF sound); gap in controls and in carrier data. Similar sigma for all four films despite a tenfold thickness range is compatible with intrinsic film behaviour, but a substrate or metal shunt has not been excluded.

**Claims affected.** A-06, B-05, B-09, B-10, C-02, E-02.

**What would close it.** Hall measurements and a substrate blank.

## Topic 5: Bulk comparator

**What the paper does.** Plots "He et al." [32] as bulk SnS.

**What standard practice requires.** Matched form, doping and direction.

**Assessment.** Gap. The source studies hole-doped crystals [C-001].

**Claims affected.** B-02, B-03, C-09, E-05, E-06, E-07.

**What would close it.** A bulk or target-derived sample measured the same way.

## Topic 6: Uncertainty and replication

**What the paper does.** Error bars on kappa only; one film per thickness; no repeats or heating-cooling cycle reported.

**What standard practice requires.** Combined uncertainty on PF and ZT and repeated films.

**Assessment.** Gap. Calculation: with assumed 5% on S, 5% on sigma and 9% on kappa, dZT/ZT = sqrt((2x5)^2+5^2+9^2) = 14% (the S and sigma figures are assumptions; the result ranges from 10% at 2% each to 18% at 7% each). Data are available nowhere.

**Claims affected.** C-05, C-09, E-05, E-06, E-08.

**What would close it.** Repeats and a stated uncertainty budget; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | uncertainties stated and carried | departs | Topic 6 |
| P-2 | text, figures, numbers agree | departs | B-08, C-09, A-01 |
| P-3 | substrate and reference control | departs | Topics 4, 5 |
| P-4 | TDTR processing described | departs | Topic 1 |
| P-5 | films and repeats counted | departs | Topic 6 |
| P-6 | evidence matches claim size | departs | E-01, E-05, E-07 |
| P-7 | data and inputs available | departs | Topics 1, 6 |
| P-8 | conclusions match results | departs | E-07, E-11 |
| P-9 | one transport direction | departs | Topic 2 |
| P-10 | phase and texture known | departs | Topic 3 |
| P-11 | thickness against scale bars | departs | A-01 |
| P-12 | EDS quantified | departs | A-02 |
| P-13 | ZEM-3 substrate and blank | not enough detail to tell | A-06 |
| P-14 | comparator matched | departs | Topic 5 |
| P-15 | Hall data | departs | B-05, C-02 |
| P-16 | filtering evidence | departs | E-02 |
| P-17 | MFP and grain size | departs | D-04, D-07 |
| P-18 | confinement length scales | departs | E-01 |
| P-19 | ZT uncertainty and repeats | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
