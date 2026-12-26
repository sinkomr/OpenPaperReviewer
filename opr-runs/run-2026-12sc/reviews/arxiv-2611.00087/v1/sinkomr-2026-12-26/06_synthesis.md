# Review of "Characterization of a hybrid superconducting RF cavity for use in axion searches"

| | |
|---|---|
| Paper | arXiv:2611.00087v1 |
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

The paper reports one cooldown and one field ramp to 6 T of an aluminium cavity holding a Nb3Sn-coated niobium rod, following five modes. The observations hold: three superconducting steps in Q, an improvement of the TM010 Q by factors of 1.86 and 2.87 on cooling, loss of the aluminium's superconductivity in field, and a 1.56 gain retained at 6 T. The rod surface resistances derived from them (79% of copper at zero field, 2.33 times copper at 6 T) do not hold as quoted. The single most important reason is that the aluminium resistance assumed in the subtraction is contradicted by the paper's own aluminium transition. Redoing the subtraction with the measured step gives about 3 times copper in the state the 79% came from, about 0.35 times copper once the niobium substrate is also superconducting, and about 4.7 times copper at 6 T.

**In plain language.** The authors tested a coated part inside a microwave cavity to see whether it loses less energy than copper. The raw measurements show it losing less energy as it cools. The conversion of those measurements into "how good is the coating" uses a number for the aluminium walls that their own data show is too large. With that fixed, the coating does worse in a strong magnetic field than the paper says.

## 2. What the paper establishes

- Three clear transitions in cavity Q, near the critical temperatures of Nb3Sn, Nb and Al (D-01), seen in several modes over a run that reaches about 30 mK and 6 T (F-01).
- TM010 Q rises from 6,590 to 12,260 and 18,900 (D-03), and to 163,000 with the aluminium superconducting (D-12).
- The aluminium loses superconductivity at the first field step (E-01); Q then declines slowly to 6 T (E-02, E-03).
- At 6 T the TM010 Q is 10,260, 1.56 times the warm all-normal value (E-07). That reference has a normal niobium-compound rod, so it is not a comparison with copper.
- A large loss change at the niobium transition implies that RF fields reach the substrate (D-10, F-03).
- That Nb3Sn may still improve on copper holds as a hedged possibility, with the cited in-field Nb3Sn work (F-02). This rod does not show it at 6 T.
- Recording all four S-parameters, stating the fit-window error procedure (B-05), tabulating geometric factors and Q values, and stating thermometry limits make most of the checks below possible.

## 3. Main problems

No finding is Critical: each affected headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The quoted rod resistances rest on an aluminium value the data contradict (C-03, D-07, D-08, E-09)

**What the paper does.** It takes the 6061 wall resistance as 16.8 mΩ at 5.2 GHz and solves 1/Q = R_Al/G_cav + R_rod/G_rod + R_Cu/G_tab for the rod.

**What is wrong.**
- The printed 16.8 mΩ is 10.3 mΩ scaled as ν^2/3 (calculation). Eq. 10 gives that law only with the anomalous skin depth of Eq. 13. The 6061 value is about four times the anomalous value of pure aluminium, so classical ν^1/2 scaling should apply, giving 14.85 mΩ. The 10.3 mΩ itself agrees with Fig. 3b of the published ref. 61.
- The loss removed at the aluminium transition is 1/18,900 − 1/163,000 = 4.68e-5 (measured, Table V). This fixes R_Al/G_cav without any simulation, and is about 11 mΩ with the tabulated cavity geometric factor (16.8 mΩ would need a factor 1.5 times higher).
- After the niobium step Q = 18,900 exceeds the 13,600 computed for a lossless rod. The paper attributes this to unmodelled niobium regions, but added niobium can only lower Q (D-08).
- 2.68 mΩ is a small difference of large terms with no error bar; the 18% error on the cavity geometric factor alone exceeds the rod term.

**Result of redoing it from the paper's own numbers** (calculation; assumes copper tabs as modelled and that the loss removed at the aluminium transition is also present unchanged in the other states):

| TM010 state | Paper | State difference |
|---|---|---|
| Nb3Sn superconducting, Nb normal | 2.68 mΩ (0.79 × Cu) | 10.6 ± 1.9 mΩ (3.1 × Cu) |
| Nb3Sn and Nb superconducting | not given | about 1.2 mΩ (0.35 × Cu) |
| 6 T | 7.88 mΩ (2.33 × Cu) | about 15.8 mΩ (4.7 × Cu) |

The ± is the rod geometric factor only. The second row is a small difference, good to roughly a factor of three; the rod is at most about 2 mΩ there.

**What survives.** At zero field with niobium superconducting the rod is less lossy than copper; at 6 T it is more lossy than copper.

**Would resolve it.** The state-difference analysis with an error budget, or the rod measured in a host of known loss against a copper rod.

#### I-2: The loss model does not reproduce the mode dependence (D-05)

The paper says the small gains of TE110 and TM012 agree with the geometric factors. Table II predicts nearly equal gains at the Nb3Sn step for all five modes (2.8 to 3.2). The measured gains are 1.86, 2.17, 2.17, 0.94 and 1.09. In the normal state TE110 is predicted at 5,600 and measured at 1,930. The aluminium resistance implied by the aluminium step runs from 11 to 57 mΩ across modes. Some mode-dependent loss is missing from the model (seam, ends, antennas or mode identification are candidates; none is tested). The TM010 state differences in I-1 subtract whatever vanishes at the aluminium transition, so they do not depend on identifying it, but they do assume it is the same in each state.

**Would resolve it.** A simulation including those features, compared with the normal-state Q of all five modes.

## 4. Minor and cosmetic points

- The geometric-factor errors (18 to 27% for TM010) do not follow from the stated method: a ±0.1% rescaling should barely move them, and ref. 27 found at most 5% with the same tolerance. Release the swept values and a mesh-convergence test (C-09).
- ν^-14/3 omits the noise-temperature rise named with it; ν^-20/3 if Tsys ∝ ν (A-01).
- Copper Q falls because surface resistance rises; the anomalous skin depth itself decreases (A-02).
- Eqs. 5-6 need |S11|+|S22|, not |S11+S22| (B-03). Undercoupling was verified for most fits, not all (B-04).
- Normal Nb is 57 mΩ, not 81 (C-04); the "24 times copper" becomes 17 (F-04).
- Normal Nb3Sn scales to 56 mΩ, not 46.7 (C-05).
- A tenfold coating resistance lowers the estimated Q by 13%, not 55% (C-11). The all-copper entry of Table III recomputes to 36,900, not 39,000 (C-13).
- The 6.5 GHz depinning frequency is in ref. 65, not ref. 66 (C-07). 673 MHz is for RRR 110 niobium, and Bc2 appears as both 0.3 and 0.4 T (C-08).
- Eq. 15 lacks the 1/T prefactor (C-06, cosmetic).
- The three-mode matrices are ill-conditioned rather than singular (C-14).
- A 19.2 K onset exceeds the Nb3Sn maximum of about 18.3 K (D-02).
- "TE111" should read TE110 in the higher-mode discussion (D-04).
- The proximity-effect cause of the 10 K dip is untested (D-06). Residual flux is about five orders too small to explain the niobium step (D-11).
- Several Q ratio errors are understated (D-13).
- Only two of four observed critical fields exceed the simulated ones (E-04). The 0.2 mT-wide Nb3Sn Hc1 range cannot be resolved with sweeps every 10 minutes (E-05).
- The comparison with a simulated all-aluminium cavity inherits the model error (E-08).
- Integration into ADMX cannot be assessed here (F-05).
- Base temperature appears as 70 mK, 25 mK and, for one spectrum, 8.5 mK (B-02).

## 5. Concerns raised at intake

None; standard review.

## 6. References

Ref. 65 (Alimenti) reports the 15 GHz value used, and its classical relation does not give the paper's rescaled number. Ref. 66 (Keckert) does not contain the depinning frequency. Ref. 67 supports 673 MHz for one niobium purity. Ref. 30/73 (Posen) and ref. 27 (Braine) support their use. Ref. 61, the source of the two aluminium resistances, tabulates 12.2 µΩ in its published version; 10.3 mΩ is not in its main text but agrees with its Fig. 3b. Ref. 64 was not opened. A 2006 review by Godeke confirms the Nb3Sn critical-temperature ceiling.

## 7. Methods

Sound: the Q steps are large, appear in several modes and in loaded Q, and the fit and error procedures are stated. Gaps: the participation model is not tested against a known state; surface resistances lack error budgets; there is no copper control, rod thermometer or down-ramp; VNA sweeps are sparse through transitions; data are on request only.

## 8. What would settle the open questions

Items 1 and 3 are the smallest set that resolves the Major findings, and both use existing data.

1. Redo the rod resistances by state differences, with propagated errors, for TM010 and the other four modes.
2. Release the swept geometric factors with a convergence test, and correct the frequency scalings.
3. Test the model against the normal-state Q of all five modes with seam, ends and antennas included.
4. Measure a copper rod in the same cavity at zero field and 6 T.
5. Add rod thermometry, denser sweeps and a down-ramp.
6. Inspect the rod surface and end caps by microscopy.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: three transitions | established |
| D-03: gains of 1.86 and 2.87 | established |
| D-07: rod 79% of copper | established in part |
| E-01: aluminium transition in field | established |
| E-02: gradual Nb3Sn degradation | established |
| E-07: 1.56 gain at full field | established |
| E-09: rod 2.33 times copper at 6 T | established in part |
| F-01: scope of the characterization | established |
| F-02: Nb3Sn may still beat copper | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Scan-rate frequency scaling | 1 | Partially Supported | Minor | High |
| A-02 | Cause of falling copper Q | 1 | Contradicted | Minor | High |
| A-03 | SRF versus copper Q | 1 | Supported | none | Medium |
| A-04 | Type I materials in haloscopes | 1 | Supported | none | Medium |
| A-05 | In-field degradation and high-Hc2 materials | 1 | Supported | none | High |
| A-06 | Design expectation for the rod | 1 | Supported | none | High |
| B-01 | Indium-filled seam | 1 | Supported | none | Medium |
| B-02 | Base temperatures | 1 | Supported | none | Medium |
| B-03 | Coupling formulae | 1 | Partially Supported | Minor | High |
| B-04 | Ports undercoupled throughout | 1 | Partially Supported | Minor | High |
| B-05 | Uncertainty from fit windows | 1 | Supported | none | High |
| C-01 | Geometric limit of hybrid Q | 1 | Supported | none | High |
| C-02 | Copper and aluminium anomalous resistance | 1 | Supported | none | High |
| C-03 | Extrapolated 6061 resistance | 2 | Contradicted | Major | Medium |
| C-04 | Niobium normal-state resistance | 1 | Contradicted | Minor | High |
| C-05 | Nb3Sn normal-state resistance | 1 | Contradicted | Minor | High |
| C-06 | BCS resistance expression | 1 | Partially Supported | Cosmetic | Medium |
| C-07 | Nb3Sn depinning frequency | 1 | Partially Supported | Minor | High |
| C-08 | Niobium Bc2 and depinning frequency | 1 | Partially Supported | Minor | High |
| C-09 | Geometric-factor uncertainties | 2 | Unsupported | Minor | Medium |
| C-10 | Tab-dominated superconducting Q | 1 | Supported | none | High |
| C-11 | Tolerance to coating resistance | 1 | Contradicted | Minor | High |
| C-12 | Doubled copper resistance | 1 | Supported | none | High |
| C-13 | Rod-only state predicted below all-copper | 1 | Supported | none | High |
| C-14 | No multi-mode decomposition | 1 | Partially Supported | Minor | High |
| D-01 | Three transitions | 2 | Supported | none | Medium |
| D-02 | Early onset of the Nb3Sn step | 1 | Contradicted | Minor | High |
| D-03 | Improvement factors through the niobium transitions | 2 | Supported | none | High |
| D-04 | Which modes gained least | 1 | Contradicted | Minor | High |
| D-05 | Mode dependence explained by geometry | 2 | Contradicted | Major | High |
| D-06 | Cause of the Q dip near 10 K | 2 | Unsupported | Minor | Medium |
| D-07 | Rod resistance and comparison with copper | 2 | Partially Supported | Major | High |
| D-08 | Q above the model ceiling | 2 | Contradicted | Major | High |
| D-09 | Shortfall in the fully superconducting state | 1 | Supported | none | High |
| D-10 | Effect of niobium transition: defects or flux penetration | 2 | Supported | none | Medium |
| D-11 | Residual-flux explanation | 2 | Unsupported | Minor | Medium |
| D-12 | Q after the aluminium transition | 1 | Supported | none | High |
| D-13 | Uncertainty of improvement ratios | 1 | Partially Supported | Minor | High |
| E-01 | Aluminium transition in field | 1 | Supported | none | High |
| E-02 | Gradual degradation from the Nb3Sn mixed state | 2 | Supported | none | Medium |
| E-03 | Plateau above 1.2 T | 1 | Supported | none | High |
| E-04 | Observed fields versus simulation | 1 | Contradicted | Minor | High |
| E-05 | Observed Nb3Sn critical field | 2 | Unsupported | Minor | Medium |
| E-06 | Antenna jump near 4 T | 1 | Supported | none | Medium |
| E-07 | Gain retained at full field | 2 | Supported | none | High |
| E-08 | Gain over all-aluminium prediction | 1 | Partially Supported | Minor | High |
| E-09 | Rod resistance at 6 T | 2 | Partially Supported | Major | High |
| F-01 | Scope of the characterization | 1 | Supported | none | Medium |
| F-02 | Nb3Sn may still beat copper | 2 | Supported | none | Medium |
| F-03 | Imperfections spoil the gain | 1 | Supported | none | Medium |
| F-04 | Exposed niobium versus copper | 1 | Partially Supported | Minor | High |
| F-05 | Integration into ADMX | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Esmenda et al., New J. Phys. 27, 105005; arXiv:2503.22637 | full_text | confirmed |
| C-002 | Alimenti et al., arXiv:2008.11656 | full_text | confirmed |
| C-003 | Keckert et al., arXiv:1810.13301 | full_text | confirmed (does not report the depinning frequency) |
| C-004 | Godeke, arXiv:cond-mat/0606303 | full_text | confirmed |
| C-005 | Posen et al., arXiv:2201.10733 | full_text | confirmed |
| C-006 | Braine et al., arXiv:2208.11799 | full_text | confirmed |
| C-007 | Aull and Knobloch, arXiv:1507.04105 | full_text | confirmed |
| C-008 | Probst et al., arXiv:1410.3365 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary file of ref. 61 was not opened. Refs. 25, 35, 64, 68, 69, 71 and the textbooks were not opened.
- Preprint versions were read for refs. 27, 30, 65 and 66.
- No raw sweeps, temperature or field logs, or COMSOL model were available. Values from figures are read by eye from 300 dpi renders.
- The state-difference resistances are the reviewer's calculation from Tables II and V; they have not been checked against the data by a person.
- The scan-rate prefactor in Eq. 1 was not checked.
