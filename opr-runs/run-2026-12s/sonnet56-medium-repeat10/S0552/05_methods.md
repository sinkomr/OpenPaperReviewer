# Methods deep-dive

## Topic 1: Sample and characterization

**What the paper does.** Hydrothermal polycrystalline powder (Sec. II); structure from an unpublished reference.

**What standard practice requires.** Phase purity (powder XRD) and bulk susceptibility or heat capacity alongside a local probe; published single-crystal work on this compound provides such data [C-001] [C-002].

**Assessment.** Gap: none is shown, so impurity contributions to low-T relaxation and line shape cannot be bounded.

**Claims affected.** A-01, B-06, B-08, C-10.

**What would close it.** XRD refinement, chi(T), M(H) and C(T) on the same powder.

## Topic 2: 31P spectra as order parameter

**What the paper does.** Spin-echo spectra, frequency-swept when broad; Lorentzian fits at low field; T series at 0.5, 8, 15.5, 26 T.

**What standard practice requires.** Line splitting or broadening tracked across TN with a stated site model, as in the ordered phases of [C-003].

**Assessment.** Sound: the T series at 26 T separates site structure from order. Gap: no order signature at 0.5 T; no resolved splitting at 15.5 T; no site model for three lines.

**Claims affected.** B-06, C-01, C-02, C-03, C-04, D-03.

**What would close it.** Spectra versus T at each field with fits, or single crystals.

## Topic 3: T1 analysis

**What the paper does.** Stretched-exponential inversion recovery over 0.3-50 K and 0.5-26 T.

**What standard practice requires.** Stated recovery quality and beta; power laws and gaps over wide windows, as fitted in [C-003].

**Assessment.** Sound: dense coverage in T and H. Gap: no beta(T), error bars on fit results or fit windows; TN criteria unstated; low-T deviation from activation at 6-8 T not discussed.

**Claims affected.** A-05, B-07, B-08, C-08, C-09, C-10.

**What would close it.** Recovery curves, beta(T), windows and uncertainties; data to 0.1 K.

## Topic 4: Magnetization from the NMR shift

**What the paper does.** Average frequency minus gamma H at 1.6 K, normalized at 26 T, interpolated and differentiated (Fig. 8).

**What standard practice requires.** A shift-susceptibility comparison and errors on derivatives; a plateau is a dM/dH minimum [C-004].

**Assessment.** Sound: error bars on points, and the text calls the derivative qualitative. Gap: interpolation unstated, Van Vleck term not treated, "average frequency" undefined, plateau reading inconsistent with the derivative.

**Claims affected.** D-04 to D-09.

**What would close it.** Magnetization at low T on the same powder.

## Topic 5: Consistency between text and figures

**What the paper does.** Combines spectra, T1 and shift into Fig. 9.

**What standard practice requires.** One value per quantity.

**Assessment.** Gap: TN differs between methods and between Figs. 5 and 9; boundaries are drawn without data; high-field temperature limit is misstated; abstract names Kn where Fig. 8 plots Delta f.

**Claims affected.** A-04, C-04, C-05, C-07, C-12, D-06, E-01.

**What would close it.** A table of transition points with criteria and uncertainties.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data available or a reason why not.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit spectra, recovery curves and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Values agree across paper | departs | C-04, C-07, C-12; Topic 5 |
| P-3 | Figures show what text says | departs | C-02, D-08 |
| P-4 | Derived numbers reproducible | departs | B-10, D-07 |
| P-5 | Absence controls | complies | D-01; 26 T series |
| P-6 | Ordinary alternatives tested | departs | B-04, C-03 |
| P-7 | Evidence proportionate to headline | departs | B-09, D-08 |
| P-8 | Conclusions match results | departs | C-10, D-08 |
| P-9 | Fits and smoothing described | departs | D-06; Topic 4 |
| P-10 | Sample number and scatter | not enough detail to tell | Topic 1 |
| P-11 | Uncertainties and calibration | departs | B-03, C-09; 27Al field calibration stated |
| P-12 | Order seen in spectra | departs | B-06, C-01 |
| P-13 | Adequate T window | departs | B-07, B-08, C-10 |
| P-14 | Plateau as dM/dH minimum | departs | D-08, D-09 |
| P-15 | Supersolid spin structure resolved | departs | B-09, E-02 |

## Effect on verdicts

No verdict changed.
