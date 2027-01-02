# Review of "Magnetic History and Field Sweep Rate Effects on Transformation Hysteresis in Ni41Co9Mn31.5Ga18.5"

| | |
|---|---|
| Paper | arXiv:2611.22442v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in Ni41Co9Mn31.5Ga18.5 powder, one field cycle strongly lowers the field at which martensite reverts to austenite, also on microsecond single-turn-coil pulses. That holds. The size of the effect is less secure than written: at 13 K the second-pulse transformation field is given as 26.1 T in the text and Fig. 3, while the marker and largest derivative peak in Fig. 2(b) are at about 28 T. With 28 T the width reduction at 13 K is 44% rather than 52%, outside the quoted 50–60%. The suggestion that the cycled martensite is more sweep-rate sensitive rests on comparing two instruments, two temperatures and possibly two specimen forms, so it is one possible reading rather than a demonstrated difference.

**In plain language.** These alloys change crystal structure in a strong magnetic field, and they normally do not change back at the same field. After one cycle the gap between the two fields shrinks, and the paper shows this happens even when the field rises in millionths of a second. One plotted value disagrees with the quoted number, and the explanation about speed sensitivity needs a like-for-like experiment.

## 2. What the paper establishes

- A large history effect on microsecond pulses: the increasing-field transformation drops by at least 10 T between first and second shots (B-15), and the narrowing comes mainly from that field (B-10).
- The negative half of the first pulse already shows a transformation about 12 T lower than the first rise, supporting formation of the metastable state within microseconds (C-03). Sample heating does not plausibly explain this.
- The re-used millisecond data are quoted consistently with their source (B-08, B-09), and the first-pass widths are about 23–25 T from 13 to 156 K (B-13).
- The paper presents its mechanisms as possibilities and says these data cannot separate them (D-07, E-08).

Done well: a two-shot comparison within one instrument at each temperature, and powdering to limit eddy currents.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 13 K second-shot transformation field disagrees with its own figure, and the 50–60% figure depends on it (B-06, B-07, B-14)

The text (p. 4) and Fig. 3 give 26.1 T. In Fig. 2(b) the second-application triangle is at 28.2 ± 0.3 T, at the largest red peak; 26 T lies on the flank of that peak, just above a dip at about 25 T that separates it from another at about 22–23 T. The other markers agree with the text to 0.3 T. 26.1 T is also the negative-field value from the first pulse. With the marker value, W2 = 28.2 − 14.3 = 13.9 T and the reduction is 1 − 13.9/24.7 = 44%. A midpoint of the two red peaks could give about 26 T, but that is not the method the paper states. No uncertainty is quoted; taking the half-widths of the Fig. 3 bars (peak widths) as errors gives roughly ±15–20 percentage points on each reduction (error propagation, independent fields). The claim that survives: cycling lowers the width substantially, roughly by half. Related points that follow from this value are B-12 and C-02. Resolve it by releasing the derivative traces and the peak rule and correcting the figure or the number.

![Fig. 2(b) crop: the second-application marker sits near 28 T](figures/fig2b_crop.png)

*Look at the upper inverted triangle above the red dashed peak, between the 20 and 40 T ticks. From Fig. 2(b) of Kihara et al., arXiv:2611.22442v1; cropped and enlarged.*

#### I-2: The greater sweep-rate sensitivity of the metastable martensite is not isolated (D-05)

STC minus ND is −0.5 T for the first application and +5.7 T (+7.8 T with the marker) for the second, against half-widths of about ±2.5 T (STC) and ±1.3 T (ND) per field. So the contrast is visible, at about 6 ± 4 T. But instrument, initial temperature (13 against 4.2 K), specimen mounting and field history all change with the rate. The STC specimen is re-annealed powder in epoxy; the paper does not describe the ND specimen, and its source says the sample was held on a quartz block with grease [C-001]. The conclusions offer a different athermal term as an alternative, which would remove the need for a different rate sensitivity. Temperature alone cannot explain the sign within Eq. (1), but the rate explanation needs r0 below about 2×10^9 T/s (D-04, calculation). What survives: the second-shot fields differ between the two set-ups more than the first-shot fields do.

## 4. Minor and cosmetic points

- D↑ at 13 K is about 10 T with the marker value, not 13 T (B-12).
- The "equal in magnitude" statement for −26.1 T is not borne out by the plotted markers (C-02).
- Epoxy cannot buffer the sample temperature on a microsecond scale; my estimate is that hysteresis loss takes a "13 K" sample to roughly 40–60 K during the first pulse (B-01, methods Topic 2; assumptions listed there).
- A → M* fields differ by 3 T between STC and ND, so "nearly identical" holds only for M → A (D-03).
- The required r0 range for the rate argument is not stated (D-04).
- Relaxation of M* toward M is untested (E-03).
- Refs. [31–33] address paths from austenite in stoichiometric Ni2MnGa, not the M* to A barrier (E-04).
- Refs. [18], [20] and [29] could not be checked (A-04, E-05, E-06).
- Fig. 2(a): the positive-field arrows of the second loop point the wrong way; the two branches do not coincide at high field and no background treatment is described.
- No reference or description for the single-turn-coil magnetometry; no uncertainties, specimen count or data statement.

## 6. References

Ref. [19] (read as preprint) supports its use. Refs. [23] (abstract) and [30] (preprint) support theirs. Ref. [22] was read as abstract only; its exponents are confirmed secondhand through [19]. Refs. [31–33] support in part. Refs. [20] and [29] could not be judged. 32 of 33 references match their DOI records; [28] has no identifier and was not checked. No retraction or correction was reported.

## 7. Methods

Sound: the within-instrument two-shot design and the use of fine powder. Gaps: peak extraction and uncertainty; self-heating; the cross-instrument comparison; pickup processing and background; specimen count and thermal resets; data availability (details in 05_methods.md).

## 8. What would settle the open questions

1. The STC dM/dH traces and peak rule at all temperatures, with uncertainties and repeat shots (resolves I-1).
2. The same powder–epoxy specimen measured in both magnets at one initial temperature with matched field history (resolves I-2).
3. Several sweep rates on one specimen to fit r0 and Q0K.
4. A self-heating estimate or thermometry, and the delay between shots.
5. Time-resolved X-ray diffraction for the M* structure, as the paper proposes.

There are no Critical findings; items 1 and 2 are the smallest set that resolves the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-14: cycling reduces the width by about 50–60% | established in part |
| B-15: suppression persists on a microsecond timescale | established |
| D-05: M* more sweep-rate sensitive than M | established in part |
| D-07: possible explanations (barrier or athermal term) | established |
| B-10: reduction dominated by the increasing-field transformation | established |
| C-03: negative branch supports M* formation within microseconds | established |

For D-07, "established" means only that these are admissible possibilities.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2M ground state (cited) | 1 | Supported |  | High |
| A-02 | Cycling reduces hysteresis, attributed to M* | 1 | Supported |  | High |
| A-03 | Rate dependences fit framework | 1 | Supported |  | Medium |
| A-04 | Ni-Mn-In microstructure [18] | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Eu2In [14] | 1 | Supported |  | Medium |
| B-01 | Epoxy suppresses heating | 1 | Partially Supported | Minor | Medium |
| B-02 | STC pulse shape | 1 | Supported |  | High |
| B-03 | Sweep rates | 1 | Supported |  | High |
| B-04 | Jumps seen in both | 1 | Supported |  | High |
| B-05 | STC 1st fields | 1 | Supported |  | Medium |
| B-06 | STC 2nd H-up = 26.1 T | 2 | Contradicted | Major | High |
| B-07 | 13 K width falls 52% | 2 | Partially Supported | Major | High |
| B-08 | ND fields | 1 | Supported |  | High |
| B-09 | ND widths, 82% | 1 | Supported |  | High |
| B-10 | Reduction is mainly H-up | 1 | Supported |  | High |
| B-11 | T dependence of fields | 1 | Supported |  | Medium |
| B-12 | D-up about 13 T | 2 | Partially Supported | Minor | High |
| B-13 | 1st widths 22–25 T | 1 | Supported |  | High |
| B-14 | Width reduced 50–60% | 2 | Partially Supported | Major | Medium |
| B-15 | Suppression persists at µs | 2 | Supported |  | High |
| B-16 | STC residual width larger than ND | 1 | Supported |  | High |
| C-01 | Consistent with M* picture | 1 | Supported |  | Medium |
| C-02 | Negative field equals 2nd H-up | 2 | Contradicted | Minor | High |
| C-03 | Negative branch supports µs M* | 2 | Supported |  | Medium |
| D-01 | Slow sweeps reduce H_TA | 1 | Supported |  | High |
| D-02 | p, q values | 1 | Supported |  | Medium |
| D-03 | No delay evident | 2 | Partially Supported | Minor | Medium |
| D-04 | Higher STC field not due to temperature | 2 | Partially Supported | Minor | Medium |
| D-05 | M* more rate sensitive | 2 | Partially Supported | Major | Medium |
| D-06 | Lower barrier could explain both | 1 | Supported |  | Medium |
| D-07 | Possible explanations | 2 | Supported |  | Medium |
| E-01 | Weak T dependence of W | 1 | Supported |  | Medium |
| E-02 | ND W(T) from [19] | 1 | Supported |  | High |
| E-03 | Competition weakens T dependence | 2 | Unsupported | Minor | Medium |
| E-04 | Modulated paths lower barrier | 1 | Partially Supported | Minor | Medium |
| E-05 | 14M reduces hysteresis [20] | 1 | Cannot Evaluate | Minor | Low |
| E-06 | H_µ composition dependence [29] | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Delay in Ni-Mn-In [30] | 1 | Supported |  | High |
| E-08 | Data cannot separate causes | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kihara, Xu, Miyake, Kinoshita, Tokunaga, Adachi, Kanomata, High-field magnetization and magnetic phase diagram of metamagnetic shape memory alloys Ni50-xCoxMn31.5Ga18.5 (x = 9 and 9.7), Scripta Materialia 181, 25-29 (2020) | full_text | confirmed |
| C-002 | Kihara et al., Observation of inverse magnetocaloric effect in magnetic-field-induced austenite phase of Heusler alloys Ni50-xCoxMn31.5Ga18.5 (x = 9 and 9.7), Physical Review Materials 5, 034416 (2021) | full_text | confirmed |
| C-003 | Xu et al., Magnetic field hysteresis under various sweeping rates for Ni-Co-Mn-In metamagnetic shape memory alloys, Applied Physics Letters 103, 122406 (2013) | abstract | confirmed |
| C-004 | Pfeuffer et al., Influence of the martensitic transformation kinetics on the magnetocaloric effect in Ni-Mn-In, Physical Review Materials 4, 111401(R) (2020) | full_text | confirmed |
| C-005 | Umetsu et al., Magnetoresistance and transformation hysteresis in the Ni50Mn34.4In15.6 metamagnetic shape memory alloy, Materials Transactions 54, 291-296 (2013) | abstract | confirmed |
| C-006 | Guillou et al., Non-hysteretic first-order phase transition with large latent heat and giant low-field magnetocaloric effect, Nature Communications 9, 2925 (2018) | abstract | confirmed |
| C-007 | Zeleny, Straka, Sozinov, Heczko, Transformation paths from cubic to low-symmetry structures in Heusler Ni2MnGa compound, Scientific Reports 8, 7275 (2018) | abstract | confirmed |
| C-008 | Zeleny et al., Effect of electron localization in theoretical design of Ni-Mn-Ga based magnetic shape memory alloys, Materials & Design 209, 109917 (2021) | abstract | confirmed |
| C-009 | Gruner et al., Modulations in martensitic Heusler alloys originate from nanotwin ordering, Scientific Reports 8, 8489 (2018) | full_text | confirmed |
| C-010 | Xu et al., The thermal transformation arrest phenomenon in NiCoMnAl Heusler alloys, Metals 3, 298-311 (2013) | abstract | unverified |
| C-011 | Konoplyuk et al., Origin of temperature hysteresis of the magnetic transition in martensitic phase of Ni51.9Mn27Ga21.1 alloy, Scripta Materialia 154, 60-63 (2018) | metadata | unverified |
| C-012 | Sepehri-Amin et al., Microstructural origin of hysteresis in Ni-Mn-In based magnetocaloric compounds, Acta Materialia 147, 342-349 (2018) | metadata | unverified |
| C-013 | Takeyama, Sakakura, Matsuda, Miyata, Tokunaga, Precise magnetization measurements by parallel self-compensated induction coils in a vertical single-turn coil up to 103 T, Journal of the Physical Society of Japan 81, 014702 (2012) | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of refs. [19] and [30] and of the other preprints read were not opened; I-2 uses the preprint of [19].
- J-STAGE and MDPI were blocked by the session's network settings, and some publisher downloads failed, so refs. [22], [23], [14], [31], [32] were read as abstracts and [29] not beyond its abstract; [18] and [20] beyond their records not at all.
- Values read from figures carry about ±0.3 T (markers) and ±0.5 T (Fig. 3 points). No numerical data were available.
- Curves for 63, 97 and 156 K are not shown, so those peak positions could not be checked.
- The heating and r0 estimates are calculations with stated assumptions, not measurements.
