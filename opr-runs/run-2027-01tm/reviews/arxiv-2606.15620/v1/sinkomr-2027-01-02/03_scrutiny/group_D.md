# Scrutiny: group D, angle dependence and scaling

### D-01: Not purely 2D

**Check.** MR at 90 degrees is 420 % against 22379 % at 0 degrees. With MR roughly quadratic, misalignment alone would need sin(d) = (420/22379)^0.5 = 0.14, about 8 degrees. The angle calibration and the in-plane field direction relative to the current are not stated. Thoutam et al. see finite in-plane MR and 3D scaling in WTe2 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-001
- **Summary:** In-plane MR is too large for a small misalignment, and prior work agrees.

### D-02: In-plane MR order

**Claim (verbatim).** "The in-plane MR decreases monotonically with Ta content at all temperatures, consistent with the progressive increase in mass anisotropy γ." (Table II caption, p. 8)

**Internal evidence.** Traced from the figures at 5 T: Fig. 7b 90 degrees is about 4 % (Table II: 34 %); Fig. 9c is about 3.8 % (Table II: 1.6 %). From the figures the order at 30 K is 81, 4, about 12 % and at 50 K 20, 3.5, 3.7 %: at 30 K the order is broken, and at 50 K x = 0.05 and 0.1 cannot be told apart. The 5 K order is compatible with the figures (about 390, 250 and, very coarsely, 150 to 220 %).

**Alternatives.** Typing errors in Table II or wrong curves in the figures.

**Strongest reading.** In-plane MR decreases with nominal x at 5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b; paper: Fig. 9c; paper: Table II
- **Would settle it:** Correct the table or figures from raw data.
- **Summary:** Figs. 7b and 9c disagree with Table II and break the monotonic order at 30 K and leave none resolvable between the doped crystals at 50 K.

### D-03: In-plane MR reflects gamma

**Claim (verbatim).** "decreases monotonically with Ta content at every temperature, from 420% to 264% to 190% at 5 K directly reflecting the increasing mass anisotropy γ with doping" (Sec. III.D, p. 8)

**Internal evidence.** The in-plane value is not a direct measure of gamma: it scales with the out-of-plane MR, which changes by a factor of 3.75 across the series. The ratio MR(0)/MR(90) is the more relevant quantity: 53, 59, 306 at 5 K.

**Alternatives.** Misalignment, mobility and scattering anisotropy.

**Strongest reading.** The 5 K ratio MR(0)/MR(90) is larger at x = 0.1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Sec. III.D; paper: Table II
- **Would settle it:** gamma from data that obey the scaling.
- **Summary:** In-plane MR depends on mobility as well as gamma, and no gamma exists for x = 0.1.

### D-04: Thermal suppression

**Claim (verbatim).** "The thermal suppression of in-plane MR is most rapid for x = 0.05, reflecting the thermally stabilized γ in that composition." (Table II caption, p. 8)

**Internal evidence.** Calculation, MR(5 K)/MR(50 K) from Table II: 420/19 = 22, 264/3.7 = 71, 190/1.6 = 119. Between 5 and 30 K: 5.5, 7.8, 13.6. A stabilised gamma would also not produce faster suppression by itself.

**Strongest reading.** x = 0.05 is suppressed faster than pristine.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** Correct the sentence.
- **Summary:** Table II itself shows x = 0.1 is suppressed fastest.

### D-05: Pristine scaling collapse

**Claim (verbatim).** "For pristine WTe2, the scaling collapse is excellent at all measured temperatures." (Sec. III.D, p. 9; Fig. 6a)

**Internal evidence.** Eq. (4) has eps^2 = cos^2 + sin^2/gamma^2, so eps(theta) >= cos(theta) for every gamma. A collapse therefore requires MR(theta, 5 T) >= MR(0, 5 cos(theta) T). From the traced 0 degree curve of Fig. 5a, MR(0, 4.33 T) = 0.77 and MR(0, 2.5 T) = 0.26 of the 5 T value. The measured 30 and 60 degree curves reach 0.46 and 0.15. Fig. 6a (5 K inset) instead shows the 30 degree curve ending at about 16 of 19.4 mOhm, a ratio of 0.82. The two figures do not show the same data. With gamma = 6.687 the traced 30, 60 and 90 degree curves fall 1.6 to 1.8 times below the 0 degree curve (figures/scaling_test.png). At 30 K, a collapse only moves points sideways, so each curve in Fig. 6a must end at the resistance measured at 5 T: the 60 degree curve of Fig. 5b gives about 4.4 mOhm (zero-field value 1.07), and Fig. 6a ends it at 3.6.

**Literature.** Thoutam et al. do find this scaling in WTe2, with gamma from 1.9 to 5 [C-001]; that supports the method, not these curves.

**Alternatives.** Wrong angle labels in Fig. 5a (the 30 and 60 degree ratios would need about 48 and 69 degrees at gamma = 6.687), a different data set in Fig. 6a, or an undisclosed adjustment. The paper describes none.

**Standard practice.** Collapse plotted from the same R(H, theta) as the raw figure, with residuals (P-4, P-14).

**Authors' best reply (checked in Phase 7).** The claim also covers 30 and 50 K, and there the raw curves of Figs. 5b and 5c at 30 and 60 degrees do collapse, within about 8 %, for one gamma of about 2.5 to 2.8, though not for the printed 4.901 at 30 K; at 90 degrees the agreement is poorer (up to about 25 %).

**Strongest reading.** The pristine data of Figs. 5b and 5c (30 and 50 K) are approximately consistent with single-gamma scaling at 30 and 60 degrees; the 5 K data are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. 6a; paper: Eq. (4); C-001
- **Would settle it:** Release R(H, theta) tables and replot Fig. 6 from them.
- **Summary:** The 5 K data of Fig. 5a cannot collapse for any gamma; a collapse is possible only at 30 and 50 K.

### D-06: Pristine gamma values

**Claim (verbatim).** "The extracted anisotropy parameter γ decreases strongly with temperature: γ = 6.687 at 5 K, 4.901 at 30 K, and 2.056 at 50 K." (Sec. III.D, p. 9; Fig. 6)

**Internal evidence.** No fit procedure or uncertainty is given, although three or four decimals are quoted. The 90 degree point of Fig. 6b at 30 K is eps = 0.24 (gamma = 4.2), not 1/4.901 = 0.20. The 5 K value rests on data that violate the scaling (D-05).

A Phase 7 fit of the traced 30 and 60 degree curves of Figs. 5b and 5c gives gamma of about 2.5 at 30 K and 2.75 at 50 K, against the printed 4.901 and 2.056; no gamma fits Fig. 5a.

**Alternatives.** gamma chosen by eye on a collapse that is insensitive to it at 90 degrees.

**Standard practice.** Fit criterion, uncertainty, several angles (P-3).

**Strongest reading.** The angular anisotropy of the pristine MR falls from 5 K to 50 K (ratio 53 to 6.4, Fig. 5).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; paper: Fig. 6b
- **Would settle it:** Refit from raw data with uncertainties.
- **Summary:** The printed values do not follow from the plotted curves; only a weaker anisotropy at 30 and 50 K than at 5 K is shown.

### D-07: Monotonic gamma

**Claim (verbatim).** "It is observed that Ta substitution leads to monotonic increase of γ across all temperatures, indicating a progressive deepening of quasi-two-dimensional Fermi surface character." (Abstract; Fig. 8 caption; Sec. IV)

**Internal evidence.** gamma(30 K) = 4.901 at x = 0 and 4.592 at x = 0.05 (Figs. 6a, 8a). No gamma is printed for x = 0.1, where the paper says single-gamma scaling fails. Fig. 8b's own points give at 90 degrees eps = 0.125, 0.278, 0.445, i.e. gamma = 8.0, 3.6, 2.25, against pristine values from Fig. 6b of 6.7, 4.2, 2.05: x = 0.05 is then above pristine only at 5 K by more than the reading error, and below it at 30 K.

**Alternatives.** The small differences may be within the unstated fit uncertainty.

**Standard practice.** Uncertainties on gamma (P-3).

**Authors' best reply (checked in Phase 7).** In Figs. 5 and 9 the x = 0.1 crystal has a larger angular MR anisotropy than the pristine one at every temperature. That is a ratio of MR values, not a mass anisotropy: the paper says x = 0.1 has no single gamma, at 5 K the x = 0.05 crystal is less anisotropic than the pristine one at 30 and 60 degrees, and a fit of the 30 K curves gives gamma 2.5 and 2.7, not resolvably different.

**Strongest reading.** The angular MR anisotropy is larger in the x = 0.1 crystal than in the pristine one.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6a; paper: Fig. 8a; paper: Fig. 8b; paper: Fig. 10
- **Would settle it:** gamma with uncertainties on several crystals from data that collapse.
- **Summary:** The paper's own gamma falls from x = 0 to 0.05 at 30 K, and none is given for x = 0.1.

### D-08: Scaling holds for x = 0 and 0.05

**Claim (verbatim).** "The single-γ scaling holds well for x = 0 and x = 0.05, confirming that anisotropic 3D transport described by a single ellipsoidal effective mass is preserved under moderate Ta doping." (Sec. III.D, p. 9; Abstract)

**Internal evidence.** At 5 K the 30 degree curve reaches 0.46 (x = 0) and 0.58 (x = 0.05) of the 0 degree value at 5 T; Eq. (4) requires at least 0.76 (D-05). Fig. 8a instead shows 48.5 against 65 mOhm (0.74 to 0.75). At 50 K, x = 0.05 gives 0.71 against a bound of 0.78.

**Literature.** Zhu et al. find two electron and two hole pockets [C-004].

**Alternatives.** Even a true collapse would be consistent with, not proof of, a single ellipsoid: WTe2 has several electron and hole pockets [C-004].

**Standard practice.** Collapse from the plotted data with residuals (P-14).

**Authors' best reply (checked in Phase 7).** At 30 K the raw 30 and 60 degree curves of Figs. 5b and 7b collapse on the 0 degree curve, within about 5 %, with gamma of about 2.5 and 2.7. The 90 degree curves do not follow with that gamma (about 2 times below for x = 0, more for x = 0.05), so the narrower form stops at 60 degrees.

**Strongest reading.** At 30 K the x = 0 and x = 0.05 data at 0, 30 and 60 degrees are consistent with single-gamma scaling, with gamma other than printed for x = 0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. 7a; paper: Eq. (4)
- **Would settle it:** Replot from raw data.
- **Summary:** The necessary condition fails at 5 K for both compositions; only at higher temperature can the curves collapse.

### D-09: Thermal stabilisation of gamma

**Claim (verbatim).** "Ta doping progressively suppresses this thermal collapse the drop in γ reduces to 49% at x = 0.05 and 43% at x = 0.1." (Sec. III.D, p. 9; Sec. IV)

**Internal evidence.** The printed values give 1 - 4.081/7.982 = 49 % at x = 0.05 against 69 % for pristine. The 50 K point of Fig. 8b is eps(90) = 0.445 (gamma = 2.25) and eps(60) = 0.62 (gamma about 2.3), not 0.245 and 0.54 as gamma = 4.081 requires; with it the drop is about 72 %, no smaller than pristine. No x = 0.1 value is printed at any temperature, so 43 % has no visible source.

**Standard practice.** All gamma values listed with uncertainty (P-3).

**Authors' best reply (checked in Phase 7).** The raw MR ratios of Figs. 5 and 7 change less with temperature at x = 0.05 than in the pristine crystal. That is not a drop in gamma: no gamma fits the 5 K curves, and x = 0.1 has none at any temperature.

**Strongest reading.** The angular MR ratio of the x = 0.05 crystal varies less with temperature than that of the pristine one.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 8b; paper: Fig. 10
- **Would settle it:** A table of gamma for all x and T with the fits.
- **Summary:** No gamma exists for x = 0.1, and Fig. 8b implies a much larger drop at x = 0.05.

### D-10: Anisotropy ratio constancy

**Claim (verbatim).** "the angular MR anisotropy ratio MR(0°)/MR(90°) for x = 0.05 remains nearly constant between 5 K and 50 K, whereas in pristine WTe2 it collapses by nearly an order of magnitude over the same range." (Sec. III.D, p. 9)

**Internal evidence.** Calculation from the (d) insets and Table II: x = 0.05: 15537/264 = 59, 747/34 = 22, 103.5/3.7 = 28, a change of up to 2.7 times. Using Fig. 7b the 30 K value is about 200. Pristine: 53, 10, 6.7 (a factor of 8, as stated).

**Strongest reading.** The ratio falls less between 5 and 50 K at x = 0.05 (factor about 2) than at x = 0 (factor 8).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; paper: Fig. 7b
- **Would settle it:** Consistent 90 degree data.
- **Summary:** The x = 0.05 ratio is 59, 22, 28 on Table II and about 59, 200, 29 on the figures.

### D-11: Breakdown at x = 0.1

**Claim (verbatim).** "The mass anisotropy scaling that holds for x = 0 and x = 0.05 breaks down for x = 0.1" (Abstract; Fig. 10)

**Internal evidence.** Fig. 10 shows no collapse, and Fig. 9a confirms it: 30 degrees reaches 0.33 of the 0 degree value, below the 0.76 bound. Figs. 5a and 7a give 0.46 and 0.58, also below it, so at 5 K no composition collapses. At 30 and 50 K the contrast is partly real: x = 0.1 gives 0.68 and 0.65 (below the 0.77 bound), pristine 0.81 and 0.84 (above it), and x = 0.05 0.84 at 30 K and 0.71, slightly below, at 50 K. Fig. 10's own 30 degree curve (35.5 of 58 mOhm, 0.61) also disagrees with Fig. 9a (0.33).

**Alternatives.** An angle-calibration or labelling error common to all three sets.

**Standard practice.** One collapse criterion applied to all samples (P-4).

**Strongest reading.** Single-gamma scaling does not describe the x = 0.1 data at any of the three temperatures, whereas at 30 K it can describe x = 0 and 0.05 up to 60 degrees.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9a; paper: Fig. 10; paper: Figs. 5a, 7a
- **Would settle it:** Same residual metric for all three, from raw data.
- **Summary:** x = 0.1 does not collapse; the contrast with x = 0 and 0.05 holds at 30 K but not at 5 K.

### D-12: Excess anisotropy over ellipsoid

**Claim (verbatim).** "The observed MR(0°)/MR(90°) ratio of 306 at 5 K is 3.15 times larger than the single-ellipsoid γ2 prediction" (Sec. III.D, p. 9)

**Internal evidence.** 58211/190 = 306 is right. 306/3.15 = 97 implies gamma = 9.9, which appears nowhere; the text only says gamma approaches about 9. If scaling fails there is no independently defined gamma. The prediction is also gamma^n, not gamma^2, when MR goes as B^n (9.9^1.9 = 78).

**Alternatives.** 90 degree MR of this size is very sensitive to alignment: 190 % of 58211 % corresponds to sin(d) of about 0.05.

**Strongest reading.** The 5 K anisotropy ratio is about 306.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.D; paper: Fig. 10
- **Would settle it:** State how gamma was fixed, e.g. from a named angle.
- **Summary:** The gamma needed for the prediction is never reported.

### D-13: Multi-pocket interpretation

**Claim (verbatim).** "where the angular magneto-resistance anisotropy substantially exceeds single-ellipsoid predictions, pointing to a multi-pocket Fermi surface with distinct anisotropies." (Abstract; Sec. IV)

**Internal evidence.** The argument rests on the x = 0.1 breakdown being distinct (D-11, true at 30 K, not at 5 K) and on an excess over a prediction with no reported gamma (D-12). No multi-band angular model is fitted.

**Literature.** WTe2 is already known to have several pockets with different anisotropies, pristine included [C-004].

**Alternatives.** Misalignment, angle mislabelling, different contact configuration or a data-handling error would also break a collapse.

**Standard practice.** A model or an independent probe of pocket anisotropies (P-7).

**Authors' best reply (checked in Phase 7).** The claim is worded as a pointer ("pointing to"), the x = 0.1 breakdown is real in Figs. 9b and 9c where the pristine data pass (Figs. 5b, 5c), and WTe2 has several pockets [C-004].

**Strongest reading.** The x = 0.1 breakdown is compatible with pockets of distinct anisotropy, which is one possible cause and is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-11
- **Basis:** paper: Fig. 10; paper: Figs. 5a, 7a, 9a; C-004
- **Would settle it:** Quantum oscillations or a multi-band fit after the angle data are verified.
- **Summary:** Multiple pockets are a possible cause of the x = 0.1 breakdown, but no analysis identifies them.

### D-14: Agreement with quantum oscillations

**Claim (verbatim).** "This small but finite anisotropy is consistent with quantum oscillation measurements that reveal a 3D Fermi surface of moderate anisotropy in WTe2 [26, 47]" (Sec. III.D, p. 9)

**Internal evidence.** Ref. [47] was not opened.

**Literature.** Zhu et al. report k_c/k_a between 2 and 3 for all pockets [C-004]; Thoutam et al. find gamma from 1.9 to 5 [C-001]. The 6.687 here is above both and the difference is not discussed.

**Strongest reading.** WTe2 is 3D with moderate anisotropy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-001
- **Would settle it:** Discuss the difference.
- **Summary:** Prior work supports a 3D surface of moderate anisotropy; the 5 K value here exceeds the published range.

### D-15: Comparison with graphite and YBCO

**Check.** 2.056 is below 8 and 12. Refs. [46, 48, 49] were not opened. Thoutam et al. quote 12.1 for graphite and about 8 for YBa2Cu3O7 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The comparison values agree with those quoted in prior work.

### D-16: Measurement geometry

**Claim (verbatim).** "The magnetic field B was rotated from θ = 0° (H ∥ c axis, perpendicular to the ab plane) to θ = 90° (H ∥ ab plane), with the current flowing along the a-axis in the ab plane." (Sec. III.D, p. 7)

**Internal evidence.** The Fig. 3 caption states current along the b axis. The in-plane field direction, and so whether the 90 degree geometry is transverse or longitudinal, is not given. No crystal-axis determination is described.

**Standard practice.** Stated and verified geometry (P-8).

**Strongest reading.** Field was rotated from the c axis toward the plane.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** State I, the rotation plane and how axes were found.
- **Summary:** Fig. 3 and its caption put the current along b.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 7 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-08, D-11
- Registry changes made in this phase: none
