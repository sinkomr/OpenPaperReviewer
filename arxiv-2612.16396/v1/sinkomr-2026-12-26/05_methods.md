# Methods deep-dive

## Topic 1: Preparation and replication

**What the paper does.** One batch per condition; 3-18 specimens per batch; mean ± SD within batch (Sec. III.A, Table S1).

**What standard practice requires.** Independent replicate batches to separate a synthesis effect from preparation scatter (unverified judgement).

**Assessment.** Gap. The paper says the errors are within-batch; its conclusions about variables do not carry that. Densities are consistent with the compositions except P99.3 (measured 12.2 against about 15 mg/cm3 implied by 1:0.25:25 TMOS:H2O:MeOH), which is not discussed and could indicate silica loss or swelling.

**Claims affected.** D-01, D-09.

**What would close it.** Three batches at two or three conditions.

## Topic 2: Uniaxial compression

**What the paper does.** Balance and micrometer, specimen in a glass tube under a coverslip, slope over 1-4 % strain, copper-rod compliance check (Sec. III.E).

**What standard practice requires.** Known specimen geometry, plane-parallel ends, stated loading rate, representative curve; [C-001] reports ends and strain rate.

**Assessment.** Sound: compliance check (2 %), exclusion of the seating region is stated, E called apparent. Gap: no diameters (Fig. 1 suggests 7-12 mm), coverslip mass, wall-friction check, balance resolution or curve. Order of magnitude for the softest sample, diameter 11.8 mm: 1-4 % strain on 0.16 kPa is 1.6-6.4 Pa, or 0.17-0.70 mN (18-70 mg on the balance); a 40 mg coverslip (assumed) is a comparable preload.

**Claims affected.** B-01, B-06.

**What would close it.** Curves, geometry, coverslip mass, and a reference specimen of kPa modulus.

## Topic 3: SAXS analysis

**What the paper does.** Power-law fits at 0.1-0.5 nm^-1 (Dm) and 0.9-2 nm^-1 (alpha) (Sec. III.C).

**What standard practice requires.** A stated range over which the slope is constant, preferably a decade [C-006], or a form-factor fit.

**Assessment.** Gap. The vector curves of Figs. 4a and S2 were read from the PDF (axis ticks as calibration). The alpha values mostly recompute. Dm does not: the slope changes continuously across the window, most for batch 1 (2.09 at 0.105-0.2, 2.59 at 0.105-0.5 nm^-1). Low-q trends (B = 3 highest, T = 22 C lowest) survive; differences below about 0.1 do not.

**Claims affected.** C-06, C-07, D-06, D-08.

**What would close it.** Release of I(q), a common window or Teixeira fit, window spread as the error.

## Topic 4: Nitrogen physisorption

**What the paper does.** BET over p/p0 0.05-0.30 on one specimen per batch; error from mass and fit.

**What standard practice requires.** Isotherms and BET consistency checks (unverified judgement).

**Assessment.** Gap: no isotherm or C value; errors exclude specimen-to-specimen scatter. Dpore = 4V/S is correctly presented as a derived descriptor. A 3.7-9.5 nm equivalent solid size follows from S = 288-746 m2/g.

**Claims affected.** C-02, C-03, D-05.

**What would close it.** Isotherms, C values, two or three specimens per batch.

## Topic 5: Consistency of figures and tables

**What the paper does.** Tables IV, V and Figs. 3-7 present the same batches.

**What standard practice requires.** Figures plot the tabulated values.

**Assessment.** Table arithmetic (porosity, Vpore, Dpore) is sound. Departures: batch 1 Dm 2.17 plotted against 2.11; 99.05 % batch at 20.1 instead of 20.9 mg/cm3 in Fig. 3b; D = 5 and 8 d plotted at 4.8 and 8.1 d; literature series mislabelled in Fig. 3a.

**Claims affected.** B-07, C-02, C-06, D-04.

**What would close it.** Regenerate Figs. 3, 5 and 7 from the tables.

## Topic 6: Data availability

**What the paper does.** No data or code statement; specimen table supplied.

**What standard practice requires.** Curves and fit inputs available (unverified judgement).

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit stress-strain, I(q) and isotherm data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and supplement available | departs | Topic 6 |
| P-2 | errors include dominant terms | departs | Topics 1, 3 |
| P-3 | variables separated from batch scatter | departs | claims D-01, D-09 |
| P-4 | processing applied as stated | departs | claim C-07 |
| P-5 | evidence proportional to claims | departs | claims B-05, D-09 |
| P-6 | text, tables, figures agree | departs | Topic 5 |
| P-7 | sample sizes for trends | departs | claims B-03, B-05 |
| P-8 | specimen geometry and preload | not enough detail to tell | Topic 2 |
| P-9 | stress-strain curve shown | departs | Topic 2 |
| P-10 | fractal range adequate | departs | Topic 3 |
| P-11 | BET range justified | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
