# Methods deep-dive

## Topic 1: XAS with line-fitting iPFY

**What the paper does.** iPFY on a cleaved crystal at 300, 150 and 20 K with a CoO energy reference (Sec. 2).

**What standard practice requires.** A bulk-sensitive, saturation-free measure [C-007]; for Ba compounds, separation of the emission lines [C-006].

**Assessment.** Sound in choice and calibration. Gap: no emission spectra, fit residuals, number of scans or normalization are shown.

**Claims affected.** B-01, B-02.

**What would close it.** Emission fits and raw scans.

## Topic 2: Distortion sensitivity

**What the paper does.** Visual comparison of temperature dependence with D3d and D4h calculations at ±100 meV (Figs. 2–4).

**What standard practice requires.** A numerical comparison with uncertainties over sign and magnitude, using polarization dependence where possible [C-006].

**Assessment.** Gap. The reviewer's extraction (group C) shows that only the negative-sign cases separate from cubic, mainly D3d, and mainly at the 778.5 eV feature. The 300 K LV data are recorded but not shown; with a random distribution of distortion axes its linear dichroism would average out, so it tests only a uniform distortion. The orientation and polarization used for the distorted calculations are not stated. The underlying strength is that three temperatures were measured and the trigonal −100 meV case is disfavoured at the highlighted feature.

**Claims affected.** C-08, C-09, E-05.

**What would close it.** Difference spectra with errors; fit of Δ and its distribution.

## Topic 3: XMCD and moments

**What the paper does.** σ+/σ− at 6 T, 30 and 150 K; calculation with an adjusted exchange field (Sec. 4).

**What standard practice requires.** Amplitude comparison with polarization degree and geometry accounted for, or sum rules [C-005].

**Assessment.** Gap: no sum rules, polarization degree, field reversal or scan statistics; 150 K signal at noise. Using one stated effective parameter for the partial polarization is transparent.

**Claims affected.** D-04, D-05.

**What would close it.** Sum-rule m_L/m_S with errors; thermal moment from the model at 6 T, 30 K compared with bulk M.

## Topic 4: Model parameters

**What the paper does.** Hartree–Fock Slater integrals at 75 %, LDA hybridization scaled to 80 %, U and Δ from literature, all listed (Sec. 2, ref. [30]).

**What standard practice requires.** Stated sources and sensitivity.

**Assessment.** Listing the parameters and stating the scaling is sound. Gap: the source for U and Δ does not cover Co2+ [C-002]; no sensitivity or fit for 10Dq; Jeff undefined.

**Claims affected.** B-03, C-03, E-02, E-07.

**What would close it.** Correct citation; sensitivity table; operator definition.

## Topic 5: Sample characterization and data availability

**What the paper does.** Single-crystal and powder XRD (appendix); data deposit cited.

**What standard practice requires.** Composition check on the measured crystal; open data.

**Assessment.** Structure well characterized. Gap: refined Co occupancy differs from nominal and no chemical analysis is given. The data DOI could not be opened from this run; no code or input files are stated.

**Claims affected.** A-04, A-05.

**What would close it.** EDX or ICP; deposit of Quanty input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | not enough detail to tell | Topic 5 |
| P-2 | Uncertainties carried through | departs | E-07; Topic 4 |
| P-3 | Controls and nulls | departs | D-05; Topic 3 |
| P-4 | Alternatives tested | departs | C-09, D-04 |
| P-5 | Processing described | not enough detail to tell | Topic 1 |
| P-6 | Conclusions match results | departs | C-09, E-05 |
| P-7 | Independent evidence | departs | E-05; Topic 3 |
| P-8 | Values consistent | departs | A-05, D-03, E-01, E-02 |
| P-9 | Figures show what text says | complies | C-05 |
| P-10 | Sample and scan numbers | departs | Topics 1, 3 |
| P-11 | iPFY decomposition shown | departs | B-01; Topic 1 |
| P-12 | Quantitative distortion comparison | departs | C-09; Topic 2 |
| P-13 | Quantitative XMCD | departs | D-05; Topic 3 |
| P-14 | Parameter sources and sensitivity | departs | B-03, C-03; Topic 4 |

## Effect on verdicts

No verdict changed.
