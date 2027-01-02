# Review of "Nonmonotonic Scaling of the Anomalous Hall Effect in a Bicollinear Antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2604.12636v1 |
| Notices on the paper | none found on arXiv; a Science Advances version (doi:10.1126/sciadv.aef9859) could not be opened, so its notices and changes were not checked |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It covers arXiv v1; the later journal version may differ.

## 1. Summary

The paper reports that in 25-monolayer FeTe films on SrTiO3 the Hall resistivity curves with field most strongly near 49 K, and that the intercept of a high-field line peaks there. Those observations stand. The interpretation, an intrinsic Berry-curvature anomalous Hall effect accompanied by a canted moment, is not established. The single most important reason: an ordinary multi-carrier Hall effect was dismissed using a "mobility" obtained from a Hall coefficient that passes through zero, while a small high-mobility channel reproduces the 49 K curve, and the paper's own low-field Hall coefficient changes sign at the peak temperature.

**In plain language.** The films show an unusual bend in their sideways voltage as the magnetic field grows, mostly around 49 kelvin. The authors attribute it to a quantum-geometric property of the electrons. A much more ordinary cause, two kinds of charge carriers moving at different speeds, has not been ruled out. The magnetic signal offered as support is about as small as its own error bars.

## 2. What the paper establishes

- The nonlinearity of ρxy(B) is largest at 48-49 K (C-02), and the intercept of the 12.5-13.5 T fit has a clear negative peak there (C-03), about 0.63 µΩ·cm (4 S/cm).
- Fig. 1 shows c-axis-oriented films with a registered interface (A-01) and 2a magnetic stripes in spin-polarized STM on a companion film (A-04).
- ρxx follows ln T above about 65 K (B-02); V_th and the high-field R_H change sign together near 45 K (D-04).
- The zero-field symmetry argument that the Berry-curvature Hall response vanishes is correct (E-04).
- Methods done well: ρxy antisymmetrization, a bare-substrate magnetometry control, and a combination of transport, thermopower, magnetometry and optics.

Verdicts: 7 Supported, 13 Partially Supported, 14 Unsupported, 3 Contradicted, 3 Cannot Evaluate.

## 3. Main problems

### 3.1 Critical

#### I-1: Ordinary multi-carrier Hall effect not excluded (D-03, D-02, C-05, D-05, C-08)

- The mobility estimate µB ≈ 3 × 10⁻³ uses |R_H|/ρ. With electrons and holes, R_H can vanish while every mobility stays large (D-02). R_H and V_th both change sign near 45-48 K.
- Calculation by this review: a linear background plus ΔR·B/(1+(B/Bc)²), ΔR = -0.19 µΩ·cm/T, Bc = 31 T (µ ≈ 300 cm²/Vs, about 1.5 % of the conductivity, about 7 × 10¹⁷ cm⁻³, expected magnetoresistance about 0.25 %), put through the paper's own 12.5-13.5 T subtraction, reproduces the 49 K curve of Fig. 2C to 0.002 µΩ·cm rms. It shows the data are compatible with an ordinary origin, not that this is the origin (D-03).
- The paper dismisses carrier-type change because it happens near 45 K, "a little smaller than the Tp". Fig. 3A's low-field R_H crosses zero near 48.3 K (D-05).
- FeTe films with curvature at 40-70 K, where the Hall slope changes sign, were analysed with two-band models (arXiv:1009.6035).
- Hence the intercept is not shown to be an anomalous Hall signal, and the inference from non-monotonic scaling to an unusual mechanism does not follow (C-05, C-08).

![Low-field Hall coefficient versus temperature, crossing zero near 48 K](figures/fig3a_crossing.png)

*What to look at: the low-field R_H (B < 4 T) crosses zero between the 48 K and 49 K points, at the temperature of the intercept peak. From Fig. 3A of Wang et al., arXiv:2604.12636v1; cropped and enlarged.*

#### I-2: The field-induced canted moment is not demonstrated (C-06, E-02)

The film moment in Fig. 4C (3-9 × 10⁻³ µB/Fe) has error bars of about ±7 to ±9 × 10⁻³ and no feature at 49 K, so the 0.26° tilt is not clearly distinguishable from zero. The emu/cm³ and µB/Fe panels differ by a factor of about 30 under film-volume normalization, Fig. 4B is 1000 times smaller than Fig. 4C, and no normalization is stated. Resolution: stated normalization, raw data, and a measurement sensitive to linear canting up to 13.5 T.

#### I-3: No evidence links the signal to topological Berry curvature (F-05, G-04, E-05, F-04)

No Berry-curvature calculation, band measurement or model of σxy(B) appears. The topology statement rests on database band structures and on excluding other causes (I-1). Ref. 51, a private communication titled as a Berry-curvature calculation, is not cited in the text. The linear term (about 1.2 µΩ·cm at 13.5 T at 49 K) is larger than the intercept (0.63), so "primarily governed by the intrinsic topology" is not shown. Resolution: a calculated σxy(B,T) for the canted BCAF state compared in sign and size.

### 3.2 Major

#### I-4: The ordering temperature is probably not well fixed at 60 K (B-01)

60 K is the resistivity maximum. The dρ/dT maximum (48.3 K), the low-field R_H zero (about 48.3 K) and the highest RMCD point (47 K) cluster lower. In bulk FeTe the Hall sign changes at TN (arXiv:2203.06432), although bulk TN for this composition can be 57-69 K (arXiv:1307.3422) and films are often broadened. If TN is near 48 K, the Hall peak is at the transition itself, and the argument against spin fluctuations fails (F-01).

#### I-5: The scaling result is not a test of a scaling law (C-07)

σxx covers a factor of 1.23 and temperature changes the order parameter and carrier balance along the curve. The non-monotonic plot is real as a temperature-parametric curve; a departure from conventional scaling needs disorder variation at fixed temperature.

#### I-6: The AHE is not high for a collinear antiferromagnet (G-01)

Mn5Si3 films give 5-20 S/cm (arXiv:2012.15651) and RuO2 about 330 S/cm at high field (arXiv:2002.08712), against 4 S/cm here.

## 4. Minor and cosmetic points

- A-02, A-08: Fe1.08Te and XPS rest on unseen supplement. A-07: priority claim not checkable.
- A-03: the STM film differs from transport films. A-05: (00n) XRD fixes c only. A-06: HAADF cannot resolve O.
- B-03: Kondo origin of the low-T upturn not separated from localization.
- C-01: the Hall slope stays negative down to 12 K. C-04: "almost 10 times" is about 7.8. C-09: dirty-regime scaling omitted. C-10: ref. 27 reports both behaviours.
- D-01, E-01: magnetization shape argument is limited. E-03: RMCD peak not significant (χ² ≈ 7 for 14 degrees of freedom).
- F-02, F-03: dρ/dT coincidence and correlation do not identify a mechanism. G-02: domain argument asserted. G-03: a spontaneous AHE for current along [001] is forbidden by symmetry.
- The V_th sign change at 285 K has no R_H counterpart and is not discussed.
- Refs. 46 and 49 are identical; refs. 48-51 appear uncited.

## 6. References

Onoda et al. supports the scaling summary only in part (C-002). The FeTe film papers (C-004, C-005) use two-band analyses where this paper dismisses them. Kim et al. (C-006) supports Kondo hybridization in bulk FeTe, not a Berry-curvature enhancement; it carries an Author Correction whose content was not read. Meng et al. (C-010) was read as an abstract only.

## 7. Methods

Sound: antisymmetrization, substrate control, broad structural characterization. Gaps: single-window intercept with no uncertainty and no multi-carrier fit; magnetometry normalization and significance; TN from a resistivity maximum; no calculation for the mechanism; no film count, data statement or supplement.

## 8. What would settle the open questions

Smallest set for the Critical findings:
1. Joint multi-carrier fit of σxx(B) and σxy(B) at each temperature, with magnetoresistance resolved to 0.1 % and fields well above 14 T (I-1).
2. Film moment with stated normalization, raw data and field-linear canting measured to 13.5 T (I-2).
3. A Berry-curvature calculation of σxy(B,T) for the canted BCAF state (I-3).

Further: an order-parameter measurement of TN on the transport film; scaling at fixed temperature across films of different disorder; fit-window variation; a second film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: TN about 60 K | established in part |
| C-02: nonlinearity peaks near 49 K | established |
| C-03: negative peak in the intercept | established |
| C-05: large anomalous Hall conductivity | not established |
| C-06: field-induced canted moment | not established |
| C-07: non-monotonic, unconventional scaling | established in part |
| D-03: not multiband ordinary Hall | not established |
| F-05: related to topological Berry curvature | not established |
| G-04: primarily intrinsic topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial single-crystal films | 1 | Supported | none | Medium |
| A-02 | Stoichiometry Fe1.08Te | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Defect-free surface | 1 | Partially Supported | Minor | Medium |
| A-04 | BCAF stripes | 1 | Supported | none | Medium |
| A-05 | Lattice parameters | 1 | Partially Supported | Minor | High |
| A-06 | Interface stacking | 2 | Partially Supported | Minor | Medium |
| A-07 | First report of the double termination | 1 | Cannot Evaluate | Minor | Low |
| A-08 | Cap prevents oxidation | 1 | Cannot Evaluate | Minor | Low |
| B-01 | TN about 60 K | 1 | Partially Supported | Major | Medium |
| B-02 | Log resistivity above TN | 1 | Supported | none | Medium |
| B-03 | Low-T upturn is Kondo scattering | 2 | Unsupported | Minor | Medium |
| C-01 | Hall slope changes sign below TN | 1 | Partially Supported | Minor | High |
| C-02 | Nonlinearity peaks near 49 K | 2 | Supported | none | Medium |
| C-03 | Negative peak in the intercept | 2 | Supported | none | Medium |
| C-04 | Tenfold rise of conductivity | 1 | Partially Supported | Minor | High |
| C-05 | Large anomalous Hall conductivity | 2 | Unsupported | Critical | Medium |
| C-06 | Field-induced canted moment accompanies the peak | 2 | Unsupported | Critical | High |
| C-07 | Non-monotonic scaling beyond conventional laws | 2 | Partially Supported | Major | Medium |
| C-08 | Breakdown implies unusual mechanism | 2 | Unsupported | Major | Medium |
| C-09 | Conventional scaling is monotonic | 1 | Partially Supported | Minor | High |
| C-10 | Low-field linear response agrees with refs 27, 29 | 1 | Partially Supported | Minor | Medium |
| D-01 | Magnetization rules out extrinsic AHE | 2 | Partially Supported | Minor | Medium |
| D-02 | Low mobility excludes nonlinear ordinary Hall | 2 | Unsupported | Major | High |
| D-03 | Multiband ordinary Hall excluded | 2 | Unsupported | Critical | High |
| D-04 | Thermopower sign change matches high-field R_H | 1 | Supported | none | Medium |
| D-05 | Carrier-type change is not the cause | 2 | Contradicted | Major | High |
| E-01 | Tiny temperature-independent film moment | 1 | Partially Supported | Minor | Medium |
| E-02 | Canting angle 0.26 degrees | 2 | Unsupported | Major | High |
| E-03 | RMCD slope peak near TN | 2 | Unsupported | Minor | High |
| E-04 | Zero-field Berry curvature vanishes | 1 | Supported | none | Medium |
| E-05 | Nonlinear term is intrinsic, from field-altered bands | 3 | Unsupported | Major | Medium |
| F-01 | Spin fluctuations cannot explain the peak | 2 | Unsupported | Minor | Medium |
| F-02 | dρ/dT peak coincides with Hall peak | 1 | Partially Supported | Minor | Medium |
| F-03 | Intercept correlates linearly with dρ/dT | 1 | Partially Supported | Minor | High |
| F-04 | Kondo coherence enhances Berry curvature | 3 | Unsupported | Major | Medium |
| F-05 | AHE relates to topological Berry curvature | 3 | Unsupported | Critical | High |
| G-01 | AHE high for a collinear antiferromagnet | 2 | Contradicted | Major | High |
| G-02 | Domains do not cancel | 2 | Unsupported | Minor | Medium |
| G-03 | Spontaneous AHE for current along [001] | 3 | Contradicted | Minor | High |
| G-04 | Hall response is primarily topological | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | Onoda et al. 2008 (arXiv:0712.0210v2) | full_text | confirmed |
| C-003 | Šmejkal et al. 2022 (arXiv:2107.03321v1) | full_text | confirmed |
| C-004 | Tsukada et al., JPSJ (arXiv:1009.6035v2) | full_text | confirmed |
| C-005 | Tsukada et al., Physica C (arXiv:1102.0332v1) | full_text | confirmed |
| C-006 | Kim et al. 2023 (arXiv:2203.06432v1) | full_text | confirmed |
| C-007 | Koz et al. 2013 (arXiv:1307.3422v1) | full_text | confirmed |
| C-008 | Reichlova et al. (arXiv:2012.15651v2) | full_text | confirmed |
| C-009 | Feng et al. (arXiv:2002.08712v2) | full_text | confirmed |
| C-010 | Meng et al. 2023 | abstract | unverified |
| C-001 | Science Advances version of this paper (doi:10.1126/sciadv.aef9859) | metadata | unverified |
| C-011 | Author Correction to Kim et al. (doi:10.1038/s41467-024-46779-7) | metadata | unverified |
| C-012 | Siddiquee et al. 2023, ref. 15 (record check only) | metadata | unverified |
| C-013 | Author Correction to ref. 15 (doi:10.1038/s41467-024-55351-2) | metadata | unverified |
| C-014 | Publisher Correction to the published RuO2 paper (doi:10.1038/s41928-022-00907-7) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S7 were not available; the journal version refused access (HTTP 403).
- Sources were read as arXiv versions, not published ones; Meng et al. as abstract only; the Kim et al. correction was not read.
- Plot values were read from rendered figures; the carrier estimate is an order-of-magnitude calculation on six digitized points and is not unique.
- References without printed identifiers (background) were not record-checked.
