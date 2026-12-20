# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726, version v1 (8 October 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-20) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review); the intake question was not asked because the run was automated |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field and longitudinal-field muon spin relaxation (µSR) on polycrystalline Ba3HoRu2O9 and zero-field µSR on Ba3GdRu2O9, with a muon-site and dipolar-field calculation, and concludes that the Ho compound has a "multi-scale inhomogeneous" magnetic state, the Gd compound a homogeneous one, and that the rare-earth ion tunes between them through competing 4d-4f interactions. The measurements establish less than that. They show bulk quasi-static magnetism below about 10 K in the Ho compound and below 12–15 K in the Gd compound, relaxation rates in the Ho compound that rise on cooling from roughly 50–60 K, and spin dynamics that persist in the ordered state of the Ho compound. They do not show spatial inhomogeneity in the Ho compound, homogeneity in the Gd compound, or a tuning mechanism. The single most important reason is that below each transition about two thirds to three quarters of the muon signal lies outside the time window of the pulsed source, in both compounds alike, so the static field distributions that the paper calls "broad" and "narrow" are not observed; what is fitted is the slowly relaxing remainder. In addition, the "strong local fields" of 0.8–1.5 kG that the abstract takes from a Redfield analysis do not follow from the paper's own equation: put into Eq. (4), the tabulated values give relaxation rates 170 to 1150 times larger than the rates plotted, which correspond to about 45–70 G.

**In plain language.** Muons implanted in a magnet act as tiny compass needles that report the magnetic field where they stop. In both materials most of the muon signal disappears from view when the material orders magnetically, which tells us that order sets in but hides the detail of the fields. The paper reads the small remaining signal as showing that one material is magnetically patchy and the other uniform; the data shown cannot distinguish those cases. One key set of numbers in the paper also does not agree with the formula the paper says it used.

## 2. What the paper establishes

- **A bulk transition to quasi-static magnetism at about 10 K in Ba3HoRu2O9.** The summed asymmetry falls from about 20 % to about 5 % and both relaxation rates peak at 10–11 K (B-03, B-04, B-06). This is a local-probe confirmation that the 10 K transition known from neutron diffraction involves most of the sample volume.
- **Enhanced relaxation in the Ho compound from about 50–60 K down to the 10 K transition** (the supported part of B-07 and B-08), consistent with the upper transition near 50 K reported by neutron diffraction.
- **Quasi-static magnetism at the muon site appears only near 10 K** (B-09). Between about 15 and 46 K the full asymmetry is present. This is an informative result in its own right, because neutron diffraction reports long-range order in that range; the paper does not discuss it.
- **Two-exponential relaxation at all temperatures in the Ho compound**, including the paramagnetic state (B-01).
- **A single bulk magnetic transition between 12 and 15 K in Ba3GdRu2O9**, with a loss of about two thirds of the relaxing asymmetry and rate maxima at the 15 K point (C-04, C-06, the supported part of C-03; A-05).
- **Field dependence of the Ho relaxation**: the slow rate λ2 is suppressed by more than a factor of ten between low field and 3000 G at 5 K (D-02); the asymmetry is not recovered at 2 K in 2000 G (D-11); the fluctuation time of the λ2 component shortens by a factor of about three between 5 and 30 K (the supported part of D-09). The surviving signal relaxes on a microsecond scale in field, which indicates persistent spin dynamics in the ordered state (the supported part of D-03).
- **Methods that serve the reader:** raw spectra with fits are shown for representative temperatures and fields; fitted parameters carry error bars; the restriction of the Redfield analysis to one component is disclosed (D-06); the paper itself raises the covariance of the two fitted amplitudes and the possibility that precession is too fast for the instrument.
- **Premises and citations that check out:** synthesis route, instruments and calibration as stated (A-01, A-02, A-03); the statements taken from Refs. [22] and [20] (F-05, F-06).
- **An order of magnitude from the calculation:** kilogauss dipolar fields at candidate muon sites (the supported part of E-01), consistent with the missing asymmetry.

## 3. Main problems

### 3.1 Critical

#### I-1: The Redfield local fields do not follow from the paper's own equation, and what is built on them falls (D-07, D-10, D-08, E-06)

Table I lists Hloc = 1488, 1412, 1102, 842 and 781 G with τc = 0.0215–0.0053 µs. In Eq. (4) the low-field rate is 2γµ²Hloc²τc, which for these values is 690, 362, 108, 57 and 47 µs⁻¹. The fitted curves in Fig. 7 have low-field plateaus of 0.60, 0.83, 0.385, 0.313 and 0.275 µs⁻¹ (read to ± 0.02). The discrepancy is a factor of 170 to 1150 and is not constant, so one unit factor does not explain it. With the paper's τc, the plotted rates correspond to fluctuating fields of about 44–68 G (55–75 G with τc taken from the curves). The tabulated τc, by contrast, is of the size the roll-off of the curves shows, within 15–30 % from 10 to 60 K; at 5 K it is 1.65 times what the curve gives (D-09). The tabulated pairs at 5 and 10 K would also give γµHlocτc of 2.7 and 1.5, outside the fast-fluctuation regime that the formula assumes (the regime is described in [C-001]; the numerical condition is this review's statement). An independent check agrees: at 30–60 K the full muon asymmetry is observed relaxing at 0.2–1 µs⁻¹, which fields of 0.8–1.1 kG fluctuating at 164–189 MHz would not allow. The gyromagnetic ratio used is from [C-003]; the calculation is tabulated in `05_methods.md`, Topic 4.

Three statements rest on these numbers. The abstract's "strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity" (D-10) fails on each part: the fields are not strong on the paper's own equation, a fit with a single correlation time per temperature shows no distribution of timescales, and a fluctuating-field amplitude together with a correlation time describes any homogeneous system. The inference that 842 G and 781 G at 50–60 K demonstrate surviving short-range correlations (D-08) fails with the numbers and would not follow from correct ones, since a paramagnet has a fluctuating field of that kind with or without correlations. The "excellent quantitative agreement" between Hloc and the calculated dipolar fields of 777–1678 G (E-06) loses its experimental side, and compares a static field with a fluctuating-field amplitude in any case.

What would resolve it: the fit function as coded, the value of γµ used, and parameters with uncertainties that reproduce Fig. 7 through the stated equation.

### 3.2 Major

#### I-2: Spatial inhomogeneity in the Ho compound is not shown (B-02, B-05, C-09, D-04, F-01)

Each argument for an inhomogeneous state has an ordinary alternative that the paper does not exclude, and in several cases states itself.

- Two relaxation components (B-02) are present up to 100 K, in the paramagnetic state, and the paper assigns them to two muon sites on p. 9.
- The absence of oscillations (B-05) is expected from the paper's own calculated fields, 0.78–1.68 kG or 10.5–22.7 MHz, which lie beyond what a pulsed source resolves [C-001]; the paper says so on p. 3 and omits it from the Conclusion. The Gd compound, called narrow, shows no oscillations either.
- The temperature dependence of A1/A2 (C-09) is offered as proof of phase coexistence. Fig. 4 shows the ratio is held over no temperature range at the 2:1 that the argument takes as the geometric value, and that it varies as widely between 12 and 60 K (0.3 to 1.7), where one magnetic structure or none is present, as below 10 K (0.7 to 3.1), the only range in which two phases coexist [C-004]. The figure has no error bars, and the paper acknowledges that the two amplitudes covary.
- Static fields together with residual relaxation (D-04) are read as static regions coexisting with fluctuating regions. A uniformly ordered powder gives exactly this: two thirds of the polarization is lost to the static field and one third relaxes through fluctuations [C-001]. The surviving fraction, 22–27 %, leaves no room for a non-static volume.

The headline statement (F-01) therefore stands only in the narrower form given in section 2. What would resolve it: magnetic volume fractions and resolved precession signals from a continuous-source measurement below 10 K.

#### I-3: The "homogeneous" Gd reference and the Ho–Gd contrast rest on fit-function choices (C-03, C-07, C-08, C-10, E-04)

The Gd compound is called homogeneous with a narrow static field distribution because its fit contains a Gaussian term. That term has a rate of 0.13 µs⁻¹ at 5 K, equivalent to a field width of about 1.5 G, and is present with nearly the same rate at 50 K in the paramagnetic state (C-03). The paper's own calculation puts the static fields in this compound at 3.2 and 5.1 kG, a thousand times larger, and says the calculated field scale "aligns perfectly" with the Gaussian relaxation (E-04). The loss of two thirds of the asymmetry shows that large static fields are present; the Gaussian term describes a slow relaxation of the remainder, not the field distribution. The A1/A2 ratio near 0.45 is called a "perfect match with the 1:2 geometric expectation" (C-10), but no such expectation is derived, both calculated Gd sites have the same multiplicity, and the ratio is between an exponential and a Gaussian amplitude that depend on a fitted background of 11 %. Read as the one-third to two-thirds rule of a static powder [C-001], it fails as well: the two terms together are only the surviving third of the signal.

The contrast with the Ho compound (C-07, C-08) then rests on different fit functions applied to data from different instruments, over different temperature ranges, with LF data for one compound only. The two compounds do differ, in transition temperatures and in the extended range of enhanced relaxation in Ho; in the features the paper uses to separate "homogeneous" from "inhomogeneous" (loss of asymmetry, absence of precession, residual relaxation in the ordered state) they behave alike. What would resolve it: both compounds on one instrument, fitted with both models, with LF data and continuous-source spectra for each.

#### I-4: The muon-site and dipolar-field calculation does not confirm the origin of a field distribution (E-07, E-08)

There is no measured field distribution for the calculation to confirm: no precession is resolved and its only quantitative comparison is with the Redfield Hloc (I-1). The site search is an electrostatic-potential model with a neural-network seeding step; in the version available when the paper was posted it had been benchmarked on MnSi and four fluorides, with no oxide, no lattice relaxation and a 20 % field error for its quantitative benchmark, and the later version cites this paper as the experimental reference for these two compounds [C-005]. The established approach relaxes the lattice around the muon [C-002]. The inputs are not given, the Ho moments are the 8.1 K values of Ref. [18] and not saturation values [C-004], and for the Gd compound the magnetic structure is neither stated nor known [C-007]. The statement that distributed fields and incomplete decoupling "up to 46 K" are consequences of K1–K2 coexistence (E-08) contradicts the paper's own statement, and Ref. [18], that the two structures coexist only below 10 K. What the calculation supports is an order of magnitude: kilogauss fields, different for the two magnetic structures, consistent with the missing asymmetry. What would resolve it: measured frequencies below 10 K, and a relaxed first-principles check of the sites with stated inputs.

#### I-5: "46 K" is not determined by the µSR data (B-07)

The 10 K scale is clear. The upper scale appears as a gradual rise of both rates on cooling below about 50–60 K. The only feature at 46 K is a single temperature point where the two amplitudes jump in opposite directions and both rates sit above their neighbours, the pattern that a trade-off between two fitted exponentials gives; the summed asymmetry does not change there, and in the 2000 G scan the comparable irregularity is at 52–55 K. A gradual rise of the rate above a transition is not in itself a second scale: the rate in the Gd compound, with one transition, also rises from 50 K down to 15 K (Fig. 3d). Earlier work gives about 50 K [C-004], and the abstract's TN1 = 46 K has no stated derivation (A-04). What would resolve it: finer temperature steps between 40 and 60 K, fits with the amplitude ratio fixed, and a stated criterion with uncertainty.

#### I-6: Tuning by the rare-earth ion and the 4d-4f mechanism are asserted, not tested (F-02, F-03)

The conclusion that the rare-earth ion tunes the ground state "from homogeneous to a complex, multi-scale inhomogeneous state" through competing 4d-4f interactions needs both end states (I-2, I-3) and a test of the cause. Two compounds that differ in moment, anisotropy, crystal field and ordering temperatures cannot isolate one cause, and no quantity related to 4d-4f coupling is measured. The paper attributes the difference to rare-earth anisotropy in the abstract and conclusion and says on p. 10 that it "is not just a basic result of Ho being anisotropic"; the mechanism on p. 10 is argued by analogy with other material families. What stands is that the two members differ in their transitions and muon relaxation. What would resolve it: the same measurements across several members of the series.

## 4. Minor and cosmetic points

- A-04: the abstract gives TN1 = 46 K; Ref. [18] gives about 50 K [C-004].
- A-06: Ref. [18] reports both propagation vectors below TN2 from powder data; "microscopic" coexistence in domains is not something it establishes [C-004].
- B-08: relaxation is finite up to 100 K; only its excess over the high-temperature plateau ends near 50–60 K.
- B-09: the 46 K assignment is borrowed from Ref. [18]; µSR shows no static field between 15 and 46 K, which the paper does not discuss.
- C-02: the 11 % background of the Gd data is attributed to the holder without an independent measurement; the low-temperature amplitudes depend on it.
- C-05 (Contradicted): the text says the fast component dominates at low temperature in Gd; Fig. 3c shows the slow Gaussian component dominating below 12 K.
- D-01 (Contradicted): the text says A2 decreases with field at 5 K; Fig. 6a shows it flat and then rising, with the summed asymmetry doubling.
- D-12 (Contradicted): the text places the amplitude redistribution at 2000 G "around 5-8 K"; Fig. 8b shows it between 10 and 20 K.
- D-03: 3000 G is only about twice the quoted internal field, so incomplete decoupling proves nothing; the relaxation of the surviving signal is what indicates dynamics.
- D-05: finite relaxation at 50–60 K does not show that the fluctuations are correlated.
- D-09: no uncertainties on τc; at 30–60 K it rests on one or two field points.
- D-13: robustness to the A1–A2 covariance is asserted without a test, while the A1/A2 ratio carries the argument of p. 5.
- D-14: two fitted rates are not a broad distribution of fluctuation timescales.
- E-01, E-02, E-03: no inputs, energies or uncertainties for the calculated sites; moments mislabelled as saturation values; Gd = 7.94 µB is the paramagnetic effective moment (gS = 7 µB); the Gd magnetic structure is not stated.
- E-05: a two-site origin is plausible, but the 2:1 amplitude ratio it implies is not held over any temperature range, and p. 5 argues against the same geometric origin.
- E-09, F-07: statements of novelty and application relevance too general to test.
- F-04: "not reported in any d-f coupled magnetic systems" is a universal negative resting on five citations, which were not read in this review.
- Cosmetic: the LF figures are cited in the text one number below their captions (pp. 5–8); "electric dipolar fields" (p. 3) for magnetic dipolar fields; "asimmetry" on the axis of Fig. 3a; "homogenous" (p. 9); Refs. [6] and [22] lack volume and page; Ref. [36] is cited as a whole book.

## 5. Concerns raised at intake

None: this is a standard review. The intake question was not asked because the run was automated.

## 6. References

- Ref. [18] (read in full as arXiv:2005.10861v2) supports its use in part [C-004]: two transitions, the propagation vectors, coexistence below TN2 and the 8.1 K moment values are there; TN1 is about 50 K, not 46 K; the moments used are not saturation values; coexistence is not said to be microscopic and is confined to T < TN2.
- Ref. [35] (both arXiv versions read in full) supports its use in part [C-005]: it describes the method and, in its later version, lists the same sites and fields; it does not validate them independently, and its stated scope is candidate sites ahead of first-principles refinement.
- Ref. [22] (abstract and conclusion read) supports F-05 and A-05, and states that the magnetic structure of the Gd compound is not determined [C-007].
- Ref. [20] (abstract and searched passages read) supports F-06 [C-006].
- Ref. [28] was opened at abstract level for the muon gyromagnetic ratio [C-003].
- Ref. [36] (Slichter) could not be opened; only its bibliographic record was confirmed [C-009]; no verdict rests on it.
- Not read: Refs. [21], [37], [38], [41]–[46]. Records were checked for 21 references with a constructible identifier; 20 match and none carries a notice; the identifier tried for Ref. [21] was not found. In Phase 7 the record of Ref. [36] was also looked up and matches.
- Relevant work not cited: an independent study of the magnetism of Ba3GdRu2O9 [C-008], and the standard review of muon-site determination [C-002].

## 7. Methods

1. **Pulsed-source time window (gap).** The missing asymmetry is shown and used as a sign of order, but not carried into the interpretation of the fitted line shapes.
2. **Fit models and comparability (gap, with sound elements).** Spectra, fits and error bars are shown; no fit statistics, no alternative models, different instruments and backgrounds for the two compounds.
3. **Longitudinal-field measurements (gap).** A reasonable set of scans; the maximum field is about twice the internal field, and three text statements about the amplitudes do not match the figures.
4. **Redfield analysis (gap).** Tabulated fields do not reproduce the plotted rates through Eq. (4); no uncertainties.
5. **Muon-site and dipolar calculation (gap).** Useful order of magnitude; unvalidated sites, missing inputs, comparisons between unlike quantities.
6. **Samples (gap).** One sample of each compound, no characterization shown.
7. **Uncertainties (gap for derived quantities, sound for primary parameters).**
8. **Availability (gap).** No data statement; code not available; facility proposal numbers are given.
9. **Internal consistency (gap).** Listed in `05_methods.md`, Topic 9. Separate figures show separate data.

## 8. What would settle the open questions

1. **Smallest set for the Critical finding:** the Redfield fit function as coded, γµ as used, and fitted parameters with uncertainties that reproduce Fig. 7 through the stated equation (I-1).
2. Zero-field spectra of both compounds at a continuous muon source: precession frequencies, line widths and magnetic volume fractions below the transitions. This decides I-2, I-3 and I-4 together.
3. Both compounds on one instrument over the same temperature range, with LF scans to 1 T or more, each fitted with both models (and a stretched exponential) with fit statistics (I-3).
4. Fits with the amplitude ratio fixed, error bars on A1/A2, and finer temperature steps between 40 and 60 K (I-2, I-5).
5. Inputs, site energies and fields at all magnetically inequivalent positions for the site calculation, with a relaxed first-principles check, the 1.5 K moments and, for Gd, a determined magnetic structure and 7 µB (I-4).
6. Characterization of the two measured samples.
7. The same µSR measurements on further members of the series to test the tuning claim (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Ba3HoRu2O9 exhibits a multi-scale inhomogeneous magnetic state | established in part (quasi-static order below 10 K with persistent dynamics; not inhomogeneity or broad field distributions) |
| B-07: µSR identifies two magnetic energy scales near 46 and 10 K | established in part (10 K; a gradual rise of the rates below 50–60 K, not "46 K") |
| D-10: Redfield analysis demonstrates strong local fields and distributed timescales, confirming inhomogeneity | not established |
| E-07: muon-site and dipolar calculations confirm the origin of the broad field distribution | established in part (kilogauss fields that differ between K1 and K2; nothing confirmed against measurement) |
| C-03: Ba3GdRu2O9 has a homogeneous antiferromagnetic ground state with a narrow static field distribution | established in part (one bulk transition at 12–15 K; not homogeneity or a narrow distribution) |
| C-08: fundamentally different magnetic behaviour in the two compounds | established in part (different transitions and relaxation rates; same loss of asymmetry; LF for Ho only) |
| F-02: the rare-earth ion tunes the ground state from homogeneous to inhomogeneous through competing 4d-4f interactions | established in part (the two members differ; neither end state nor the mechanism is shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Solid-state synthesis of both samples | 1 | Supported | none | Medium |
| A-02 | EMU for Ho, HIFI for Gd | 1 | Supported | none | High |
| A-03 | α = 0.984 and 1.256 | 1 | Supported | none | Medium |
| A-04 | Ho: orderings at TN1 = 46 K and TN2 = 10 K | 1 | Partially Supported | Minor | High |
| A-05 | Gd: single ordering at 14.5 K | 1 | Supported | none | Medium |
| A-06 | Neutron work shows microscopic K1–K2 coexistence below TN2 | 1 | Partially Supported | Minor | Medium |
| B-01 | Two-exponential fits describe Ho ZF spectra | 1 | Supported | none | Medium |
| B-02 | Two components at all T mean a heterogeneous state | 2 | Unsupported | Major | High |
| B-03 | Both amplitudes drop by about 2/3 near 10 K | 1 | Supported | none | High |
| B-04 | Both rates rise strongly around 10 K | 1 | Supported | none | High |
| B-05 | No oscillations means broadly distributed fields | 2 | Unsupported | Major | High |
| B-06 | Rate maxima near 10 K as critical slowing down | 1 | Supported | none | Medium |
| B-07 | µSR identifies energy scales near 46 and 10 K | 2 | Partially Supported | Major | High |
| B-08 | Finite relaxation persists up to nearly 46 K | 1 | Partially Supported | Minor | High |
| B-09 | Assignment of the 46 K and 10 K scales | 2 | Partially Supported | Minor | Medium |
| C-01 | Exponential plus Gaussian fits describe Gd spectra | 1 | Supported | none | Medium |
| C-02 | Abg = 11 % from the holder, without effect | 1 | Partially Supported | Minor | Medium |
| C-03 | Gd: homogeneous AFM state, narrow static field distribution | 2 | Partially Supported | Major | High |
| C-04 | Gd asymmetry reduced below 14.5 K | 1 | Supported | none | High |
| C-05 | Gd: fast component dominates at low T | 1 | Contradicted | Minor | High |
| C-06 | Gd exponential rate peaks near 14.5 K | 1 | Supported | none | High |
| C-07 | Gaussian (Gd) against exponential (Ho) as narrow against broad | 2 | Unsupported | Major | High |
| C-08 | Fundamentally different behaviour of the two compounds | 2 | Partially Supported | Major | High |
| C-09 | T-dependence of A1/A2 confirms phase coexistence in Ho | 2 | Unsupported | Major | High |
| C-10 | A1/A2 = 1:2 confirms a homogeneous static state in Gd | 2 | Unsupported | Major | High |
| D-01 | At 5 K A1 rises and A2 falls with field | 1 | Contradicted | Minor | High |
| D-02 | λ2 strongly suppressed by field at 5 K | 1 | Supported | none | High |
| D-03 | Incomplete decoupling shows dynamics in the ordered phase | 2 | Partially Supported | Minor | Medium |
| D-04 | Static and fluctuating regions coexist | 2 | Unsupported | Major | High |
| D-05 | Finite relaxation at 50–60 K shows correlated fluctuations | 2 | Unsupported | Minor | Medium |
| D-06 | Redfield analysis restricted to λ2 | 1 | Supported | none | High |
| D-07 | Hloc = 1488, 1412, 1102 G from the Redfield fit | 2 | Contradicted | Critical | High |
| D-08 | Hloc of 842 and 781 G at 50–60 K shows surviving correlations | 2 | Unsupported | Major | High |
| D-09 | τc falls from 0.0215 to 0.0053 µs | 2 | Partially Supported | Minor | Medium |
| D-10 | Redfield analysis demonstrates strong fields, distributed timescales, inhomogeneity | 2 | Unsupported | Critical | High |
| D-11 | Asymmetry not recovered at 2 K in 2000 G | 1 | Supported | none | High |
| D-12 | Amplitude redistribution around 5–8 K at 2000 G | 1 | Contradicted | Minor | High |
| D-13 | A1–A2 covariance does not affect the interpretation | 1 | Unsupported | Minor | Medium |
| D-14 | 2000 G data show static and dynamic components and broad timescales | 2 | Partially Supported | Minor | Medium |
| E-01 | Two Ho muon sites with 1678.3 and 1447.8 G | 2 | Partially Supported | Minor | Medium |
| E-02 | Saturation moments used for K1 and K2 | 1 | Partially Supported | Minor | High |
| E-03 | Two Gd sites with 3247.9 and 5095.2 G | 2 | Unsupported | Minor | High |
| E-04 | Gd fields align perfectly with Gaussian relaxation | 2 | Contradicted | Major | High |
| E-05 | Sites 24l and 12j explain the two components | 2 | Unsupported | Minor | Medium |
| E-06 | Excellent agreement of calculated fields with Hloc | 2 | Unsupported | Major | High |
| E-07 | Calculations confirm the origin of the broad field distribution | 2 | Partially Supported | Major | High |
| E-08 | Effects up to 46 K are consequences of K1–K2 coexistence | 2 | Contradicted | Major | High |
| E-09 | ML-assisted site prediction is novel and cutting-edge | 2 | Unsupported | Minor | Medium |
| F-01 | Ho: multi-scale inhomogeneous magnetic state | 2 | Partially Supported | Major | High |
| F-02 | Rare-earth ion tunes homogeneous to inhomogeneous via 4d-4f competition | 2 | Partially Supported | Major | High |
| F-03 | Inhomogeneity driven by competing 4d-4f interactions, not just anisotropy | 2 | Unsupported | Major | High |
| F-04 | Not reported in any d-f coupled magnetic system | 3 | Unsupported | Minor | Low |
| F-05 | Similar magnetocaloric response of Ho, Tb, Gd members | 1 | Supported | none | Medium |
| F-06 | Ba3HoRu2O9 is unique in its family | 1 | Supported | none | Medium |
| F-07 | Atomic-level view of control knobs for applications | 2 | Unsupported | Minor | Medium |

Counts: 16 Supported, 16 Partially Supported, 17 Unsupported, 6 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. J. Blundell, Spin-polarized muons in condensed matter physics, Contemporary Physics 40, 175 (1999); arXiv:cond-mat/0207699 | full text | confirmed |
| C-002 | S. J. Blundell and T. Lancaster, DFT+µ: Density functional theory for muon site determination, Applied Physics Reviews 10, 021316 (2023); arXiv:2307.10076 | full text | confirmed |
| C-003 | A. D. Hillier et al., Muon spin spectroscopy, Nature Reviews Methods Primers 2, 4 (2022) | abstract | confirmed |
| C-004 | T. Basu et al., Physical Review B 102, 020409 (2020); arXiv:2005.10861 (the paper's Ref. [18]) | full text | corrected |
| C-005 | A. Pandey et al., arXiv:2609.17063, v1 and v2 (the paper's Ref. [35]) | full text | confirmed |
| C-006 | E. Kushwaha et al., Physical Review B 109, 224418 (2024); arXiv:2309.13465 (the paper's Ref. [20]) | abstract | confirmed |
| C-007 | M. Kumar et al., ACS Applied Energy Materials (2026); arXiv:2512.24758 (the paper's Ref. [22]) | abstract | confirmed |
| C-008 | S. Chhillar, K. Mukherjee, C. S. Yadav, J. Phys.: Condens. Matter (2022); arXiv:2110.01417 | abstract | confirmed |
| C-009 | C. P. Slichter, Principles of Magnetic Resonance, 3rd ed. (Springer, 1990) (the paper's Ref. [36]) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists for the paper; nothing was missing on that account.
- Values read from figures carry the reading uncertainties given in `00_extraction.md`; the review had no access to the underlying data.
- Ref. [36] (Slichter) could not be opened; the form and validity range of Eq. (4) were not checked against it. The Critical finding uses only the paper's own equation, table and figure.
- The numerical frequency limit of the ISIS instruments was not verified from a source; the review relies on the paper's own statement that fast precession may be unresolved, on the general statement in [C-001], and on the observed missing asymmetry.
- Refs. [20] and [22] and the uncited study [C-008] were read at abstract level with text searches, not in full. The Supplemental Material of Ref. [18] was not read. Refs. [21], [37], [38], [41]–[46] were not opened.
- The publisher's pages of the American Physical Society could not be opened; arXiv author manuscripts were read instead, and may differ in detail from the published versions.
- The muon-site calculation could not be reproduced: neither the code nor its inputs are available.
- No search was made for counter-examples to the novelty statement F-04.
- No person has checked this review.
