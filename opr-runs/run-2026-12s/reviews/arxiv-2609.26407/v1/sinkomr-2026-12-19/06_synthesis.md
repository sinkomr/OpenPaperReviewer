# Review of "Observation of the Nernst effect driven by longitudinal spin fluctuations"

| | |
|---|---|
| Paper | arXiv:2609.26407, v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0-6, from get_session); 10 (phase 7 sub-agent, numeric setting shown in its prompt) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Of the sources the paper cites, only the abstracts of refs. 36, 44 and 45 and the record of ref. 35 were reached in this run; what the paper cites them for is unverified, and statements resting on them are marked so.

## 1. Summary

The paper measures the Ettingshausen effect by lock-in thermography on four sintered Mn1-aCraSb bars (a = 0–0.6) in an in-plane field of 0.33 T, converts it to a Nernst coefficient S_xy, and splits S_xy into S_I and S_II using zero-field Hall and Seebeck data. It reports that S_xy stays finite a little above the Arrott Curie temperature while the anomalous Hall resistivity vanishes, that the derived transverse thermoelectric conductivity α_xy has a peak at T_C, and that a Kubo-formula model with longitudinal spin fluctuations reproduces this. The measurements are clean enough to show a Nernst signal that falls through T_C and has a tail above it for a = 0 (2–3σ up to about 35 K above T_C). The claims built on the tail do not stand as written: it is compared with quantities taken at zero field, although the signal is measured at 0.33 T where the magnetisation near T_C is not zero; the "peak" is one point of one sample (a = 0.2 has none); the conversion to S_xy is not documented; the Mott relation is not tested; other explanations (field-induced magnetisation, a spread of T_C, paramagnon drag) are argued away, not measured; and the model has adjusted parameters and fails below T_C. The most important reason is that the key comparison mixes magnetic states, so the tail above T_C cannot yet be attributed to spin fluctuations.

**In plain language.** Ferromagnets can turn heat into a sideways voltage, and this effect is normally expected to disappear when the magnet is heated past its Curie temperature. The authors saw a small signal that lasts a little beyond that temperature in one sample and say it comes from fluctuating spins. A weak tail is there in the data, but it was measured in a magnetic field that itself magnetises the material near that temperature, and the explanation was fitted by hand rather than tested. The evidence does not yet separate the proposed cause from simpler ones.

## 2. What the paper establishes

- Sintered, hexagonal Mn1-aCraSb with T_C decreasing from 480 to 295 K as Cr increases, shown by magnetisation (A-01, A-02, A-04). The a = 0 sample's T_C is about 100 K below the literature value for stoichiometric MnSb [C-003], which the paper does not discuss.
- A clean H-odd thermoelectric signal in lock-in thermography for a = 0 and 0.2, with the 0°/180° phase behaviour expected for the Ettingshausen effect and a decay above T_C (B-02 in part, B-03). The a = 0.4 signal is small and a = 0.6 is undetectable.
- A measured S_xy that decreases through T_C and for a = 0 stays at 2–3σ from zero up to about 35 K above the zero-field T_C (C-02, in part). The expected disappearance of ANE with zero-field magnetisation is consistent with prior work [C-002] (C-01).
- The derived α_xy and S_II are arithmetically consistent with the plotted data and with Eq. (2) (checked in C-04 and Topic 4), and the drawn model curve follows Eq. (10)–(11) (checked in E-01).
- The cited MnBi study reports magnon-induced transverse thermoelectric conductivity [C-001] (D-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The conversion of the Ettingshausen signal to S_xy is not documented (B-01)

Every S_xy value, and with it S_I and α_xy, derives from A_odd/j (Fig. 3g), but the paper does not give the formula that converts it (the text sends the reader to Methods, pp. 8–9, which stop at A_odd and φ_odd). The origin of the error bars, the 0-Hz extrapolation at each temperature (only room temperature is shown, Fig. 3e) and a run on a known sample are also absent, so "precise quantification … in isothermal condition" is not demonstrated. What would resolve it: the conversion with assumptions, the error budget and a reference-sample run.

#### I-2: The tail, the "peak" and the Mott inference compare different magnetic states, and rest on few points (C-02, C-03, C-04, C-05)

S_xy is measured in 0.33 T in-plane, while M_s and ρ_AHE are zero-field values from Arrott plots and a 2–3 T Hall fit (p. 9). Extended Data Fig. 2a shows μ0M ≈ 0.12 T at 0.33 T for a = 0 at 480 K; scaled with the ferromagnetic-phase coefficient this gives about 0.2×10⁻⁷ V/K, around 40% of the measured −0.50×10⁻⁷ V/K (C-02). S_I = S_xy − S_II uses the zero-field ρ_AHE, and an in-field ρ_xy of 0.5×10⁻⁸ Ω m at 480 K would cut its excess over the neighbouring 458 K point from 0.16 to 0.05×10⁻⁷ V/K, a third of its uncertainty (C-04). That maximum is one point 1–1.5σ above its neighbours for a = 0; for a = 0.2 the largest |α_xy| is at T/T_C ≈ 0.92–0.96, while the caption says both show "the peak". The abstract's "manifests around the Curie temperature" (C-03) refers to S_I, since the measured S_xy decreases monotonically through T_C. The Mott relation is not evaluated (no σ_xy(ε) or power-law analysis, as Pu et al. do [C-002]), so "suggesting the breakdown" (C-05) rests on a comparison of S_xy with ρ_AHE; drag also breaks it [C-001]. A T_C spread in samples that are Mn-rich by the T_C(δ) relation [C-003], and an ordinary Nernst term, which a one-band estimate puts 3–13 times below the tail but which is not measured for these samples (B-04), are further unexcluded sources of the tail. What would resolve it: S_xy at several fields with M(H,T) and ρ_xy at the same field and geometry on the same bars up to 1.2 T_C, replicates, and error bars on S_II.

#### I-3: Alternative mechanisms are argued away, not measured (D-02, D-04, E-03)

Magnon drag is excluded by a lifetime argument; the cited MnBi data cover 80–300 K and the source names paramagnon drag [C-001]. The step in κ_xx at T_C (Extended Data Fig. 3c) is not discussed. Berry-curvature and spin-texture mechanisms are excluded because they would also show ρ_AHE anomalies, which refers back to the zero-field ρ_AHE. There is no measurement of longitudinal fluctuations (susceptibility, neutron, μSR) and no field or composition scaling of the tail, so the title's "driven by longitudinal spin fluctuations" is a hypothesis. What would resolve it: an independent fluctuation probe, field scaling of the tail against M(H,T), and low-temperature S_xy for drag signatures.

#### I-4: The model has adjusted parameters, fails below T_C and its derivation is not shown (E-01)

I reproduced the drawn curve from Eqs. (10)–(11): it matches the a = 0 data above T_C within 0.5σ, lies above the a = 0.2 data (2.7σ at T/T_C = 1.035), and is 3–18 times smaller than the data below T_C. The amplitude and Q are set by hand "to qualitatively discuss" (p. 11), Γ2 is assumed and the derivation of Eq. (10) from Eq. (8) is not shown. Four or five points with 60–100% errors do not discriminate this from other decaying functions. What would resolve it: independent parameter values, a fit statistic and a comparison model.

## 4. Minor and cosmetic points

- A-03 (Minor): the cited agreement of T_C with ref. 36 could not be checked; the a = 0 absolute T_C is about 100 K below the stoichiometric literature value [C-003].
- B-02 (Minor): signals are "clear and homogeneous" only for a = 0, 0.2 at lower temperature; edge features appear at higher T (Fig. 3c).
- B-04 (Minor): S_ONE is small by a one-band estimate (3–13 times below the tail at 498–551 K) and by the a = 0.6 null, but it is not measured for a = 0 and 0.2 and only one field is used; a = 0.6 has about twice the resistivity of a = 0, so it is not an exact null.
- D-03 (Minor): S_II is zero at T_C because the zero-field ρ_AHE is; this does not test a Seebeck-based fluctuation term. The text I opened of ref. 32 does not discuss spin fluctuations [C-002].
- E-02 (Minor): the explanation for the ferromagnetic-side disagreement is a conjecture.
- E-04 (Minor): no boosting of transverse conversion is shown; the signal at T_C is smaller than at lower T.
- Cosmetic: Extended Data Fig. 5 caption cites a non-existent "Eq. (12)"; ref. 35 is printed "Ki … Siiirane" (the record lists Takei as first author, Crossref) [C-008]; ref. 49 "Schiirmann"; ref. 42 "Smith, A. W. & Smith, A. W.".

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- Ref. 14 (He et al.) supports the existence of magnon-induced α_xy in MnBi (80–300 K) and, by its own statements, lists paramagnon drag and says drag breaks the Mott relation [C-001]; it does not test drag near T_C.
- Ref. 32 (Pu et al.) supports ANE = 0 above T_C in zero field and a power-law-based Mott test; it does not discuss spin fluctuations [C-002].
- Ref. 52 reports a Nernst signal near T_C in SrRuO3 [C-004]; what it reports for ρ_AHE was not checked.
- Refs. 36, 44 and 45 were read at abstract level only. Ref. 45: multilayers, no ordinary-Nernst discussion [C-005]. Ref. 44: Cr-doped MnSb thin films, no ordinary-Nernst discussion in the abstract [C-006]. Ref. 36: magnon-drag thermopower, no T_C values in the abstract, so what the paper cites it for stays unverified [C-007]. Ref. 35 was reached at record level only [C-008].
- Record check: 20 of 22 matched; ref. 35 has a garbled first author; refs. 36, 38, 51 have correction notices on their records that were not read.

## 7. Methods

Sound: lock-in and odd-in-H analysis for the relative temperature dependence, phase consistency, and the transport measurements (arithmetic consistency of S_II and α_xy). Gaps: undocumented S_xy conversion, no error origin or propagation, in-field versus zero-field comparison, no composition or T_C uncertainty, one sample per composition, model parameters set by hand, data on request only (Topics 1–7 in `05_methods.md`).

## 8. What would settle the open questions

1. S_xy, M and ρ_xy measured at the same fields (0.1–1 T) and geometry on the same bars up to 1.2 T_C, with S_II recomputed in field (settles I-2 and part of I-3; the smallest set for the Major findings together with item 2).
2. The S_xy conversion formula, error budget and a reference sample (I-1).
3. Composition and transition width of the bars; replicates; a = 0.4 with error bars (I-2).
4. An independent probe of longitudinal fluctuations and low-temperature S_xy for drag signatures (I-3).
5. Independent determination of model parameters and a fit statistic (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: finite Nernst coefficient across T_C while ρ_AHE disappears | established in part (a = 0 tail of 2–3σ to about +35 K at 0.33 T; a = 0.2 one 2σ point) |
| C-03: the Nernst effect "manifests around T_C" | established in part (S_xy falls through T_C; only derived S_I of one sample has a one-point maximum) |
| C-04: peak of α_xy around T_C | established in part (one point in a = 0, none in a = 0.2) |
| C-05: suggesting the breakdown of the Mott relation | established in part (S_xy and zero-field ρ_AHE differ; the relation is not tested) |
| E-01: theory reproduces the peak with longitudinal fluctuations | established in part (paramagnetic side of a = 0 with adjusted parameters) |
| E-03: Nernst effect driven by longitudinal spin fluctuations | established in part (tail and compatible model; attribution untested) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | hexagonal structure, no other intermetallic phase | 1 | Supported | none | Medium |
| A-02 | T_C = 480, 450, 385, 295 K | 1 | Supported | none | Medium |
| A-03 | T_C trend agrees with ref. 36 | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Cr precipitates in doped samples | 1 | Supported | none | High |
| B-01 | LIT gives precise isothermal S_xy | 2 | Partially Supported | Major | Medium |
| B-02 | clear and homogeneous A_odd, φ_odd | 1 | Partially Supported | Minor | Medium |
| B-03 | A_odd/j finite to T_C, decays above | 1 | Supported | none | Medium |
| B-04 | S_ONE negligible | 2 | Partially Supported | Minor | Medium |
| C-01 | ANE expected to vanish at T_C | 1 | Supported | none | Medium |
| C-02 | finite S_xy across T_C, ρ_AHE vanishes | 2 | Partially Supported | Major | Medium |
| C-03 | Nernst effect manifests around T_C | 2 | Partially Supported | Major | Medium |
| C-04 | peak of α_xy around T_C | 2 | Partially Supported | Major | Medium |
| C-05 | suggesting breakdown of Mott relation | 3 | Partially Supported | Major | High |
| D-01 | magnon drag on α_xy in MnBi | 1 | Supported | none | High |
| D-02 | drag cannot explain results near T_C | 2 | Unsupported | Major | Medium |
| D-03 | S_II → 0 shows no Seebeck-based contribution | 2 | Unsupported | Minor | Medium |
| D-04 | previous mechanisms cannot explain anomaly | 2 | Unsupported | Major | Medium |
| E-01 | theory reproduces the peak | 2 | Partially Supported | Major | Medium |
| E-02 | T-independent Λ_xy explains the mismatch | 1 | Unsupported | Minor | Medium |
| E-03 | Nernst effect driven by longitudinal spin fluctuations | 3 | Partially Supported | Major | Medium |
| E-04 | another way for boosting transverse conversion | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Joule 5, 3057 (2021), ref. 14 (arXiv:2009.02211v3) | full_text | confirmed |
| C-002 | Pu et al., PRL 101, 117208 (2008), ref. 32 (arXiv:0807.4942) | full_text | confirmed |
| C-003 | Taylor et al., PRB 91, 224418 (2015) (arXiv:1504.07145) | full_text | confirmed |
| C-004 | Francis et al., arXiv:2511.20962, ref. 52 | full_text | corrected |
| C-005 | Kim et al., J. Phys. D 59, 275001 (2026), ref. 45 | abstract | confirmed |
| C-006 | Min et al., APL 128, 242403 (2026), ref. 44 | abstract | confirmed |
| C-007 | Polash et al., J. Mater. Chem. C 8, 4049 (2020), ref. 36 | abstract | unverified |
| C-008 | Takei, Cox, Shirane, Phys. Rev. 129, 2008 (1963), ref. 35 | metadata | unverified |

## Appendix C: Limits of this review

- The full texts of refs. 36, 44 and 45 were not reachable (publisher hosts not reachable from this session); only their abstracts were read. A-03 is Cannot Evaluate for this reason.
- The paper's figure data are read from the PDF images (reading uncertainty ±0.02×10⁻⁷ V/K on S_xy, S_I, S_II; ±0.03×10⁻² A K⁻¹ m⁻¹ on α_xy); the error bars are the authors' and their origin is not stated.
- The calculations of the field-induced ANE scale (C-02), the in-field S_II sensitivity (C-04) and the ordinary-Nernst estimate (B-04) are order-of-magnitude estimates under the stated assumptions (S_xy/M coefficient of the ferromagnetic phase; in-field ρ_xy value assumed; one-band S_xx θ_H).
- Refs. 53, 54, 57, 58 (theoretical basis of the model) and the thermography refs. 13, 38, 39 were record-checked only; I did not judge how well the formalism maps onto the problem.
- No supplementary material beyond the Extended Data was supplied or referred to; data are available only on request.
