# Methods

## Topic 1: Samples and characterization

**What the paper does.** Slow-cooled, quenched mosaic crystals; PXRD, EDX, SEM (p. 2).

**What standard practice requires.** Composition of the measured material and identification of which pieces went into which measurement.

**Assessment.** Sound for structure and phase purity. Gap: no EDX composition, no sample identifiers; "mosaic crystals", "few crystals" and "single crystals" (Fig. 2 caption) are used for the µSR sample.

**Claims affected.** A-04, A-05, E-02

**What would close it.** Report composition and list pieces per technique.

## Topic 2: Resistivity and mean free path

**What the paper does.** Four-probe R(T) on one crystal; Drude l with unstated kF and ρ0.

**What standard practice requires.** Stated inputs and a geometry factor; ρ(300 K) here (73 µΩcm) is 2–3 times that implied by ref. 18 (23–30 µΩcm) [C-002].

**Assessment.** Gap: the absolute resistivity and so l are uncertain.

**Claims affected.** A-03, E-01

**What would close it.** State geometry, kF, ρ0.

## Topic 3: ac susceptibility

**What the paper does.** One curve at 71.93 Hz, said to be at 0.12 GPa.

**What standard practice requires.** Instrument, drive amplitude, pressure calibration.

**Assessment.** Gap: none of these is described; Methods does not mention ac susceptibility or pressure.

**Claims affected.** B-01, B-03

**What would close it.** Describe the measurement; repeat at ambient.

## Topic 4: TF-µSR lineshape analysis

**What the paper does.** Three Gaussian components; second moment minus σnm (Eqs. 3–5), MUSRFIT.

**What standard practice requires.** Component asymmetries, background fraction, σnm and goodness of fit.

**Assessment.** The method is standard and Fig. 2b, c show a good time-domain fit. Gap: none of the component parameters is given. Eqs. 3 and 4 write sums over i = 0..3 for three components.

**Claims affected.** C-01, C-06

**What would close it.** Tabulate components and volume fraction.

## Topic 5: Field dependence and λ, Hc2

**What the paper does.** Eq. 6 fitted to σsc(H) at each T.

**What standard practice requires.** Use within the stated κ range [C-001], residuals and χ².

**Assessment.** Eq. 6 is stated for κ ≥ 5; the sample has κ ≈ 1. A numerical Ginzburg-Landau solution made for this review shows the error is −5 % to +7 % for b = 0.34–0.9, so λ and Hc2 barely move. The misfit remains (residuals to about 0.2 µs⁻¹). Fig. 3b has points at 17.5 and 22.5 mT that appear in neither Fig. 2d nor the list of fields; the 22.5 mT zero lies above the fitted Hc2.

**Claims affected.** C-06, C-07, C-08

**What would close it.** Show every fit and all data.

## Topic 6: Gap analysis

**What the paper does.** Dirty-limit α-model fit to 10 points (Eq. 7).

**What standard practice requires.** Data low enough in T/Tc and precise enough to separate models; stated Tc [C-012].

**Assessment.** The dirty limit is reasonable (l/ξ0 ≈ 0.15 with ξ0 = 1.8 µm). Gap: Eq. 7 is misprinted, Tc unstated, no alternative fitted.

**Claims affected.** D-01 to D-05

**What would close it.** Fit alternatives; state Tc.

## Topic 7: ZF-µSR

**What the paper does.** Two spectra, Kubo-Toyabe times exponential.

**What standard practice requires.** Fitted rates and a bound.

**Assessment.** Sound design (true zero field, two temperatures); gap: no numbers.

**Claims affected.** C-04

**What would close it.** Quote σZF and λ with errors.

## Topic 8: Data, labels and availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data for headline results.

**Assessment.** Gap. Labels: "Pm–31" for P-3m1 in Fig. 1a; λ⁻² axis unit µm⁻¹ in Fig. 3a; repeated tick label "0.01" in Fig. 3d; "upper inset of the Fig. 3(a)" does not exist; H2 for Hc2 in the ξ formula. The literature λ(0) for clean PdTe2 from a tunnel-diode fit is about 220 nm [C-015] against 130 nm here; such fits fix λ(0) weakly, so this is a note.

**Claims affected.** all

**What would close it.** Deposit raw spectra; fix labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and detail available | departs | Topic 8 |
| P-2 | uncertainties carried through | departs | C-05, F-01 |
| P-3 | comparison without the effect | departs | Topic 7; E-02 |
| P-4 | processing repeatable | not enough detail to tell | Topic 4 |
| P-5 | evidence in proportion | departs | D-01, E-03 |
| P-6 | internal consistency | departs | D-03, D-04, F-03 |
| P-7 | sample count and scatter | not enough detail to tell | Topic 1 |
| P-8 | formula within range | departs | Topic 5; C-06 |
| P-9 | full gap against dirty nodal | departs | D-01 |
| P-10 | volume fraction reported | departs | C-01; Topic 4 |
| P-11 | ZF bound | departs | C-04 |
| P-12 | mean free path inputs and threshold | departs | E-01 |

## Effect on verdicts

No verdict changed.
