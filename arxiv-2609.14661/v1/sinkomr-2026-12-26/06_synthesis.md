# Review of "Constraint-Traceable Liquid-Nitrogen Dewar Design for Low-Noise HTS-SQUID Magnetometry"

| | |
|---|---|
| Paper | arXiv:2609.14661v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper scans body radius and neck fraction of a G10 liquid-nitrogen Dewar under a volume, mass and length budget, compares a one-parameter boil-off model with a 137 h weighing run, and shows junction and SQUID data. The weighing record, the scan's hold-time contours, the corner location of the optimum and the SQUID modulation hold up. Three things need to change. The 224 h figure is an extrapolation by a model that, late in the measured run, loses liquid more slowly than the vessel did (measured boil-off about 20 % above the model); extrapolating from the measured tail gives roughly 190–220 h. The noise spectrum matches the ac-biased trace of one SQUID in the authors' earlier preprint (Ref. 26), and neither ac bias nor that origin is stated. No measurement shows that the Dewar leaves the SQUID noise unchanged. The mass constraint that fixes the design point also depends on unstated dimensions.

**In plain language.** The team designed a small liquid-nitrogen flask to keep a magnetic sensor cold, and watched one flask for almost six days. Their simple model follows the record well overall, but near the end the liquid disappears faster than the model says, so the predicted nine days is probably optimistic. The sensor's noise plot also appears in an earlier paper by the same group, and the test that would show the flask does not disturb the sensor is not reported.

## 2. What the paper establishes

- A clearly written two-parameter scan whose hold-time contours can be reproduced from the text (A-01), with a feasible optimum at the corner of the two constraint lines that survives changes of conduction strength and emissivity ratio (A-05, A-07).
- A 137.3 h weighing record of one vessel (B-01), and a fitted emissivity that an independent refit returns (A-03).
- A chronological calibration and holdout, which is a real test: the one-parameter model has a holdout RMSE of 0.014 kg, against 0.058 kg for an exponential fitted to the same 40 h (B-02, B-03).
- A transition and a Fraunhofer-like field response of a junction (C-01, C-05).
- V–Φ modulation at seven bias currents, maximum 36.2 µV (D-01, D-02), and a noise figure inside the range of the cited works opened (D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model drifts from the data where the extrapolation starts (B-02, B-04, B-07)

The holdout RMSE is small, but the residuals are a smooth curve, not scatter: −0.015 kg at 6 h, +0.017 kg at 64 h, −0.028 kg at 136 h. Over 116–136 h the measured points imply 0.323 W and the model 0.270 W. The 224 h value integrates the model for another 87 h. Restarting from the last measured mass gives about 218 h at the model's rate, 204 h with the late 1.2 ratio kept, and 188 h at a constant 0.32 W. This span is an estimate of model-form sensitivity, not a confidence interval; it assumes the late drift persists (an idealised vapour-cooling variant gives about 237 h but fits the last point worse). A heat path that does not fall with liquid level would produce such a drift (27 % of the sidewall radiation made level-independent fits the whole record with RMSE 0.008 kg, a post-hoc fit that shows only that the form is not unique). One vessel also cannot test how the model changes with R and r. A run to the 10 mm endpoint would settle the number; a second geometry would test the design use.

![Residuals of measured minus model mass, and effective heat load from measured and model slopes](figures/holdtime_residuals.png)

*Top: the residual drifts instead of scattering. Bottom: after about 70 h the measured load stays above the model's. Redrawn from the vector data of Fig. 2a of Shi et al., arXiv:2609.14661v1; residuals and 16 h slopes computed for this review.*

#### I-2: The noise figure lacks its conditions, matches an earlier spectrum, and the system claim rests on separate tests (D-03, E-02)

Fig. 4b agrees bin by bin (10–1500 Hz, median ratios 0.96–1.01) with SQUID S1 under **ac bias** in Fig. 4d of Ref. 26 [C-001], and looks like a smoothed version of it; the fine structure above 30 Hz also follows it. This paper cites Ref. 26 only for fabrication. It does not state ac bias, shielding, smoothing or how Aeff = 0.35 mm² was obtained. The same device under dc bias in Ref. 26 has a 100–1000 Hz median of about 14 µΦ0/√Hz (about 80 fT/√Hz, converted with this paper's Aeff). Authors may reuse their own data, and both texts could describe one measurement made in this Dewar; the paper needs to say which. Endurance (with no stated probe or sensor in the vessel) and noise are shown separately, so compatibility of a working system is shown only in that narrower sense.

![Overlay of the noise spectrum with the earlier preprint's trace](figures/noise_overlay.png)

*The red curve follows the grey one, including the low-frequency fall. Red: Fig. 4b of Shi et al., arXiv:2609.14661v1 (vector data). Grey: Fig. 4d, S1, of Xiang et al., arXiv:2608.15846v1 (digitized from the raster figure). Both replotted on common axes.*

#### I-3: "Retained" and "no evident system-level penalty" have no comparison (D-05, E-03)

One spectrum is shown. There is no measurement of the same SQUID outside the G10 Dewar and no magnetic test of the vessel. Below 30 Hz the spectrum rises steeply (about f^−2.7 in amplitude between 10 and 20 Hz), and its source is not examined. Paired spectra in this Dewar and a reference cryostat, same shield and bias, down to 1 Hz, would settle it.

#### I-4: The constraint that selects the design cannot be reproduced (A-04, E-01)

M_model sums G10 volumes whose outer-wall, plate and shoulder dimensions are not given. An assumed assembly with a 3.9 mm outer wall and 5.5 mm plates reproduces the plotted line within 2 g; with a 2 mm wall the line would have a very different slope. These fitted values are the review's inference. Listing the dimensions or releasing the code would close this.

## 4. Minor and cosmetic points

- A-06: 3.85 kg and 550 mm have no stated numerical source; the reference Dewar is 3.876 kg full (2.558 + 1.318) and 551.8 mm long by Eq. 1, and sits essentially at the "optimum". Say which came first.
- C-02: the temperature and device of Fig. 3b are not stated. The R(T) fit, taken below its 81–87 K range, gives a rough Ic ≈ 30 µA at 77 K (using the textbook relation for γ, from recollection), against 222.5 µA in the map.
- C-03: neff = 2.03 requires R_N ≈ 0.42 Ω, which is not reported; R_N = 0.5 Ω gives 1.43 with a worse fit.
- C-04 (cosmetic): three side lobes per side are visible, not two.
- E-04: transferability of the framework is not tested.
- Also: Fig. 3a runs to about 103 K while Sec. 2.5 gives 77–100 K; the "standard-pressure-anchored temperature axis" is not explained.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. 26 supports the fabrication statement, and is also where the noise spectrum appears. Ref. 19 supports its use (abstract). Refs. 27–30 give values spanning the quoted range (two as preprints, two as abstracts). Refs. 31 and 32 and Ref. 23 were not read. All identifiers checked match their records. The NIST G-10 fit used in Eq. 5 is not cited and could not be opened here.

## 7. Methods

Sound: explicit equations; chronological holdout; disclosed junction processing steps; single-vessel limitation stated. Gaps: no residual analysis or model-form range; unstated mass-proxy dimensions; unstated probe load, field-sweep temperature, R_N, noise bias mode, shielding and smoothing; no baseline for comparative statements; data and code on request only.

## 8. What would settle the open questions

1. State when, where and how the Fig. 4b spectrum was taken (Dewar, bias, shield, averaging) and its relation to Ref. 26.
2. Show residuals of Fig. 2a and run one fill to the 10 mm endpoint with the sensor installed.
3. Paired noise spectra of one SQUID in this Dewar and a reference cryostat.
4. Give the G10 dimensions or code for Eq. 4.
5. Give temperature, device and R_N for Fig. 3.

No finding is Critical; items 1–4 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: constraint-traceable scan | established |
| A-05: optimum at the constraint corner | established |
| B-01: 137.3 h, 1.22 L | established |
| B-02: model reproduces 97.3 h holdout | established in part |
| B-04: 224 h hold time | established in part |
| C-01: transition and Fraunhofer-like response | established |
| D-01: 36.2 µV modulation | established |
| D-03: 41.5 fT/√Hz noise | established in part |
| E-01: reproducible design method | established in part |
| E-02: compatibility with long-endurance, low-noise systems | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Scan workflow | 1 | Supported | none | High |
| A-02 | Integrated G10 conductivity | 1 | Supported | none | Medium |
| A-03 | Fitted emissivities | 1 | Supported | none | High |
| A-04 | Mass line at r = 0.361 | 1 | Cannot Evaluate | Major | High |
| A-05 | Optimum at corner | 1 | Supported | none | High |
| A-06 | Origin of limits | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | No reserve | 1 | Supported | none | High |
| B-01 | Endurance record | 1 | Supported | none | High |
| B-02 | Holdout reproduced | 2 | Partially Supported | Major | Medium |
| B-03 | Average heat load | 1 | Supported | none | High |
| B-04 | 224 h | 2 | Partially Supported | Major | Medium |
| B-05 | Model heat loads | 1 | Supported | none | High |
| B-06 | Reason for decline | 1 | Supported | none | High |
| B-07 | Compare geometries, project | 2 | Partially Supported | Major | Medium |
| C-01 | Transition and Fraunhofer-like response | 1 | Supported | none | High |
| C-02 | Weak link under LN2 conditions | 1 | Partially Supported | Minor | Medium |
| C-03 | A–H exponent | 1 | Partially Supported | Minor | High |
| C-04 | Ic and side lobes | 1 | Partially Supported | Cosmetic | High |
| C-05 | Transition temperatures | 1 | Supported | none | High |
| D-01 | 36.2 µV | 1 | Supported | none | High |
| D-02 | Modulation at all biases | 1 | Supported | none | High |
| D-03 | 41.5 fT/√Hz | 2 | Partially Supported | Major | High |
| D-04 | State-of-the-art range | 1 | Supported | none | Medium |
| D-05 | Noise retained in Dewar | 2 | Unsupported | Major | High |
| E-01 | Reproducible method | 2 | Partially Supported | Major | High |
| E-02 | System compatibility | 2 | Partially Supported | Major | Medium |
| E-03 | No system penalty | 2 | Unsupported | Major | Medium |
| E-04 | Transferable framework | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xiang et al., arXiv:2608.15846 (Ref. 26) | full_text | confirmed |
| C-002 | Beyer et al. 1998 (Ref. 27) | abstract | confirmed |
| C-003 | Lam et al. 2013 (Ref. 28) | abstract | confirmed |
| C-004 | Ruffieux et al. 2020 (Ref. 30), preprint | full_text | confirmed |
| C-005 | Trabaldo et al. 2019 (Ref. 29), preprint | full_text | confirmed |
| C-006 | Hato and Tanabe 2018 (Ref. 19) | abstract | confirmed |
| C-007 | NIST G-10 CR properties page | none | unverified |

## Appendix C: Limits of this review

- No raw data: values come from the figures' vector paths, and the Ref. 26 trace and Fig. 3b from raster images.
- The NIST G-10 page was blocked by the network policy (A-02).
- Refs. 31, 32 (metadata only) and Ref. 23 were not read; the two preprints were read for the passages used.
- The hold-time range, inferred wall thicknesses, A–H extrapolation and variant models are this review's calculations, with the assumptions stated in the blocks.
- No supplementary material exists.
