# Group C: Scaling and the critical exponent

### C-01: Scaling collapse confirms finite-size scaling

**Claim (verbatim).** "The scaling collapse is well preserved across a wide temperature window, confirming the applicability of the finite-size scaling framework." (p. 8)

**Internal evidence.** The collapses are in Figs. S2 and S3, which were not supplied; the main text shows none. The procedure (p. 8) rescales each group of isotherms "with respect to the lowest available temperature" and takes zν from the slope of ln(T/T0) against ln(t). The width of the temperature window, the number of isotherms per group and the collapse quality are not stated in the main text.

**Literature.** The same procedure is described for Pb (C-001), which quotes a fitted slope with uncertainty (zν = 3.42 ± 0.25 for one group) and shows collapses in its supplement.

**Alternatives.** Not assessable without the collapses.

**Standard practice.** Show at least one collapse and the zν uncertainty (P-9, P-10, P-11, P-22).

**Strongest reading.** None can be formed without the figures.

**Severity (Phase 7 re-rating).** Marked Major at first. The paper does give the collapses (Figs. S2 and S3, p. 8); what is missing is the reviewer's access to them, not a defect found in the paper, and the weaknesses of the zν analysis that can be seen from the main text are rated under C-02 and C-05 (Major), which this claim blocks. A reporting gap (the key evidence of the scaling is only in the supplement, with no uncertainty on zν in the main text) is a Minor finding.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Figs. S2, S3 not supplied
- **Would settle it:** the scaling collapses and the ln(T/T0) versus ln(t) fits with uncertainties for every group, for the 13, 12 and 11 nm films.
- **Summary:** The collapses that support the zν analysis are only in supplementary figures that were not available.

### C-02: Divergent critical exponent, indicating a quantum Griffiths singularity

**Claim (verbatim).** "Transport measurements show a divergent critical exponent near the quantum critical point, indicating a quantum Griffiths singularity (QGS)." (Abstract, p. 1; Summary p. 13: "the critical exponent diverges for all films")

**Internal evidence.** Four data sets carry this: 13 nm Fig. 3b (9 points), Fig. 3c (3 points); 12 nm Fig. 4d (7 points); 11 nm Fig. 4h (7 points). Eq. (3), zν = C(B − Bc**)^(−νψ), is fitted with νψ fixed at 0.6; the free parameters are C and the critical field. (i) Where is the divergence? In Fig. 3b the largest measured zν is about 2.1 at 2.18 T and the curve diverges at 2.46 T, outside the data; in Fig. 4h the largest is 2.4 at 2.2 mT against Bc* = 1.8 mT, a gap of 0.4 mT. In Fig. 3c (8.8 at 1.81 T) and Fig. 4d (10.6 at 1.35 T) one point per panel sits close to the singular field; all other points have zν of about 0.3 to 2.7. (ii) With two free parameters and 3 to 9 points, and the fit form fixed in advance, no uncertainty on zν, no alternative form tried (a constant zν, a power law in T), and the divergent point in two panels a single measurement, the fits do not test the divergence. (iii) For the 13 nm film the same data are given two divergences: toward 2.46 T from below as B rises (Fig. 3b) and toward 1.70 T from above as B falls (Fig. 3c); the text mentions the first only. A single infinite-randomness critical point cannot have two critical fields in one data set. (iv) The zν values depend on the collapses of C-01, not available.

**Literature.** The activated form with νψ = 0.6 is a standard description for 2D random transverse-field Ising criticality (C-004: νψ = 0.60(6)), and the Pb study uses it with the same exponent (C-001). The Pb study quotes zν = 3.42 ± 0.25 for one group and shows zν growing as the field tends to a critical value, with uncertainties given; the claim should be held to that standard (P-26). The Pb source also attributes the anomalous boundary to fluctuations (with strong SOI in the published text), with rare-region scaling kept for zν.

**Alternatives.** A finite-range increase of the effective zν that is not divergent, from the temperature-dependence of a non-monotonic R(T); a fit artefact from the low number of points; a different critical field for each branch (not a single critical point).

**Standard practice.** zν with uncertainties, enough points near Bc* to show curvature to a divergence, and a comparison with a non-divergent form (P-25, P-26, P-22, P-4).

**Strongest reading.** In each film the effective zν grows as B approaches a field that the fit places at 1.7 to 2.46 T (13 nm), 1.25 T (12 nm) and 1.8 mT (11 nm), and an activated form with νψ = 0.6 describes the growth. Whether zν diverges, and at a single critical field, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 3b, 3c p. 9; Figs. 4d, 4h p. 10; p. 8; C-001; C-004
- **Would settle it:** zν with uncertainties at finer field spacing near the fitted critical fields, with a non-divergent comparison fit and a single consistent Bc*.
- **Summary:** zν grows toward fitted fields, but the divergence rests on one point per panel and a fixed-form two-parameter fit.

### C-03: Bc* = 2.46 T from the activated scaling fit

**Claim (verbatim).** "The activated scaling relation provides an excellent description of our experimental data, as illustrated by the solid blue fit in Fig. 3(b), from which we extract a characteristic critical field of Bc* = 2.46 T." (p. 9)

**Internal evidence.** Fig. 3b labels the fitted field "Bc** = 2.46 T"; Fig. 3c labels a second fit "Bc* = 1.70 T"; the text (p. 9) uses Bc** in Eq. (3) and Bc* for 2.46 T. The text does not mention Fig. 3c. The fitted value 2.46 T exceeds the highest crossing field (2.23 T, Fig. 3a) and the T → 0 locus value (1.70 T). No fit quality measure or uncertainty is given; "excellent" is a visual statement for 9 points and two free parameters. Eq. (3) as written, (B − Bc**)^(−νψ), is undefined for the plotted B < Bc**; an absolute value is intended.

**Literature.** The exponents come from [45], [46] (C-003, C-004; see F-07).

**Alternatives.** Not applicable beyond C-02.

**Standard practice.** One critical field per film with an uncertainty, consistent notation (P-3, P-4, P-18).

**Strongest reading.** One fit of the 13 nm data to the activated form gives 2.46 T with no stated uncertainty, and a second gives 1.70 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p. 9; Figs. 3b, 3c
- **Would settle it:** the uncertainty of the fitted critical field and an explanation of the two values.
- **Summary:** 2.46 T is one of two fitted critical fields for the 13 nm film (the other is 1.70 T), with no uncertainty.

### C-04: The divergence is on the superconducting side

**Claim (verbatim).** "here the anomalous phase boundary causes the divergence to occur as the field is lowered toward the superconducting side" (p. 9)

**Internal evidence.** Fig. 3b shows zν rising as B increases toward 2.46 T (the opposite of "lowered"); Fig. 3c shows zν rising as B decreases toward 1.70 T, which fits the sentence. The statement thus matches one of two panels and the other fit goes the other way. The Pb study (C-001) reports divergence "with decreasing field" as the anomalous behaviour.

**Literature.** C-001 supports the direction for Pb.

**Alternatives.** None.

**Standard practice.** A statement of direction should match the figure (P-18).

**Strongest reading.** In Fig. 3c, as in the Pb source, zν rises as the field is lowered; Fig. 3b rises in the other direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 9, Figs. 3b, 3c; C-001
- **Would settle it:** a single stated direction and field range for each film.
- **Summary:** The sentence matches Fig. 3c and not Fig. 3b.

### C-05: Divergence at Bc* ≈ 1.25 T for the 12 nm film

**Claim (verbatim).** "highlights a pronounced divergence when approaching the quantum critical point at Bc* ~ 1.25 T [Fig. 4(d)]" (p. 10)

**Internal evidence.** Fig. 4d has 7 points: zν = 10.6 at 1.35 T, then 2.4, 1.9, 1.4, 1.0, 0.8 and 0.7 at 2.4 to 4.6 T. One point lies within 1.1 T of the fitted Bc* = 1.25 T; the other six follow a smooth decay with field to values below 3. The divergence is carried by that one point and the fit form (νψ = 0.6 fixed, C and Bc* free). No uncertainty is given.

**Literature.** Same as C-02.

**Alternatives.** A smooth increase of zν at low field without divergence.

**Standard practice.** Several points near Bc* with uncertainties (P-25, P-26, P-21).

**Strongest reading.** zν for the 12 nm film increases by a factor of about 15 from 4.6 T to 1.35 T; a divergence at 1.25 T is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4d p. 10
- **Would settle it:** additional isotherm groups between 1.0 and 2.0 T with zν uncertainties.
- **Summary:** zν grows to 10.6 at the lowest-field point; the divergence at 1.25 T rests on that single point.

### C-06: Bc* = 1.8 mT for the 11 nm film

**Claim (verbatim).** "Scaling analysis yielded a low critical field, Bc* of 1.8 mT as seen in Figure 4(h)." (p. 11)

**Internal evidence.** Fig. 4h has 7 points from 2.2 mT (zν = 2.4) to 13.7 mT (0.32); the curve diverges at 1.8 mT, 0.4 mT below the lowest data point. The crossing fields of Fig. 4g run from 1.4 to 13.7 mT. A field of 1.8 mT is of the order of a superconducting magnet's remanent field after excursions to several tesla (speculation: typical values are a few to tens of mT, not verified here; no field calibration or hysteresis check is described). The 11 nm film has Rsq ≈ 21 kΩ at 0 mT and 0.4 K (D-03).

**Literature.** None needed.

**Alternatives.** A fit of two parameters to a smooth decay; an offset in the applied field.

**Standard practice.** Field calibration and remanence statement at the mT level (P-5, P-3, P-4).

**Strongest reading.** A fit places a singular field near 1.8 mT, below the measured range, with no uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Figs. 4g, 4h p. 10
- **Would settle it:** the field zero offset after the last high-field excursion and the fit uncertainty.
- **Summary:** 1.8 mT is a fit parameter below the lowest measured point, with no field-offset or uncertainty statement.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02 (E-01, F-06), C-05, C-06 (D-04)
- Registry changes made in this phase: none
