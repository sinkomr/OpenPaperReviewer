# Group D: Comparison of detection methods

### D-01: Sectors match or exceed harmonics

**Claim (verbatim).** "Normalized by the counting noise, sector dark-field analysis matched the harmonics" (Abstract, p. 1)

**Internal evidence.** Table 2, sectors vs harmonics: annealed (100) 47.3/47.0, 46.1/44.2; (010) 57.7/56.0, 52.8/51.1; as-cast (100) 19.1/19.5, 11.7/9.6; (010) 55.3/47.6, 43.7/37.5; weak (200), (300): sectors higher.

**Literature.** No outside source is needed.

**Alternatives.** Detection fractions at a control-band threshold could hide different in-band false rates; Table S9 tests only harmonics and GLRT. The injection (Table 4) independently puts sectors close to harmonics.

**Standard practice.** P-11: in-band rate for sectors would be optional.

**Strongest reading.** Sectors are at least as good as harmonics here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables 2, 4
- **Summary:** In Table 2, noise-normalized sectors are within 0.4 points of the harmonics or above them in the populated bands.

### D-02: Holds for (100) and (010), not against MAD sectors at (200)/(300)

**Claim (verbatim).** "and detected several times more than other established methods." (Abstract, p. 1)

**Internal evidence.** Text restricts the comparison to (100) and (010) ('2.5–10 times more than with the MAD'), which Table 2 confirms (2.5 to 9.9). Weak reflections, annealed F: sectors noise/MAD = 9.1/6.3 = 1.44 at (200) and 16.3/9.8 = 1.66 at (300); unfiltered 1.44 and 1.44. As-cast (200), (300): all values lie near the 1% false-alarm level. Against per-pattern polar peaks the annealed (200)/(300) ratios are 3.3–3.6 (filtered) and 3.5–5.7 (unfiltered), so the shortfall is against MAD sectors.

**Literature.** The published method of [C-003] for face-on domains, template matching, is not among the comparators (B-07).

**Alternatives.** The authors can reply that Results p. 14 names (100) and (010), and that as-cast (100), a weak case in the abstract's own wording, gains 3.7–4.7× over MAD sectors. Both are right and narrow the finding to the higher orders; the abstract and Discussion p. 19 still give no band. Part of the polar-peak gap is pooling, not the method: pooled polar peaks reach 32.8% at annealed (100), so 47.3% is 1.4× that.

**Standard practice.** P-4, P-13: the abstract should carry the same band restriction as the text.

**Strongest reading.** For the (100) and (010) bands, noise-normalized sectors detect several times more than MAD-scored sectors and than per-pattern polar peaks (2.4× at annealed filtered (100)). For annealed (200) and (300), about 1.4–1.7× over MAD sectors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; C-003
- **Would settle it:** State bands and comparators in the sentence; add template matching as a comparator.
- **Summary:** Holds for (100) and (010), including as-cast (100); for annealed (200)/(300) the gain over MAD-scored sectors is only 1.4–1.7×.

### D-03: GLRT/harmonics ratios at (100) and (010) are 1.18–1.40 in

**Claim (verbatim).** "The likelihood-ratio test detected 20–40% more" (Abstract, p. 1)

**Internal evidence.** Recomputed: 1.26, 1.23 ((100) annealed F, U); 1.21, 1.18 ((010)); 1.26, 1.28, 1.38, 1.40 (as-cast). The text says 18–40%. Against noise-normalized sectors the range is 1.05–1.29, so 'more' refers to the harmonics. Annealed (200) and (300) gain more (1.45–2.0).

**Literature.** No outside source is needed.

**Alternatives.** In-band false-alarm rates differ: antisymmetric GLRT 1.25% vs three-fold harmonic 0.90% at annealed F (100), but 0.28% vs 0.38% at (010) (Table S9), too small to produce 20%.

**Standard practice.** P-11.

**Strongest reading.** As written, relative to the harmonics.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables 2, S9
- **Summary:** GLRT/harmonics ratios at (100) and (010) are 1.18–1.40 in four scans.

### D-04: (0.54/0.66)² = 0.67 (F) and (0.60/0.80)² = 0.56 (U) against

**Claim (verbatim).** "for narrow arcs like the measured ones, needed about a third less dose." (Abstract, p. 1)

**Internal evidence.** Recomputed from Table 4: dose ratio (A_GLRT/A_harm)² = 0.67 (F), 0.56 (U); against noise-normalized sectors 0.58, 0.64. SNR ∝ √dose is assumed.

**Literature.** No outside source is needed.

**Alternatives.** The injected pairs share the GLRT template's radial Gaussian and, at 12°, its azimuthal shape; only azimuthal width was varied (Table S3, favourable for GLRT at 6–12°, against it at 30°). Injection omits charge sharing and centring error. Measured widths come from strong detections (D-06).

**Standard practice.** P-12: a radial-width mismatch test would be informative; optional.

**Strongest reading.** About a third less dose than the harmonics for arcs of 6–12° that match the template radially.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables 4, S3
- **Summary:** (0.54/0.66)² = 0.67 (F) and (0.60/0.80)² = 0.56 (U) against harmonics, in an injection of template-shaped arcs.

### D-05: Holds at amplitude 1, not at 6° and amplitude 1.5

**Claim (verbatim).** "For arcs of 6–12°, the GLRT recovered the most pairs" (Results, p. 14)

**Internal evidence.** Table S3: at amplitude 1 the GLRT (or free-width GLRT) leads at 6° and 12°; at amplitude 1.5 and 6°, pooled polar peaks 88.1%, free-width 82.9%, GLRT 82.7%.

**Literature.** No outside source is needed.

**Alternatives.** The sentence cites Fig. 5G, which shows amplitude 1 only, and there a GLRT variant leads at 6° and 12° (at 6° free width 70.2%, fixed width 69.9%). It also cites Table S3, whose amplitude 1.5 row does not follow at 6°.

**Standard practice.** P-2.

**Strongest reading.** True at amplitude 1, and at 12° for both amplitudes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3, Fig. 5G
- **Would settle it:** Add 'at amplitude 1'.
- **Summary:** True at amplitude 1 and at 12°; at 6° and amplitude 1.5, pooled polar peaks recovered 88.1% against 82.7% for the GLRT.

### D-06: Widths were established on strong detections; the deposited

**Claim (verbatim).** "For the lamellar arcs of these films the template therefore applies, and the GLRT is the most sensitive method." (Results, p. 15)

**Internal evidence.** Widths (median σ 10°, 90% below 14–17°) are from detections above twice the threshold.

**Literature.** The deposited results file [C-005] also tabulates weak harmonic detections (threshold to twice threshold), not reported in the paper: annealed F median 10°, 90th percentile 25°; as-cast F median 12°, 75th percentile 25°.

**Alternatives.** Width fits on weak signals are noisy and drift to wide templates, so these numbers do not show the weak arcs are broad. They do leave the width of the marginal population, where the choice of method matters, unestablished. At σ = 20–30° the GLRT is no better than harmonics (Table S3).

**Standard practice.** P-12.

**Strongest reading.** GLRT is the most sensitive for the strong arcs measured; probably but not demonstrably for weak ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S3; C-005
- **Would settle it:** Width of an average over weak detections, aligned on the fitted angle, on independent patterns.
- **Summary:** Widths were established on strong detections; the deposited results show broader best-fit widths among weak ones.

### D-07: Agreement on joint detections is confirmed in deposited

**Claim (verbatim).** "Where two methods both detected a pattern, their orientations mostly agreed within 15°, so the additional detections extend the same domains rather than adding random orientations." (Results, p. 14)

**Internal evidence.** The paper gives no number or figure.

**Literature.** The deposited results [C-005] give, for harmonics and GLRT, 82–86% agreement within 15° at (100) and 73–76% at (010) on jointly detected patterns.

**Alternatives.** GLRT-only detections could include more false ones than joint detections; agreement on the joint set cannot show otherwise. The injection benchmark (Table 4, angle-checked) is separate evidence that extra GLRT detections are largely real.

**Standard practice.** Show orientations of GLRT-only detections against neighbouring joint detections.

**Strongest reading.** The two methods mostly agree where both detect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Orientation coherence of GLRT-only detections with adjacent joint detections.
- **Summary:** Agreement on joint detections is confirmed in deposited results, but it does not test the additional, single-method detections.

### D-08: Normalization changes sector detections 2.5–10× at strong

**Claim (verbatim).** "For detection, normalizing each pattern by the measured counting noise, with a three-fold harmonic as noise reference, a model of the zero beam and one false-alarm rule, mattered more than the choice of basis" (Conclusions, p. 20)

**Internal evidence.** Strong bands: MAD→noise 2.5–10×, sectors→GLRT 1.05–1.29×. Weak (200): 1.44 (normalization) vs 1.43 (GLRT over sectors), a tie; (300): 1.66 vs 1.38. The ZB model and three-fold reference are not isolated by this comparison; η columns of Table 3 isolate the ZB model for F/U only.

**Literature.** No outside source is needed.

**Alternatives.** Pooling also differs from per-pattern peaks, but the sector pair differs only in normalization.

**Standard practice.** P-4.

**Strongest reading.** Holds clearly for strong bands and marginally for weak ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables 2, 3
- **Summary:** Normalization changes sector detections 2.5–10× at strong bands; basis changes are 1.2–1.4×.

### D-09: Threshold transfer

**Check.** Table 2 control2: polar peaks 0.0–0.8%, all other methods 0.9–1.6%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Pooled polar peaks give 0.0% in control2 for filtered scans against a nominal 1%.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
