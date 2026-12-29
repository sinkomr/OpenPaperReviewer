# Review of "X-ray induced structural and dynamical changes in supramolecular polymer networks"

| | |
|---|---|
| Paper | arXiv:2611.32349v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper exposes a Cu(I)-crosslinked tetra-PEG hydrogel to 8.05 keV X-rays and follows WAXS, SAXS and XPCS. It reports dose-rate dependent restructuring, a pre-crystallization step, expulsion of water and complex dynamics. The data clearly show that the scattering and the speckle dynamics of the exposed spot change with time at the higher fluxes, and not detectably in the water peak at the lowest ones. The explanations are not established. The falling water peak indicates less water in the beam, not that the network expels it, and the pre-crystallization rests on a broad rise seen clearly in one series. The absolute dose rates do not follow from the stated inputs and beam size, and the plotted slopes are not proportional to dose rate.

**In plain language.** X-rays change this soft material while it is being measured. The paper shows that well. It does not show what the change is, and the stated X-ray doses may be several times too high.

## 2. What the paper establishes

- Relative dose rates set by the silicon absorbers (A-02), and a fresh spot for each series (A-04).
- The WAXS water peak is stable at 98 Gy/s (B-01) and falls and shifts to lower q at 409 Gy/s and above (B-02). These series are a clear, well displayed result.
- At the highest flux, SAXS intensity at q above 0.005 Å^-1 rises two- to threefold (C-01).
- X-ray heating is negligible (C-03), confirmed here by an estimate of about 0.02 K.
- Oscillating two-time correlations appear at intermediate flux (D-03), and the fitted slow decay is compressed (E-04).
- Combining structure and dynamics, and assessing dose with care, is a sound recommendation (F-01).

Values in "Gy/s" below are the paper's nominal labels (see I-4).

## 3. Main problems

### 3.1 Critical

#### I-1: Pre-crystallization is not shown (C-06)

The only support is a rise at 1.2-1.6 Å^-1 that is clear at 1704 Gy/s alone. There are no crystalline peaks, no correlation length, no run that goes on to crystallize, and no control. The body says "might" and "perhaps"; the abstract says the changes are "indicating a pre-crystallization step". Radiation crosslinking or scission, amorphous aggregates, background drift or gas would also raise the signal. Settled by: Bragg peaks growing from this signal at higher dose, or a local probe of PEG order.

### 3.2 Major

#### I-2: Water leaves the beam, but expulsion by the network is not shown (C-07)

The water peak falls while the 98 Gy/s series stays stable, so less water is probably in the illuminated volume (the normalization is not described). Water that only separates locally from polymer stays in the 200 µm beam and still scatters; it must leave the beam, or gas must take its place. Gas could push out gel and water together. At 409 Gy/s the peak falls almost as much as at 1704, while SAXS rises no more than in the control, against a higher polymer fraction. Radiolytic gas is a plausible cause (hypothesis, from unverified yield values): at the nominal doses it would exceed its solubility many times. What stands: water is probably lost from the spot. Settled by: transmission through the spot against time, and the same series on uncrosslinked polymer solution and water.

#### I-3: Low-q rise, SAXS rise and "restructuring" (B-04, C-02, C-05)

The low-q WAXS rise stated for 409 and 1704 Gy/s is marginal at 409 (change +0.008 of the peak height, at most +0.016 in any block, against +0.085 at 1704). The SAXS intensity is said to rise with X-ray intensity, but the stable 98 Gy/s control rises too: by 1.37 at q = 1.45e-3 Å^-1 (1.16 at 409, 1.28 at 1704) and by 1.78 at 0.01 Å^-1 (1.37, 2.73). What stands: at 1704 Gy/s the exposed spot changes on both length scales. The assignment to polymer chains is not tested.

![SAXS curves at three dose rates](figures/fig2_saxs.png)

*SAXS against q (both logarithmic) at, left to right, 98, 409 and 1704 Gy/s; lighter is later. The left (control) panel also rises with time. From Fig. 2 of Gießelmann et al., arXiv:2611.32349v1; cropped to the SAXS row.*

#### I-4: Absolute dose rates (A-03)

Eq. 2 uses 1.13e-15 J for an 8.05 keV photon (correct: 1.29e-15 J; 1.13e-15 J is 7.05 keV) and an exposed area of 1e-4 cm² for a stated 200×200 µm beam (4e-4 cm²). With the stated inputs the top setting gives 1.52e3 Gy/s, not the tabulated 1704; with correct energy and the stated beam area, 4.3e2 Gy/s. The ratios between settings are unaffected. Settled by: measured footprint and flux.

#### I-5: The shift rate is not proportional to dose rate (B-06, B-07)

The slopes are -2.36, -3.41 and -3.39 (1e-5 Å^-1 s^-1) at 409, 835 and 1704 Gy/s. Divided by dose rate they are -5.8, -4.1 and -2.0 (1e-8 Å^-1 Gy^-1), so the dependence does not disappear. The inset looks flat because its axis is of order 1e-5. What stands: the shift grows to about 835 Gy/s and then saturates.

![Fitted slopes against dose rate with inset](figures/fig3b.png)

*The main panel saturates; the inset axis is over 100 times coarser than m/D. From Fig. 3B of Gießelmann et al., arXiv:2611.32349v1; cropped.*

#### I-6: The dynamic sequence in the text is only partly shown (D-05, D-08)

The abstract gives an overall slow-down; at 1704 Gy/s the fitted slow time falls, and the Summary says the dynamics speed up again. The inference to permanent structures rests on this slow-down, and no binding is measured. What stands: the maps evolve in a complex, non-monotonic way that differs with flux, and a fast decay is fitted at 1704 Gy/s.

#### I-7: Origin of oscillations and compressed decays (D-06, E-05)

Heterodyne mixing is a sound reading [C-002, C-003], in other systems. That the two components are polymer populations, or that γ > 1 shows stress relaxation in the network, is not tested. Flow, bubbles, window scattering or beam-driven motion could give both.

#### I-8: Slow relaxation times (E-03)

Times of 3360-4390 s come from delays of 350-700 s, with a shrinking window as they fall. The red fit curves cannot be produced by the stated formula with these times unless the contrast or baseline is near 0.29 and 0.87 instead of 0.16 and 1; neither is reported. Settled by: fits over a common window with stated baseline.

## 4. Minor and cosmetic points

- The article of Ref. 3 was not opened, so the stability of the starting gel is not judged (A-01).
- Low-flux series separate beam-induced change from ageing, but dose, dose rate and elapsed time are not disentangled; nothing is plotted against dose (A-05).
- "Ionization in the PEG chains" should read ionizing radiation: the sample is 96 % water, so water radicals and Cu(I) redox are untested alternatives (C-08).
- The 409 Gy/s cuts show no seconds-scale decay; they are flat to within 0.005 from 1 to 30 s (D-02).
- No cut shows the slow-down in the first 100 s at 835 Gy/s (D-04).
- Peak "narrowing" depends on the background model (B-03).
- The 1.3 Å^-1 feature has no background measurement (B-05).
- The index (210) is probably (120); unverified (B-08).
- No post-exposure mechanical data (C-04).
- "No dynamics" at 98 Gy/s holds only to about 0.01 in C (D-01).
- The supplementary evidence for 1704 Gy/s oscillations is missing (D-07).
- Fast-decay amplitudes are not given (E-01); its trend is nearly flat (E-02).
- The data link is a placeholder (F-02).
- Cosmetic: 98 Gy/s is called the lowest rate (24 is); "four" conditions for five; the Fig. 4 caption gives "1.3, 5.8, 11.8" as dose rates (they are transmissions in %); Table 1 has 1.3 % for 1.4 %; the two-component formula lacks minus signs; "Curves are shifted horizontally" (vertically); the "Supporting information" sentence is cut off.

## 6. References

Heterodyne references 26 and 28 support the general interpretation in other systems. Ref. 3 was seen only as a data record. Refs 16 (dose formula), 24 and 25 (PEG reflections) and 27 could not be opened; Ref. 27 carries a correction whose content was not read.

## 7. Methods

Sound: fresh spot per series, low-flux series as internal reference, simultaneous SAXS/WAXS, two-time display of non-stationarity. Gaps: dose determination, no background or transmission data, no water or unlinked-polymer controls, no replicates, radiolysis not considered, fits beyond the delay window.

## 8. What would settle the open questions

Smallest set; the first two address the water question (I-2) and the Critical finding (I-1):

1. Transmission through the spot against time, and the same series on pure water and an empty cell.
2. Background-subtracted WAXS/SAXS of uncrosslinked tetra-PEG and higher-dose runs, to test for growing PEG order.
3. Measured beam footprint and flux; corrected Table 1.
4. Shuttered runs that separate dose from dose rate and time.
5. Relaxation time against t_w and q for all rates, with baseline and contrast stated.
6. Repeats, data deposit and the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: absolute dose rates | established in part |
| B-04: low-q WAXS rise | established in part |
| B-07: shift correlated with dose rate | established in part |
| C-02: SAXS rise and X-ray intensity | established in part |
| C-05: restructuring over length scales | established in part |
| C-06: pre-crystallization | not established |
| C-07: water expelled | established in part |
| D-05: fast then overall slow-down | established in part |
| D-06: oscillations from multiple populations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | stable, homogeneous starting material | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | relative dose-rate scale | 1 | Supported | none | Medium |
| A-03 | absolute dose rates | 1 | Partially Supported | Major | High |
| A-04 | fresh spot per measurement | 1 | Supported | none | Medium |
| A-05 | isolating beam effects | 2 | Partially Supported | Minor | Medium |
| B-01 | stable WAXS at 98 Gy/s | 1 | Supported | none | High |
| B-02 | water peak falls and shifts | 1 | Supported | none | High |
| B-03 | water peak narrows | 2 | Unsupported | Minor | Medium |
| B-04 | low-q WAXS rise | 2 | Partially Supported | Major | High |
| B-05 | 1.3 Å^-1 feature | 2 | Unsupported | Minor | Medium |
| B-06 | slope divided by dose rate | 2 | Contradicted | Major | High |
| B-07 | shift correlated with dose rate | 2 | Partially Supported | Major | High |
| B-08 | crystalline PEG reflections | 1 | Cannot Evaluate | Minor | Low |
| C-01 | SAXS rise at 1704 Gy/s | 1 | Supported | none | High |
| C-02 | SAXS rise and X-ray intensity | 2 | Partially Supported | Major | High |
| C-03 | heating negligible | 1 | Supported | none | High |
| C-04 | no drying or mechanical change | 2 | Unsupported | Minor | High |
| C-05 | restructuring over length scales | 2 | Partially Supported | Major | Medium |
| C-06 | pre-crystallization | 2 | Unsupported | Critical | Medium |
| C-07 | water expelled | 2 | Partially Supported | Major | Medium |
| C-08 | ionization of PEG chains | 2 | Partially Supported | Minor | Medium |
| D-01 | no dynamics at 98 Gy/s | 1 | Partially Supported | Minor | High |
| D-02 | fast decay at 409 Gy/s | 2 | Unsupported | Minor | Medium |
| D-03 | oscillations at 409 Gy/s | 1 | Supported | none | Medium |
| D-04 | slow-down in first 100 s at 835 Gy/s | 2 | Partially Supported | Minor | Medium |
| D-05 | fast then overall slow-down | 2 | Partially Supported | Major | High |
| D-06 | oscillations from multiple populations | 2 | Partially Supported | Major | Medium |
| D-07 | 1704 Gy/s description | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | slow-down means permanent structures | 2 | Unsupported | Major | Medium |
| E-01 | two processes | 2 | Partially Supported | Minor | Medium |
| E-02 | fast time trend | 2 | Partially Supported | Minor | Medium |
| E-03 | slow time falls 4250 to 3300 s | 2 | Unsupported | Major | Medium |
| E-04 | compressed exponent | 2 | Supported | none | Medium |
| E-05 | stress relaxation | 2 | Unsupported | Major | Medium |
| F-01 | method recommendation | 1 | Supported | none | Medium |
| F-02 | data availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Thavayogarajah, Giesselmann, Zank, Kraft, Ahmadi, Amann-Winkel, Seiffert, Microscopic stru | abstract | confirmed |
| C-002 | Li et al., Intrinsic Dynamics of Amorphous Ice Revealed by a Heterodyne Signal in X-ray Ph | full_text | confirmed |
| C-003 | He et al., Bridging microscopic dynamics and rheology in the yielding of charged colloidal | full_text | confirmed |
| C-004 | Jeffries, Graewert, Svergun, Blanchet, Limiting radiation damage for high-brilliance biolo | metadata | unverified |
| C-005 | Golitsyn et al., Crystallization in PEG networks, Polymer 165, 72-82 (2019) | metadata | unverified |
| C-006 | Takahashi, Tadokoro, Structural Studies of Polyethers. X. Crystal Structure of Poly(ethyle | metadata | unverified |
| C-007 | He et al., Transport coefficient approach for characterizing nonequilibrium dynamics in so | metadata | unverified |
| C-009 | Amann-Winkel, Karina et al., XPCS at elevated pressure and cryogenic temperatures (preprint) | metadata | unverified |
| C-010 | NIST X-ray Mass Attenuation Coefficients, table for liquid water | none | unverified |
| C-011 | Le Caër, Water Radiolysis: Influence of Oxide Surfaces on H2 Production under Ionizing Rad | none | unverified |

## Appendix C: Limits of this review

- Publisher pages refused access and some hosts were outside this session's network settings; Refs 16, 24, 25, 27, the NIST water table and a radiolysis source were not opened. Radiolysis yields and the water attenuation coefficient are unverified and no verdict rests on them alone.
- No supplementary material or raw data. Numbers were read from the vector figures; "peak height" units are measured above the 1.25 Å^-1 level because the plots have no intensity zero.
- Ref. 3 was read only as a data-record description.
