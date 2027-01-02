# Review of "Giant Domain-Wall Hall Magnetoresistance in Magnetic Topological Semimetal"

| | |
|---|---|
| Paper | arXiv:2604.11452v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a field-odd longitudinal resistance in Co3Sn2S2 nanoflakes that appears only while the magnetization is nonuniform, and attributes it to the anomalous Hall field being redistributed around domain boundaries. That core observation and mechanism stand. The model side is weaker than presented. The announced formula is not written down. The part of the Fig. 4 agreement that it appears to verify is a circuit identity, and the part that is specific to the model, equal and opposite signals on the two edges, departs by up to about 10 Ω in the paper's own intermediate state. The size comparison uses raw ohms, and the effect and a similar comparison for Co3Sn2S2 were reported in 2024 in work the paper does not cite.

**In plain language.** In a magnet split into regions of opposite magnetization, the sideways (Hall) voltage can leak into the lengthwise resistance measurement. This paper shows that effect clearly in thin flakes of one magnetic material. Its simple rule for predicting the two edges holds closely only in the simpler domain states, and the effect is not as new as the text suggests.

## 2. What the paper establishes

- A resistance change of about ±50 Ω, odd in field, appears at a few oersted between about 155 K and TC (B-01), and it is not a static electrode misalignment (B-02).
- It is confined to fields where the Hall signal is unsaturated and reverses with field and magnetization (C-01, C-02, D-06, B-04).
- Its dominant part reverses sign between the two edges and follows the difference of the two Hall signals, as expected for an anomalous-Hall field redistribution (D-03, D-04, E-02, E-08).
- Measuring both Hall pairs and both edges (Fig. 4) is a well-chosen data set; it is what allows the test in I-1.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The verification rests on a circuit identity, and equal-and-opposite edges do not hold in general (D-02, D-05, D-07, E-07)

For any potential distribution, U_CD − U_AB = U_CA − U_DB. So R*(CD) − R*(AB) = Ryx(CA) − Ryx(DB) for every material and domain pattern. The values digitized from Fig. 4 obey this to about 0.5 Ω, which checks the consistency of the measurement, not the model. The model adds R*(CD) = −R*(AB). In Fig. 4(c,d):

| B (Oe) | R*AB (Ω) | R*CD (Ω) | edge sum / 2 (Ω) | edge difference / 2 (Ω) |
|---|---|---|---|---|
| +165 | −36.4 | +41.2 | +2.4 | 38.8 |
| +215 | −11.1 | +30.0 | +9.5 | 20.6 |
| +235 | −8.6 | +25.2 | +8.3 | 16.9 |
| −200 | +18.2 | −26.9 | −4.4 | −22.6 |

Reading uncertainty is about ±1.5 Ω. AB and CD were recorded simultaneously. A first-order calculation for a sheet with position-dependent Hall angle shows why: a domain pattern near a probe that is not mirror-symmetric across the width gives the same-sign voltage on both edges. The multi-step switching of junction DB is where this is expected, though no domain image exists to confirm it. The general formula for random, arbitrary-angle or compositional domains (D-07) is referred to a "Fig. S3" that is not available. What would resolve it: plot the edge sum over the loop, state the symmetry assumptions, and compare with a potential-flow solution for imaged domains.

#### I-2: The "concise formula" is not written (D-01)

No equation relating R* to the Hall resistances appears in the text, figures or captions. The calculated curves of Fig. 4 correspond to R*(CD) = −R*(AB) = [Ryx(CA) − Ryx(DB)]/2, which is this review's reconstruction. The equation, sign convention and conditions should be stated.

#### I-3: The tenfold comparison is not size-independent and does not isolate topology (E-01, E-03)

Table 1 compares resistances in ohms, which scale as ρ/t, without thickness or temperature. The 50.80 Ω entry names no figure or device; the 17.4 nm device saturates at 40.5 Ω. The 0.09 Ω entry agrees with [C-001]; 0.77 Ω was not found in the preprint of its source, whose plotted values reach about 0.16 Ω [C-002]; 1.20 and 1.95 Ω could not be checked, because only the abstracts of their sources were read. Fe3GeTe2, listed among conventional magnets, is itself a candidate nodal-line semimetal with a large Berry-curvature Hall response [C-008]. A large effect remains plausible after normalization (for Co/Pt, a rough estimate gives 70 against 0.17 µΩ cm, and Fujiwara et al. find a large normalized value in a Co3Sn2S2 film [C-003]), but the stated causal step from topology to a tenfold gain is not shown. What would resolve it: ρasym/ρxx or Hall angle for every entry.

#### I-4: Prior work already covers multi-domain states and this material (E-05)

The text contrasts itself with earlier single-wall or saturated-state studies. The cited work of Cheng et al. shows the effect with several bubble domains [C-001], and Su et al. study it in multidomain textures [C-002]. Fujiwara et al. (Commun. Mater. 5, 239, 2024), not cited, report the same mechanism in Co3Sn2S2 Hall bars with varied wall number, equate its size to the Hall resistance, and state that the normalized value exceeds other materials by more than an order of magnitude [C-003]. What is distinct here is spontaneous, uncontrolled domains near TC in a 17.4 nm CVT-grown nanoflake; measuring two Hall pairs and both edges was already done by Cheng et al. and Fujiwara et al. The paper should say so and compare.

## 4. Minor and cosmetic points

- A-02: the offset formula in the Fig. 4 caption should use the half sum, not the half difference, of the two zero-field values. As printed it would remove the Hall signal.
- B-03: "dose not overlap during cooling and warming" has no warming data.
- B-05: the anisotropy explanation for the behaviour below 155 K is not tested.
- C-03: Bn is not monotonic in Fig. 2(b); it is lowest (−58 Oe) near 158 K.
- D-08: the sources cited for reuse of nucleation sites support it only partly, as far as they were read; [20] shows it directly for Co/Pt.
- E-04: several resistance values appear during a sweep; stability and repeatability are not tested.
- E-06 (cosmetic): [21] is a study of n-type InSb, not Co/Pt [C-004].
- Fig. 1(a) and Fig. 2 have no y-axis values; reference [23] is volume 36, printed as 10; "dose not" (p. 2) and "concise and domain model" (p. 4).

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

[25] supports its use [C-005]. [20], [24], [1], [18] and [19] support their use in part. [21] does not support the Co/Pt description. [16], [17], [22] and [23] could not be judged on the specific point from abstracts. [9] and [15], checked from abstracts, support the distinction drawn in E-08. No retraction or expression of concern was found; [8] has a published author correction of an affiliation only [C-011], on which no claim depends.

## 7. Methods

The measurement design (both field polarities, saturated reference, two Hall pairs and two edges) is sound. Gaps: devices are not identified figure by figure; no current, calibration or uncertainties; no domain imaging; no size-independent comparison; no data statement; a missing supplement.

## 8. What would settle the open questions

Smallest set for the Major findings:

1. Write the formula and its assumptions (I-2).
2. Plot R*(AB) + R*(CD) for the Fig. 4 data (I-1).
3. Tabulate ρasym/ρxx with thickness and temperature for all Table 1 entries (I-3).
4. State what is new relative to [20], [24] and Fujiwara et al. (I-4).

Further: domain imaging during transport, with a potential-flow calculation; warming data; device table; remanent-state and cycling tests.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ~50 Ω field-odd dip near TC | established |
| C-01: only in multi-domain states | established |
| D-01: concise formula revealed | established in part |
| D-02: formula verified | established in part |
| D-03: pseudo-resistance from AHE redistribution | established |
| D-05: R*(CD) = −R*(AB) | established in part |
| E-01: order of magnitude larger than conventional | established in part |
| E-02: correlated with Berry phase | established |
| E-03: topology raised it tenfold | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth and thickness | 1 | Supported |  | Medium |
| A-02 | Hall offset-correction formula | 1 | Contradicted | Minor | High |
| A-03 | Curie temperature | 1 | Supported |  | High |
| B-01 | resistance dip near TC at low field | 1 | Supported |  | High |
| B-02 | not an electrode-mismatch signal | 1 | Supported |  | High |
| B-03 | cooling and warming differ | 1 | Unsupported | Minor | High |
| B-04 | domain state inferred from Ryx | 1 | Supported |  | Medium |
| B-05 | why the signal vanishes below 155 K | 2 | Partially Supported | Minor | Medium |
| C-01 | signal only in multi-domain states | 1 | Supported |  | High |
| C-02 | antisymmetry of ΔRxx | 1 | Supported |  | High |
| C-03 | trend of Bn and Bd | 1 | Partially Supported | Minor | High |
| D-01 | the "concise formula" | 2 | Partially Supported | Major | High |
| D-02 | experimental verification of the formula | 2 | Partially Supported | Major | High |
| D-03 | pseudo-resistance from AHE field redistribution | 2 | Supported |  | Medium |
| D-04 | rule 1 | 1 | Supported |  | High |
| D-05 | rule 2, R*(CD) = −R*(AB) | 2 | Partially Supported | Major | High |
| D-06 | rule 3 | 1 | Supported |  | High |
| D-07 | generality of the formulas | 2 | Cannot Evaluate | Major | Medium |
| D-08 | nucleation at the same defects | 1 | Partially Supported | Minor | Medium |
| E-01 | order of magnitude larger than conventional magnets | 2 | Partially Supported | Major | Medium |
| E-02 | correlation with Berry phase | 2 | Supported |  | Medium |
| E-03 | topology raised the effect tenfold | 2 | Partially Supported | Major | Medium |
| E-04 | multi-resistance-state application | 2 | Partially Supported | Minor | Medium |
| E-05 | what is new relative to earlier studies | 2 | Contradicted | Major | Medium |
| E-06 | prior Co/Pt studies | 1 | Partially Supported | Cosmetic | High |
| E-07 | an effective formula for multi-wall cases | 2 | Partially Supported | Major | High |
| E-08 | distinct from two earlier effects in Co3Sn2S2 | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. M. Cheng et al., doi:10.1103/physrevlett.94.017203 | full_text | confirmed |
| C-002 | Y. Su et al., doi:10.1103/physrevapplied.17.014013 | full_text | confirmed |
| C-003 | K. Fujiwara et al., doi:10.1038/s43246-024-00688-w | full_text | confirmed |
| C-004 | R. T. Bate et al., doi:10.1063/1.1736110 | abstract | confirmed |
| C-005 | M. W. Jia et al., doi:10.1063/1.5007691 | abstract | confirmed |
| C-006 | W. Niu et al., doi:10.1103/physrevb.104.125429 | abstract | confirmed |
| C-007 | G. Hu et al., doi:10.1002/adma.202403154 | abstract | confirmed |
| C-008 | K. Kim et al., doi:10.1038/s41563-018-0132-3 | abstract | confirmed |
| C-009 | E. Liu et al., doi:10.1038/s41567-018-0234-5 | abstract | confirmed |
| C-010 | S. Howlader et al., doi:10.1088/1361-648x/abc4d1 | full_text | confirmed |
| C-011 | Q. Wang et al., Author Correction, doi:10.1038/s41467-018-06643-x | abstract | confirmed |
| C-012 | J. Zhao et al., doi:10.1103/physrevb.107.l060408 | abstract | confirmed |
| C-013 | B. Jiang et al., doi:10.1103/physrevlett.126.236601 | abstract | confirmed |
| C-014 | H. Zhang et al., doi:10.1016/j.jallcom.2024.174570 | abstract | confirmed |
| C-015 | M. Kuila et al., doi:10.1016/j.jmmm.2018.10.083 | abstract | confirmed |
| C-016 | I. V. Soldatov et al., doi:10.1063/1.5003719 | abstract | confirmed |

## Appendix C: Limits of this review

- "Fig. S3" was not available (no ancillary files on arXiv).
- Full text not read for [1] (abstract only relied on), [9], [15], [16], [17], [19], [21], [22], [23], [25] and the Fe3GeTe2 study; [20], [24] and [18] were read as preprints.
- The 1.20 and 1.95 Ω table values could not be checked from abstracts, and 0.77 Ω was not found in the preprint.
- Fig. 4 values were digitized from the image embedded in the PDF (about ±1.5 Ω); raw data are not available.
- The parity argument in I-1 is this review's first-order derivation; no numerical simulation was run.
- The search for uncited prior work was limited and may have missed studies.
