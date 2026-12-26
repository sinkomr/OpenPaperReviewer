# Phase 5: Methods

## Topic 1: Creep measurement and viscosity

**What the paper does.** DMA creep on ribbons, 100 ± 5 MPa, ≈ 9 h, new sample per test, η = σ/(3ε̇) (§3). Lines fitted to η(t) (Fig. 1).

**What standard practice requires.** A stated fit window and residuals, replicates, a linear-stress check, and separation of anelastic strain. No benchmark source was opened, so this is unverified judgement.

**Assessment.** Gap. Lines appear to start near 10⁴ s; several curves bend below them late (B-02). One tabulated slope disagrees with its plotted line (B-07). Cu49Hf42Al9 is not shown (B-03). These affect ∆S/kB at the 0.1–0.3 level.

**Claims affected.** B-02, B-03, B-07.

**What would close it.** Fit windows, residuals, replicate runs and the missing panel.

## Topic 2: Shear modulus

**What the paper does.** Room-temperature G0 by RUS; G(t) at temperature by EMAT (§3); Fig. 2 for one glass.

**What standard practice requires.** Uncertainties on G0 and the fit parameters C and θ.

**Assessment.** Sound for the use made of it: only ln G0 enters Eq. 15, and a 10% change is 0.1 kB (B-06). The kinetic data do not enter the result, so they add no independent support to ∆S.

**Claims affected.** B-04, B-05, D-04.

**What would close it.** State that the EMAT data are illustrative, or use them.

## Topic 3: The activation-parameter extraction

**What the paper does.** ∆S/kB = A/kB − ln f0 − ln t0 − ln(B/G0) (Eq. 15).

**What standard practice requires.** ∆H and the prefactor determined from data that can separate them, with the temperature dependence of ∆H handled; [35] does this for another process [C-001].

**Assessment.** Gap, and the decisive one. One measured number per state (B/G0) cannot fix both ∆H and ∆S; A supplies ∆H. A is defined for linear heating and applied to an isothermal hold (A-09).

Budget (derivation by this review; each input varied alone, with t0 = 630 s):

| Input changed | Effect on every ∆S/kB |
|---|---|
| f0: 10¹² → 2.5×10¹² Hz | −0.92 |
| f0: 10¹² → 10¹³ Hz | −2.30 |
| f0: 10¹² → 10¹⁴ Hz | −4.61 |
| t0: 630 → 60 s | +2.35 |
| t0: 630 → 6300 s | −2.30 |
| A: ±5% | ±1.84 |
| A: 3.17 → 3.1×10⁻³ eV/K | −0.81 |
| G0: −10% | −0.11 |

The table's spread across states, about 3 kB, comes from B/G0; the zero comes from the inputs.

**Claims affected.** A-07 to A-10, C-06, C-10, C-11, C-13, D-02, D-03, D-06.

**What would close it.** Isothermal rates at several temperatures or ageing times with ∆H determined independently, or calibration of Eq. 15 on a system of known activation parameters.

## Topic 4: Uncertainty and replication

**What the paper does.** σ ± 5 MPa; "±0.1 GPa" on B; R ≥ 0.97. None on G0, t0, A, f0 or ∆S. Replicates not stated.

**What standard practice requires.** Uncertainties propagated to derived quantities (JCGM 100:2008, not opened in this run).

**Assessment.** Gap. The measurement errors are probably small beside the input choices of Topic 3.

**Claims affected.** B-07, C-06, C-10.

**What would close it.** An error budget including A, f0 and t0.

## Topic 5: Internal consistency and availability

**What the paper does.** Compositions differ between §3 and Table 1 (Pd40Cu30Ni10P20 vs Pd40Cu40Ni10P20, which sums to 110; Zr50Cu34Ag8Al8 vs Zr50Cu40Ag4Al6). Table 1 caption t0 = 100 s vs 630 s. f0* = 3×10¹⁸ s⁻¹. Three Zr-Cu B/G0 entries do not equal B/G0. [12] and [35] are one paper. No data or code statement.

**What standard practice requires.** One value and one sample list throughout.

**Assessment.** Gap: correctable errors that do not by themselves change the conclusions.

**Claims affected.** C-02, C-03, B-03.

**What would close it.** Corrections and deposit of the creep curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 5 |
| P-2 | Samples and values agree | departs | Topic 5; B-03, C-02, C-03 |
| P-3 | Derived numbers recompute | departs | C-06, B-07 |
| P-4 | Figures match text | departs | B-02, B-03 |
| P-5 | Control or null | departs | A-10 |
| P-6 | Alternatives tested | departs | A-10, C-10 |
| P-7 | Independent support | departs | A-07, D-03 |
| P-8 | Conclusions match results | departs | C-07, C-09, D-04 |
| P-9 | Fit windows and processing | not enough detail to tell | Topic 1 |
| P-10 | Replicates | not enough detail to tell | Topic 4 |
| P-11 | Uncertainty to ∆S | departs | Topic 4 |
| P-12 | Calibration | not enough detail to tell | Topic 4 |
| P-13 | Anelastic and stress-linearity | not enough detail to tell | Topic 1 |
| P-14 | Sensitivity to f0 | departs | Topic 3 (dependence stated, not tabulated) |
| P-15 | T-dependence of ∆H | departs | Topic 3; A-10 |

## Effect on verdicts

No verdict changed.
