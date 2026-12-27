# Review of "Opto-Electrical Detection of Donor Bound Excitons in Silicon-on-Insulator Substrate"

| | |
|---|---|
| Paper | arXiv:2609.15674, v1 (14 Sep 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: not set; agent default |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Three outside sources (C-006, C-007, C-008) were not opened beyond their records and remain unverified; the statements that rest on them are marked in Sections 3, 6 and Appendix B.

## 1. Summary

The paper reports electrically detected spectra from three silicon-on-insulator films at 4 K: a 1 µm natural-Si layer doped with P during growth (A) and two 300 nm films with an 80 nm isotopically purified 28Si layer implanted with P at about 10^17 (B, suspended) and 10^18 cm^-3 (C). Each shows a laser-wavelength-resonant photoconductive peak near the P donor-bound-exciton (D0X) line, shifted by ≈0.05–0.17 meV (A) and by 1.7 and 2.7 meV (B, C), with widths several to tens of times those in bulk; for A the magnetic-field-dependent profile fits the standard strain model. The measured spectra and their shifts and widths are solid. What is not established is that the 1.7 and 2.7 meV shifted features in the 28Si layers are P D0X (no donor-free control, no species or dose series, no field-resolved lines), the quantitative strain values (a hydrostatic coefficient about 6.5 times that of the work it cites, with a sign that appears reversed, and for A an uncorrected isotope offset), and the attribution of the broadening to strain gradients (B is broader than C, but filtering, geometry-dependent heating and the missing power series are not excluded).

**In plain language.** The authors show that a known way of reading out donor electrons in silicon by shining a precisely tuned laser and measuring a current can be made to work on the thin silicon-on-insulator chips used for photonics. In the thickest chip the signal behaves as expected. In the thinner ones the signal is found at clearly different laser wavelengths and is much broader, and the authors explain this by strain in the thin film, but their measurements do not separate strain from other causes and do not prove the signal there comes from the same process.

## 2. What the paper establishes

- Photoconductive resonances exist in all three films, with positions and widths as read from Figs. 2 and 4 (B-02, C-02). The ≈1.7 and ≈2.7 meV shifts and the order-of-magnitude broadening in B and C are measured directly and do not depend on the filter.
- For sample A the line is identified with P D0X, shifted and broadened modestly, and its profile changes with field as the strain model describes (B-01, D-01 in the narrower form: "consistent with", not "resolved").
- The field insensitivity of B and C is what the model predicts: Zeeman shifts of tens of µeV against widths of order 100–300 µeV (D-05, recomputed).
- Isotope disorder cannot be the source of the broadening in the 28Si layers (E-02), and the interference fringe in sample B is correctly identified with the 725 µm handle wafer (F-02, recomputed: 222 µeV period gives 734 µm).
- The priority statement is reasonable: electrical D0X detection had been limited to bulk (B-04, Ref 14 opened).
- Methods done well: raw and filtered spectra are shown together (Fig. S1); the SI states honestly that for B and C only bounds on width and shear can be given; the sample table and layer design are clear.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Assignment of the shifted B and C features to P D0X, and what it implies for "readout in thin layers" (B-03, G-01)

The claim to have detected D0X in SOI including 28Si layers rests, for the two films that carry the 28Si part, on a peak 1.7 or 2.7 meV from the bulk line (Fig. 2b, Fig. 4). The field dependence is not expected to separate lines at this width (D-05), and no donor-free control, no second donor species, no polarisation or power dependence and no dose series at fixed geometry are shown. The shift moves with doping as would damage or doping effects, which the paper lists itself (p. 3). The conclusion that "the Auger-mediated electrical readout mechanism remains functional" (G-01) rests on this assignment, on an untested mechanism label and on spectra that are all normalised. What stands: electrically detected resonances in all three films; a clear D0X in the thick natural-Si film. Resolving it: the same measurement on a non-implanted 28Si film and on an As-implanted film, and high-field spectra.

#### I-2: Strain values and their sign depend on an inconsistent deformation-potential set and, for A, on the isotope zero (D-02, D-03)

Recomputing from the SI (p. 7): with a − Ξd = −3.2 eV and Ξu = 17.41 eV, the fitted strains reproduce the read peak positions (165, 1700, 2700 µeV) exactly, via a shift of −27.0 eV × ε (calculation), i.e. a hydrostatic coefficient Ξd + Ξu/3 − a = 9.0 eV. The paper's own Ref 17 reports 1.39 ± 0.03 eV (Table II, opened, C-003) and a re-analysis of Ref 12 giving 2.0 eV, from which a − Ξd = +3.2 eV follows, the opposite sign to the printed value (Ref 12's supplement was not read). With Ref 17's sign the coefficient would be 2.6 eV, and with its measured value 1.39 eV, so the strain required for B and C is about 3.5–6.5 times larger (2.2–4.1×10^-4 for B). The sign of the strain is a separate point: Ref 17's Eqs. (1), (6) and (9) give a transition shift +(Ξd + Ξu/3 − a)·Tr ε with a positive coefficient for either sign of a − Ξd, so a blue shift needs tensile strain, whereas the paper's blue shifts come from negative strains it calls compressive; the "compressive" label in D-03 is therefore not established (Medium confidence: Ref 12's supplement and the paper's code are not available, and the SI does not state its sign convention). For A, zero detuning is the 28Si line, but natural bulk Si already lies ≈100 µeV above it in Fig. 2a, so most of A's 165 µeV offset is not strain. The ordering C > B > A of the shifts is robust; absolute values, signs, "well constrained" and "relaxed in B" are not. No uncertainties are given. Resolving it: recalculate with an explicit convention and Ref 17's potentials, with fit uncertainties and a natural-Si zero.

#### I-3: Broadening attributed to inhomogeneous strain (E-01)

The support is that component widths are 140 µeV in suspended B and 120 µeV in non-suspended C, and that B is the broader line. Both widths are lower limits from a fit with a degeneracy (SI p. 8), with no uncertainty, and B's spectrum was notch-filtered while C's was not (F-01: the filter lowers the peak by about a quarter in Fig. S1c and its stop bands overlap the Fourier content of a 140 µeV line). The plotted envelopes do differ, ≈370–390 µeV for B and ≈240–250 µeV for C (re-measured in Phase 7), and the ordering counts against a dose-driven mechanism, since B has a tenth of C's dose. What it does not do is separate strain gradients from other geometry-dependent causes: a suspended membrane is thermally anchored only through its electrodes, so local heating or power broadening would also be larger in B, and no power series, illumination or dose-at-fixed-geometry data are given. The authors' own earlier simulation expected flat strain in suspended films (Ref 13, opened; a 10 µm gap, not 100 µm), and no strain gradient is calculated here. The width is large and strain is a candidate, but implantation damage, residual impurities and power effects are not excluded, and the paper's conclusion itself says the broadening is yet to be understood (p. 5); that sentence concedes the origin is open, but the results text (p. 3) presents the B-versus-C difference as support, which is what is narrowed here (severity follows the headline rule for a Partially Supported headline claim). Resolving it: a power series, a dose series with an unimplanted control, and a calculated strain gradient.

## 4. Minor and cosmetic points

- C-02: "roughly an order of magnitude" holds against float-zone silicon (component widths 15–28 times) and is generous against Czochralski (about 5 times; envelopes 4–7 times); confidence Medium.
- C-01: the sample A shift is ≈35–65 µeV relative to the plotted bulk peaks (165 µeV from the 28Si line), not "∼100 µeV"; "linewidth" means a component width (19 and 50 µeV, "comparable" to bulk) in one place and an envelope ("twice") in another; FWHM or HWHM is never stated.
- C-03: donors per unit area are about 2× (B) and 20× (C) those of A from the stated doses, so "comparable" fails for C and a thinner layer does not explain C's weaker signal; absolute signals are not shown.
- D-01: HH and LH contributions are inferred from fits, not resolved; no residuals or parameter uncertainties.
- D-04: bounds are correctly framed, but Eq. S5 as printed (sum over i≠j) gives twice the zero-field splitting seen in Fig. 3c (88 vs ≈43 µeV, my calculation; the i<j form gives 44 µeV and matches Ref 17's Eq. (10)); the Fig. 4 caption uses "maximum shear strain" while the text says zero shear fits equally well.
- A-01: the P profile, anneal and activation are not shown; the arithmetic of the layer averages is right.
- E-03, F-01, G-02, G-03, H-02: see their blocks. G-02 "several meV" is 1.7–2.7 meV; for H-02, Ref 16 concerns hyperfine tuning under hydrostatic strain.
- Experimental conditions are missing: laser power and spot, bias, lock-in settings, above-gap light (found crucial in Ref 13), the channel plotted in Figs. 2 and 4, wavelength calibration.
- No data or code availability statement; Ref [23] is a placeholder, although the SI is appended; Refs [24], [28] have no identifier.
- The listing says 5 figures; the PDF has four numbered figures plus Fig. S1.

## 5. Concerns raised at intake

None (standard review; the question could not be asked in this automated run).

## 6. References

- [17] (C-003, full text): supplies the model and Ξu, but its hydrostatic coefficient is 1.39 eV, not the 9.0 eV implied by the paper's fixed pair, and its Eqs. (1), (6), (9) give a positive coefficient, so a blue shift needs tensile strain; supports in part.
- [13] (C-002, full text): bulk widths as cited (per-component FWHM); reports above-gap light and power series; simulation of suspended films expects flat strain; supports, with different linewidth definitions.
- [12] (C-001, main text only): the supplement with the deformation potentials was not available; the first on-chip D0X detection is confirmed.
- [14] (C-004, full text): supports the bulk-only priority statement for electrical detection.
- [16] (C-005, abstract only): concerns donor spin hyperfine tuning with hydrostatic strain; supports in part.
- [25] (C-006), [22] (C-007), [24]: only bibliographic records (or none); statements resting on them are unverified. Ref 24 could not be looked up.

## 7. Methods

Sound: layer design and doses; isotope statement; fringe identification and the side-by-side presentation of raw and filtered data; honest treatment of the width/shear degeneracy. Gaps: detection conditions and calibration; donor profile and anneal; controls and identification of the shifted lines; the notch filter's effect on width; the deformation-potential set, sign convention and zero of energy; uncertainties; data availability. Details are in 05_methods.md.

## 8. What would settle the open questions

1. A donor-free, non-implanted 80 nm 28Si control and an As-implanted sample, measured the same way (smallest set for I-1), and high-field (>1 T) spectra of B and C.
2. Strain values recomputed with an explicit deformation-potential convention and Ref 17's values, with uncertainties from the fits, and a natural-Si zero for A (I-2).
3. A power series and a dose series at fixed geometry, an unfiltered fit of B with a fringe model, and a calculated strain profile for suspended and supported films (I-3).
4. Absolute signals and noise for all samples, unnormalised, with laser power and bias; a P profile after the anneal.
5. A single definition of linewidth with uncertainties for every position and width.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: resonances near the D0X wavelength in samples A, B and C | established |
| B-03: first ensemble opto-electronic D0X measurements in SOI, including 28Si layers | established in part (sample A; shifted features in 28Si layers not identified) |
| C-02: shifts of about 2 meV and order-of-magnitude broadening in B and C | established |
| E-01: broadening attributed primarily to inhomogeneous strain | established in part (large broadening; origin not established) |
| G-01: Auger-mediated readout remains functional in thin strained layers | established in part (electrical resonance seen; mechanism and identity not shown) |

Verdict counts: 10 Supported, 15 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severity counts: 5 Major, 10 Minor, 10 none.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The implantation energy was chosen to place the peak ph… | 1 | Partially Supported | Minor | Medium |
| A-02 | 29 Si concentration less than 800 ppm, measured with SI… | 1 | Supported | none | Medium |
| B-01 | In sample A, a high-resolution wavelength sweep near th… | 1 | Supported | none | Medium |
| B-02 | Measurements on samples A, B and C all reveal optoelect… | 1 | Supported | none | High |
| B-03 | Here we demonstrate first ensemble opto-electronic meas… | 2 | Partially Supported | Major | Medium |
| B-04 | All prior D0 X detection experiments have been performe… | 2 | Supported | none | Medium |
| C-01 | In sample A, the resonance is shifted to higher energy… | 1 | Partially Supported | Minor | High |
| C-02 | In samples B and C, the resonances are shifted further,… | 2 | Supported | none | Medium |
| C-03 | Although the volume doping concentration is higher in s… | 1 | Partially Supported | Minor | High |
| D-01 | we resolve the heavy-hole and light-hole splitting and… | 2 | Partially Supported | Minor | Medium |
| D-02 | The diagonal components are well constrained in all sam… | 2 | Partially Supported | Major | Medium |
| D-03 | The compressive strain is largest in sample C, where th… | 2 | Partially Supported | Major | Medium |
| D-04 | For sample B, the lower limit of the linewidth is 140 µ… | 2 | Partially Supported | Minor | Medium |
| D-05 | we do not observe a clear change in the magnetic field… | 1 | Supported | none | High |
| E-01 | we attribute the broadening primarily to inhomogeneous… | 2 | Partially Supported | Major | Medium |
| E-02 | Since the device layers of samples B and C are isotopic… | 1 | Supported | none | Medium |
| E-03 | In SOI, the strain environment is expected to be signif… | 2 | Partially Supported | Minor | Medium |
| F-01 | We therefore remove the modulation with narrow band-sto… | 1 | Partially Supported | Minor | Medium |
| F-02 | The measured interference frequency corresponds to a si… | 1 | Supported | none | High |
| G-01 | the D0 X transition is detectable in SOI, confirming th… | 2 | Partially Supported | Major | Medium |
| G-02 | In fact, this is the first demonstration that the mecha… | 2 | Partially Supported | Minor | Medium |
| G-03 | these first SOI measurements establish an important bas… | 1 | Partially Supported | Minor | Medium |
| H-01 | The exciton then decays predominantly via an Auger proc… | 1 | Supported | none | High |
| H-02 | These strain effects are well described by the Pikus-Bi… | 1 | Partially Supported | Minor | Medium |
| H-03 | The device layer was grown by the Czochralski method, w… | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lo et al., Hybrid optical-electrical detection of donor electron spins with bound excitons in silicon, arXiv:1411.1324 (2014); Nat. Mater. 14, 490 (2015), doi:10.1038/nmat4250 (record only for the journal version) | full_text (main text; supplement not obtained) | confirmed |
| C-002 | Loippo, Kanniainen, Muhonen, Strain effects in phosphorus bound exciton transitions in silicon, Phys. Rev. Mater. 7, 016202 (2023) | full_text | confirmed |
| C-003 | Vogl et al., Strained donor-bound excitons in 28Si, Phys. Rev. B (2026), arXiv:2510.09252 | full_text | confirmed |
| C-004 | Conti et al., Donor-bound-exciton strain microscopy in silicon devices, arXiv:2408.17382 | full_text | confirmed |
| C-005 | Mansir et al., Linear hyperfine tuning of donor spins in silicon using hydrostatic strain, Phys. Rev. Lett. 120, 167701 (2018) | abstract | confirmed |
| C-006 | Sumikura et al., Bound exciton photoluminescence from ion-implanted phosphorus in thin silicon layers, Opt. Express 19, 25255 (2011) | metadata | unverified |
| C-007 | Safonov, Davies, Lightowlers, Line shape of the no-phonon luminescence of excitons bound to phosphorus in carbon-doped silicon, Phys. Rev. B 54, 4409 (1996) | metadata | unverified |
| C-008 | JCGM 100:2008, Evaluation of measurement data: Guide to the expression of uncertainty in measurement | none | unverified |

## Appendix C: Limits of this review

- Ref 12's supplementary information, where the deformation potentials are tabulated, was not obtained, so the sign question in I-2 rests on Ref 17's table (Medium confidence) and on the paper's printed value.
- Refs 22, 24, 25 and the Pikus–Bir reference were not opened; the paper's own supplement is appended to the PDF and was read.
- No raw spectra are available, so widths and positions were read from figure crops (uncertainties given in the blocks; the envelope widths of B and C were re-measured in Phase 7); my numerical test of the notch filter and the sign and magnitude estimates are indicative and depend on stated assumptions.
- Recalled facts (a 20 keV P implant range of 25–30 nm; pressure and thermal-contraction behaviour of silicon) are not verified sources and carry no verdict.
- Prior-art search was limited to arXiv and Crossref queries.
- Phase 7 was run by a fresh sub-agent; its model and effort are recorded in run.json.
