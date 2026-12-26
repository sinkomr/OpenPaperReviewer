# Phase 5: Methods deep-dive

## Topic 1: Resonance fitting and Qi

**What the paper does.** Circle fit of S21 with complex Qc (Eq. 1, Fig. 1).
**What standard practice requires.** A fit that handles asymmetry, with reported Qc and fit uncertainties [C-009].
**Assessment.** Sound in method. Qc values, fit residuals and the meaning of the Qi uncertainties are not reported.
**Claims affected.** B-01, B-02.
**What would close it.** Tabulate Qc and show a fit at the lowest power.

## Topic 2: Power dependence

**What the paper does.** Qi at −130 to −80 dBm (Fig. 2(a)).
**What standard practice requires.** Qi against photon number down to about one photon, at stated temperature [C-001].
**Assessment.** Gap: no photon number, Qc or temperature; the chip 2 changes of up to about 20 % are not discussed; the −80 dBm values of some resonators differ from the −80 dBm temperature-sweep base values (2A: about 7.48×10³ in Fig. 2(a) against 6.54×10³ in Table A1; 1D: 6.66 against 7.06).
**Claims affected.** B-04, B-05, D-05.
**What would close it.** A table of photon numbers and sweep conditions, and an explanation of the offsets (separate cooldowns, temperature or background).

## Topic 3: Frequency-shift model fitting

**What the paper does.** TLS + quasiparticle and paramagnetic + quasiparticle fits to one representative resonator (Fig. 3); parameters for ten (Table A1).
**What standard practice requires.** Stated fit range and weights, residuals, and a physical check of the fitted parameters [C-002].
**Assessment.** The comparison of shapes is sound: a reviewer refit of the digitized data (to 10 K) confirms that a TLS form with free amplitude does not fit (rms 0.025 to 0.028×10⁻³ against 0.0081). The physical size of c is not checked: it corresponds to 10 to 34 moments per unit cell (D-02). Over the low-temperature range alone θ is correlated with the quasiparticle T² coefficient (a T/(T+θ) refit to 10 K prefers θ ≈ 29 K), so θ and c depend on the assumed quasiparticle law.
**Claims affected.** C-01, C-02, C-04, D-01, D-02, D-03.
**What would close it.** Residuals for all resonators, a moment-density estimate, a broadened bound-state fit.

## Topic 4: Loss model fitting and figure

**What the paper does.** Fig. 4(b) compares a "TLS fit" and a "Logarithmic fit"; Table A1 gives A and B of Eq. 11.
**What standard practice requires.** The plotted function is the stated one, with background loss written explicitly [C-001].
**Assessment.** Gap: neither curve is the stated equation (E-01, E-03). The Table A1 logarithmic fits themselves reproduce the digitized data. Chip 2 is better described by a logarithm in 1/Qi (1.0 to 3.3 %) than in Qi (2.5 to 3.3 %).
**Claims affected.** E-01, E-02, E-03.
**What would close it.** Replot and state the functions.

## Topic 5: Penetration depth from simulation

**What the paper does.** HFSS, Q3D and iteration (App. A).
**What standard practice requires.** Propagation of simulation, geometry and material uncertainties into λ.
**Assessment.** Gap: quoted errors are scatter only. Reviewer estimate: a 0.5 % error in fs moves λ by about 8 % (assumed Lk/Lg ≈ 0.08). L'g, G, fs and α are not reported. Appendix A lists a fit parameter "n" that is not defined.
**Claims affected.** A-03, A-05, E-04.
**What would close it.** Table of fs, G, L'g, α and their uncertainties.

## Topic 6: Controls, samples and availability

**What the paper does.** Ten resonators, one chip per film type, one process; no reference resonator; no data or code statement.
**What standard practice requires.** A control where the YBCO effect should be absent; several chips for material comparisons.
**Assessment.** The ten-resonator set is a strength for reproducibility within a chip. Gap: a package, substrate, CeO2 or process origin of the loss or the paramagnetic term is not tested; raw data are not available.
**Claims affected.** A-05, D-01, F-04, F-05.
**What would close it.** A Nb or Al resonator on the same stack or in the same package; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reimplementable | departs | Topics 1, 4, 5 |
| P-3 | Consistent samples and values | departs | B-02; Topic 2; Fig. 1 power (−130 vs −120 dBm) |
| P-4 | Derived numbers recomputable | complies | C-05, A-03 means recomputed |
| P-5 | Figures show what text says | departs | B-04, E-03 |
| P-6 | Separate data are separate | complies | B-06 |
| P-7 | Control measurement | departs | Topic 6 |
| P-8 | Alternatives tested | departs | D-01, E-08 |
| P-9 | Evidence in proportion | departs | D-01, E-09 |
| P-10 | Conclusions match results | departs | B-02, F-02, E-08 |
| P-11 | Processing described and robust | not enough detail to tell | Topics 3, 5 |
| P-12 | Units and representative choice | departs | Topic 3; which resonator is shown is not stated |
| P-13 | Uncertainty and calibration | departs | A-03; drive power and thermometry calibration not described |
| P-14 | Photon number | departs | Topic 2 |
| P-15 | TLS temperature dependence | departs | C-03, E-01 |
| P-16 | Complex-Qc fit | complies | A-02 |
| P-17 | Moment density physical | departs | D-02 |
| P-18 | Bound state vs impurity tests | departs | D-03, D-05 (paper states they are not distinguished) |

## Effect on verdicts

No verdict changed.
