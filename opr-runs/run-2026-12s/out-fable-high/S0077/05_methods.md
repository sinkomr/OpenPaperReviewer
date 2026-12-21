# Phase 5: Methods deep-dive

Nine topics. Numbers marked "reviewer's estimate" were computed in this review from values the paper prints or plots; their inputs and reading uncertainties are given.

## Topic 1: Crystals, composition and sample identity

**What the paper does.** Self-flux growth from a feed with Fe:Ni = 0.67:0.33 (p. 3); EDXS on "a few randomly selected crystals" giving Fe:Ni:Ga:Te = 26:23.2:16.7:34.1 and "x = 0.45 ± 0.02"; one set of elemental maps (Fig. 1b); one out-of-plane XRD scan (Fig. 1c). Magnetic measurements "on single crystals of Ni0.45FGT" (p. 3).

**What standard practice requires.** The number of crystals analysed and their spread; which crystal each magnetic measurement used, with its mass and orientation; for a claim about single-spin against cluster freezing, some information on homogeneity below the micrometre scale.

**Assessment.** Gap. The growth recipe and instruments are described fully enough to repeat, and the composition is measured, not assumed, which matters because it differs from the feed by more than a third. Missing: the number of crystals and the spread (the quoted averages give x ≈ 0.47, A-01); whether Figs. 2 to 11 come from one crystal; any structural information beyond (00l) reflections (no lattice parameters, no in-plane scan). In a series where TC and the magnetic state change steeply with x [C-008], a spread of ±0.02 in x between crystals could shift Tf by kelvins, so sample identity matters for every cross-figure comparison below.

**Claims affected.** A-01, A-02, D-02, E-07, F-01.

**What would close it.** A table of per-crystal compositions; a statement of which crystal (mass, dimensions, orientation) gave each figure.

## Topic 2: dc magnetometry: field direction, demagnetization and consistency between figures

**What the paper does.** M(T) at 50 Oe, M(H) at 5 K, 1/χ at 1 T in a SQUID-VSM (p. 3). The field direction relative to the plate is not stated. Magnetization is given per gram.

**What standard practice requires.** The field direction for an anisotropic layered crystal; a demagnetization estimate when the susceptibility is large; the procedure used to set a 50 Oe field and a true zero field in a superconducting magnet after high-field runs; the same magnitude for the same state wherever it is plotted. The sum rule M_TRM + M_ZFC = M_FC is used as a consistency check in the cited literature [C-001].

**Assessment.** Gap.

- Demagnetization (reviewer's estimate). Peak χ = 0.555/50 = 0.0111 emu g⁻¹ Oe⁻¹. Density from formula mass 496.3 g/mol, Z = 2, a = 3.986 Å, c ≈ 15.9 Å [C-008]: ρ ≈ 7.5 g/cm³ (±3 %). So χ_vol ≈ 0.083 emu cm⁻³ Oe⁻¹ and 4πχ_vol ≈ 1.05. For a 4 × 3 × 0.1 mm plate with the field along c, N ≈ 0.95 (oblate-spheroid approximation) and the largest apparent magnetization is H/(4πNρ) = 50/(4π × 0.95 × 7.5) ≈ 0.56 emu/g, equal to the observed maximum (0.555). For an in-plane field N ≈ 0.02 to 0.03 and the correction is 2 to 3 %. If the field was along c, the height and shape of the maximum in Fig. 2 are set largely by sample shape; the paper does not allow the reader to tell.
- Consistency between figures (read from the plots, ±0.005 emu/g unless stated):

| State (50 Oe) | M(T) curves, Fig. 2 (also Figs. 4, 7, 8) | Relaxation figures |
|---|---|---|
| ZFC, 5 K | ≈ 0.075 | 0.043 to 0.047 after up to 15 000 s (Fig. 5a) |
| ZFC, 20 K | ≈ 0.22 | 0.28 at start, 0.34 after 6000 s (Figs. 9a, 10b, 11) |
| FC, 20 K | ≈ 0.40 | M_ZFC + M_TRM = 0.278 + 0.262 = 0.54 at start; 0.340 + 0.202 = 0.54 after 6000 s (Fig. 9) |
| 30 K | FC ≈ 0.47, ZFC ≈ 0.45 | 0.55 to 0.57 (Fig. 11) |

  The relaxation runs at 20 and 30 K sit 20 to 40 % above what the M(T) curves and the sum rule allow, and the 5 K relaxation run sits 40 % below. The sum M_ZFC + M_TRM is constant in time, as it should be, at a value near the peak of Fig. 2 and not near its FC value at 20 K. Different crystals, a different field direction, or a different actual field would each produce this; none is stated.
- What is sound: the reference ZFC and FC curves reproduce between Figs. 2, 4, 7 and 8 to within the line width, and the memory and reference runs of Fig. 8 agree to 0.002 emu/g away from the dips.

**Claims affected.** B-01 (note only), D-02, E-07 (note only), F-01.

**What would close it.** The field direction for every figure; the sample used; the magnet-reset procedure before low-field and zero-field steps; M(T) and relaxation data from the same mounting.

## Topic 3: ac susceptibility and dynamic scaling

**What the paper does.** χ′(T) at seven frequencies from 1 to 999 Hz with a 2 Oe drive (Fig. 3a), in emu/Oe; Tf(f) plotted in Fig. 3(c); Mydosh parameter from the two end frequencies; a linear fit of log τ against log t (Eq. 2, Fig. 3b); a linear Vogel-Fulcher plot (Eq. 4, Fig. 3c). χ″ is not shown. No dc bias field was applied.

**What standard practice requires.** A stated procedure and uncertainty for Tf(f); TSG, fitted or fixed, with its value; uncertainties of τ0 and zν that include their dependence on TSG; a stated choice of free and fixed parameters in the Vogel-Fulcher fit, and a criterion if the two laws are compared [C-011]; parameter windows applied only to values known to better than the window width [C-013].

**Assessment.** Gap, and the one with the largest effect on the paper's classification.

- The total shift is 0.98 K, about two temperature steps of the data near the maximum (0.5 K). The plotted Tf values are given to 0.05 K with no stated procedure.
- TSG is not reported. From the abscissae of Fig. 3(b) and the ordinates of Fig. 3(c) it lies between 45.2 and 45.5 K, and the two panels cannot be mapped onto each other with one TSG to better than about 0.1 K in Tf.
- The stated τ0 and zν do not reproduce the line in Fig. 3(b) (C-05, C-06).
- Reviewer's sensitivity test: least-squares fit of Eq. 2 to the seven Tf values read from Fig. 3(c), for fixed TSG.

| TSG (K) | zν | τ0 (s) |
|---|---|---|
| 45.2 | 12.5 | 2 × 10⁻²⁰ |
| 45.5 | 10.2 | 4 × 10⁻¹⁸ |
| 45.8 | 7.9 | 2 × 10⁻¹⁵ |
| 46.0 | 6.3 | 2 × 10⁻¹³ |
| 46.2 | 4.5 | 6 × 10⁻¹¹ |

  The residual sum of squares changes little across the table (0.56 to 0.39 in log τ units squared), so the data do not select TSG. The stated zν = 8.1 corresponds to TSG ≈ 45.8 K and the stated τ0 to TSG ≈ 46.0 K; no single TSG gives both. With TSG fixed at 45.5 K, random errors of ±0.05 K on Tf move log τ0 by about ±1 and zν by about ±0.7 (Monte Carlo, 4000 draws).
- The Vogel-Fulcher plot fixes f0 at 1/τ0, which is not stated; its parameters inherit the uncertainty of τ0 (C-08).
- What is sound: seven frequencies over three decades is the usual coverage for this instrument; the frequency dependence below the maximum is plain in the raw curves; the Mydosh parameter is reproducible from Fig. 3(c).

**Claims affected.** C-03, C-05, C-06, C-07, C-08, C-10, C-11, F-01.

**What would close it.** χ′ and χ″ on a finer temperature grid; a table of Tf(f) with uncertainties; a three-parameter power-law fit with confidence regions; extension to lower and higher frequencies.

## Topic 4: Curie-Weiss analysis

**What the paper does.** Fits 1/χ at 1 T to a modified Curie-Weiss law with free χ0 (p. 4, Fig. 2 inset); data extend to about 350 K.

**What standard practice requires.** The fit range, and a check that θCW and C are stable against it.

**Assessment.** Gap, minor. The fit line follows the data above about 120 K and the constants reproduce the plotted values (B-04). The range is not stated and the bracketed uncertainties are statistical. The sign and approximate size of θCW are robust.

**Claims affected.** B-04; B-05 is unaffected.

**What would close it.** The fit range and the result for two other ranges.

## Topic 5: Relaxation, aging and the relaxation-rate curves

**What the paper does.** ZFC relaxation at 5 K for tw = 100, 5000 and 3000 s (Fig. 5); stretched-exponential fits; S(t) for tw = 3000 s only; TRM decays at three temperatures and two fields with the W(t) analysis (Fig. 6).

**What standard practice requires.** Relaxation rates derived from the measured data by a stated procedure, for a set of waiting times on one sample, to show that the characteristic time follows tw [C-005], [C-001]; fit uncertainties.

**Assessment.** Gap. The relaxation curves themselves are of good quality (scatter about 0.2 % of M over 15 000 s) and the fits follow them. The aging analysis does not use that quality: S(t) is shown for one tw, has no scatter, and matches the derivative of the fitted function (D-04); the fitted τ is about 3000 s for all three waiting times (D-05). The W(t) analysis is reproducible from Fig. 6, but covers only 0.11 to 0.33 Tf and a factor of two in field (D-07).

**Claims affected.** D-02, D-04, D-05, D-07, D-08.

**What would close it.** S(t) from the data for at least three waiting times; n(T) up to near Tf.

## Topic 6: FC and ZFC memory protocols

**What the paper does.** FC cooling with zero-field halts of 1.5 h at three temperatures, then warming (Fig. 7). ZFC cooling with 2.5 h stops at 10 and 25 K, field applied at 3 K, measurement on warming, compared with a reference ZFC run (Fig. 8).

**What standard practice requires.** A ZFC stop protocol, which independent moments fail, with a reference run under the same conditions [C-001], [C-002].

**Assessment.** Sound. The paper states that FC memory is not specific and then does the ZFC test; the dip at 25 K is about 5 % of the signal against a run-to-run mismatch of about 0.5 %. This is the strongest measurement in the paper. A repeat on a second crystal and the cooling rate of the "rapid" cooling are not given.

**Claims affected.** E-01, E-02, E-03, E-04 (all Supported).

**What would close it.** Nothing is needed for the claims made.

## Topic 7: Temperature cycling as a test between models

**What the paper does.** Relaxation at 20 K interrupted for 6000 s at 10 K (with and without a field change) or at 30 K, in ZFC and field-off modes (Figs. 9 to 11), following Ref. [63]; reads the asymmetry as favouring the hierarchical model.

**What standard practice requires.** An observable on which the two models differ; in the spin-glass literature, small temperature steps with an effective-age analysis [C-005]; a control showing that the effect is absent where the model says it should be.

**Assessment.** Gap. The measurements are clean and the asymmetry is real. As a test it has no discriminating power: non-interacting particle models reproduce every curve of this protocol [C-001], [C-002], [C-003], [C-004], and the step of 10 K is 0.22 Tf in a range where M itself changes by tens of per cent with temperature.

**Claims affected.** E-08, E-09.

**What would close it.** Cycles of a few per cent of Tf with effective-age analysis, in ac susceptibility or TRM.

## Topic 8: Uncertainties and replication

**What the paper does.** Gives uncertainties for x and for the Curie-Weiss constants only. Every dynamic parameter (δTf, τ0, zν, T0, Ea, β, τ, n) is a bare number. One composition; the number of crystals measured magnetically is not stated; no measurement is reported as repeated.

**What standard practice requires.** An uncertainty for each quantity that a conclusion rests on, and at least a statement of how many samples were measured.

**Assessment.** Gap. For the observations (maximum, bifurcation, frequency shift, memory) the signals are large and the lack of error bars changes nothing. For the classification as canonical it is decisive, because the classification consists of placing fitted numbers inside windows.

**Claims affected.** C-03, C-05, C-06, C-08, C-10, C-11, D-02, D-07.

**What would close it.** Uncertainties from the fits including parameter correlations, and one repeat of the ac measurement on a second crystal.

## Topic 9: Availability of data and code

**What the paper does.** Makes no statement; there is no supplementary material and no ancillary file on the listing.

**What standard practice requires.** The data behind the main figures in a repository, or a reason why not.

**Assessment.** Gap. The questions raised under Topics 2, 3 and 5 could be answered at once from the raw Tf(f) table and the relaxation files.

**Claims affected.** None directly.

**What would close it.** Deposit of the M(T), χ′(T, f), χ″(T, f) and M(t) data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topics 3, 4, 5; C-05, C-08, B-04, D-04 |
| P-3 | Uncertainty on each quantity | departs | Topic 8; A-01, B-04, C-03, C-05, C-06, C-08, D-02, D-07 |
| P-4 | Uncertainty carried through | departs | C-10 |
| P-5 | Calibration, field setting, mass | not enough detail to tell | Topic 2 |
| P-6 | Control where effect absent | complies for ZFC memory; departs for aging and cycling | Topic 6; D-05, E-09 |
| P-7 | Alternatives tested | departs | C-02, D-08, E-09, F-01 |
| P-8 | Processing steps described | departs | Topics 3, 5; C-01, C-03, D-04 |
| P-9 | Raw data beside processed | complies for χ′(T) and M(t); departs for S(t) | Fig. 3(a), Fig. 5(a); D-04 |
| P-10 | Robust to processing choices | departs | Topic 3; B-04, C-05, C-08 |
| P-11 | Tier-3 evidence | not applicable | no tier-3 claim |
| P-12 | Independent lines of evidence | complies for glassy freezing; departs for "canonical" | C-02, E-03, C-11, F-01 |
| P-13 | Conclusions match results | departs | C-11, E-09, F-01 |
| P-14 | Values beyond limits | complies; χ(Tf) ≈ 74 C/Tf is large but not beyond a limit | F-01; Topic 2 |
| P-15 | Same values everywhere | departs | Topic 2; D-02, E-07 |
| P-16 | Numbers recomputable | departs for τ0 and T0; complies for δTf, α, Ea/kBT0, C | A-01, C-03, C-05, C-08, C-09, C-10 |
| P-17 | Figures show what text says | departs for Fig. 3(b) | C-05; A-02 |
| P-18 | Separate measurements, separate data | complies | E-02; Topic 2 |
| P-19 | Number of samples | departs | Topics 1, 8; A-01 |
| P-20 | Analysis choices disclosed | departs | Topics 3, 5 |
| P-21 | Scatter fits measurement | departs for S(t) | D-04 |
| P-22 | Field direction, demagnetization | not enough detail to tell | Topic 2; B-01 |
| P-23 | Scaling-fit disclosure | departs | Topic 3; C-05, C-06, C-08 |
| P-24 | Windows sourced and applied | complies on sourcing; departs on application | C-04, C-07, C-10, C-11 |
| P-25 | Aging over several tw | departs | Topic 5; D-05 |
| P-26 | ZFC + TRM = FC | departs across figures | Topic 2; E-07 |
| P-27 | Memory test that SPM fails | complies | Topic 6; E-04 |
| P-28 | Cycling can discriminate | departs | Topic 7; E-09 |
| P-29 | n over relevant range | departs | Topic 5; D-07, D-08 |

## Effect on verdicts

No verdict changed. The methods review supports the Phase 3 verdicts as written; the cross-figure inconsistencies of Topic 2 are recorded as notes on B-01 and E-07 and as part of the Minor finding on D-02.
