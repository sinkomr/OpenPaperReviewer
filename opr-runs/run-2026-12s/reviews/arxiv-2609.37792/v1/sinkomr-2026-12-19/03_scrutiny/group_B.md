# Group B: Magnetization and the TC systematics

### B-01: Long-range ferrimagnetic order in all mixed-B samples

**Claim (verbatim).** "all mixed-cation compositions retain robust long-range magnetic ordering with well-defined ferrimagnetic transitions." (p.5)

**Internal evidence.** Fig. 5a shows FC χ(T) only, for five samples, at an unstated field. Each curve rises on cooling; MnCrFeGa, MnCrFeGaAl and MnCrFeGaTi pass through a broad maximum near 30–45 K and decrease below it, and the Al curve has a tail extending 50 K or more above its drawn TC (the Ti curve falls sharply near 120–135 K, so it has no comparable tail). No ZFC curve, M(H) loop, AC susceptibility or remanence is in the main text (the SI is said to hold magnetization data; not supplied). Long-range order is shown by NPD only for MnCrFeGaTi (D-05). For MnCr, MnCrFe (same sample as [16], where NPD exists), MnCrFeGa and MnCrFeGaAl the evidence for long-range, ferrimagnetic order is the shape of one FC curve.

**Literature.** The same group's [11] reports FC/ZFC irreversibility for related chromites (C-002), and [10]'s abstract (not opened) reports spin-glass-like transitions for Ga and Al end members (C-009, unverified); both mean that a susceptibility upturn alone has not been taken as proof of order in this family.

**Alternatives.** Cluster-glass or spin-glass freezing with ferrimagnetic short-range order; canted ferrimagnetism with a low-temperature freezing (the downturn below about 40 K is compatible with this).

**Standard practice.** ZFC/FC splitting, M(H) hysteresis and a field stated; ideally NPD or AC susceptibility (P-5, P-25). Partly in SI.

**Strongest reading.** All five samples show a magnetic transition with a net moment (FC susceptibility upturn); long-range collinear ferrimagnetic order is shown for MnCrFeGaTi and, by [16], for MnCrFe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, p.6; Fig. 7
- **Would settle it:** ZFC/FC and M(H) loops at stated fields, or NPD, for MnCr, MnCrFeGa and MnCrFeGaAl.
- **Summary:** Order is shown by neutrons for one sample here (MnCrFe has neutron data in [16]); for the rest an FC susceptibility curve cannot distinguish long-range ferrimagnetism from glassy freezing, and the TC averages depend on it.

### B-02: Measured TC closely matches the arithmetic average of end-member TCs

**Claim (verbatim).** "the experimentally measured TC values closely match those estimated from the arithmetic mean of the TC values of the corresponding single-B-site parent compounds" (p.5)

**Internal evidence.** Inputs (table beside Fig. 5c): Cr 35, Mn 88, Fe 650, Ga 0, Al 0 K; Ti is not given, so zero is assumed. Recomputing the equal-weight average and reading the measured values from Fig. 5c (±3 K; drawn bars about ±5–7 K, origin unstated):

| B | average (K) | measured (K) | difference | relative |
|---|---|---|---|---|
| MnCr | 61.5 | 82 | +20.5 | +33% |
| MnCrFe | 257.7 | 296 | +38.3 | +15% |
| MnCrFeGa | 193.2 | 192 | −1.2 | −0.6% |
| MnCrFeGaAl | 154.6 | 145 | −9.6 | −6% |
| MnCrFeGaTi | 154.6 | 135 | −19.6 | −13% |

RMS deviation 21.8 K. Four of five points differ from the line by more than their drawn bars. A least-squares line of measured against predicted has slope 1.08 and intercept −8 K, so a 1:1 relation is a fair description with scatter of about 20 K. The rule has no fitted parameter, which is a real strength: it is a prediction. For comparison, a crude dilution baseline, a least-squares line in the Fe fraction alone (two fitted parameters), leaves an RMS of 32 K, worse than the parameter-free rule (22 K): this review therefore does not show that simple dilution does better, only that the authors test no baseline. The MnCrFe point is the sample of [16] (TC 293 K there; C-001), not new data. TC is not defined in the paper (onset, inflection, or slope; [14] uses a slope method, C-003), and the end-member values carry no uncertainty and enter the average without one.

**Literature.** [14] reports a near-linear fall of TC with non-magnetic dilution in a spinel HEO (C-003): a smooth dependence on the magnetic fraction is already known and is a natural baseline. The Fe end member (650 K) contributes 84% of every Fe-containing average, so the comparison is mainly a test of how TC falls as Fe is diluted.

**Alternatives.** (i) Simple magnetic dilution with Fe-dominated A–B coupling, which also gives a monotone, roughly linear dependence; the data cannot separate it from a "mean of TCs" because only five compositions span about 60–300 K and all share one A site. (ii) Different TC definitions shifting each point by tens of K (the Al and Ti curves are broad).

**Standard practice.** Uncertainties on measured and input TCs carried into the comparison; a stated TC definition; a baseline; compositions chosen to test the rule, including ones where Fe is not the main contributor (P-4, P-21, P-23, P-24, P-26).

**Strongest reading.** Across five compositions of this family, TC follows the equal-weight mean of the end-member values with no fitted parameter and an RMS scatter of about 22 K (up to +38 K and −20 K), larger than the error bars drawn; this is a useful rough rule, not a close match.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-01, B-05
- **Basis:** paper: Fig. 5c, p.6 (differences recomputed above); C-001; C-003
- **Would settle it:** TC with stated definition and uncertainties for each end member and mixture in the same measurement, plus a composition where the average is far from the Fe-dilution line.
- **Summary:** A zero-parameter average tracks five compositions to about 22 K RMS, but four points lie up to 38 K from it, beyond their error bars, and no dilution baseline is tested.

### B-03: "Strikingly linear dependence" of TC on end-member TCs

**Claim (verbatim).** "we uncover a strikingly linear dependence of the magnetic transition temperature (TC) on the TCs of the corresponding single B-site high-entropy systems." (Abstract)

**Internal evidence.** Fig. 5c plots measured against predicted TC with a slope-1 line that is not fitted. No linear regression, correlation coefficient or confidence interval is given. A fit of my own gives slope 1.08 and intercept −8 K for five points (scatter as in B-02), but with five points on one A site, and the Fe fraction controlling the x-axis, "linear dependence" reduces to "TC falls roughly in proportion to the weighted end-member TCs". The dependence on the end-member TCs themselves (as opposed to a few varied compositions) is not tested: the end-member TCs are not varied independently.

**Literature.** See B-02.

**Alternatives.** As B-02.

**Standard practice.** Regression with uncertainties and a test against a null; more compositions (P-20, P-21).

**Strongest reading.** Across five compositions, TC is roughly proportional (slope about 1) to the equal-weight mean of the end-member TCs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-02, B-05
- **Basis:** paper: Fig. 5c, p.6
- **Would settle it:** regression of TC on the weighted mean with uncertainties over more compositions, including unequal weights.
- **Summary:** A slope-1 trend is visible for five points; "strikingly linear" outruns an unfitted line and five compositions.

### B-04: The trend persists in the Al and Ti compositions

**Claim (verbatim).** "Remarkably, this trend persists even in highly complex (Ni0.2Mg0.2Co0.2Cu0.2Zn0.2)(Cr0.2Mn0.2Fe0.2Ga0.2X0.2)2O4, X = Al and Ti." (Abstract)

**Internal evidence.** Fig. 5c: Al sample 145 K vs 154.6 K predicted (−9.6, −6%), Ti sample 135 K vs 154.6 K (−19.6, −13%). For Al the prediction uses measured end members; for Ti it uses an assumed zero for a Ti end member that the paper never reports (Fig. 1b lists Cr, Fe, Al, Ga, Mn). The Al sample's XRD, Raman, XAS and NPD are not shown; only χ(T) and the lattice constant. In the average these two samples differ from MnCrFeGa only by an added zero-TC component that scales all TCs by 4/5; the data show that the TC falls by that factor to within 10–20 K. The Ti sample's TC is below the prediction by more than its error bar.

**Literature.** See B-02.

**Alternatives.** The agreement for these two is what simple dilution of the MnCrFeGa composition would give.

**Strongest reading.** Adding a fifth, non-magnetic cation to MnCrFeGa lowers TC by roughly the 20% expected from dilution (about −10 K for Al, −20 K for Ti relative to prediction); for Ti the end-member input is an assumption.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-02
- **Basis:** paper: Fig. 5c, Fig. 1b, p.2 and p.6
- **Would settle it:** the measured TC (or lack of order) of the Ti end member, and the Al sample's structural and spectroscopic data.
- **Summary:** The dilution step is reproduced to about −10 K (Al) and −20 K (Ti, with an assumed zero end member), a weaker statement than "persists".

### B-05: End-member TCs are taken from [10–12]

**Claim (verbatim).** "Magnetic transition temperatures for single B-site compositions are taken from ref [10, 11]" (Fig. 5 caption)

**Internal evidence.** The Fig. 5 caption cites [10, 11], the Fig. 1 caption [10–12]. The end-member values enter every point of Fig. 5c.

**Literature.** [11] was opened: its Table III gives the Cr end member as 35 K, labelled AFM (TN), with a Curie–Weiss temperature of −467 K (C-002). Fig. 1b's axis is labelled "TC (TN)", but the text and the Fig. 5c table call all values TC and average them. [10] and [12] were not opened (C-009, C-008): the Mn (88 K, tetragonal, ferrimagnetic by [10]'s abstract), Fe (650 K), Ga and Al (0) values are unverified, and the abstract-level summary of [10] describes frustrated or glassy Ga and Al compounds (not a plain paramagnet). No source gives a Ti value.

**Alternatives.** Different synthesis or TC definition for end members than for mixtures would change the inputs.

**Standard practice.** Same-batch end members with the same TC criterion (P-22, P-24).

**Strongest reading.** The Cr value is confirmed (as a Néel temperature); the others are plausible and unverified here; the Ti entry is missing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 5c table; C-002
- **Would settle it:** the Mn, Fe, Ga, Al values from [10] and [12] with their TC definitions, and a Ti end-member measurement.
- **Summary:** Cr is confirmed as a TN; Mn, Fe, Ga, Al could not be checked; Ti is absent.

### B-06: J mirrors TC and averages arithmetically

**Claim (verbatim).** "the evolution of J mirrors that of TC, exhibiting a nearly arithmetic compositional dependence" (p.5–6)

**Internal evidence.** Fig. 5b, read to ±0.05 in J: Al/Ga 0.75, Cr 2.50, Mn 3.18, Fe 3.87; mixtures CrMn 2.85, CrMnFe 3.22, CrMnFeGa 2.78, CrMnFeGaAl 2.50, CrMnFeGaTi 2.53. Equal-weight means of the end-member J: CrMn 2.84, CrMnFe 3.19, CrMnFeGa 2.58 (plot +0.20), CrMnFeGaAl 2.21 (plot +0.29, +13%). So J is roughly arithmetic. But TC is not a function of J in Fig. 5b: Mn (J ≈ 3.2) has TC 88 K and CrMnFe (J ≈ 3.2) has 296 K; Cr (J = 2.5) 35 K and CrMnFeGaAl (J = 2.5) 145 K. No µeff, Curie–Weiss fit, or formula for J (from L and S or from S alone) is given, and the Ti J cannot be averaged (no end member). The mean-field form TC ∝ Jex J(J+1) is not tested.

**Strongest reading.** J, derived in an unstated way, averages roughly linearly (within 13%); "mirrors TC" holds only in the sense that both are weighted averages, since TC is not a single-valued function of J.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, p.6 (values read and averaged above)
- **Would settle it:** a table of µeff, J and Curie–Weiss fits for every sample.
- **Summary:** J averages to about 13% but does not determine TC (Fig. 5b); inputs are not given.

## Group B summary

- Verdicts: 0 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
