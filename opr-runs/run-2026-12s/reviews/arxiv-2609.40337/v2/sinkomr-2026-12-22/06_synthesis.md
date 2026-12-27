# Review of "Quantization through dissipation: impurity states and the optical quantum Hall effect"

| | |
|---|---|
| Paper | arXiv:2609.40337, v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the THz optical Hall conductivity of two GaAs 2D electron gases and computes disordered Landau levels numerically. It argues that the cyclotron resonance alone does not give quantized plateaus through the Kramers-Kronig (KK) relation, and that weak low-frequency absorption by impurity states supplies the rest. The spectra, the DC plateaus and a plateau-like feature at 0.6 THz in the lower-mobility sample are shown. In the model, the full KK integral gives e²/h and the part above 0.3ωc does not. That the resonance alone does not give quantized plateaus holds. The main limit is that the experiment stops at 0.3 THz: the impurity contribution named in the title is not measured, so its role rests on one simulated model. KK is an identity obeyed by any causal response, so the result is an accounting of where the spectral weight of a quantized response sits more than a new explanation of quantization.

**In plain language.** A quantized electrical response can be rebuilt by adding up how a material absorbs light at all frequencies. The authors propose that a small amount of absorption at very low frequencies, caused by impurities, is needed to get the exact value. Their computer model shows this. Their measurements do not reach those frequencies.

## 2. What the paper establishes

- Two samples with quantized ν = 2 DC plateaus (A-03, A-04), and complex optical Hall spectra dominated by a cyclotron resonance, with an extra shoulder only in the lower-mobility sample (B-02, B-03) and little temperature dependence at 3 T (B-04).
- The cyclotron resonance alone does not give quantized plateaus: in the model the part above 0.3ωc is not quantized, and in the data the window integral, with or without a restored resonance tail, does not reproduce the full DC plateaus (E-02).
- A flat region near 2.5 e²/h at 0.6 THz in the lower-mobility sample, over the field range of its DC plateau, at two temperatures (B-06). A similar THz feature has precedent [C-002], and theory predicted non-quantized ac plateaus (B-10) [C-003].
- The measured 0.3 THz values differ from DC in a way that requires the response to change below 0.3 THz (C-03).
- In the simulated model, the full KK integral is quantized, the part above 0.3ωc is not, and separate low-frequency transitions make up the difference (D-01, D-03, D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The impurity contribution is not observed (E-03, E-05)

Nothing below 0.3 THz is measured, so its sign, size and origin rest on the simulation. The simulation treats a spinless ν = 1 level with one disorder; the data concern ν = 2 in two differently disordered samples. What holds: the experiments are consistent with a change below 0.3 THz, and the model offers one candidate. Resolution: low-frequency spectra on these samples; simulations matched to them.

#### I-2: A sum-rule decomposition is presented as an explanation and a demonstrated link (E-01, E-04, E-06)

Eq. (1) holds for any causal response. The total is quantized because the DC value is; topology constrains the total, not the split between resonance and low-frequency parts, which changes with chemical potential in Fig. 4b and vanishes at µ2. No closed, quantitative comparison on measured data is shown. What holds: in the model, part of the sum rule needed for quantization is carried by low-frequency impurity transitions. Resolution: an argument that constrains that part without using the DC result, or a narrower wording.

## 4. Minor and cosmetic points

- C-02: the KK test integrates 0.3–2.5 THz only and states no extrapolation. The omitted range is not negligible (a smooth continuation adds about 0.3 e²/h at 3 T, lower-mobility sample), though adding it would not produce a plateau. In the higher-mobility sample the window integral matches the DC plateau from 3.0 to 3.5 T.
- A-05: Eq. (5) has the opposite sign to Eq. (4); Fig. 1 and Figs. 2–3 use opposite signs of σxy.
- B-09: oscillations in "Drude transport parameters" are stated but no parameter is shown.
- B-01: no Drude fit is shown.
- B-07: the wider plateau at 1.6 K is not resolved by the data.
- B-05: in the higher-mobility sample Re σxy(0.3 THz) is not above DC near 3.5 T.
- B-08: the higher-mobility data are smooth but lie well above 1/B below about 3 T.
- C-01: at 5 T the resonance tail above 2.5 THz is not negligible.
- D-02: the "µ = ℏωc" spectrum is drawn at about 1.15 ℏωc.
- E-07: sensitivity to disorder as a probe is suggested, not shown.
- C-04: the sign change attributed to [17] could not be checked beyond its abstract [C-001].
- A-04 (cosmetic): the higher-mobility plateau is centred near 3.0 T.
- Temperature is given as 1.5 K in some places and 1.6 K in others; error bars are not defined; no data or code statement.

## 6. References

The record lookup found matching records for the references with identifiers that could be looked up, and no retraction notices. [18], [26], [27] and [32] were read and support their use [C-002, C-003, C-004, C-005]. [17] was read at abstract level and supports the low-frequency absorption, not the stated sign change [C-001]. [33] was read at abstract level and concerns bound states around impurities [C-008]. [19], [23], [31], [24], [25] were consulted at abstract or full-text level [C-006, C-007, C-009, C-010, C-011]. [6] and [7] were read at abstract level [C-012, C-013].

## 7. Methods

Phase-resolved polarimetry with DC transport on the same samples is a sound combination, and the DC plateaus match the stated densities. Gaps: the KK extrapolations are not stated (Topic 2); no Drude fits are shown; Eq. (5) sign; numerical convergence not stated; one disorder strength; no data or code.

## 8. What would settle the open questions

1. Hall spectra below 0.3 THz (down to the GHz range) on both samples, closing the KK integral to the DC value. This would settle I-1 and the experimental part of I-2.
2. A fit of the resonance plus any extra mode, integrated from 0 to infinity, compared with DC with uncertainties. This needs no new data and would sharpen how much is missing.
3. Simulations over disorder strength and range, at ν = 2 with parameters estimated for the samples.
4. A theoretical constraint on the low-frequency part, if "topologically enforced" is meant beyond the sum rule.
5. Stated sign convention, Drude parameters against field, deposited spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: an additional route to understanding quantization | established in part |
| E-02: cyclotron resonance alone gives no quantized plateaus | established |
| E-03: quantization recovered only with the low-frequency part | established in part |
| E-04: the contribution is topologically enforced | established in part |
| E-05: experiments demonstrate the impurity correction | established in part |
| E-06: direct quantitative link between optical and DC response | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Quantization exact and robust | 1 | Supported | none | Medium |
| A-02 | Existing explanations | 1 | Supported | none | Medium |
| A-03 | Two samples and mobilities | 1 | Supported | none | Medium |
| A-04 | DC plateaus near 3.5 T | 1 | Partially Supported | Cosmetic | High |
| A-05 | Faraday formula for σxy | 1 | Contradicted | Minor | High |
| B-01 | Drude description | 1 | Partially Supported | Minor | High |
| B-02 | Extra absorption below ωc | 2 | Supported | none | High |
| B-03 | None in higher mobility | 1 | Supported | none | High |
| B-04 | No temperature dependence | 1 | Supported | none | High |
| B-05 | 0.3 THz above DC, both samples | 2 | Partially Supported | Minor | Medium |
| B-06 | Plateau at 0.6 THz | 2 | Supported | none | High |
| B-07 | Wider at 1.6 K | 2 | Unsupported | Minor | High |
| B-08 | Higher mobility follows 1/B | 1 | Partially Supported | Minor | High |
| B-09 | Drude-parameter oscillations | 2 | Unsupported | Minor | High |
| B-10 | Prior theory | 1 | Supported | none | High |
| C-01 | High frequencies suppressed | 1 | Partially Supported | Minor | Medium |
| C-02 | Windowed KK misses plateaus | 2 | Partially Supported | Minor | Medium |
| C-03 | 0–0.3 THz must matter | 2 | Supported | none | Medium |
| C-04 | Sign change in [17] | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Full KK gives plateau | 2 | Supported | none | Medium |
| D-02 | Sign of low-frequency part | 2 | Partially Supported | Minor | High |
| D-03 | Contribution up to 0.3 e²/h | 2 | Supported | none | High |
| D-04 | Compensation of resonance part | 2 | Supported | none | Medium |
| E-01 | Additional route | 3 | Partially Supported | Major | Medium |
| E-02 | Resonance alone not quantized | 2 | Supported | none | Medium |
| E-03 | Recovered only with low-frequency part | 3 | Partially Supported | Major | Medium |
| E-04 | Topologically enforced | 3 | Partially Supported | Major | Medium |
| E-05 | Experiments demonstrate correction | 3 | Partially Supported | Major | High |
| E-06 | Direct quantitative link | 2 | Partially Supported | Major | Medium |
| E-07 | Probe of origin | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Arakawa et al. 2022 | abstract | confirmed |
| C-002 | Ikebe et al. 2010 | full_text | confirmed |
| C-003 | Morimoto et al. 2009 | full_text | confirmed |
| C-004 | Abelev et al. 2026 | full_text | confirmed |
| C-005 | Morimoto et al. 2010 | full_text | confirmed |
| C-006 | Dziom et al. 2019 | abstract | confirmed |
| C-007 | Henriksen et al. 2006 | full_text | confirmed |
| C-008 | Yoshioka 2007 | abstract | confirmed |
| C-009 | Kono et al. 1994 | abstract | confirmed |
| C-010 | Chang et al. 1992 | abstract | confirmed |
| C-011 | Huant et al. 1993 | abstract | confirmed |
| C-012 | Thouless et al. 1982 | abstract | confirmed |
| C-013 | Niu et al. 1985 | abstract | confirmed |

## Appendix C: Limits of this review

- [1]–[5], [8], [9] and most background references were not read; A-01 and A-02 rest on general knowledge of the field.
- [17] full text was not available; [34] was not read, so the polarimetry calibration was not assessed.
- Digitized values come from raster figures (about ±0.1 in the lower-mobility 3 T integral, 0.3 in the higher-mobility one); no raw data were available. Spectra at fields other than 3 T were traced by colour and only the 2 T value is used.
- The extrapolation below 0.31 THz used here is an assumption for comparison, not a measurement.
- The simulations were not rerun.
