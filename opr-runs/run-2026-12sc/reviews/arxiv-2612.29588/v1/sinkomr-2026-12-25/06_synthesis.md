# Review of "Influence of AlN Buffer Layer Texture on NbN and NbTiN Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.29588v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper shows that sputtered AlN can be made with dominant (100), (002) or (101) texture in films a few hundred nanometres thick, and reports that AlN buffers raise the midpoint TC of 10 nm NbN by about 2.1 K and of 10 nm NbTiN by about 1.4 K, with little change at 120 nm. Two buffer recipes give nearly the same TC. The further step, that lattice matching is therefore not the main cause, is weaker than stated: the texture of the 50 nm buffers and the structure of the superconducting films are not shown, and the two 10 nm NbN values without buffer and on the 0.30 buffer are identical to values published in the paper's reference [3], where the buffer was 20 nm thick and deposited at lower power. The roughness explanation for the higher sheet resistance is not supported. The barrier mechanism is compatible with the critical-temperature data, as the paper says, but untested. No finding is rated Critical; six claims carry Major findings.

## 2. What the paper establishes

- Three dominant AlN textures were obtained by changing gas ratio and temperature (B-04).
- Only (002) AlN gives a close hexagonal match to (111) NbN or NbTiN, and (101) is much worse (A-02, A-05).
- At 10 nm the buffered films have higher midpoint TC than unbuffered ones, by the stated amounts (D-01), and the effect is much smaller at 120 nm (D-02, D-03).
- The sheet-resistance, RRR and roughness values are as described (D-05, D-06, D-07, E-01).
- Growing buffer and superconductor without breaking vacuum, on thick thermal oxide, with two materials and a thick-film comparison, is a sound design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Two NbN entries equal previously published values, one of them for a different buffer (C-01)

Table III lists 10 nm NbN without buffer at 9.36 K and 281 Ω/sq, and on the 0.30 N2/Ar buffer at 11.42 K and 346 Ω/sq. Table II of reference [3] (arXiv 2408.17256v2) [C-003] lists the same four numbers for its HiPIMS films on bare thermal oxide and on a **20 nm** AlN buffer deposited by DC sputtering at **100 W**. This paper describes **50 nm** buffers, and its AlN settings use 200 W.

| | TC (K) | Rsq (Ω/sq) |
|---|---|---|
| This paper, no buffer / 0.30 buffer (50 nm described) | 9.36 / 11.42 | 281 / 346 |
| Reference [3], no buffer / AlN buffer (20 nm) | 9.36 / 11.42 | 281 / 346 |

The paper does not say whether these are the earlier measurements. This review does not infer how the match arose. If they are the earlier films, the NbN texture comparison (11.42 against 11.45 K) spans two buffer thicknesses and deposition powers. The texture of the earlier buffer is stated to be (101) with no data. The journal version of [3] was not read. The NbTiN pair, which has no counterpart in [3], shows the same near-equality, and the RRR values differ slightly from the resistance ratios in [3]; neither settles which films the NbN rows are. What would resolve it: a statement of which entries are reused, with the buffer thickness, power and XRD for each, or a new NbN pair on 50 nm buffers.

#### I-2: The structures being compared are not shown (C-02, C-04, D-04)

No XRD is given for either 50 nm buffer, although the text says it confirmed the texture, and none for any NbN or NbTiN film, although all are said to be (111)-textured. The gains on the two buffers agree to 0.03 K (NbN) and 0.02 K (NbTiN), one film each, so the equality of TC is measured but the equality of everything except AlN texture is not. What would resolve it: XRD or TEM of both buffers and of the 10 nm films on all three underlayers, and replicate films.

#### I-3: The lattice-matching conclusion goes further than the evidence (E-03, F-01)

Equal gains from two recipes suggest that a long-range (002) template may not be needed for room-temperature growth. They do not show that lattice matching is a minor contributor: the thick (101) film still has (002) grains, the 50 nm textures are unknown, local matching at grain level is not examined, and the NbN pair is subject to I-1. What would resolve it: buffers with verified, strongly different texture and an image of the NbN/AlN interface.

## 4. Minor and cosmetic points

- A-01: not all of [1]-[7] show the lattice-match attribution; [5] already offers a diffusion barrier.
- A-03: [3] as read gives the resistivity rise at one thickness only.
- A-04: the (101) texture of the buffers used in [3] is stated without data; no conclusion rests on it by itself.
- B-02: Table I's 4.0, 200 °C coefficients give n(382 nm) = 2.038, outside the quoted 1.99-2.02 and off the curve in Fig. 3.

![Fig. 3 with Table I's fit for the 4.0, 200 °C film](figures/fig3_table1_4N2Ar_200C.png)

*Blue dots: Eq. 1 evaluated with Table I's 4.0, 200 °C coefficients; they leave the plotted red curve below about 500 nm. From Fig. 3 of Horne et al., arXiv:2612.29588v1; dots added by this review.*

- B-03: SEM thicknesses are not given, and Fig. 1 has no independent scale bar.
- B-05: crystallite sizes are Scherrer estimates without uncertainty or instrumental width.
- B-06: the n-texture trend is one of averages; the groups overlap.
- E-02: the roughness explanation is untested. Roughness was measured only on bare AlN (0.8-0.9 nm) and SiO2 (0.4 nm), and the same buffers raise sheet resistance by 15-23% in NbN and 58-73% in NbTiN. Reference [3] reports the same NbN rise (281 to 346 Ω/sq) on an AlN buffer of 0.4 nm roughness and judged roughness unlikely to explain it [C-003]; the paper does not mention this. The paper words the explanation as a possibility and leaves its effect to future work.
- E-04 (judged Supported as a statement of consistency): the barrier itself is not tested. No interface chemistry is measured, and buffered films are more resistive, not less, which removal of a resistive reacted layer alone would not give (compare the thickness, sheet-resistance and TC relation of [C-010]). Oxygen scavenging by TiN from SiO2 is reported [C-008], so the hypothesis is plausible. XPS depth profiles or TEM-EELS, with film thickness and grain size on each underlayer, would test it.
- C-03, C-06: EDS results are not shown; the NbTiN optimum rests on a thesis that could not be reached.
- D-02: the 120 nm NbTiN films have lower TC with buffer (by 0.24-0.28 K), which the text does not mention.
- F-02: the high-temperature contrast is background, not a result of this work.
- F-03: extension to other nitrides is untested.
- Fig. 2's lowest trace has a second red curve that is not identified (methods, Topic 1).

## 6. References

Records of the 16 references with DOIs match, with no notice found. [1] and [2] support the attribution (abstracts); [5] and [6] support it in part; [7] does not show a buffer-induced gain; [4] and [16] could not be judged from what was reached; [3] supports the TC gain and NbN optimum (full arXiv text); [17] supports the chemistry in part (abstract). [14] could not be reached.

## 7. Methods

Sound: XRD texture analysis of the thick AlN films, stated TC and RRR definitions, in-situ growth, unbuffered and thick-film controls. Gaps: no structural data on the films as used, no replicates, R(T) curves or uncertainties, unidentified reuse of values, no interface measurement, no data statement.

## 8. What would settle the open questions

1. State the origin and buffer conditions of every Table III entry (I-1).
2. XRD of the 50 nm buffers and of the 10 nm superconducting films (I-2, I-3).
3. Replicated NbN and NbTiN pairs on equal-thickness buffers, with R(T) curves (I-2).
4. XPS depth profiles or TEM-EELS, and thickness and grain size per underlayer (E-02, E-04).

No finding is Critical; items 1 and 2 are the most decisive.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: AlN texture switched between (100), (002), (101) | established |
| C-02: 50 nm buffers keep that texture | not established |
| D-01: 10 nm TC gains of 2.1 and 1.4 K | established |
| D-02: much smaller effect at 120 nm | established |
| D-04: similar gains for both textures | established in part |
| E-03: benefit not primarily from lattice matching | established in part |
| E-04: consistent with a barrier | established (as consistency only; mechanism untested) |
| F-01: lattice match not required | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | attribution to lattice match | 1 | Partially Supported | Minor | High |
| A-02 | only (002) matched | 1 | Supported | none | Medium |
| A-03 | previous buffer results | 1 | Partially Supported | Minor | Medium |
| A-04 | earlier buffers were (101) | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | (101) poorly matched | 1 | Supported | none | Medium |
| B-01 | insulating | 1 | Supported | none | Medium |
| B-02 | range of n | 1 | Contradicted | Minor | High |
| B-03 | SEM thickness | 1 | Cannot Evaluate | Minor | High |
| B-04 | texture can be switched | 1 | Supported | none | High |
| B-05 | crystallite sizes | 1 | Partially Supported | Minor | Medium |
| B-06 | n against texture | 1 | Partially Supported | Minor | High |
| B-07 | no trend with gas or temperature | 1 | Supported | none | High |
| C-01 | 50 nm buffers | 1 | Partially Supported | Major | Medium |
| C-02 | texture at 50 nm | 1 | Cannot Evaluate | Major | High |
| C-03 | NbTiN stoichiometry | 1 | Cannot Evaluate | Minor | High |
| C-04 | (111) texture | 1 | Cannot Evaluate | Major | High |
| C-05 | 0.20 optimum for NbN | 1 | Supported | none | High |
| C-06 | 0.20 optimum for NbTiN | 1 | Cannot Evaluate | Minor | High |
| D-01 | 10 nm TC gain | 1 | Supported | none | Medium |
| D-02 | smaller at 120 nm | 1 | Supported | none | High |
| D-03 | 120 nm films alike | 1 | Supported | none | High |
| D-04 | same gain for both textures | 2 | Partially Supported | Major | Medium |
| D-05 | sheet resistance rise | 1 | Supported | none | High |
| D-06 | (101) more resistive | 1 | Supported | none | Medium |
| D-07 | RRR constant | 1 | Supported | none | High |
| E-01 | AlN roughness | 1 | Supported | none | Medium |
| E-02 | roughness explains resistance | 2 | Unsupported | Minor | Medium |
| E-03 | not primarily lattice matching | 2 | Partially Supported | Major | Medium |
| E-04 | consistent with a barrier | 2 | Supported | none | Medium |
| E-05 | thickness trend fits | 1 | Supported | none | High |
| F-01 | lattice match not required | 2 | Partially Supported | Major | Medium |
| F-02 | regime dependence | 1 | Partially Supported | Minor | Medium |
| F-03 | other nitrides | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shiino et al. 2010, doi:10.1088/0953-2048/23/4/045004 | abstract | confirmed |
| C-002 | Rhazi et al. 2021, doi:10.1088/1361-6668/abe35e | abstract | confirmed |
| C-003 | Horne et al., arXiv:2408.17256v2 (doi:10.1088/1361-6668/ad921a) | full_text | confirmed |
| C-004 | Wei et al. 2021, doi:10.1080/21663831.2021.1919934 | abstract | confirmed |
| C-005 | Schmidt et al., arXiv:1609.09694 (doi:10.1109/TASC.2016.2637358) | full_text | confirmed |
| C-006 | Yang et al. 2023, doi:10.3390/ma16237468 | full_text | confirmed |
| C-007 | Kobayashi et al. 2020, doi:10.35848/1882-0786/ab916e | full_text | confirmed |
| C-008 | Filatova et al. 2019, doi:10.1021/acs.jpcc.9b05800 | abstract | confirmed |
| C-009 | Ababneh et al. 2020, doi:10.1016/j.tsf.2019.137701 | abstract | confirmed |
| C-010 | Ivry et al. 2014, arXiv:1407.5945 | full_text | confirmed |
| C-011 | Angelkort et al. 2001, doi:10.1016/S1386-1425(01)00490-5 | metadata | unverified |
| C-012 | Birkholz 2005, doi:10.1002/3527607595 | metadata | unverified |
| C-013 | Perez et al. 2023, doi:10.1021/acsnano.3c05485 | abstract | confirmed |
| C-014 | Dimitrova et al. 1999, doi:10.1016/S0921-5107(99)00221-4 | metadata | unverified |
| C-015 | Horne, M.S. thesis 2025 | none | unverified |
| C-016 | Published record, doi:10.1109/tasc.2026.3765464 | metadata | unverified |
| C-017 | Jain et al. 2013, doi:10.1063/1.4812323 | metadata | unverified |
| C-018 | Patidar et al. 2023, doi:10.1016/j.surfcoat.2023.129719 | metadata | unverified |
| C-019 | Smits 1958, doi:10.1002/j.1538-7305.1958.tb03883.x | metadata | unverified |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed; the IEEE version was not read.
- Reference [3] was read as its arXiv v2, not the journal version.
- References [4] and [16] were not read in full; [14] was not reached; some publisher hosts were blocked.
- No raw data were available. Values read from figures carry reading uncertainty (about 0.001 in n).
