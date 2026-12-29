# Phase 5: Methods deep-dive

## Topic 1: Thermomechanical measurement and cure state

**What the paper does.** Sheets cured 75 °C 2 h; E measured at six temperatures from 27 to 120 °C after 10 min holds (p. 2).

**What standard practice requires.** Thermoelastic separation needs equilibrium, reversible E(T). Sylgard 184 modulus and crosslink density depend strongly on cure temperature [C-001], [C-002].

**Assessment.** Gap: no cooling run, post-cure or specimen order is reported.

**Claims affected.** B-04, B-06, B-07, E-02, E-05, F-09.

**What would close it.** Heat-cool cycles, or post-cure above 120 °C before measuring.

## Topic 2: Slope, intercept and their uncertainties

**What the paper does.** Linear fits (Fig. 2a,b); slope errors in Fig. 2c; ES = T dE/dT, EU = E - ES with error bars (Fig. 5).

**What standard practice requires.** Propagated uncertainties and a stated fit (checklist P-2, P-6).

**Assessment.** Sound in that slopes and derived parts carry bars. Gaps: EU is a 300 K extrapolation; curvature in some titania series; the ζbulk error seems not to enter Fig. 6.

**Claims affected.** B-04, E-03, F-06.

**What would close it.** Report the fit weighting, residuals and covariance.

## Topic 3: Internal consistency of numbers

**What the paper does.** Plots the same moduli in Figs. 1b, 1c, 2b and derives φn, ξe and ξxray.

**What standard practice requires.** One value per quantity, reproducible from the stated equations (P-8).

**Assessment.** Gap: titania E differs between panels; stated densities do not give the plotted φn; Eq. 7 does not give Fig. 3b; Fig. 4d is π/q*, not 1/q*. The pure-PDMS ζe does follow from Eq. 5, and ζphase at most points from Eq. 9.

**Claims affected.** A-03, B-03, C-04, D-06, D-07.

**What would close it.** A data table with every input constant.

## Topic 4: Scattering analysis

**What the paper does.** SAXS with transmission and background correction; fitted q^-α; I q^α peaks; four lengths (Fig. 4).

**What standard practice requires.** Stated fit windows, particle form and structure factors, reference samples (P-12, P-13).

**Assessment.** Instrument and correction steps are described. Gap: particle signal is not modelled, the peak is weak and depends on α, titania data are absent. Fig. 4d labels the data "WAXS" although the methods describe q from 0.04 nm^-1.

**Claims affected.** D-01 to D-08.

**What would close it.** Model fits, particle-only and unfilled-network references, data at 0.2 and 0.8%.

## Topic 5: Samples, controls and replication

**What the paper does.** Two fillers, eleven filled compositions plus a pure sheet; "five experiments" per point.

**What standard practice requires.** Controls for graft chains, solvent and matrix filler; unit of replication (P-4, P-9, P-11).

**Assessment.** Sound: two chemically different cores and a broad loading series. Gaps: no control with free grafted chains; Sylgard 184 already contains silica-type filler [C-002]; "five experiments" may be five specimens or five loadings.

**Claims affected.** B-06, B-07, C-05, A-01, A-02.

**What would close it.** The controls named above and a specimen count.

## Topic 6: Effective-medium analysis

**What the paper does.** Solves Eq. 9 for ζphase at each loading; plots against hn from Eq. 8.

**What standard practice requires.** A defined phase volume and fewer parameters than data points (P-14).

**Assessment.** Gap: ζphase is excess per core volume; Fig. 6 reparametrizes Fig. 3a.

**Claims affected.** F-04 to F-07, F-10.

**What would close it.** An independent interphase volume and a predictive test.

## Topic 7: Availability

**What the paper does.** No data or code statement; no supplement.

**Assessment.** Gap: values must be read from plots.

**Claims affected.** D-04, A-01.

**What would close it.** Deposit force-strain curves, I(q) files and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainty propagation | departs | Topic 2 |
| P-3 | Calibration stated | not enough detail to tell | no load, temperature or q calibration stated |
| P-4 | Processing and cure controls | departs | Topics 1, 5 |
| P-5 | Alternatives tested | departs | B-06, D-03, F-08 |
| P-6 | Fits and peak picking described | departs | Topics 2, 4 |
| P-7 | Evidence matches claims | departs | E-06, F-04, F-10 |
| P-8 | Values consistent and recomputable | departs | Topic 3 |
| P-9 | Replication unit | not enough detail to tell | Topic 5 |
| P-10 | Reversible E(T) | departs | Topic 1 |
| P-11 | Matrix filler considered | departs | Topic 5 |
| P-12 | Network feature separated from particles | departs | Topic 4 |
| P-13 | q*-to-length convention | departs | D-06 |
| P-14 | Interphase volume defined | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
