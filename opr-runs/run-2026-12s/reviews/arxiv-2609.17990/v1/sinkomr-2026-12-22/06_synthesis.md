# Review of "Experimental assessment of the Wiedemann–Franz law in thin metal films using thermoreflectance and electrical measurements"

| | |
|---|---|
| Paper | arXiv:2609.17990v1 (accepted manuscript; J. Appl. Phys. 140, 115101) |
| Notices on the paper | none found (arXiv page, Crossref); publisher page not reachable |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures thermal conductivity and heat capacity (80-300 K) and resistivity (about 150-300 K) of five metal films, and compares them with Wiedemann-Franz (WF) estimates. The measurements show large differences between films, near-bulk heat capacity, and large departures from the Sommerfeld value for Ta and Ti. Several statements about the data do not match the figures. Most important, sputtered Ti deviates from the WF estimate by 45% of the estimate (31% of the measured value) at 300 K, not the stated 5-20%. The paper's own bulk curves also give bulk Ti about the same Lorenz number as the Ti film at 300 K, so that excess is not shown to be a film effect. The descriptions of the Al resistivity slopes, and the explanation of the low-temperature Lorenz number, are also wrong.

**In plain language.** Engineers often estimate how well a thin metal film carries heat from how well it carries electricity. The paper tests that shortcut on five films. Its measurements are useful, but the titanium film misses the shortcut by much more than the paper says, and solid titanium would miss it too. Several other statements disagree with the paper's own graphs.

## 2. What the paper establishes

- Thermal conductivity and heat capacity of five films from multi-frequency thermoreflectance, with fits and sensitivities shown for two (B-01).
- Three Al films made by different routes differ about threefold in conductivity (B-02).
- Fitted heat capacities agree with bulk within a few percent (B-07).
- Ta resistivity is about ten times bulk and steeper with temperature, and Ti resistivity runs parallel to bulk (C-05, C-06).
- The Al films deviate from the WF estimate by 5-15% at 300 K (D-01); Ta by about 35% of the measured value, outside its interval (D-02, D-03).
- Ti and Ta apparent Lorenz numbers as plotted (D-09, D-11), with a hedged reading for Ta (D-12).
- The WF estimate is a usable first approximation, to about 10-20%, for the three Al films (E-01).
- Measuring directly is preferable for films like the Ta and Ti ones (E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The stated 5-20% deviation does not hold for Ti (D-15)

Fig. 5(a) gives 13.0 W/mK measured against 9.0 estimated at 300 K, and Fig. 5(d) gives L = 3.56e-8 against 2.44e-8. Over 80-300 K the Ti deviation runs from -29% to +45%. The abstract, Sec. III.E and the conclusions all state 5-20%. The Ti deviation is comparable to Ta's (35% of measured, 54% of estimate). Resolution: correct the range and define the deviation.

### 3.2 Major

#### I-2: Ta is not the lone outlier, and no cause of the departures is isolated (D-04, D-13)

Ta does show that L0 can fail for a resistive film: its Lorenz number (3.72e-8 at 300 K) is well above bulk Ta (2.60e-8, computed from the plotted curves). But Ti, grouped with the smaller deviations, departs nearly as much. For Ti, k ρ/T of bulk is 3.43e-8 at 300 K against 3.56e-8 for the film (at 150 K: 3.53 against 2.82), and a phonon contribution of several W/mK is computed for crystalline Ti [C-002]. So the Ti excess over L0 is not shown to come from disorder. Al and Ta films do lie above their bulk values at 300 K, but no structural data tell disorder, grain boundaries or phase apart. Resolution: plot bulk L(T), compare film by film, and narrow the attribution.

#### I-3: Resistivity slopes are described wrongly (C-01, C-02)

Slopes relative to bulk over 150-300 K are 1.39 (thermal Al), 1.94 (e-beam Al) and 1.85 (sputtered Al). The text calls the first two roughly parallel to bulk and the third markedly different. None is parallel, and the e-beam film departs most. At 150 K the offset model misses the thermal and e-beam films by about 30% and 38%, but the sputtered film by only 13%, against the paper's account of where the model adds error.

#### I-4: The source of the mismatch is misattributed (D-05)

The model resistivity meets the measured one at 300 K to within 1% in every film, so the 300 K deviations come from using L0 alone. At lower temperature the model error lowers the estimate, and for Al and Ta near 150 K it opposes the L0 error instead of adding to it.

#### I-5: Lorenz-number physics is reversed (D-07, D-08)

Elastic scattering preserves WF; inelastic electron-phonon scattering suppresses the Lorenz number, and its weakening lets it recover [C-001]. The text assigns the low-temperature suppression to elastic scattering and the recovery and overshoot to growing inelastic scattering.

#### I-6: No route dependence of the Lorenz number is resolved (D-14)

The three Al films give 2.68, 2.58 and 2.60 (e-8) at 300 K, within errors, although their resistivities differ 2.7-fold. Ti and Ta were made by one route only. L varies with temperature and metal; route and disorder dependence are not shown.

#### I-7: The Ta temperature dependence needs verification (C-07)

The film rises from 82 to 139 µΩ cm between 150 and 300 K. Beta-Ta films are reported with negative temperature coefficient [C-004], and the Mooij correlation predicts a small coefficient at this resistivity [C-003]. A mixed-phase film or a measurement artefact are both possible; the data cannot tell. The Ta Lorenz number's rise with temperature depends on this.

## 4. Minor and cosmetic points

- Sputtered Al is about 25% of bulk k, not 50-60% (B-04); e-beam Al is 46%, not approaching bulk (B-03).
- Sputtered Al resistivity is 5 to 10 times bulk over 150-300 K, not four (C-03); its temperature dependence differs from bulk, not from the e-beam film (C-04).
- The excess of Ti over L0 is not shown to be a disorder effect (D-10).
- C_m agrees with bulk more closely than the quoted thickness uncertainties suggest; the paper says thickness was fixed independently, and the supplement is needed to confirm the check (A-06).
- The WF guidance rests on one metal (Al), 150-300 K and each film's own resistivity (E-01, Supported with that caveat).
- Mayadas-Shatzkes predicts near-parallel curves and cannot explain the steeper slopes (C-08).
- Citations: ref. 45 is about phonons in silicon (B-09); ref. 36 reports no thermal conductivity in its abstract (B-08); refs. 29 and 35 could not be checked (B-10).
- Resistivity points below 150 K (A-07); C_m intervals narrow relative to thickness error (A-05); no G sensitivity curve (A-02); supplement unavailable (A-01, A-03).
- Beta-Ta assignment rests partly on resistivity alone (A-08); mechanisms lack structural data (B-06); Al L above L0 at 300 K is not resolved (D-06); data only as plots (E-03).
- Typos: "Lapp = Lapp + ..." should read Le (p.9); "Leff" in the Fig. 4 caption.

## 6. References

Ref. 22 supports its use, and also contradicts the paper's later mechanism. Ref. 51 supports a phonon term in crystalline Ti, not a disorder effect. Refs. 36 and 38 support in part. Ref. 45 does not support its use. Refs. 29, 35, 41, 52 could not be judged from abstracts; ref. 37 was not read. All 48 references with a DOI matched on first author and year, with no notice reported; refs. 26, 33, 42 and 44 were not checked.

## 7. Methods

Sound: multi-frequency, two-spot SPS on fused silica, with sensitivities shown, gives a direct conductivity measurement that does not assume WF. Gaps: ρ0 and the deviation formula are unstated; no bulk Lorenz-number baseline; no resistivity uncertainty or contact checks; thickness propagation unclear; one film per condition and no structural data; no tabulated data.

## 8. What would settle the open questions

1. A table of k_m, ρ, ρ0, k_WF and L per film and temperature (settles I-1, I-3, I-4). This is the smallest step for the Critical finding.
2. Bulk L(T) beside each film (I-2).
3. Repeat Ta R(T), both van der Pauw configurations, up and down, plus XRD (I-7).
4. SEM thickness values and the uncertainty budget, S1 and S3 (A-05, A-06).
5. Replicate films across routes with grain-size data (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: SPS yields k and C of the films | established |
| B-02: k depends strongly on deposition route | established |
| B-07: C_m within ±8% of bulk | established |
| D-01: Al deviates 5-20% from WF | established |
| D-15: Ti deviates 5-20% from WF | contradicted |
| D-02: Ta deviates up to 40% | established |
| D-03: Ta deviation exceeds uncertainty | established |
| D-04: Ta, unlike the smaller deviations, shows the L0 limit | established in part |
| D-13: L_app shows disorder and phase effects | established in part |
| D-14: L_app varies with route, T, disorder | established in part |
| E-01: WF good to 10-20% for weakly disordered films | established |
| E-02: Measure directly for resistive films | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The thermal model and detailed uncertainty analysis are prov… | 1 | Cannot Evaluate | Minor | High |
| A-02 | The SPS signals show negligible sensitivity to 𝐺 under all m… | 1 | Partially Supported | Minor | Medium |
| A-03 | Perturbation analysis further shows that varying 𝐺 has less … | 1 | Cannot Evaluate | Minor | High |
| A-04 | imposing thermal isotropy changes the inferred conductivity … | 1 | Supported | none | Medium |
| A-05 | The 95% intervals of the extracted parameters were obtained … | 1 | Partially Supported | Minor | Medium |
| A-06 | This agreement provides an important internal consistency ch… | 2 | Cannot Evaluate | Minor | Medium |
| A-07 | the electrical resistivity of each film was measured from 15… | 1 | Partially Supported | Minor | High |
| A-08 | the Ta film is therefore tentatively described as β-Ta-rich.… | 2 | Partially Supported | Minor | Medium |
| B-01 | SPS measurements from 80 to 300 K yield the film thermal con… | 1 | Supported | none | Medium |
| B-02 | The measured thermal conductivity is highly sensitive to dep… | 1 | Supported | none | High |
| B-03 | Thermally evaporated and e-beam evaporated films approach th… | 1 | Contradicted | Minor | High |
| B-04 | the magnetron-sputtered Al film shows a substantially reduce… | 1 | Contradicted | Minor | High |
| B-05 | Sputtered Ti shows an intermediate reduction in 𝑘𝑚 , with it… | 1 | Supported | none | High |
| B-06 | this reduction is attributed primarily to enhanced grain-bou… | 2 | Partially Supported | Minor | Medium |
| B-07 | volumetric heat capacity 𝐶𝑚 , with 𝐶𝑚 agreeing with bulk val… | 1 | Supported | none | Medium |
| B-08 | magnetron-sputtered Al exhibits reduced thermal conductivity… | 1 | Partially Supported | Minor | Medium |
| B-09 | In contrast, the magnetron-sputtered Al film shows a substan… | 1 | Unsupported | Minor | Medium |
| B-10 | Thermally evaporated and e-beam-evaporated Al typically form… | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | For the thermally evaporated Al film, the measured resistivi… | 1 | Contradicted | Major | High |
| C-02 | The e-beam-evaporated Al film shows similar behavior.… | 1 | Contradicted | Major | High |
| C-03 | Its resistivity is approximately four times larger than the … | 1 | Partially Supported | Minor | High |
| C-04 | The sputtered Al film exhibits a markedly different temperat… | 2 | Partially Supported | Minor | High |
| C-05 | The sputtered Ti film displays a resistivity curve that is a… | 1 | Supported | none | High |
| C-06 | Its resistivity is nearly an order of magnitude higher than … | 2 | Supported | none | High |
| C-07 | Such high resistivity is consistent with values reported for… | 2 | Partially Supported | Major | Medium |
| C-08 | The MS model is therefore used here only as a qualitative fr… | 2 | Contradicted | Minor | Medium |
| D-01 | Compared with WF-based estimates using 𝐿0 and a modeled resi… | 2 | Supported | none | Medium |
| D-02 | 𝑘𝑚 deviates by 5–20% for Al and Ti and up to 40% for sputter… | 2 | Supported | none | Medium |
| D-03 | For the sputtered Ta film, the ~40% deviation lies well outs… | 2 | Supported | none | Medium |
| D-04 | While the smaller deviations are comparable to experimental … | 2 | Partially Supported | Major | Medium |
| D-05 | This mismatch arises from the compounding of two approximati… | 2 | Contradicted | Major | High |
| D-06 | For the Al films, 𝐿app tracks near or slightly below 𝐿0 at l… | 2 | Partially Supported | Minor | High |
| D-07 | At low temperatures, where elastic defect and boundary scatt… | 2 | Contradicted | Major | High |
| D-08 | Near room temperature, the recovery and slight overshoot are… | 2 | Contradicted | Major | High |
| D-09 | The sputtered Ti film exhibits 𝐿app values consistently abov… | 2 | Supported | none | Medium |
| D-10 | In a disordered sputtered microstructure, non-electronic con… | 2 | Partially Supported | Minor | Medium |
| D-11 | with 𝐿app rising from approximately 2.0 × 10−8 to 3.7 × 10−8… | 2 | Supported | none | Medium |
| D-12 | this behavior is consistent with a non-negligible non-electr… | 2 | Supported | none | Low |
| D-13 | further reveal that deposition-induced disorder, grain-bound… | 2 | Partially Supported | Major | Medium |
| D-14 | Overall, 𝐿app varies systematically with deposition route, t… | 2 | Partially Supported | Major | High |
| D-15 | 𝑘𝑚 deviates by 5–20% for Al and Ti… | 2 | Contradicted | Critical | High |
| E-01 | For relatively low-resistivity, weakly disordered films, the… | 2 | Supported | none | Medium |
| E-02 | For highly resistive or strongly disordered films, direct th… | 1 | Supported | none | Medium |
| E-03 | The directly measured 𝑘𝑚 (𝑇), 𝐶𝑚 (𝑇), and electrical resisti… | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lavasani et al. 2019 (ref. 22) | full_text | confirmed |
| C-002 | Tong et al. 2019 (ref. 51) | full_text | confirmed |
| C-003 | Park et al. 2001, Mooij rule | full_text | confirmed |
| C-004 | Kovaleva et al. 2015, beta-Ta | abstract | corrected |
| C-005 | Jiang et al. 2018, TDTR tutorial | full_text | confirmed |
| C-006 | Choi 2020 (ref. 36) | abstract | confirmed |
| C-007 | Schmidt et al. 2010 (ref. 29) | abstract | confirmed |
| C-008 | Hostetler et al. 1999 (ref. 35) | abstract | confirmed |
| C-009 | Marconnet et al. 2013 (ref. 45) | abstract | confirmed |
| C-011 | Catania et al. 1993 (ref. 38) | abstract | confirmed |
| C-012 | Liu et al. 2022 (ref. 41) | abstract | confirmed |
| C-013 | Henager and Pawlewicz 1993 (ref. 52) | abstract | confirmed |
| C-016 | Schauer and Roschy 1972 (ref. 37) | none | unverified |
| C-017 | Mayadas and Shatzkes 1970 (ref. 5) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Secs. S1-S5 were not obtained (publisher page HTTP 403; no arXiv ancillary files).
- Values are read from vector figure coordinates, not from tabulated data.
- Several sources were read as abstracts only; ref. 37 was not read; Mooij's 1973 paper was not opened.
- Bulk Lorenz numbers depend on the paper's plotted reference curves; the underlying handbooks were not opened.
- No human has checked this review.
