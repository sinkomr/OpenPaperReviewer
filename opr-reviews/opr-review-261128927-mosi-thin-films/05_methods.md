# Phase 5: Methods deep-dive

## Topic 1: Composition control and determination

**What the paper does.** Co-sputtering from elemental targets with independently set rates (Mo 1–4.5 Å/s, Si 0.8–1.3 Å/s); x computed from QCM-calibrated linear rates with bulk densities, Eq. (1) (Sec. II.A). No composition is measured on any film; x is called "nominal" in Sec. III.C.

**What standard practice requires.** Composition measured on films grown under the reported conditions (T-THIN-FILM-GROWTH item 4; T-COMPOSITION-ANALYSIS item 1). Comparable MoSi work measured it by EELS [C-001].

**Assessment.** Gap. The method is internally consistent (the rate windows reproduce x ≈ 0.12–0.50), but every trend in the paper is indexed by an unmeasured quantity, and the paper's purpose is stoichiometry selection. A systematic offset (density of sputtered films, tooling factors, resputtering) would shift all compositions together and would not be visible in any figure.

**Claims affected.** A-01, C-05, D-02, D-06, D-08, F-06.

**What would close it.** RBS, WDS or EDX on thick calibration films across the range, EELS or XPS depth profiles on thin films, compared with nominal x.

## Topic 2: Thickness determination

**What the paper does.** Thickness = deposition time × QCM rate (Sec. II.B); XRR on "selected samples", fitted with substrate/film/cap, but shown only for 41 nm MoSi and 72 nm Mo with no fit or values (Fig. 3). The Si cap thickness is not given.

**What standard practice requires.** Thickness measured on the reported films, with the XRR data shown with fit, model and values (T-THIN-FILM-GROWTH item 2).

**Assessment.** Gap. For the 1–6 nm films, which carry the R□(d) analysis, the substrate comparison and the LK estimate, thickness is nominal. One local inversion in Table II (R□ at 1.92 nm < at 2.4 nm on all substrates) is what a calibration error would produce. The XRR axis is labelled 2θ while the fringe period suggests θ (A-03).

**Claims affected.** A-03, C-02, C-07, C-09, C-10, C-11, E-02, E-03, F-03.

**What would close it.** XRR (with fits) on several ultrathin films per substrate and a QCM-vs-XRR table; state the cap thickness.

## Topic 3: Structure determination

**What the paper does.** XRD on one alloy film (x = 0.35, ≈41 nm) and one Mo film; the absence of peaks is asserted for all compositions (Sec. II.C, III.A, Fig. 2). Instrument, wavelength and geometry are not stated.

**What standard practice requires.** A detection limit, more than a symmetric scan for thin films (grazing incidence or electron diffraction), and patterns at the compositions where crystallinity is expected (T-XRD items 2, 8).

**Assessment.** Gap at the Mo-rich end: Kubo reports a crystalline phase below 20% Si [C-005] and Bosworth reports crystallisation can be avoided by substrate cooling [C-002]; the paper's x = 0.14–0.16 films, including the x = 0.16 Tc reference, are in that region and are not shown. Sound as a positive control: the Mo film's bcc peaks show the setup sees crystalline Mo.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** XRD/GIXRD and TEM diffraction for x = 0.14–0.16 films.

## Topic 4: Room-temperature sheet resistance measurement

**What the paper does.** Four-point probe with finite-geometry factors 3.11–4.31, described as following "the van der Pauw formalism" (Sec. II.D). No probe spacing, sample size, current, or repeat measurement; no uncertainty.

**What standard practice requires.** Formula, factor and dimensions stated together; the conducting-layer thickness known (T-TRANSPORT item 2).

**Assessment.** Gap in reporting; nothing indicates the measurements themselves are wrong. The 30% range of geometric factors is large and should be justified per sample. The in-situ Si cap is in parallel with the film; for an undoped amorphous Si cap its contribution is likely small, but it is not discussed.

**Claims affected.** A-05, all of Group C and E quantitatively.

**What would close it.** A table of sample dimensions, probe spacing and factor; one sample measured in two configurations.

## Topic 5: Tc measurement

**What the paper does.** Four-wire measurements on wire-bonded samples (Sec. II.D); four values in Table I. No R(T) curves, criterion, widths, thermometry, current.

**What standard practice requires.** Stated criterion, transition shown, widths given (CL-SUPERCONDUCTIVITY items 1 and 4).

**Assessment.** Gap for comparisons at the 0.2 K level (D-03); adequate for the 5.2–7.7 K range. The δTc homogeneity analysis promised in Sec. II.D is not reported (A-06). No Tc of ultrathin films is reported, although those are the detector-relevant films.

**Claims affected.** A-06, D-01, D-02, D-03, F-03, F-06.

**What would close it.** R(T) curves with criterion and δTc for all Tc films, and Tc for 4–6 nm films.

## Topic 6: Data consistency across abstract, text, figures and tables

**What the paper does.** Quotes ranges (R□ 110–1990 Ω/□; ρ 125–478 µΩ·cm; ρ 273–478 µΩ·cm "within this series"; R□ 200–360 Ω/□ for x = 0.27–0.32), a sample set ("21 … films … d = 2–6.1 nm"; "2 to 50 nm"; "d ≥ 2.4 nm"), and compositions (x = 0.16 vs ≈0.17) that do not match each other or the plotted and tabulated data.

**What standard practice requires.** The same quantity has the same value everywhere and derived numbers can be recomputed (C-CONSISTENCY items 1, 2).

**Assessment.** Gap. Recomputing from Table II, Fig. 1 and Fig. 4 contradicts six quoted values or descriptions (A-04, C-01, C-02, C-10, E-03, F-02). The qualitative trends survive; the quoted numbers do not. The text also has many artefacts (broken cross-references, typos, an empty "Dated:" line, a Table II caption announcing NbN data the table does not contain).

**Claims affected.** A-04, C-01, C-02, C-10, E-03, E-06, F-02, D-06.

**What would close it.** A single sample table (film, run, substrate, nominal x, nominal and XRR d, R□, ρ, Tc) from which every quoted range is computed.

## Topic 7: Replication, sample selection and statistics

**What the paper does.** One film per composition/thickness/substrate cell; "Samples with well-defined composition and thickness were included in the analysis" with no criterion or count of exclusions (Sec. II.D); no uncertainties anywhere; trends judged by eye.

**What standard practice requires.** Number made and measured, exclusion criteria, independent replicates, uncertainties (C-STATISTICS items 1, 3, 4; T-REPRODUCIBILITY items 1–3).

**Assessment.** Gap. Acceptable for qualitative trends that span factors of 2–100 (C-05, C-07, D-02 overall), not for 5–40% effects (E-01, E-02, D-03).

**Claims affected.** A-07, C-06, D-03, E-01, E-02, E-04.

**What would close it.** Repeat films, error bars, and a stated selection rule.

## Topic 8: Data and code availability

**What the paper does.** No data or code statement; XRD/XRR details deferred to a poster (Ref. 22) and sample selection to proceedings (Ref. 20), neither with an identifier.

**What standard practice requires.** Data behind figures available; analysis described to be repeatable (C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** A-03, A-07, B-01.

**What would close it.** Deposit the R□, d, x, Tc table and XRR/XRD raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | A-02, A-05; Topics 2, 4 |
| P-3 | Uncertainties stated | departs | A-01, D-01, D-03; Topic 7 |
| P-4 | Uncertainties propagated | departs | C-02, C-09; Topic 2 |
| P-5 | Calibration described | not enough detail to tell | Topics 1, 2, 4, 5 |
| P-6 | Control comparison | complies | B-03 (Mo XRD control) |
| P-7 | Alternatives tested | departs | E-02, E-04, C-04 |
| P-8 | Independent lines of evidence | departs | B-02, A-03 |
| P-9 | Conclusions match results | departs | C-01, C-02, D-02, F-06 |
| P-10 | Processing steps described | departs | Topics 2, 4, 5 |
| P-11 | Unprocessed data shown | departs | A-06, D-01; Topic 5 |
| P-12 | Same value everywhere | departs | Topic 6 |
| P-13 | Derived numbers recomputable | departs | C-10, F-02, F-03 (arithmetic complies) |
| P-14 | Figures match text | departs | C-11 (no guide in Table II), A-03 (XRR axis) |
| P-15 | Overlapping data consistent | departs | C-05 (Fig. 1 vs Table II at 5 nm) |
| P-16 | Sample size and selection | departs | A-04, A-07 |
| P-17 | Effect sizes with uncertainties | departs | D-03, E-01, E-02 |
| P-18 | Scatter vs measurement | not enough detail to tell | C-06 |
| P-19 | Geometry and correction factor | not enough detail to tell | A-05; Topic 4 |
| P-20 | Contacts and excitation | not enough detail to tell | Topic 4 |
| P-21 | Growth conditions repeatable | departs | E-02 (Al2O3 substrate, cap thickness, target distance missing) |
| P-22 | Thickness measured on reported films | departs | A-03; Topic 2 |
| P-23 | Composition measured | departs | A-01; Topic 1 |
| P-24 | Substrate comparison growth-matched | not enough detail to tell | E-01, E-02 |
| P-25 | XRD detection limit | departs | B-01, B-02 |
| P-26 | More than one symmetric scan | departs | B-02 |
| P-27 | Peaks assigned | complies | B-03 (≈88° feature unassigned) |
| P-28 | Tc criterion | departs | D-01, A-06 |
| P-29 | Zero resistance shown | not enough detail to tell | D-01 |
| P-30 | Yield, typical vs best | departs | A-04, A-07 |
| P-31 | Independent preparations | not enough detail to tell | E-01, E-02 |
| P-32 | Variation related to sample properties | departs | C-06 |
| P-33 | Ageing and storage | not enough detail to tell | Si cap stated; storage time not given |
| P-34 | Comparison with other laboratories | departs | D-06, C-03 |
| P-35 | XRR model and residuals | departs | A-03, B-05 |
| P-36 | Exponential guide justified | departs | C-05 (no parameters; curve looks linear) |
| P-37 | LK uses low-T normal-state R□ and film Tc | departs | F-03 |
| P-38 | Direction of the LK bound | complies | F-04 |

## Effect on verdicts

No verdict changed.
