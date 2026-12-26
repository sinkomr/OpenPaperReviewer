# Group C: Zero-field muSR on Ba3GdRu2O9 and the comparison

### C-01: Relaxation peak at the Gd transition

**Check.** Fig. 3d has its maximum (about 2.1 per microsecond) at the 15 K point, and A1 + A2 falls from 11.4 % at 15 K to 5.3 % at 12 K (Fig. 3c). Bulk data give 14.8 K [C-007]. A single transition is seen.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-007
- **Summary:** The rate peaks at the 15 K point and the asymmetry collapses between 15 and 12 K, matching the 14.8 K bulk anomaly.

### C-02: Gd Gaussian is a narrow static field distribution

**Claim (verbatim).** "with Gaussian relaxation consistent with a narrow static field distribution" (Abstract, p. 1; Sec. III, p. 4)

**Internal evidence.** Fig. 3d gives sigma = 0.133 per microsecond at 5 K and 0.262 at 15 K. Dividing by the muon gyromagnetic ratio (0.08516 rad per microsecond per G) gives field widths of 1.6 and 3.1 G. The paper computes static dipolar fields of 3247.9 and 5095.2 G at the two sites (p. 9), that is 277 and 434 rad per microsecond. The Gaussian therefore cannot be the ordered moments' static field distribution. Three further points agree: sigma peaks at the transition and halves on cooling to 5 K, whereas a static ordered field grows on cooling; the Gaussian amplitude is larger above TN (about 6 %) than below (3.6 %); and about 70 % of the sample signal is already lost at 5 K (A1 + A2 = 16.9 % at 50 K, 5.0 % at 5 K). The width could instead be read as a small spread about a large mean field, but such a signal would precess at 44 and 69 MHz; Eq. (3) has no oscillating term and none is seen.

**Literature.** In a powder magnet two thirds of the signal precesses in the internal field and one third is preserved [C-011]. What is left at 5 K (30 %) is that one-third tail, whose slow decay reflects dynamics or weak residual fields, not the width of the static field.

**Alternatives.** Longitudinal relaxation of the one-third tail; a tail shape set by the fixed 11 % background. Neither is discussed.

**Standard practice.** A static Gaussian distribution is identified by a Kubo-Toyabe dip and recovery, or by LF decoupling. Neither is shown.

**Strongest reading.** The slowly relaxing remnant can be fitted by a Gaussian. That remnant does not measure the ordered state's static fields, so no narrower form of the claim about them survives.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; Sec. III, p. 9; C-011
- **Would settle it:** ZF at a continuous source to see the precessing signal, and LF decoupling of the Gd compound to test whether the Gaussian part is static.
- **Summary:** The Gaussian width equals 1.6-3 G, a thousand times below the paper's calculated 3248-5095 G, shrinks on cooling below TN, and exists above TN.

### C-03: Gaussian weight dominates at low temperature

**Check.** At 5 K A2 = 3.6 % and A1 = 1.4 %, so the Gaussian fraction is 0.71; at 50 K it is 0.32. The fraction rises because the exponential part is lost faster, while the Gaussian amplitude itself falls from about 6 to 3.6 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** A2 is about 71 % of the relaxing signal at 5 K, although its absolute size falls below TN.

### C-04: Fast component dominates in ordered Gd compound

**Claim (verbatim).** "The slowly relaxing component increases above this temperature, while the fast relaxing component dominates at low temperatures." (Sec. III, p. 5)

**Internal evidence.** At 5-10 K the exponential part has rate 0.7-1.3 per microsecond and amplitude 1.3-1.6 %, the Gaussian part 0.13-0.17 per microsecond and 3.6-3.8 %. The dominant low-temperature component is the slow one. This also conflicts with the correct statement on p. 4 that the Gaussian part dominates.

**Literature.** Not needed.

**Alternatives.** A labelling slip.

**Standard practice.** Not applicable.

**Strongest reading.** Above TN the faster exponential part has more weight; below TN the slower Gaussian part does.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Correct the sentence or the figure legend.
- **Summary:** Fig. 3c,d show the reverse: the slow Gaussian part dominates below TN and the fast exponential part above.

### C-05: Gd compound is a homogeneous antiferromagnet

**Claim (verbatim).** "shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K" (Abstract, p. 1; Sec. IV, p. 11)

**Internal evidence.** A1 + A2 falls from 16.9 % (50 K) to 5.0 % (5 K), leaving 30 %, close to the one third expected if the whole sample orders. That is sound evidence of volume-filling order. Homogeneity is a further statement, argued from the Gaussian (C-02), from the 1:2 ratio (C-07) and from a smooth change of asymmetry. The last also holds for the Ho compound at 10 K.

**Literature.** The antiferromagnetic character is known from bulk data [C-007].

**Alternatives.** An inhomogeneous ordered state in kilogauss fields would give the same pulsed-source spectra, because the part of the signal carrying the field distribution is lost in both cases.

**Standard practice.** Homogeneity is judged from precession linewidths.

**Strongest reading.** Ba3GdRu2O9 orders throughout its volume below about 14.5 K. Its degree of homogeneity is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Sec. III, pp. 4-5, 9
- **Would settle it:** ZF at a continuous source: one or two sharp frequencies would show homogeneity directly.
- **Summary:** A 70 % asymmetry loss shows bulk static order below about 14.5 K; the arguments for homogeneity (Gaussian shape, 1:2 ratio, smooth variation) do not hold.

### C-06: Ratio must be 2:1 in a static state

**Claim (verbatim).** "If the magnetic state is purely static and strictly tied to the crystal geometry, this ratio should remain locked at 2:1." (Sec. III, p. 5)

**Internal evidence.** No derivation or reference is given. The ratio 2:1 matches the multiplicities 24l:12j found later in the paper, but nothing links component 1 to site 24l. It would also require equal occupation per position, although no site energies are given.

**Literature.** For static fields in a powder the 2/3:1/3 split arises within every single site [C-011], so A1/A2 mixes geometry, site and dynamics. Below 10 K about 78 % of the signal is outside the fit altogether (B-02).

**Alternatives.** A ratio near 2 or 0.5 can equally come from the powder 2/3:1/3 split.

**Standard practice.** P-10.

**Strongest reading.** If the two components were the two sites, equally occupied per position and fully visible, the ratio would be 2:1. None of these conditions is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 5; Fig. 4; Eqs. (2), (3); C-011
- **Would settle it:** A model in which each site has fixed weight and its own transverse and longitudinal parts, fitted to all temperatures at once.
- **Summary:** The fitted components are assigned to sites by assumption, and in the ordered state each site's signal itself splits into a lost 2/3 and a visible 1/3.

### C-07: Perfect 1:2 match confirms Gd is homogeneous

**Claim (verbatim).** "This perfect match with the 1:2 geometric expectation confirms that the Gd compound behaves exactly as expected for a simple, homogeneous, and static magnetic ground state." (Sec. III, p. 5; Fig. 4)

**Internal evidence.** Page 9 states that in the Gd compound 'Both are located at general 24l Wyckoff positions'. Equal multiplicities give 1:1. The measured ratio is 0.43-0.46 at 5-10 K and 0.55 at 12 K (Fig. 4, no error bars). In addition the values plotted in Fig. 3c give 1.4/3.6 = 0.40 at 5 K and 1.3/3.8 = 0.35 at 8 K, below the 0.45 and 0.43 of Fig. 4.

**Literature.** The site assignment agrees with the MEOWN paper, which also lists 24l for both [C-003].

**Alternatives.** The powder 2/3:1/3 split, or chance. The authors could reply that Gd site 1 (z = 0.260) lies only 0.15 A from the mirror plane, so that its two mirror images merge into 12 effective positions and give 12:24 = 1:2. The paper does not say this. It calls both sites general 24l positions, gives no occupations, and compares fractions of a signal of which 70 % is already lost.

**Standard practice.** P-10.

**Strongest reading.** The fitted amplitude ratio settles near 0.45 below TN. It matches no geometric expectation derived in the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, pp. 5 and 9; Fig. 4
- **Would settle it:** Give the derivation of 1:2 for two 24l sites, or drop the argument.
- **Summary:** The paper's own calculation puts both Gd sites on 24l positions, for which equal occupation gives 1:1, not 1:2; no derivation of 1:2 is given.

### C-08: Ratio change proves phase coexistence in Ho

**Claim (verbatim).** "This strong temperature dependence confirms that the signals in the Ho compound are driven by genuine magnetic phase coexistence" (Sec. III, p. 5; Fig. 4)

**Internal evidence.** In Fig. 4 the Ho ratio runs from 0.72 at 2 K to 3.1 at 10 K, but also from 0.3 at 35 K to 1.7 at 60 K, that is in the single-phase and paramagnetic ranges. The Gd ratio runs from 0.43 at 8 K to 2.1 at 50 K. A strong temperature dependence is therefore common to both compounds and to states without phase coexistence. Fig. 4 has no error bars, though those in Fig. 3a imply uncertainties up to about 30-40 % above 40 K.

**Literature.** K1 and K2 coexist only below about 10 K [C-001].

**Alternatives.** Covariance of amplitudes and rates (B-07); different loss of fast signal in the two components near TN2.

**Standard practice.** P-6, P-10.

**Strongest reading.** The amplitude ratio is not constant in either compound. Its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4, 6e
- **Would settle it:** Show the ratio with error bars, and the same variation in a fit that holds site fractions fixed.
- **Summary:** The ratio varies just as strongly above TN2, where only one magnetic phase exists, and by a factor of five in the Gd compound called homogeneous.

### C-09: ZF and LF show fundamental difference between compounds

**Claim (verbatim).** "longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity." (Abstract, p. 1)

**Internal evidence.** Section I states that LF was applied to the Ho compound and only ZF to the Gd compound. In ZF both lose 70-78 % of their signal at the main transition, both show no oscillation, both rates peak at the transition and both keep a relaxing tail at base temperature. The stated difference is that the slow part is fitted by an exponential in one and a Gaussian in the other; neither spectrum is fitted with the other function, and the backgrounds differ (0.9 % and 11 %).

**Literature.** Not needed.

**Alternatives.** A fit-function choice and different instruments (EMU and HIFI) with different backgrounds.

**Standard practice.** P-3: like-for-like comparison.

**Strongest reading.** The two compounds have different transition temperatures, and the Ho compound relaxes over a much wider temperature range. A fundamental difference in dynamics or homogeneity is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I, p. 2; Figs. 2, 3, 5-8
- **Would settle it:** The same LF scan and the same fit functions applied to both compounds.
- **Summary:** No LF data exist for Gd, so dynamics cannot be compared; in ZF the compounds differ in transitions and tail shape but share the main features.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05, C-08, C-09
- Registry changes made in this phase: none
