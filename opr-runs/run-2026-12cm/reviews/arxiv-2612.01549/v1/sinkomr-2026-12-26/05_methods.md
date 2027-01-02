# Methods deep-dive

## Topic 1: Purification of the carbon dots

**What the paper does.** Centrifugation at 3000 rpm and 0.22 µm filtration (Sec. 2.2), after microwaving biomass powder with NH4OH and, for two samples, 1 g of citric or ascorbic acid in 50 mL.
**What standard practice requires.** Removal of small molecules by dialysis or ultrafiltration, since bottom-up syntheses from molecular precursors form fluorescent by-products (shown for citric acid with urea or ethylenediamine) [C-006].
**Assessment.** Gap. A 0.22 µm membrane passes molecules and ions, so PL, UV-Vis, FTIR and germination results describe the whole reaction liquor.
**Claims affected.** B-03, B-05, B-11, B-16, C-01, C-03, E-03, G-01.
**What would close it.** Dialysis, with the dialysate measured too, and an acid plus ammonia blank processed without biomass.

## Topic 2: Photoluminescence

**What the paper does.** One excitation (350 nm), arbitrary units, two-Gaussian fits in wavelength (Figs. 2, 3).
**What standard practice requires.** Absorbance-matched comparison or quantum yield [C-001]; fits in photon energy.
**Assessment.** Gap. Concentration and absorbance are not given. Fig. 2b disagrees with Fig. 2d and 3b for CDs-CA. No excitation-dependence data, although the introduction frames the study around excitation-dependent emission.
**Claims affected.** B-05 to B-17.
**What would close it.** Quantum yields, excitation-emission maps, and the raw files.

## Topic 3: Raman deconvolution

**What the paper does.** Five-component fits, one spectrum per sample shown (Fig. 6, Table 1).
**What standard practice requires.** Stated line shapes and constraints, uncertainties, several spots. This is reviewer judgement.
**Assessment.** Gap. Plotted areas do not give the tabulated CDs-AA ratio (D-01) or positions (D-02). The CDs-AA spectrum is visibly noisier.
**Claims affected.** D-01, D-02, D-04, D-05.
**What would close it.** Fit reports and replicate spectra.

## Topic 4: FTIR processing

**What the paper does.** Absorbance conversion, polynomial baseline, Gaussian fits, ORB:total ratio (Sec. 3.2). The conversion A = 2 − log10(T%) is correct.
**What standard practice requires.** A stated normalisation and reference, the full fits, and replicate uncertainty. ATR intensities depend on contact and concentration.
**Assessment.** Gap. The normalisation of Fig. 5c,e is undefined, and only the 1500-1800 cm-1 fits are shown.
**Claims affected.** C-02, C-04, C-06, C-07.
**What would close it.** Full-range fits with a table of areas.

## Topic 5: Particle sizing

**What the paper does.** TEM with circled particles and histograms (Fig. 4).
**What standard practice requires.** Particle number, integer counts, lattice evidence for dot identity.
**Assessment.** Gap: non-integer counts, about 15 particles for CDs by the histogram sum, exchanged SD values.
**Claims affected.** A-03, A-04, A-05, B-15.
**What would close it.** Raw diameters and HRTEM.

## Topic 6: Germination assay and statistics

**What the paper does.** Water control, four doses, three materials, three dishes, 5 days (Sec. 2.5, Table 2, Fig. 7). The water control, dose series and tabulated RSG, RRG and GI are sound in design, and the arithmetic reproduces.
**What standard practice requires.** Consistent seed numbers, spread on every quantity, a test against control, a cited criterion. No precursor or acid controls here (reviewer judgement).
**Assessment.** Gap: 30 versus 25 seeds; means ending in .5; no test; error-bar type unstated. The control radicle length is given as 113.0 (mm in Fig. 7) after 5 days in a 90 mm dish; this is possible only for curled roots and is worth confirming, including units.
**Claims affected.** E-02 to E-07.
**What would close it.** Per-dish data and a stated analysis.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | no statement |
| P-2 | Uncertainties and calibration | departs | Topics 2-5 |
| P-3 | Controls and blanks | departs | Topic 1; water control present in Topic 6 |
| P-4 | Processing stated and shown | departs | Topics 3, 4 |
| P-5 | Evidence in proportion | departs | B-16, C-05, G-02 |
| P-6 | Internal consistency | departs | A-04, B-06, B-08, D-01, D-02, E-02, E-05 |
| P-7 | Sample size and tests | departs | Topics 5, 6 |
| P-8 | Matched absorbance or quantum yield | departs | Topic 2 |
| P-9 | Removal of by-products | departs | Topic 1 |
| P-10 | Robustness of Raman ranking | departs | Topic 3 |
| P-11 | GI spread, criterion, seed numbers | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
