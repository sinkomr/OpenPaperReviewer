# Review of "Controlled fabrication of nano-aperture arrays for superfluid helium weak-link devices"

| | |
|---|---|
| Paper | arXiv:2612.26208v1 (16 December 2026) |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes how free-standing 50 nm silicon nitride films were made by KOH etching and then pierced with Ga+ FIB aperture arrays for superfluid-helium weak links. The SEM data show that the process works: films of up to about 64 µm were released, apertures of roughly 20–80 nm were milled, hole size grows smoothly with exposure, and the holes taper from entrance to exit. The explanatory and quantitative statements built on these data are weaker. The fall in silicon etch rate is seen in one of three sample series and its attribution to mass transport is not tested. The line presented as the etch-rate model is plain cavity geometry. The finished 70 × 70 device is not shown, and its stated 35 nm diameter, on which the comparison with Sato et al. rests, differs from the paper's own 28 nm exit value at the exposure used.

**In plain language.** The authors made very thin membranes with arrays of tiny holes, for experiments with superfluid helium that they have not yet done. The pictures show that the holes and membranes can be made. The reasons given for how the etching behaved are not demonstrated. The final device's specifications are stated but not shown, and some numbers disagree with each other.

## 2. What the paper establishes

- A workable process: photolithography, RIE, KOH release and FIB milling, documented with most parameters (B-01, C-11, E-02).
- Apertures from about 19 to 80 nm, counting both faces, in 50 nm nitride (C-01). Short exposures give round holes (C-03).
- The entrance is wider than the exit by about 25–30 nm from 1 s upward, giving a 14–17° side-wall angle for the stated edge definition (C-07). Imaging both faces in transmission is a sound way to look for taper.
- Exit diameter follows roughly t^0.26–0.28 between 1 and 9 s (C-09).
- Drift distorted the long exposures, and their exclusion is disclosed (C-04).
- The geometry is comparable to nitride arrays that have shown Josephson and phase-slip behaviour (E-02, A-05).

## 3. Main problems

No finding is rated Critical.

### 3.1 Major

#### I-1: Etch-rate decline and its cause (B-04, B-05)

The abstract says the paper shows that the etch rate decreases because mass transport is limited in the deepening cavities. In the Fig. 2 inset only the 520 µm series falls (about 0.97 to 0.74 µm/min between 75 and 325 min). The 510 µm series stays near 1.22 µm/min from 150 to 255 min, and the 500 µm series shows no trend. The fitted curve follows the 520 µm points only. No measurement separates transport from other causes. A bath held at 80 ± 4 °C could by itself change the rate by about ±22 % (assuming an activation energy of 0.6 eV, recalled and not verified). The decline in one series is observed (B-04). Mass transport is only a possible cause, which is how Sec. III words it ("consistent with"); the abstract should say no more than that (B-05).

*What would resolve it:* replicate depth-time series at logged temperature, and stirred against unstirred etching.

#### I-2: Window size and slope (B-06, B-08, B-13)

The text says the green line in Fig. 2 is the prediction of the fitted etch-rate model (B-09, Minor: a misdescription). Its legend is d = a − 523.17, which is d = a − √2 h with h ≈ 370 µm; the rate polynomial does not enter. After over-etching, film size depends on mask size, wafer thickness and (111) undercut, not on the (100) rate history. The stated thickness tolerance of ±15 µm alone moves d by ±21 µm, comparable to the measured 16–64 µm. A refit gives a slope of 1.37 with a standard error of 0.13, which is a marginal departure from 1. Sec. III attributes it to etching kinetics and Sec. IV says it "proves" (111) side-wall consumption; neither is measured.

*What would resolve it:* thickness and backside opening measured on each chip, then d compared with a − √2 h.

#### I-3: Reproducibility is asserted, not measured (B-14, E-01)

No chip count, yield or hole-to-hole diameter spread is given. Each mask size has one point, each exposure time apparently one measured aperture, and the error bars are the spread of four images of that hole. The film size is given as about 50, below 70 and 60 µm.

*What would resolve it:* yield per design and diameter statistics over many holes and several chips.

#### I-4: The final device and its open area (E-04, E-06)

No image or measurement of the 70 × 70 array is shown. It was milled at 1 s, where Fig. 8 gives an exit diameter of 28 ± 1.4 nm and Fig. 7 an entrance of about 54 nm, yet 35 nm is stated. The paper calls the exit diameter the effective size. With 35 nm the open area is 4.7 µm², 1.6 times that of Sato et al. (30 nm, 65 × 65: 3.0 µm²); with 28.5 nm it is 3.1 µm², a ratio of 1.05.

*What would resolve it:* SEM of the finished array and sampled exit diameters.

#### I-5: "Shifts away from a cylindrical puncture regime" (C-08)

No cylindrical stage or breakthrough is observed. The taper is about 11 nm at 0.5 s, about 26 nm at 1 s and flat afterwards. What the data show is sublinear growth with a taper established by about 1 s.

*What would resolve it:* sub-second exposures around breakthrough, ideally with transmitted-ion detection.

## 4. Minor and cosmetic points

- "Several nm" apertures near Tλ conflicts with the paper's own healing-length formula, which gives about 52 nm at 1 mK below Tλ (A-01).
- The healing-length prefactor is 0.3 nm; the cited source gives 0.40 ± 0.05 nm (A-02).
- The mass-flow amplitude attributed to Sato et al. is about ten times the value in the preprint's Fig. 2 (A-06).
- Ref. 26's abstract describes a model; the paper should say whether the 200 Hz and 3 nm it quotes were measured or computed (A-08).
- The cited source for the (111) rate of 0.02 µm/min reports no rate and used 30 wt% KOH at 85 °C (B-03).
- The 8 h estimate comes from a one-series cubic extrapolated beyond its data (B-10). The fitted slope has no uncertainty (B-07). Films "reproducibly obtained" come without counts (B-12).
- Conclusions give 25–55 nm, the abstract 25–80 nm, Fig. 7 about 19–50 nm at the exit (C-02).
- The cone inference lacks an edge criterion (C-05); the two 3 s profiles give 36.2 and 43.2 nm (C-06).
- The exponent does not show that most ions pass through the hole; a Gaussian beam-tail model also gives slow growth (C-10).
- Drift: cause untested and called both constant and decaying (D-02); 8–10 s drift is 8–17 % of 60–80 nm, not below 10 % (D-03); the predicted row shift is about 4.9 µm, not 3.6 µm (D-04).
- Pitch is 0.6 µm in the conclusions and 0.45 µm elsewhere; 0.6 µm would not fit the 40 µm field of view (E-05).
- Table I lists the Kapton diaphragm thickness as the slit film thickness (E-07) and one 30 nm diameter for papers that give about 30, 38 and 90 nm (E-08).
- "Functional" arrays were not tested functionally (E-03); multi-window capability is not shown (E-09); "observed superfluid phase slips" were not observed in this work (E-10).
- The temperature-stability requirement, the Varoquaux deflection, the Rola ratios, the literature (100) rate, the Zhao et al. values and the drift rates and total shift could not be judged (A-04, A-07, A-08, A-11, B-02, D-01, D-05).

## 6. References

Refs 12 and 11 support their use. Ref 25 supports the geometry but not the mass-flow value (preprint). Ref 18 supports the exponent, not the prefactor (abstract). Ref 22 supports the entry only in part and Ref 32 does not (preprints). Ref 26 could be read only as an abstract, which describes a model and does not give the quoted values. Ref 35 does not support the rate it is cited for (full text). Only the abstract of Ref 6 was reached; it gives no rate. Reference records, where an identifier exists, matched; no retraction or correction notice was returned.

## 7. Methods

The exposure series, two-face transmission imaging and the disclosed drift exclusion are sound. Gaps: bath temperature control of ±4 K against the rate variations discussed; no per-chip wafer thickness; no stated edge criterion or scale calibration for diameters; error bars from one hole; no data on the finished device; data only on request.

## 8. What would settle the open questions

1. Replicate etch series with logged temperature, and a stirring comparison (smallest set for I-1, with item 2).
2. A fit and statement restricted to what all series show.
3. SEM of the finished array with a diameter distribution.
4. Per-chip wafer thickness and backside opening.
5. Yield counts and several apertures per exposure.
6. TEM or cross-section of a few holes, and a stated edge criterion.
7. Corrected citations and numbers listed in section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: etch rate decreases | established in part |
| B-05: due to mass transport | established in part (possible cause only) |
| B-06: non-linear window dimensions | established in part |
| B-14: highly reproducible 60 µm films | established in part |
| C-01: apertures of 25–80 nm | established |
| C-07: entrance wider than exit by 25–30 nm | established |
| C-08: shift from cylindrical puncture regime | established in part |
| E-01: reproducible array production | established in part |
| E-02: suitable for weak-link studies (geometry) | established |
| E-04: 70 × 70, 35 nm device | not established (cannot be evaluated: no data shown) |
| E-06: open area exceeds Sato by 1.6 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Aperture size needed near Tλ | 1 | Contradicted | Minor | High |
| A-02 | Healing-length formula | 1 | Partially Supported | Minor | Medium |
| A-03 | Coupling regimes | 1 | Supported | none | High |
| A-04 | Temperature stability requirement | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Sato et al. array | 1 | Supported | none | High |
| A-06 | Sato et al. mass-flow amplitude | 1 | Contradicted | Minor | High |
| A-07 | Varoquaux deflections | 1 | Cannot Evaluate | Minor | Low |
| A-08 | Zhao et al. observations | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | Patterson et al. pores | 1 | Supported | none | Medium |
| A-10 | Fürjes grounding | 1 | Supported | none | High |
| A-11 | Rola stirring ratios | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Initial etch rate | 1 | Supported | none | Medium |
| B-02 | Literature (100) rate | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Literature (111) rate | 1 | Unsupported | Minor | High |
| B-04 | Etch rate falls with depth | 1 | Partially Supported | Major | High |
| B-05 | Mass transport as cause | 2 | Partially Supported | Major | Medium |
| B-06 | Non-linear window dimensions | 2 | Partially Supported | Major | High |
| B-07 | Fitted slope | 1 | Partially Supported | Minor | High |
| B-08 | Slope reflects kinetics | 2 | Unsupported | Major | Medium |
| B-09 | Green line as model prediction | 1 | Contradicted | Minor | High |
| B-10 | Break-through estimate | 1 | Partially Supported | Minor | High |
| B-11 | Mask widening | 1 | Supported | none | Medium |
| B-12 | Films obtained in range | 1 | Partially Supported | Minor | High |
| B-13 | Sidewall consumption proven | 2 | Unsupported | Major | High |
| B-14 | Highly reproducible large films | 1 | Partially Supported | Major | High |
| C-01 | Aperture diameter range | 1 | Supported | none | Medium |
| C-02 | Conclusion diameter range | 1 | Partially Supported | Minor | High |
| C-03 | Short exposures stay circular | 1 | Supported | none | High |
| C-04 | Drift distortion and exclusion | 1 | Supported | none | High |
| C-05 | Cone confirmed by SE and TE | 1 | Partially Supported | Minor | Medium |
| C-06 | Four measurements as error bar | 1 | Partially Supported | Minor | High |
| C-07 | Entrance–exit difference | 2 | Supported | none | Medium |
| C-08 | Departure from cylindrical puncture | 2 | Partially Supported | Major | Medium |
| C-09 | Power-law fit | 1 | Supported | none | High |
| C-10 | Instant puncture and ion transmission | 2 | Unsupported | Minor | Medium |
| C-11 | Through-holes enabled | 1 | Supported | none | Medium |
| D-01 | Initial drift rate | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Cause of drift | 1 | Unsupported | Minor | High |
| D-03 | Impact below ten percent | 1 | Contradicted | Minor | High |
| D-04 | Predicted row shift | 1 | Contradicted | Minor | High |
| D-05 | Observed shift and decay | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Reproducible array production | 1 | Partially Supported | Major | High |
| E-02 | Suitability for weak-link studies | 1 | Supported | none | Medium |
| E-03 | Functional arrays fabricated | 1 | Partially Supported | Minor | High |
| E-04 | Single-window device | 1 | Cannot Evaluate | Major | Medium |
| E-05 | Device pitch | 1 | Contradicted | Minor | High |
| E-06 | Open area exceeds Sato | 2 | Partially Supported | Major | High |
| E-07 | Table I: slit film thickness | 1 | Contradicted | Minor | High |
| E-08 | Table I: prior circular arrays | 1 | Partially Supported | Minor | High |
| E-09 | Arbitrary number of windows | 1 | Unsupported | Minor | High |
| E-10 | Observed phase slips | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-006 | Pal et al. 2021 | abstract | unverified |
| C-008 | Rola 2017 | abstract | unverified |
| C-009 | Yue and Gu 2007 | abstract | unverified |
| C-011 | Fürjes 2019 | full_text | confirmed |
| C-012 | Patterson et al. 2008 | abstract | confirmed |
| C-018 | Henkel et al. 1969 | abstract | confirmed |
| C-019 | Sukhatme et al. 2001 | metadata | unverified |
| C-022 | Hoskinson et al. 2006, Nat. Phys. | full_text | confirmed |
| C-023 | Varoquaux et al. 1987 | abstract | unverified |
| C-025 | Sato et al. 2006 | full_text | confirmed |
| C-026 | Zhao et al. 2019 | abstract | confirmed |
| C-032 | Hoskinson et al. 2006, PRB | full_text | confirmed |
| C-033 | Sudraud et al. 1987 | abstract | confirmed |
| C-035 | Yu et al. 2025 | full_text | confirmed |

## Appendix C: Limits of this review

- The full text of Ref. 6 was not reachable (publisher host blocked by the session's network settings), so the 1.5 µm/min literature value is unchecked. Ref. 8 was read as an abstract only and Ref. 19 as a record only.
- Refs 22, 25 and 32 were read as arXiv preprints; A-06 and E-08 rest on them, and A-01, A-05 and E-06 in part.
- Refs 9, 12, 18, 23, 26 and 33 were read as abstracts only.
- The 0.6 eV activation energy used in B-04 is recalled and unverified; it affects the size, not the existence, of the temperature alternative.
- Values were read from plots (about ±0.03 µm/min, ±1 µm, ±2 nm).
- No data files are public; SEM images were judged at the resolution in the PDF.
