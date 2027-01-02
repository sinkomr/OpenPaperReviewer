# Methods deep-dive

## Topic 1: TF-µSR analysis and the intermediate state

**What the paper does.** Field-cooled TF-µSR, MaxEnt P(B), time-domain fit with two components (Eq. 3), qualitative assignment of each spectrum to a phase (Figs. 3–6).

**What standard practice requires.** Fit the normal-domain field and volume fractions against field and temperature; show that the field is Bc, independent of applied field [C-006, C-007].

**Assessment.** Gap. The spectra are shown densely in T and H, which is useful, but no fit result is reported, MaxEnt settings are absent, the classification criterion is not given, and the decisive peak at a common HC is not demonstrated.

**Claims affected.** C-03, C-04, C-05, C-06, C-09, D-01, D-02.

**What would close it.** A table or plot of Bi, Ai, σi against H and T, and the resulting Bc(T) and N.

## Topic 2: Critical fields across techniques

**What the paper does.** HC(0) = 187.5(5) Oe from M–H; 165(1) Oe from µSR; ΔC/γnTc = 1.48.

**What standard practice requires.** Agreement, within stated errors, between magnetization, condensation energy and the local probe [C-001].

**Assessment.** Gap. The three disagree: the calorimetry implies about 250–280 Oe (Rutgers relation and BCS condensation energy, both calculated in block A-06). The difference between 187.5 and 165 Oe is not discussed. Which measurement is off cannot be decided from the paper.

**Claims affected.** A-05, A-06, D-02.

**What would close it.** Reversible M(H) integrated to the condensation energy, in-field C(T), and field calibration of both spectrometers on the same crystals.

## Topic 3: ZF-µSR

**What the paper does.** Spectra at 0.05 and 4 K, damped Kubo–Toyabe fit, compensation to 1 µT.

**What standard practice requires.** A null stated with its upper limit [C-005].

**Assessment.** Sound measurement; the quoted error on the derived field is wrong and no upper limit is stated.

**Claims affected.** B-01, B-02, B-03, B-04.

**What would close it.** Fit parameters with errors and an upper limit.

## Topic 4: Samples and bulk characterization

**What the paper does.** Bridgman crystals, XRD, Laue, SAED, EDX, magnetization, heat capacity; 3 g of crystals stacked on silver for µSR.

**What standard practice requires.** Sample identity across techniques; shape or demagnetization factor where critical fields are compared [C-006].

**Assessment.** Bulk superconductivity and phase are well shown. Gap: crystal shapes, orientations and demagnetization factors are not given, nor whether the measured pieces are among those used for µSR.

**Claims affected.** A-01–A-05, A-08, D-02.

**What would close it.** A sample table with masses, shapes, field directions.

## Topic 5: Calculations

**What the paper does.** PBE with SOC, DFPT phonons, Allen–Dynes with µ* = 0.13.

**What standard practice requires.** Convergence tests; an invariant when topology is claimed [C-002].

**Assessment.** λ and dynamical stability are adequately shown; broadening dependence is reported, q-mesh convergence is not; no topological invariant. Eq. 5 lacks a factor 2 for λ as printed.

**Claims affected.** E-01–E-05, F-04.

**What would close it.** q-mesh convergence and parity/Z2 analysis.

## Topic 6: Numbers, labels and availability

**What the paper does.** Table S1 and figures; no data or code statement.

**What standard practice requires.** Derived values that recompute, labels that match data, accessible data.

**Assessment.** Gap: Fig. 3(a) and the Fig. 4 300 Oe trace do not match their labels; m*, TF and one propagated error do not recompute; kF has a sign error in its exponent; ref. 51 is dated 1979; no data are available.

**Claims affected.** A-09, B-02, C-01, C-08.

**What would close it.** Corrected figures and table; deposited µSR runs (ISIS) with their identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | propagated uncertainties | departs | A-09, B-02, D-02 |
| P-3 | calibrations described | not enough detail to tell | Topic 2 |
| P-4 | controls and nulls | complies | B-01, C-02; normal-state spectra |
| P-5 | ordinary alternatives tested | departs | C-03, C-09; B-04 |
| P-6 | processing described, fits shown | departs | Topic 1 |
| P-7 | conclusions matched to results | departs | E-05, F-03, F-04 |
| P-8 | independent evidence | complies | C-04: bulk and local probes |
| P-9 | thermodynamic identities | departs | A-06 |
| P-10 | values consistent and recompute | departs | A-09, B-02, D-02 |
| P-11 | figures show what text says | departs | C-01, C-08 |
| P-12 | samples and number stated | not enough detail to tell | Topic 4 |
| P-13 | ZF upper limit | departs | B-02, B-03 |
| P-14 | normal-domain field independent of H | departs | C-05 |
| P-15 | volume fractions fitted | departs | C-04, C-06 |
| P-16 | HC against condensation energy | departs | A-06 |
| P-17 | topological invariant | departs | E-05 |

## Effect on verdicts

No verdict changed.
