# Phase 5: Methods deep-dive

## Topic 1: ToF-ERDA depth profiling of Li

**What the paper does.** A 45 MeV iodine beam at 20.3° incidence and exit on a ~450 nm stack, ToF telescope at 40.6°, beam area ~5 mm^2 (p. 4, 7). Profiles in at.% against depth in 10^15 at/cm^2 (Fig. 2, 3). No resolution, no uncertainty, no calibration description.

**What standard practice requires.** A stated depth resolution at the depth of interest and a statement of beam damage to a Li thin film [C-001]: for Li in thin-film batteries a best-case resolution of 120 x 10^15 atoms/cm^2 is reported for optimized light-ion ToF-ERDA and "significantly higher beam damage" for ToF-ERDA than for other ion-beam methods.

**Assessment.** Gap, with sound elements. The profiles resolve the layer sequence (Fig. 2), the Li/Co ratio of ~1.1 in the LCO fits the stoichiometry, and the concentrations of the plotted species sum to about 100 at.% (within ~5 at.%) at the one depth checked (1900 x 10^15 at/cm^2), which an ERDA analysis gives by construction and is not an independent check. What is missing: the resolution (visible edges are 80 to 110 nm wide), the conversion to nm, the uncertainty on every concentration, any beam-damage control, and the processing (smoothing is evident in the curves).

**Claims affected.** B-04, B-05, C-01, D-01, D-02, E-01.

**What would close it.** Resolution from a reference sharp interface; counting-statistics error bars; a fluence series at zero bias.

## Topic 2: Bias protocol and controls

**What the paper does.** Four profiles named 0 V 1st, +1 V, 0 V 2nd, −1 V (Fig. 3), apparently in that order. "+1 V to the anode" (p. 4). Nothing is said about how the stack was contacted inside the ERDA chamber, how long each bias was held, whether profiles were taken under bias ("Li depth profile during biasing" is the plot title), the current, the polarity convention, or the beam fluence per profile.

**What standard practice requires.** Operando ion-beam studies of thin-film cells profile the Li while the cell is charged and discharged [C-002]; recording voltage, current and charge alongside the profiles is standard practice for such a study (the abstract of C-002 does not say what was recorded), and a control needs an unbiased series at the same dose.

**Assessment.** Gap. The only control is a second 0 V profile, which the −1 V profile resembles; it cannot separate field from cumulative beam dose. The inventories read lower after +1 V (524, 509, 498 ± 10; not monotonic over all four profiles).

**Claims affected.** C-01, C-04, C-05, D-02, E-01, E-02.

**What would close it.** A bias protocol with current record; a randomized or repeated order of 0, +1, −1 V; a zero-bias dose series.

## Topic 3: NDP and consistency between the two techniques

**What the paper does.** NDP once, before any bias, calibrated with NIST SRM 2137: 2.21 ± 0.08 x 10^16 Li/cm^2 (p. 4). Combined with ERDA through the 9.3% (p. 5).

**What standard practice requires.** An independent absolute scale should agree with the second method on the same spot. NDP is an established absolute Li method [8]–[12] (abstract of [8] opened only).

**Assessment.** Gap with an inconsistency. The ERDA profile of the same stack integrates to about 5.2 x 10^17 Li/cm^2, 23 times the NDP value, and 5.2 x 10^17 matches the expected content of a ~100 to 200 nm LCO layer where 2.2 x 10^16 matches ~7 nm. The stated stack thickness (~450 nm) also fits the ERDA depth scale. If the NDP figure were a 6Li value, dividing by the natural abundance (about 7.5%, recalled, not checked) would give about 2.9 x 10^17 and leave a factor of about 1.7; the paper says "total lithium" and states no abundance. NDP was not repeated after bias, so it adds no test of conservation. SRM 2137 itself was not opened here; its use as a boron reference is as stated by the paper.

**Claims affected.** A-04, A-05, B-05, D-04, D-05, E-08.

**What would close it.** NDP spectrum with area and efficiency; NDP before and after bias on the ERDA spot; ERDA and NDP on a reference film.

## Topic 4: Uncertainty, statistics and replication

**What the paper does.** One sample, one profile per condition, no error bars, no counting statistics; the NDP value has ± 0.08 x 10^16; "constant within experimental uncertainty" is not quantified; 9.3% has no uncertainty.

**What standard practice requires.** An effect size with an interval, compared with the scatter between repeats (P-3, P-21, P-23).

**Assessment.** Gap. The scatter between the two nominal 0 V profiles can be read from Fig. 3: differences of 4 to 6% of the inventory (gain and loss), against 10 to 11% for +1 V. The paper's main number is only about twice its own repeat scatter.

**Claims affected.** C-01, C-03, C-05, D-01, D-02.

**What would close it.** Repeats and an uncertainty budget.

## Topic 5: Data processing

**What the paper does.** Fig. 2 and 3 show smoothed-looking curves of at.% against depth; integration windows and the route from ERDA events to profile are not stated. The 9.3% derivation is not shown.

**What standard practice requires.** Each step described, raw spectra shown, and the effect shown to survive a change of window or smoothing (P-9 to P-11).

**Assessment.** Gap. The check of this review shows the result depends on the window: the full 0 to 6500 range conserves Li to ~4%, the LCO+LAGP window loses 8%.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Raw ToF-E spectra, stopping powers and code, and window sensitivity.

## Topic 6: Sample preparation and characterization

**What the paper does.** Ion-beam sputtered layers at room temperature on polished Al2O3; ~450 nm; amorphous by assertion (p. 3). One stack.

**What standard practice requires.** Thicknesses and structure measured (P-6, P-24).

**Assessment.** Gap. The element profile shows the sequence and overlap of the layers (the Fe2O3 plateau reaches 30% of nominal). No layer thicknesses, no structural data, no electrochemical characterization.

**Claims affected.** A-02, A-03, B-01.

**What would close it.** XRD or TEM; thickness by profilometry or TEM; cell electrochemistry (I-V, OCV).

## Topic 7: Interpretation: polarization or Li transfer?

**What the paper does.** Interprets the profile change as interfacial ionic polarization from Li moving "toward the LCO/LAGP interface".

**What standard practice requires.** An interfacial space-charge claim comes with a potential or charge measurement and a width [C-003: potential drop of 1.3 V within 10 nm, measured by electron holography].

**Assessment.** Gap. The Li excess lies at the Fe2O3/lower-Cu/substrate range, the response spans ~250 to 400 nm, the amount (~10% of the film's Li, 4 x 10^-4 C over 5 mm^2 by the ERDA scale) is of the size of a bulk battery charge transfer, and the paper offers no measure that separates polarization from faradaic transfer.

**Claims affected.** C-01, C-02, E-01, E-02, E-04, E-05, F-04.

**What would close it.** Potential-profile measurement; operando electrochemistry; a stack with a blocking layer.

## Topic 8: Availability

**What the paper does.** No data or code statement; no supplementary material; no spectra.

**Assessment.** Gap. The profiles cannot be reanalysed.

**Claims affected.** all quantitative claims.

**What would close it.** Deposit the ToF-ERDA event files, profiles and NDP spectrum.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | ERDA analysis repeatable | departs | Topic 1, 5 |
| P-3 | Uncertainty on headline numbers | departs | claims D-01, D-02; Topic 4 |
| P-4 | Uncertainty carried through | departs | D-04; Topic 3 |
| P-5 | Calibration described | not enough detail to tell | A-04, B-05; Topic 1 |
| P-6 | Control where effect absent | departs | C-01, C-04; Topic 2 |
| P-7 | Order and blinding | not enough detail to tell | C-04; Topic 2 |
| P-8 | Alternatives tested | departs | E-01, E-02; Topic 7 |
| P-9 | Processing steps described | departs | Topic 5 |
| P-10 | Raw data shown | departs | Topic 5 |
| P-11 | Robustness to processing choices | departs | D-02; Topic 5 |
| P-12 | Evidence matches tier-3 claims | departs | E-01, E-02, E-03 |
| P-13 | Independent lines of evidence | departs | D-03, E-08; Topic 3 |
| P-14 | Conclusions match results | departs | abstract and p. 8 against Fig. 3; F-01, F-04 |
| P-15 | Values beyond limits | departs | D-04, D-05 (factor 23 to 27) |
| P-16 | Same values everywhere | departs | D-01 (interface region or total), C-05 (completely or close) |
| P-17 | Numbers recomputable | complies (arithmetic); departs (consistency) | D-04, D-05 |
| P-18 | Figures show what text says | departs | B-02, C-01 |
| P-19 | Separate measurements, separate data | complies: the four curves show different noise and detail | Fig. 3, C-03 |
| P-20 | Sample size | departs | E-03 |
| P-21 | Effect size with interval | departs | D-01, C-05 |
| P-22 | Analysis choices disclosed | departs | D-01, D-02 |
| P-23 | Scatter fits measurement | not enough detail to tell | C-03; Topic 4 |
| P-24 | Depth resolution shown | departs | B-04; Topic 1 |
| P-25 | Beam damage quantified | departs | E-01 |
| P-26 | ERDA inventory vs independent inventory | departs | A-04, D-04 |
| P-27 | Bias applied and timed, charge reconciled | departs | C-01, D-05; Topic 2 |
| P-28 | Space-charge vs faradaic transfer | departs | E-02, E-04 |
| P-29 | NDP spot and stack consistent | departs | A-04 |

## Effect on verdicts

No verdict changed in Phases 3 to 5. Phase 7 re-rated B-05 and E-08 (see `07_verification.md`).
