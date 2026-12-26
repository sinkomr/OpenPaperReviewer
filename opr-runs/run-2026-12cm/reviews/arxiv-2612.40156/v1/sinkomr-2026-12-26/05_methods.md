# Phase 5: Methods deep-dive

## Topic 1: samples and experimental description

**What the paper does.** Names the compound. There is no methods section: no growth, sample form, mass, orientation, number of samples, calorimeter, magnet, magnetometer, THz or MCE set-up (whole paper).

**What standard practice requires.** Sample and instrument description sufficient to repeat the measurement (card C-AVAILABILITY, judgement).

**Assessment.** Gap. It matters most for the weak high-field feature, where sample mosaic, demagnetization and field homogeneity are live explanations.

**Claims affected.** B-02, B-06, all quantities.

**What would close it.** A methods section or the supplement.

## Topic 2: heat capacity and anomaly identification

**What the paper does.** Cp to 24 T, down to 0.1 K below 1 T (Fig. 2); anomaly positions marked by symbols (Figs. 2, 3).

**What standard practice requires.** A stated criterion for each marked point, uncertainties, lattice subtraction where shoulders are interpreted; a specific-heat maximum is not a BKT temperature [C-001].

**Assessment.** Sound for the sharp lambda peaks and the dome, which are unambiguous and dense in field. Gap for the shoulders: no criterion; Fig. 2(b) and Fig. 3 differ by up to 0.45 K at 2.3-3 T.

**Claims affected.** A-07, B-01, B-02.

**What would close it.** Cm(T) with the lattice term removed, the fitting or derivative criterion, and error bars.

## Topic 3: magnetization and boundary extraction

**What the paper does.** dM/dH maxima used as critical temperatures from 0.7 to 3.3 T (Fig. 3; Fig. S3).

**What standard practice requires.** A criterion that separates transitions from broad maxima.

**Assessment.** Gap below 1.4 T.

**Claims affected.** A-05, A-06.

**What would close it.** Fig. S3 plus a width or singularity analysis.

## Topic 4: THz spectroscopy and Hamiltonian fit

**What the paper does.** Circularly polarized THz at 1.6 K; two modes fitted with linear spin-wave theory.

**What standard practice requires.** Stated helicity convention and fit uncertainties.

**Assessment.** Sound in substance: sharp modes, linear in field, reproduced by an independent recalculation and consistent with neutron values [C-002]. Gaps: helicity labels contradict the caption; no uncertainties.

**Claims affected.** C-02, C-03.

**What would close it.** Convention and uncertainties.

## Topic 5: magnetocaloric effect

**What the paper does.** Quasi-adiabatic T(H) to 28 T, up and down sweeps (Fig. 5(a)).

**What standard practice requires.** Sweep rate, thermal link, thermometer calibration in field; reading of T(H) as isentropes [C-007].

**Assessment.** The near-overlap of up and down sweeps is a good internal check. Gap: none of the set-up parameters is given.

**Claims affected.** D-01, D-02.

**What would close it.** Set-up description.

## Topic 6: tensor-network calculations

**What the paper does.** iDMRG (W = 9) for ground states; iPEPO at α = 0.1 for finite temperature (Sec. II E).

**What standard practice requires.** Bond-dimension convergence and checks that symmetry breaking is not imposed by the ansatz [C-003 shows bond-dimension dependence].

**Assessment.** Gap in what can be seen: convergence is deferred to an unavailable supplement, and Fig. 5(g) shows direction-dependent bonds in a state that should have none.

**Claims affected.** E-01, E-04, E-06, F-01.

**What would close it.** Order parameters against temperature and bond dimension with several initial states.

## Topic 7: availability

**What the paper does.** No data or code statement; reference [31] is a placeholder.

**What standard practice requires.** Data and code location.

**Assessment.** Gap.

**Claims affected.** C-04, E-01.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topics 2, 4; B-06 |
| P-3 | Comparison where feature absent | departs | E-06; B-02 |
| P-4 | Alternatives tested by measurement | departs | A-08, B-02 |
| P-5 | Processing described | departs | Topic 2 |
| P-6 | Conclusions matched to results | departs | F-03, F-04, F-05 |
| P-7 | Independent lines of evidence | departs | B-02, B-03 |
| P-8 | Text, captions, figures agree | departs | A-01, A-05, C-02 |
| P-9 | Samples stated | departs | Topic 1 |
| P-10 | Transitions against crossovers | departs | A-06, B-05 |
| P-11 | Alignment, demagnetization, quality | not enough detail to tell | B-02, B-06 |
| P-12 | Tensor-network convergence | not enough detail to tell | Topic 6 |
| P-13 | Magnetocaloric curves as isentropes | departs | D-02 |

## Effect on verdicts

No verdict changed.
