# Phase 5: Methods deep-dive

## Topic 1: PNR modelling

**What the paper does.** Co-fits 20 and 350 °C with one nuclear SLD profile, top and bottom magnetic layers free, DREAM in Refl1D, combined χ² = 6.787 ± 0.099 (Secs. 3.2, S1.2).
**What standard practice requires.** Priors, posteriors and starting conditions reported [C-011].
**Assessment.** Gap. In situ measurement of one piece after each step is a strong design and the raw data have an identifier. The shared nuclear profile assumes the thing in question (no structural change), its stated justification conflicts with Fig. S2(b), χ² near 7 means the model misses structure in the data or errors are underestimated, no parameters are tabulated, and the 20 °C ρM profile goes negative between layers. XRR, which could constrain the nuclear profile, is not co-fitted.
**Claims affected.** B-06, C-03, C-05, C-07, C-08, D-01, D-02.
**What would close it.** Free nuclear profiles per state, XRR co-fit, parameter table with posteriors, per-channel residuals.

## Topic 2: X-ray diffraction and reflectivity

**What the paper does.** XRR/XRD at 20, 200, 350 °C; substrate-normalised overlay for 20 and 350 °C; structure-factor comparison (Secs. 3.1, S3).
**What standard practice requires.** Same-piece, normalised comparison and a structural model with stated parameters (unverified judgement).
**Assessment.** Sound for showing degradation at 350 °C. Gap for 200 °C (no normalised overlay; Figs. 2(a) and S2(a) differ in apparent (003) strength), for the Se site (the calculation and Fig. S3 do not appear to match), and for peak shifts (inconsistent with one c parameter, and more than (006) moves rightwards).
**Claims affected.** A-01 to A-05, E-01.
**What would close it.** Normalised overlay at 200 °C, peak table with positions, refinement or stated structure-factor inputs.

## Topic 3: Magnetometry

**What the paper does.** SQUID-VSM with trapped-flux and shape corrections; polar MOKE.
**What standard practice requires.** Anisotropy as an energy density with correct relation (unverified judgement).
**Assessment.** Sound loops and a clear normalised overlay. Gap: Eq. (1) misses a factor of 2; Keff not reported; number of pieces and volume uncertainty not given.
**Claims affected.** B-02 to B-05.
**What would close it.** Keff from loop areas for both states and for 200 °C.

## Topic 4: Domain imaging and analysis

**What the paper does.** Zero-field XMCD-PEEM before and after 200 °C, one field series, radial FFT with log-normal fit.
**What standard practice requires.** Stated field history, several fields of view, fit definition and errors; chirality-sensitive evidence for skyrmions (unverified judgement).
**Assessment.** Images are clear and the period change is large and reproducible from the published panels. Gap: one image per state, no protocol, no control field series, no chirality.
**Claims affected.** E-02 to E-08, E-12.
**What would close it.** Protocol, replicates, control images, two-azimuth XMCD or DMI measurement.

## Topic 5: Anneal protocol and matching of states

**What the paper does.** 5 min per 50 °C step at about 1e-3 mbar in the POLREF furnace; other techniques use samples "annealed to" 200 or 350 °C.
**What standard practice requires.** One stated protocol per sample and matched states across techniques (unverified judgement).
**Assessment.** Gap: it is not stated that the SQUID, XRD, PEEM and MOKE pieces were annealed this way. Mechanism arguments carry 350 °C results to a 200 °C state. The vapour-pressure justification does not reproduce from Table S1.
**Claims affected.** A-07, E-09, E-01, E-03.
**What would close it.** A sample-by-sample table of anneal history.

## Topic 6: Availability

**What the paper does.** Repository [46] with "DOI:tbc"; ISIS data DOI 10.5286/ISIS.E.RB2500062; fit code said to be in the repository.
**What standard practice requires.** A resolvable identifier for processed data and code.
**Assessment.** Partly sound: the raw neutron data have a DOI (not opened in this review); the repository cannot yet be located.
**Claims affected.** None.
**What would close it.** The repository DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Figures match text | departs | B-06, E-01; Topic 2 |
| P-2 | Uncertainties stated and carried | departs | B-02, C-07; Topic 1 |
| P-3 | Conclusions match results | departs | D-05, D-06 |
| P-4 | Replication and dwell time | not enough detail to tell | D-01, E-03; Topic 5 |
| P-5 | Derived numbers recomputable | departs | C-07, C-08, E-04 |
| P-6 | Controls shown | departs | D-02, E-08 |
| P-7 | Independent support for interpretation | departs | B-05, D-02, E-09 |
| P-8 | PNR priors, fit quality | departs | C-05; Topic 1 |
| P-9 | XRD comparison and model | departs | A-03, E-01; Topic 2 |
| P-10 | Constants and units | departs | A-07, C-09 |
| P-11 | Anisotropy relation | departs | B-03, B-04; Topic 3 |
| P-12 | Mechanism measured in same state | departs | E-09; Topic 5 |
| P-13 | Imaging protocol and statistics | departs | E-02 to E-04; Topic 4 |
| P-14 | Chirality established | departs | E-06, E-07; Topic 4 |
| P-15 | Availability | departs | Topic 6 |
| P-16 | Separate data, plausible scatter | complies | Fig. 4(c) matches the boxed region of 4(b) as stated; no duplicated panels seen |

## Effect on verdicts

No verdict changed.
