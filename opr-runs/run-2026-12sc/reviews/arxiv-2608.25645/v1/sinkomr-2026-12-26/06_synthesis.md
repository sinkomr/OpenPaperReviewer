# Review of "Phase-sensitive cascade quantum amplifier with nearly noiseless operation"

| | |
|---|---|
| Paper | arXiv:2608.25645v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the noise of a flux-pumped Josephson parametric amplifier followed by a traveling-wave amplifier, in phase-preserving and phase-sensitive modes. The main noise results stand: 351 mK system and 200 mK added noise in phase-preserving mode, and 94 mK and 17 mK in phase-sensitive mode, below the 288 mK standard quantum limit and in agreement with what the measured cavity loss predicts. The phase-sensitive values are noise in one quadrature referred to coherent-tone gain, as the cited literature does; the paper should restate its Eqs. 11-12 for that case. The one Major point is the outlook that the cascade opens the way to probing quantum devices without noise subtraction, which is not shown and does not mention the one-quadrature restriction. The absolute calibration is weakly documented, and several secondary values are inconsistent.

**In plain language.** The amplifier is very quiet when it amplifies only one phase of a signal, and it does beat the usual limit for amplifiers that treat all phases alike. The quietness applies to that one phase only, and no actual quantum device was measured with it.

## 2. What the paper establishes

- A working phase-sensitive JPA with TWPA post-amplifier, with about 6 dB extra tone gain and about 5.7 dB SNR improvement over phase-preserving mode, and clear phase dependence (B-01, C-01, C-02, C-03).
- Near-quantum-limited phase-preserving operation, consistent with the loss model (D-01, D-02).
- Phase-sensitive system noise of 94 mK and added noise of 17 mK (0.06 quanta, against 0.71 in phase-preserving mode), below the phase-preserving SQL (D-03, D-04, D-05, D-06, E-02).
- The later chain contributes only a few mK at the operating gain (D-07, E-09).
- Internal consistency: the loss rate γ = 0.22κ predicts both measured added noises (207 against 200 mK; 16 against 17 mK). The paper does not point this out.
- Textbook statements on the quantum limits and the single-quadrature vacuum (A-01, A-03, A-04), and the cited Yurke value and squeezing remark (E-04, E-10).

## 3. Main problems

### 3.2 Major

#### I-1: Direct probing without noise subtraction is not shown (E-03)

No device or nontrivial state is measured. The low noise applies to one quadrature, of known phase, at half the pump frequency, within a JPA response about 1 MHz wide in the phase-preserving data. Page 4 states the one-quadrature condition, but the abstract and conclusion do not. Vacuum noise and about 0.06 added quanta remain. The narrower statement, low-noise single-quadrature readout, is supported.

## 4. Minor and cosmetic points

- Eq. 11 and p. 5 give a 144 mK quantum term; the phase-sensitive budget (94 = 72 + 17 + 5 mK) uses 72 mK (p. 4, Fig. 3c) without saying so at Eqs. 11-12. The convention is standard, but a broadband hot-load calibration in this mode would read about twice these values (B-03).
- The ±1 dB calibration uncertainty (about ±25%) is not in the quoted error bars (±13-15%); the Y-factor is only about 1.048, and no budget is shown (B-02, B-05).
- Eq. 12 holds only if T_S excludes the quantum term, unlike the text's usage (B-03); the preprint of Ref. 7 does not contain it (B-04).
- Table 1's 400 MHz gain-bandwidth product does not match the roughly 1 MHz wide peak at 15 dB in Fig. 2a (B-08).
- TWPA values: 700 mK added noise against about 500 mK implied by Fig. 2a (B-09); system noise given as 0.75 K, 900 mK and, implied by Fig. 3, about 1.05 K (B-10).
- "Near-quantum-limited" TWPA: its added noise is about five times the minimum (E-08).
- Zhong's value is 0.14, not 0.12 (E-05); Parker's preprint gives about 0.06-0.07 above the limit; its fitted 0.06 excludes chain noise (E-06).
- "No noise added at very low gain" follows from Eq. 12 by construction (C-04); system noise rises slightly above 22 dB (C-05).
- The TWPA's necessity is shown only at the gain used (E-01).
- No data for the 5.4-6.1 GHz range (E-07); phase stability and the loss fit are not shown (B-06, B-07).
- Eq. 6 uses G_i = G_s − 1 while the text says equal gain; Eq. 4 and Eq. 5 have typographical errors (A-02).
- Outlook remarks are untested (E-11) or rest on an unsubmitted manuscript (E-12).

## 6. References

All 34 references with identifiers match their records, with no notices reported. Of those read: refs 4, 11 and 27 support their use; ref 7 supports the half-quantum limit but Eq. 12 was not found in its preprint; ref 8 supports in part; ref 28 does not support the quoted number. Ref 13 was opened for the squeezing statement. Ref 35 is unavailable. The other references were checked by record only.

## 7. Methods

The amplifier-off calibration, the SNR-improvement method and the phase sweeps are reasonable, and the phase-preserving result is self-consistent. The gaps are Eqs. 11-12 not being restated for phase-sensitive mode, a calibration with a very small Y-factor and no budget, several values of the pre-JPA noise, and no deposited data.

## 8. What would settle the open questions

1. A measurement of a known nontrivial state without noise subtraction, or narrower wording that names the one-quadrature restriction (I-1). This is the smallest set for the Major finding.
2. A stated definition of every noise temperature for each mode, with the inputs of Eq. 12.
3. An uncertainty budget with the Y-factor data, and ideally a heated load or shot-noise source at the JPA input.
4. Gain-bandwidth and flux-tuning data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: PP near-quantum-limited, 351 mK | established |
| D-03: PS added noise 17 mK | established |
| D-04: PS system noise 94 mK | established |
| D-05: below the 288 mK SQL | established |
| E-02: nearly noiseless operation | established |
| E-03: probing without noise subtraction | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Half-photon minimum | 1 | Supported | none | High |
| A-02 | Phase-preserving noise expression | 1 | Partially Supported | Cosmetic | High |
| A-03 | Noiseless limit of phase-sensitive gain | 1 | Supported | none | High |
| A-04 | Source vacuum taken as ħω/4 | 2 | Supported | none | High |
| B-01 | Device and configuration | 1 | Supported | none | High |
| B-02 | ±1 dB calibration uncertainty | 2 | Partially Supported | Minor | Medium |
| B-03 | Definition of T_S in Eq. 12 | 2 | Partially Supported | Minor | High |
| B-04 | Eq. 12 attributed to Ref. 7 | 1 | Unsupported | Minor | Medium |
| B-05 | HEMT calibration value | 2 | Cannot Evaluate | Minor | Medium |
| B-06 | Phase stability | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | Loss rate γ = 0.22κ | 1 | Cannot Evaluate | Minor | Medium |
| B-08 | JPA gain-bandwidth product | 1 | Contradicted | Minor | Medium |
| B-09 | TWPA gain and noise values | 2 | Partially Supported | Minor | Medium |
| B-10 | T_S,TWPA of 0.75 K | 1 | Partially Supported | Minor | Medium |
| C-01 | 6 dB phase-sensitive gain | 1 | Supported | none | High |
| C-02 | About 6 dB SNR enhancement over PP | 2 | Supported | none | High |
| C-03 | Deamplification out of phase | 1 | Supported | none | High |
| C-04 | No noise added at very low gain | 1 | Unsupported | Minor | High |
| C-05 | System noise keeps lowering with gain | 1 | Partially Supported | Cosmetic | High |
| D-01 | PP system noise 351 mK | 2 | Supported | none | Medium |
| D-02 | PP added noise 200 mK | 2 | Supported | none | Medium |
| D-03 | PS added noise 17 mK | 2 | Supported | none | Medium |
| D-04 | PS system noise 94 mK | 2 | Supported | none | Medium |
| D-05 | Below the 288 mK SQL | 2 | Supported | none | High |
| D-06 | 0.71 versus 0.06 photons | 2 | Supported | none | Medium |
| D-07 | About 5 mK from later chain | 1 | Supported | none | High |
| E-01 | TWPA needed for the low system noise | 2 | Partially Supported | Minor | Medium |
| E-02 | Nearly noiseless operation | 2 | Supported | none | Medium |
| E-03 | Direct probing without noise subtraction | 2 | Partially Supported | Major | Medium |
| E-04 | Yurke value | 1 | Supported | none | Medium |
| E-05 | Zhong value | 1 | Contradicted | Minor | High |
| E-06 | Parker value | 1 | Partially Supported | Minor | Medium |
| E-07 | 5.4-6.1 GHz tunability | 2 | Unsupported | Minor | High |
| E-08 | TWPA near-quantum-limited | 2 | Contradicted | Minor | Medium |
| E-09 | JPA essential for going below SQL | 1 | Supported | none | High |
| E-10 | Squeezed input allows sub-limit measurement | 1 | Supported | none | Medium |
| E-11 | Benefit to communication protocols | 1 | Unsupported | Minor | Medium |
| E-12 | Short TWPA sections can do degenerate 3WM | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Clerk et al. 2010 (arXiv copy) | full_text | confirmed |
| C-002 | Caves et al. 2012 (arXiv copy) | full_text | confirmed |
| C-003 | Parker et al. 2022 (arXiv copy) | full_text | confirmed |
| C-004 | Yurke et al. 1988 | abstract | confirmed |
| C-005 | Zhong et al. 2013 | full_text | confirmed |
| C-006 | Malnou et al. 2024 (arXiv copy) | full_text | confirmed |
| C-007 | Malnou et al. 2018 (arXiv copy) | full_text | confirmed |

## Appendix C: Limits of this review

- Refs 4, 7, 8, 13 and 27 were read as arXiv versions; findings on Eq. 12 (B-04) and Parker's value (E-06) could differ in the published versions.
- Yurke 1988 was read as abstract only.
- Macklin 2015 (Friis formula) and Caves 1982 were not opened.
- The other references were checked by record only.
- No raw data, Y-factor traces or supplementary material exist for this paper; values read from plots carry the reading uncertainties given in the extraction.
- No human has checked this review.
