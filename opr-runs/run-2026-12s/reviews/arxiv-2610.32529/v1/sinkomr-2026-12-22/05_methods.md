# Methods deep-dive

## Topic 1: XPS depth analysis

**What the paper does.** Surface and one sputtered depth on a duplicate 0 s/60 s pair; normalised spectra, no fits or atomic fractions (Fig. 2).

**What standard practice requires.** Peak fits, stated charge reference, atomic fractions, more than one depth (unverified judgement).

**Assessment.** Gap. The surface Nb2O5 signal is clear. Bulk equality and low oxygen content are not quantified, and the areas as plotted give interior O/N about 1.2 (reviewer integration).

**Claims affected.** A-04, A-08, A-10, A-11.

**What would close it.** Atomic-fraction table and depth profile on the transport chips.

## Topic 2: GIXRD and XRR

**What the paper does.** Background-subtracted, smoothed GIXRD (Fig. 1); XRR thicknesses quoted from unpublished [23].

**What standard practice requires.** Widths and thicknesses with uncertainties and models (unverified judgement).

**Assessment.** Sound for phase identification; gap for crystallite sizes and thickness.

**Claims affected.** A-05, A-06, A-07.

**What would close it.** Unsmoothed patterns, XRR curves and fits.

## Topic 3: Device comparison and controls

**What the paper does.** One 500 nm wire per dose, each on its own chip, etched individually for 49, 80, 72, 70 s (Sec. II A).

**What standard practice requires.** Matched processing and replicated controls, since edge damage (studied after Ar ion milling) changes the critical current of NbN strips [C-003].

**Assessment.** Gap. The single untreated wire had the shortest etch. Treatment and etch history are confounded, and device scatter is unmeasured (Hall bar Tc 11.55 K against wire 12.13 K).

**Claims affected.** B-02, C-01, C-06, D-01, D-03, D-06.

**What would close it.** Several treated and untreated bridges on one chip in one etch.

## Topic 4: Switching-current fits and depairing analysis

**What the paper does.** KL closed form with Tcfit from near-Tc points; Jsw(0) free; Eq. (3) with one D, beta0 = 2.0, optical resistivity.

**What standard practice requires.** Residuals shown, inputs measured on the same film, propagated uncertainty. The prefactor agrees with [C-002].

**Assessment.** Arithmetic sound (Tables I, II recompute; xi, lambda, D reproduce). Gaps: A_0s departs from its fit by up to about 23% [Fig. 3a]; no uncertainty on eta; D from [8], on sapphire, is 0.32 cm2/s [C-001], although the paper's D comes from a matched film; the "systematic band" of Appendix A is missing.

**Claims affected.** C-02, C-03, C-11.

**What would close it.** Bc2 per film, residual plots, an uncertainty budget.

## Topic 5: Mechanism estimates

**What the paper does.** Excludes disorder by a 0.06 K extrapolation and geometry by temperature dependence; argues xi is small against d.

**What standard practice requires.** Stated inputs and a model calculation.

**Assessment.** Gap: the 0.06 K estimate cannot be checked from the stated numbers, xi/d is about 0.35, and edge damage is not addressed.

**Claims affected.** B-06, D-01, D-02, D-03, D-04.

**What would close it.** A bilayer or edge-band calculation compared with the data.

## Topic 6: Availability and unpublished inputs

**What the paper does.** No data or code statement; thickness, optical resistivity and Drude results rest on unpublished [23].

**What standard practice requires.** Data deposited or described.

**Assessment.** Gap.

**Claims affected.** A-07, B-01, B-03, B-09.

**What would close it.** Release of [23] or of the XRR and ellipsometry data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | Topics 2, 4 |
| P-3 | Controls and alternatives | departs | Topic 3; C-06 |
| P-4 | Processing described and robust | not enough detail to tell | Topic 2 |
| P-5 | Conclusions match results | departs | C-10; D-06 |
| P-6 | Internal consistency of values | departs | A-02, B-06, C-08, C-10 |
| P-7 | Independent devices per condition | departs | Topic 3 |
| P-8 | XPS fits and atomic fractions | departs | Topic 1 |
| P-9 | More than one XPS depth | departs | Topic 1 |
| P-10 | XRR model and uncertainty | departs | Topic 2 |
| P-11 | Depairing inputs from same film | departs | Topic 4 |
| P-12 | Matched etch and edges | departs | Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
