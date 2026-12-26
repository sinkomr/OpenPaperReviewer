# Review of "Electronic Noise Inhibition in Charge-Density-Wave Nanowires"

| | |
|---|---|
| Paper | arXiv:2612.25356v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-frequency current noise against bias in one device each of NbS3, o-TaS3, NbSe3 and K0.3MoO3 and finds that, well above threshold, the normalized noise SI/I² drops below its low-bias value. The curves shown do this, with a small margin in K0.3MoO3. What is weaker is the reading of them. The "no saturation" statement is not secure for o-TaS3, whose last four points are level (a hint, not proof, of a floor). The paper's own noise model, with its exponent a taken from each I–V curve, does not give the measured exponents the way the text assigns them. NbSe3 breaks the model's bound. Heating and contacts are not bounded for any device. The observation stands; the explanation and the generality are open.

**In plain language.** The authors send current through very thin crystals in which electrons can slide along together as a group. They find the current gets relatively steadier when this sliding dominates. The measurements show that in the four samples studied. They do not yet show why, or that it will happen in most such samples.

## 2. What the paper establishes

- In all four devices SI/I² peaks near threshold and then falls by one to five decades (B-01, B-04).
- At the highest bias it is below the low-bias level in each (B-02); in K0.3MoO3 only two points are clearly below the low-bias scatter.
- The four systems have clearly different CDW transitions (A-02); threshold fields, crossing points, the ℱ values and the NbS3 and o-TaS3 slopes reproduce from the figures (A-04, C-01, C-02, C-04).
- The two-channel sum and the bound ℱ ≤ (I/IN)² are correct under their stated assumptions (D-01, D-07), and the paper itself reports that NbSe3 violates the bound.
- Within that model with constant normal noise, the measured reductions require a quieter collective channel (D-02).
- Full bias sweeps are shown point by point, with example spectra, and VT is defined by an explicit criterion.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: Saturation is excluded although o-TaS3 may be levelling off (B-03)

In Fig. 3d the four highest-bias points (V/VT ≈ 8.5–10.6) are level at about 4.5e-9 Hz⁻¹, where the quoted m = −1.00 would give a fall of about a quarter. With the scatter of the whole high-bias set (about 10 % rms) this is only about a 2σ departure, and a power law fitted to all twelve points remains a fair description. It does not establish a floor, but "without evidence of saturation" should carry this exception. The fall in NbS3 and NbSe3 continues over their ranges. Data to higher bias with the noise floor shown would settle it.

![Fig. 3d of the reviewed paper](figures/fig3d_crop.png)

*Look at the level group at the right. From Fig. 3 of Brown et al., arXiv:2612.25356v1, reproduced for comment; cropped to panel d, otherwise unchanged.*

#### I-2: The noise model does not support the reading of the exponents (D-03, D-04)

The paper assigns slopes near −1 to threshold-voltage noise and slopes near −2 possibly to intrinsic collective noise, and calls the exponents a signature that separates them. But the threshold term of Eq. (3) goes as I^(−1/a) when the CDW current dominates, so it is −1 only for a = 1. Fitting Eq. (2) to the digitised I–V curves (rms 0.004–0.016 decades) gives:

| Device | a | Threshold-term slope (VT ±15 %) | Measured m |
|---|---|---|---|
| NbS3 | 0.91 | −0.92 (−0.85 to −0.98) | −0.94 |
| o-TaS3 | 0.67 | −1.64 (−1.4 to −1.9) | −1.00 |
| NbSe3 | 0.60 | −1.78 (−1.6 to −2.0) | −2.39 |
| K0.3MoO3 | 0.89 | −1.08 (−1.04 to −1.13) | −2.10 |

Only NbS3 matches. o-TaS3 could reach −1 as a mixture of terms, but then the threshold term does not set the slope. K0.3MoO3 (on four or five points) and NbSe3 fall faster than any term of Eq. (3) with constant amplitudes, so the suggestion that these slopes reflect collective-current noise, and that the exponents separate the mechanisms, has no support (D-05, D-06; both hedged in the paper, hence minor). In NbSe3, with IN = GNV and constant normal noise, even noiseless collective current could not take SI/I² below about 0.70 of the normal level. These numbers come from this review's digitisation and fit; the authors' raw data may shift them. Reporting a and overlaying Eq. (3) on each curve would settle it.

#### I-3: Dilution of normal-carrier noise does not cover NbSe3 (D-08, D-09)

For NbSe3, ℱ = 3.3 against a bound of 1.44. The paper says this is likely due to a wrong extrapolation of the normal current, which would need about a third of the normal current to be missing. Nothing measures that. The cited Hall study (abstract read) and transverse-conduction study (preprint read) show CDW effects on other transport channels in bulk NbSe3, not this deficit at 100 K. The paper calls for further study, yet its conclusions apply the two-channel reading to all four materials. A field- or temperature-dependent normal-carrier noise, heating or contacts would do the same. For the other three devices dilution is consistent but not fitted.

#### I-4: The role of the condensate's spatial correlation is not tested (D-10)

With constant normal-carrier noise, the measured ℱ values in NbS3, o-TaS3 and K0.3MoO3 do require a quieter collective channel (ratio about 0.07–0.26). This is a model-based inference. No measurement varies size, disorder or coherence, so the attribution to phase stiffness is a plausible argument, hedged as such on pp. 20–21; the abstract gives it as the interpretation without the hedge.

#### I-5: Heating and contacts are not bounded (A-03, B-08)

No absolute current, resistance, power, contact resistance or noise configuration is given. The only heating evidence is the NbSe3 I–V downturn, which does not show that heating is negligible below it. Under the assumptions in B-08 (linear-regime 20 µA resistance data on the same channel), including an extrapolation of Fig. 5a from about 132 K to 120 K, the K0.3MoO3 device would dissipate of order 0.8 mW or more at top bias, with a temperature rise of order 40 K before allowing for contact cooling and spreading. That is a conditional estimate, but earlier work by overlapping authors excluded heating with simulation and Raman thermometry [C-001], and a similar check is needed here.

#### I-6: Generality rests on one device per material (E-01, E-02)

Earlier work by overlapping authors found no fall below the normal level in NbSe3 nanowires [C-001, C-002], and the paper does not say what differs in the present NbSe3 device. That work also saw saturation in NbS3-II [C-001]. The number of devices measured and how the shown ones were chosen are not stated. The proposed "principal condition", a substantial collective current, shows no trend with ℱ across devices (NbSe3's collective share is 17 % if IN = GNV, and at least 45 % under the paper's own explanation of its bound violation).

#### I-7: The interconnect statement runs ahead of the data (E-05)

The comparison is with each device's own low-bias noise, not a metal line. It needs 4–13 times threshold, three materials were measured below room temperature, and power and current density are not reported. The paper lists these as open on pp. 20–21; the abstract's "suggest … can be used" should read as a possibility to test.

## 4. Minor and cosmetic points

- The suggested link between the steeper slopes and collective-current noise, and the use of exponents to separate mechanisms, are not supported (D-05, D-06).
- The NbSe3 and K0.3MoO3 exponent errors (±0.02, ±0.09) are smaller than the dependence on which points are used (C-03).
- The K0.3MoO3 spectrum at 292 V/cm falls about as f^−1.6, not 1/f (B-05).
- That the ℱ values are limited only by the applied bias is not shown for o-TaS3 (C-05).
- The K0.3MoO3 "commensurate CDW phase" at 100 K conflicts with qb = 0.748 in Table I (A-06).
- Threshold fields "above bulk" and scaling with cross-section are asserted without bulk values (A-05).
- The 10 Hz consistency check is not shown (A-08).
- Table I gives TP0 ≈ 470 K while one cited source gives 620–650 K; the other two were not opened (A-07).
- Fig. 5d's blue shading starts near V/VT ≈ 6.7, the crossing is near 13 (B-07, cosmetic).
- The K0.3MoO3 channel (1.5 µm long, 3.73 µm wide) is not a nanowire (A-01).
- Table II's "at Vmax" column does not use the maximum bias for NbSe3 (C-04).
- Statements on earlier literature could not be fully checked (E-03, E-04).

## 6. References

Ref. 30 supports the suppression in (TaSe4)2I and NbS3-II, but also reports NbS3-II saturation and no sub-normal noise in NbSe3 (supports in part). Ref. 55 supports the double peak. Ref. 29's saturation statement could not be checked from its abstract. Ref. 32 covers pinning and phase elasticity, not noise. Ref. 38's abstract agrees on TP1 and TP2 but gives a different TP0. Ref. 35 supports the NbSe3 gaps. Refs. 57 (abstract) and 58 (preprint) support an interaction in NbSe3 but not a quantified normal-current deficit. A review cited as ref. 34 reports no detectable lock-in transition in blue bronze.

## 7. Methods

The divider-circuit noise conversion is appropriate and the sweeps are dense. The gaps are no system noise floor or load resistance; no power, heating bound or contact values; no control without a CDW current; one device per material shown; no fitted model parameters; and data available only on request with the cited supporting information absent.

## 8. What would settle the open questions

No Critical finding exists. The most decisive steps, in order:

1. Absolute I–V, R(T) and contact fractions, with pulsed I–V or thermometry at top bias, and four-terminal noise.
2. Noise against bias above TP in the same devices, to the same power.
3. Eq. (3) fitted to each noise curve with a taken from I–V.
4. o-TaS3 to higher bias with the noise floor.
5. Several devices per material, including NbSe3 devices without suppression.
6. An independent normal-current measurement in NbSe3; size or coherence dependence of the sliding-state noise.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: noise falls strongly once sliding is established | established |
| B-02: below the low-bias level in all materials | established |
| B-03: persists with no evidence of saturation | established in part |
| B-04: common peak-then-reduction | established |
| D-09: dilution of normal-carrier noise explains it | established in part |
| D-10: correlated dynamics suppress collective noise | established in part |
| E-01: general, not due to band structure | established in part |
| E-05: usable for low-noise interconnects | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | device dimensions | 1 | Supported |  | High |
| A-02 | different transition temperatures and band structures | 1 | Supported |  | High |
| A-03 | contact resistance separated | 2 | Cannot Evaluate | Major | Medium |
| A-04 | threshold fields | 1 | Supported |  | High |
| A-05 | thresholds above bulk, scaling with cross-section | 1 | Unsupported | Minor | High |
| A-06 | K0.3MoO3 commensurate at 100 K | 1 | Contradicted | Minor | Medium |
| A-07 | NbS3 TP0 ≈ 470 K | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | 10 Hz consistency check | 2 | Cannot Evaluate | Minor | High |
| B-01 | noise falls strongly once sliding is established | 2 | Supported |  | High |
| B-02 | noise below the low-bias level in all materials | 3 | Supported |  | Medium |
| B-03 | persists without saturation | 2 | Partially Supported | Major | Medium |
| B-04 | common evolution in all materials | 2 | Supported |  | High |
| B-05 | 1/f dependence in K0.3MoO3 | 1 | Partially Supported | Minor | Medium |
| B-06 | NbSe3 double peak | 1 | Supported |  | High |
| B-07 | blue shading in Fig. 5d | 1 | Contradicted | Cosmetic | High |
| B-08 | heating negligible below V/VT = 10 | 2 | Unsupported | Major | Medium |
| C-01 | crossing points | 2 | Supported |  | High |
| C-02 | exponents for NbS3 and o-TaS3 | 2 | Supported |  | High |
| C-03 | exponents for NbSe3 and K0.3MoO3 | 2 | Partially Supported | Minor | Medium |
| C-04 | which points give ℱ | 2 | Supported |  | High |
| C-05 | ℱ values are lower bounds | 2 | Partially Supported | Minor | High |
| D-01 | two-channel sum | 1 | Supported |  | High |
| D-02 | reduction requires quieter collective current | 1 | Supported |  | High |
| D-03 | theory predicts 1/I for a ≲ 1 | 2 | Partially Supported | Major | High |
| D-04 | 1/I data are threshold noise | 2 | Partially Supported | Major | Medium |
| D-05 | 1/I² data may be collective-current noise | 2 | Unsupported | Minor | Medium |
| D-06 | exponents separate the mechanisms | 2 | Unsupported | Minor | High |
| D-07 | upper bound ℱ ≤ (I/IN)² | 1 | Supported |  | High |
| D-08 | NbSe3 exceeds the bound because IN is mis-extrapolated | 2 | Unsupported | Major | Medium |
| D-09 | dilution explains the inhibition | 2 | Partially Supported | Major | Medium |
| D-10 | correlated dynamics suppress intrinsic noise | 3 | Partially Supported | Major | Medium |
| E-01 | general characteristic, not band structure | 3 | Partially Supported | Major | Medium |
| E-02 | substantial collective current is the principal condition | 2 | Unsupported | Major | Medium |
| E-03 | earlier work showed no suppression | 2 | Cannot Evaluate | Minor | Low |
| E-04 | ref. 29 saturation | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | use in interconnects | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ghosh et al., Nat. Commun. (ref. 30), read as arXiv:2504.20957v2 | full_text | confirmed |
| C-002 | Ghosh, Rumyantsev, Balandin, Appl. Phys. Rev. (ref. 55), read as arXiv:2312.16359v1 | full_text | confirmed |
| C-003 | Monceau, Adv. Phys. (ref. 34), read as arXiv:1307.0929v1 | full_text | confirmed |
| C-004 | Farley et al. (ref. 29) | abstract | confirmed |
| C-005 | Zybtsev et al. (ref. 38), read as arXiv:1606.09542 | full_text | confirmed |
| C-006 | Fukuyama and Lee (ref. 32) | abstract | confirmed |
| C-007 | Bhattacharya et al. (ref. 19) | abstract | confirmed |
| C-008 | Sinchenko et al. 2009 (ref. 57) | abstract | confirmed |
| C-009 | Sinchenko, Monceau, Crozes 2012 (ref. 58), read as arXiv:1201.5113v1 | full_text | confirmed |
| C-010 | Perucchi, Degiorgi, Thorne (ref. 35), read as arXiv:cond-mat/0310744v1 | full_text | confirmed |
| C-011 | Wang et al. (ref. 39) | none | unverified |
| C-012 | Zybtsev et al. 2023 (ref. 40) | none | unverified |
| C-013 | Schlenker et al. (ref. 49) | none | unverified |

## Appendix C: Limits of this review

- The supporting information the paper cites was not supplied and no copy was found.
- Plot values were digitised from the embedded figure bitmaps; the I–V fits and slopes carry that uncertainty and were done with one fitting choice (two parameters, log residual).
- Refs. 29, 32, 19 and 57 were read as abstracts only; refs. 30, 55, 34, 35, 38 and 58 as preprints. Refs. 39, 40 and 49 were not opened, and refs. 62–65 are mentioned only by topic.
- The heating estimate rests on an assumed and extrapolated resistance and a one-dimensional thermal model.
- No raw data were available.
- Citation verification is partial because not every work the paper leans on was opened.
