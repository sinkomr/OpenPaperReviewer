# Phase 3: Group C scrutiny (resistive transport)

Reviewer label: GC. Claims C-01 to C-08. Figure readings are my own, made on the embedded images (img/i-012 to i-015, page images h-37, h-38, h-39, h-43) against the axis ticks of each panel; markers were located by pixel position (reading uncertainty: Tc and DeltaT +/- 0.2 K, RRR +/- 0.1, rho +/- 0.1 mOhm cm in Fig. 5a and +/- 0.02 mOhm cm in Fig. 5b). The Supplementary Information (Fig. Z7 with the onset and offset definitions, Fig. Z8, Table ZT3) was not supplied. Sources opened in this run: C-011 (Rotundu et al., full text, arXiv version) and C-140 (Ren et al., full text, arXiv).

## Readings used throughout

| Sample | p (MPa) | Tc onset (K), Fig. 5c | Tc onset (K), Fig. 9b | DeltaT (K), Fig. 5d | RRR, Fig. 5e | rho(280 K), mOhm cm (5a) | rho(50 K), mOhm cm (5b) | RRR recomputed | density (%), Fig. 1 |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 174 | 39.5 | 39.5 | 7.4 | 3.4 | 6.8 | 2.03 | 3.35 | 37.6 |
| S2 | 348 | 40.4 | 40.4 | 7.7 | 3.7 | 5.25 | 1.44 | 3.65 | 38.3 |
| S3 | 522 | 42.3 | 42.3 | 2.5 | 3.6 | 8.1-8.3 | 2.34 | 3.5 | 40.7 |
| S4 | 696 | 41.0 | 41.0 | 4.7 | 3.4 | 5.46 | 1.57 | 3.5 | 48.7 |
| S5 | 870 | 44.0-44.1 | 44.0 | 2.6 | 4.8 | 5.27 | 1.09 | 4.85 | 54.3 |
| S6 | 1044 | 43.4 | 43.4 | 2.45 | 3.6 | 8.2 | 2.25 | 3.65 | 50.8 |
| S7 | 1131 | 37.7 | 37.7 | 5.1-5.2 | 2.8 | 3.44 | 1.17 | 2.9 | 48.5 |

Recomputed RRR = rho(280 K)/rho(50 K) agrees with Fig. 5e within +/- 0.2 for every sample (uncertainty of the quotient: 0.1 for S1 to S4, 0.2 for S5, 0.15 for S7). The Tc onset points of Fig. 9b are the same numbers as those of Fig. 5c (differences below 0.1 K), so Fig. 9b is a replot, not a second measurement.

Spearman rank correlations (exact permutation p-values, two-sided; n = 7 critical value |rs| = 0.786 at p = 0.05, 0.714 at p = 0.10):

| Pair | rs | p | note |
|---|---|---|---|
| Tc onset vs relative density | 0.71 | 0.088 | S1-S6 only (n = 6): 0.94, p = 0.017; dropping S7 raises it, dropping S5 or S6 lowers it to 0.54 |
| Tc onset vs xact (Fig. 2f) | 0.04 | 0.96 | S1-S5 only (n = 5): 0.50, p = 0.45 |
| Tc onset vs pressure | 0.18 | 0.71 | S1-S6 only: 0.89, p = 0.033 |
| xact vs pressure | 0.89 | 0.012 | monotonic rise, while Tc falls at S6 and S7 |
| rho(280 K) vs relative density | 0.02 | 0.99 | no density dependence of the absolute resistivity |
| rho(280 K) vs pressure | -0.23 | 0.61 | |

With seven single samples, a rank correlation of 0.71 is not distinguishable from chance at the 5 % level; the correlation can show that two quantities vary together in this series, not that one produces the other, because pressure, density, xact, phase fractions and any run-to-run variable change together, and S1-S5 is a post-hoc subset chosen at the maximum. It cannot show the size of sample-to-sample scatter at fixed pressure; the series gives only an indirect estimate: the residuals of S1-S6 about a straight line have a standard deviation of about 1.0 K (4 degrees of freedom; an upper bound on noise if the trend is linear), and the S3 to S4 step is -1.3 K.

### C-01: Tc onset of 44.2 K, about 5 K above the lowest-pressure sample

**Claim (verbatim).** "with a superconducting onset temperature of 44.2 K, ~5 K higher than that of the lowest-pressure sample" (Abstract; pp. 15-16; Fig. 5b-c)

**Internal evidence.** Fig. 5c gives S5 = 44.0-44.1 K and S1 = 39.5 K (+/- 0.2 K each); the abstract's 44.2 K is within the reading uncertainty. The difference is 4.5-4.6 K +/- 0.3 K; "~5 K" is a rounding up, and the body text "5-6 K" (p. 15) is larger than the figure allows (P-16, a wording point). The onset definition is in Fig. Z7 (not supplied), so the absolute value cannot be tied to a stated criterion. The offset between samples does not depend on it much: in Fig. 5b the temperature at which rho reaches 10 % and 50 % of its value at 54 K is 41.9 and 43.0 K for S5 against about 37.1 and 38.2 K for S1 (S1 curve partly hidden, +/- 0.3 K), a difference of about 4.8 K at both levels. The 90 % level (47.1 K for S5) lies about 3 K above the plotted onset, so the absolute number is definition-dependent.

**Literature.** Ambient-pressure Pr1111 is reported at about 47 K at optimum doping [C-011]; a high-pressure-synthesised sample reached an onset of 52 K [C-140]. A value of 44 K is within the ambient-pressure range and below its best reports.

**Alternatives.** Thermometer offset or gradient (common to all samples, so it cancels in the difference); a different onset criterion (see above, difference robust); sample-to-sample scatter (one sample per pressure, not excluded; P-6, P-20).

**Standard practice.** Report onset, midpoint and zero-resistance temperatures with stated criteria (P-24); here the criterion sits in the SI.

**Strongest reading.** The S5 sample, measured once, has a resistive onset of 44.0-44.2 K, 4.6 K +/- 0.3 K above that of S1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b-c, Fig. 9b; C-011; C-140
- **Summary:** Measured value matches the figures within +/- 0.2 K and the gain over S1 (4.6 K) is robust to the criterion; the onset definition is in the SI.

### C-02: non-monotonic dependence of the superconducting response on pressure

**Claim (verbatim).** "The superconducting response exhibits a non-monotonic dependence on the pelletization pressure." (Abstract; Sec. III(d); Figs. 5c-e, 8, 9)

**Internal evidence.** Tc onset rises from 39.5 K (174 MPa) to 44.0 K (870 MPa), is 43.4 K at 1044 MPa and 37.7 K at 1131 MPa, with a 1.3 K dip at S4 (Fig. 5c). Over all seven samples Tc vs pressure has rs = 0.18 (p = 0.71), so no monotonic relation holds; over S1-S6 it is 0.89 (p = 0.033). The turn rests on S7, one sample 87 MPa above S6 (the other steps are 174 MPa) whose Tc is 5.7 K lower than S6's, the largest step in the series. Other readouts of S7 (ZFC/FC, Jc(0.5 T) 155 against 430 A/cm^2 for S6, DeltaT 5.2 K) agree that S7 is poorer, but they are measurements of the same sample, not replicates of the pressure effect. S5 and S6 differ by 0.7 K +/- 0.3 K, less than the 1 K scatter above. Fig. 9b repeats Fig. 5c.

**Literature.** No source tests a pressure dependence of this kind in Pr1111. [C-011] and [C-140] bear only on the Tc range.

**Alternatives.** Sample-to-sample variation (furnace position, ampoule, fluorine loss), uncontrolled xact, contact and microstructure variation. Nothing in the main text rules these out; Fig. Z8 (S5 and S7 normalised resistance) is the only reproducibility item and was not supplied.

**Standard practice.** A processing-parameter study reports at least a replicate at one or two settings and the scatter at fixed setting (P-6, P-12, P-20, P-23); none is shown in the main text.

**Strongest reading (as adjusted in Phase 7 adjudication: the claim describes the measured pattern across the series; the causal and replication question belongs to E-03).** In this series of seven single samples Tc onset rises by about 4.6 K from 174 to 870 MPa and falls by about 6.4 K from 870 to 1131 MPa, with S5 and S6 not separable; the fall at the top rests on one sample. That the variation is a dependence on pressure, rather than sample-to-sample variation, is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5c, 9b-c, Sec. II (p. 6)
- **Summary:** Tc rises then falls across the series (4-6 K steps against about 1 K scatter); whether this is a pressure effect is judged in E-03.

### C-03: Tc of S6 and S7

Short form.

**Check.** Fig. 5c gives S6 = 43.4 K and S7 = 37.7 K (+/- 0.2 K), as quoted. The fall from S5 (44.0 K) to S6 is 0.7 K, inside the scatter; "decreases" is only resolved for S7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Fig. 9b
- **Summary:** Quoted values match Fig. 5c and 9b within the reading uncertainty.

### C-04: narrower superconducting transition

**Claim (verbatim).** "It also displays a narrower superconducting transition" (Abstract; p. 17; Fig. 5b, 5d)

**Internal evidence.** The sentence follows "~5 K higher than that of the lowest-pressure sample", so the comparator is S1 (the text, p. 17, compares S1, about 7 K, with S5, about 2.6 K). Fig. 5d: DeltaT = 7.4 K (S1) and 2.6 K (S5), +/- 0.2 K. From Fig. 5b I reproduce DeltaT as onset minus the temperature where rho falls to about 2 % of its 54 K value (S5 41.5 K, S6 40.9 K): 2.6 and 2.5 K, as in Fig. 5d, so the offset is a zero-resistance criterion. The S1 foot (rho above zero between about 33 and 37 K) is visible in Fig. 5b. Width depends on the criterion: between 10 % and 50 % of rho(54 K) the width is about 1.1 K for S5 and about 1.2 K for S1 (S1 partly hidden, +/- 0.3 K); 10-90 % widths are 5.2 K (S5), 5.0 K (S3), 4.7 K (S6) and 6.4 K (S7). S3 and S6 (2.5 K) are as narrow as S5 (2.6 K; difference 0.1 K inside +/- 0.2 K), which the claim does not exclude as written.

**Literature.** Not applicable; a measurement in the paper.

**Alternatives.** Sample inhomogeneity, tails from weak links, and the offset criterion; the definitions are in Fig. Z7 (not supplied). The foot reaches zero within the data range, so a noise-floor effect is unlikely for S1.

**Standard practice.** State criteria for onset and offset and show the width at more than one criterion (P-11, P-24); only the S1 vs S5 contrast is made.

**Strongest reading.** S5 has a transition width (onset to zero resistance) of 2.6 K against 7.4 K for S1 and 4.7-7.7 K for S2, S4 and S7, equal within +/- 0.2 K to S3 and S6; the advantage lies in the zero-resistance foot, not in the steep part.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, 5d
- **Summary:** Against S1 the narrowing is large (4.8 K) and visible in the raw curves; the offset definition is in the SI and S3 and S6 are equally narrow.

### C-05: S5 has the most favorable combination of Tc and sharpness

**Claim (verbatim).** "Thus, the evolution of ΔT provides additional evidence that S5, prepared at 870 MPa, exhibits the most favorable combination of transition temperature and transition sharpness among the investigated samples." (Sec. III(d), p. 17; Fig. 5c-d)

**Internal evidence.** Tc onset: S5 44.0-44.1 K, S6 43.4 K, S3 42.3 K (+/- 0.2 K each); gaps 0.7 K (S5 to S6) and 1.8 K (S5 to S3). DeltaT: 2.6, 2.45, 2.5 K (+/- 0.2 K), so S5 is not sharper than S3 or S6. S3 and S6 differ by 1.1 K and S3 and S4 by 1.3 K in the opposite direction to the pressure order, so differences below about 1 K are within the scatter the series itself shows. The ranking also depends on the readout: at 10 %, 50 % and 90 % of rho(54 K) S5 leads S6 by 0.6, 0.8 and 1.1 K, but the 90 % Hc2 criterion of Fig. 6c puts S6 above S5 at 0 T (about 45.6 K against 44.5 K, +/- 0.3 K), and Hirr(0) the other way (40.5 against 41.8 K).

**Literature.** None needed.

**Alternatives.** The ordering of S5, S6 and S3 may be sample-to-sample scatter; no replicate is given (P-20, P-21).

**Standard practice.** A ranking of near-equal samples needs the uncertainty of each value (P-21, P-23).

**Strongest reading.** S5 has the highest nominal Tc onset (by 0.7 K over S6, not resolved) and a width equal to S3 and S6; S5, S6 and S3 form a group of the best transport samples of the series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-d, 6c, 5b
- **Would settle it:** Tc and DeltaT of replicate samples at 870 and 1044 MPa, giving the spread.
- **Summary:** S5 is among the best, but S6 and S3 are not distinguished from it; this transport result carries the optimum-at-870-MPa reading (E-01), which must be narrowed.

### C-06: RRR increases from S1 toward S5

Short form.

**Check.** Recomputed RRR (rho(280 K)/rho(50 K)) matches Fig. 5e within +/- 0.2: S1 to S4 are 3.4-3.7, flat within about 0.3, and S5 is 4.8; S6 3.6, S7 2.8. The jump at S5 comes from the lowest rho(50 K) (1.09 mOhm cm) at an unchanged rho(280 K); S5 and S6 have onsets 6-7 K below 50 K, so rho(50 K) lies in the rounded region above the transition and RRR is sensitive to it. "Increases from S1 toward S5" holds for the end points, not as a trend; the data show a plateau and a single high point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** RRR with rho(50 K) replaced by the normal-state extrapolation to 0 K, and a replicate of S5.
- **Basis:** paper: Fig. 5a-b; Fig. 5e
- **Summary:** RRR is flat (3.4-3.7) for S1-S4 and peaks only at S5 (4.8).

### C-07: pronounced non-monotonic absolute resistivity

**Claim (verbatim).** "The absolute normal-state resistivity exhibits a pronounced but non-monotonic variation with the applied pelletization pressure, rather than a simple monotonic trend." (Sec. III(d), pp. 14-15; Fig. 5a)

**Internal evidence.** rho(280 K) = 6.8, 5.25, 8.3, 5.46, 5.3, 8.3, 3.44 mOhm cm for S1 to S7 (+/- 0.1): a factor 2.4 between S7 and S3 or S6, far larger than the reading error, and up and down in sequence; rs against pressure -0.23 (p = 0.61). The text hedges the cause ("may reflect ... porosity, and intergrain connectivity"). Absolute resistivity has no relation to density here: rs = 0.02 (p = 0.99), and S4 (48.7 %) and S7 (48.5 %) differ by a factor 1.6 at 280 K. S3 and S6 agree closely (see C-08). No uncertainty of rho from geometry is given; for bar-shaped sintered Pr1111 samples, absolute resistivity is reported as uncertain by up to 30 % [C-011], less than the 2.4-fold spread seen.

**Alternatives.** Geometry and contact-spacing errors (up to about 30 % in [C-011]); sample-to-sample variation; none excluded, none large enough to remove a factor 2.4.

**Standard practice.** Report the specimen dimensions and a geometry uncertainty (P-3, P-4); dimensions are in ZT3 (SI).

**Strongest reading.** The absolute rho(280 K) of the seven samples varies non-monotonically with pressure by a factor 2.4 and does not track density.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 1; C-011
- **Summary:** The plotted factor-2.4 spread is far above the reading error and non-monotonic; geometry uncertainty is not stated.

### C-08: Fig. 5 caption, resistivity of S1-S7

**Claim (verbatim).** "Temperature dependence of the electrical resistivity of PrFeAsO0.7F0.3 samples S1–S7 prepared using different pelletization pressures." (Fig. 5 caption, p. 36)

**Internal evidence.** Seven traces are plotted. In Fig. 5a the S3 (cyan) and S6 (dark red) bands are each 0.25-0.30 mOhm cm thick (16-20 px) and overlap; S6 lies on top; cyan shows as a 1-6 px rim, below it from 100 to 285 K and above it near 60 K. Assuming equal thickness, rho(S3) minus rho(S6) is +0.06 mOhm cm (+2.4 %) at 60 K, about 0 at 80 K, then -0.045 to -0.075 (-0.5 to -1.7 %) from 100 to 280 K (+/- 0.02). Fig. 5b resolves them: 2.42 against 2.35 mOhm cm (+3.3 %) at 54 K, with S3's transition 0.7-0.9 K below S6's at 10, 50 and 90 % of rho(54 K). RRR and DeltaT also agree (3.5 and 3.65; 2.5 and 2.45 K). So the traces are not identical but agree within 3.5 % over 54-285 K, with a sign change near 80 K. S2 and S4 (38.3 and 48.7 % density) agree within 3-7 % below 200 K.

**Literature.** Absolute resistivities of such samples are reported uncertain by up to 30 % [C-011]. Judgement, no source: an effective-medium estimate for insulating spherical pores, sigma/sigma0 = (3 phi - 1)/2, gives a ratio of 2.4 between 40.7 and 50.8 % density; 3.5 % is below both.

**Alternatives.** Two specimens with similar geometry factors and similar intrinsic rho(T); the figure cannot separate these. Dimensions are in ZT3 (SI).

**Standard practice.** Show dimensions and contact geometry per trace (P-19).

**Strongest reading.** Fig. 5a shows seven distinct rho(T) traces; that S3 and S6 are independent specimens with separately determined geometry is not shown by the figure, since their absolute rho agree within 3.5 % (about 0.09 mOhm cm) from 54 to 285 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the dimensions and contact spacing of S3 and S6 (ZT3) and the raw rho(T) files.
- **Basis:** paper: Fig. 5a-b
- **Summary:** Seven different traces are shown; S3 and S6 agree in absolute rho within 3.5 % over 54-285 K.

## Group C summary

- Verdicts: 5 Supported (C-01, C-02, C-03, C-04, C-07), 3 Partially Supported (C-05, C-06, C-08), 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Severities of the Partially Supported claims: C-05 Major, C-06 Minor, C-08 Minor (C-02 was written as Partially Supported/Major and was re-judged Supported in the Phase 7 adjudication, see 07_verification.md)
- Claims that other groups depend on: C-01, C-02 and C-05 (E-01, "most favorable overall"), C-04 (E-01), C-07 and C-08 (discussion of density and connectivity)
- Registry changes made in this phase: none. Recommended: (1) C-05 stays headline no, but E-01 should list C-05 and C-02 under Depends on; (2) C-06 text could be split if the "increases from S1 toward S5" wording is judged to carry two statements (plateau, then jump); I did not split.

## Citations used in this file

```json
[
  {
    "id": "C-011",
    "reference": "C. R. Rotundu, D. T. Keane, B. Freelon, S. D. Wilson, A. Kim, P. N. Valdivia, E. Bourret-Courchesne, R. J. Birgeneau, Phase diagram of the PrFeAsO1-xFx superconductor, Phys. Rev. B 80, 144517 (2009)",
    "identifier": "arXiv:0907.1308",
    "url": "https://arxiv.org/pdf/0907.1308",
    "used_for": ["C-01", "C-07", "C-08"],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "Because the absolute values of the resistivity data carry an uncertainty of up to 30% due to the slightly off-rectangular shape of the bar-shaped samples and the size of the contact pads",
    "note": "Opened the arXiv v1 full text. The same source gives optimal Tc = 47 K at x about 0.15 for ambient-pressure Pr1111 (abstract). Its samples were cold-isostatically pressed bars, not the paper's uniaxial pellets, so the 30 % figure is a scale for geometry uncertainty, not a measured value for this paper."
  },
  {
    "id": "C-140",
    "reference": "Z.-A. Ren, J. Yang, W. Lu, W. Yi, G.-C. Che, X.-L. Dong, L.-L. Sun, Z.-X. Zhao, Superconductivity at 52 K in iron-based F-doped layered quaternary compound Pr[O1-xFx]FeAs, arXiv preprint (2008)",
    "identifier": "arXiv:0803.4283",
    "url": "https://arxiv.org/pdf/0803.4283",
    "used_for": ["C-01"],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "an onset drop of resistivity as high as 52 K, and the unambiguous zero-resistivity and Meissner transition at low temperature",
    "note": "Opened the arXiv full text (4 pages). High-pressure synthesis (6 GPa, 1250 C), nominal Pr[O0.89F0.11]FeAs; used only as a benchmark that Pr1111 onset Tc values above 44 K exist."
  }
]
```
