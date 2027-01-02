# Review of "Exposing impostor Majorana zero modes through atomic-scale shot-noise"

| | |
|---|---|
| Paper | arXiv:2604.26002, v1 |
| Notices on the paper | none found on arXiv or Crossref. A journal version with a different title exists (Phys. Rev. B 114, 314507, doi:10.1103/hz1m-d9pf); its text was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports conductance and MHz shot-noise spectroscopy on sub-gap states at defects in Fe(Se,Te), and argues that a departure of the effective Fano factor F* from 1 exposes a zero-bias peak as trivial. The conductance data show clearly that a sharp zero-bias peak can belong to a state that splits or moves with tip distance. At the second defect, the sign of F* − 1 reverses when the conductance asymmetry reverses, which is good evidence that the noise sees particle–hole asymmetry. The claim of a "decisive diagnostic" is not established. The test is one-sided: work the paper cites shows that trivial states can also give F* = 1. At the first defect the two-sided signature is small compared with an unexplained misfit of the model at zero bias and with the effect a small current offset would have. Evidence for further defects is in a Supplement that was not available.

**In plain language.** Some signals that look like an exotic particle in a superconductor have ordinary causes. The authors measure the "crackle" of the electric current to tell them apart, and in at least one case the crackle changes in the way an ordinary state predicts. But a quiet result would not prove the exotic particle, and one of the two main examples rests on a small effect whose error budget is not shown.

## 2. What the paper establishes

- A zero-bias peak that looks robust at one location can split or shift nearby or with tip distance (B-01, B-02, B-03). For defect #A this already shows a trivial state from conductance alone.
- At defect #B, changing the junction resistance moves a well-isolated state through zero energy with exchange of spectral weight (D-01, D-02).
- At defect #B the noise deviation changes sign between the two sides of the crossing (D-03). The circuit and analysis are the same and only the junction resistance changes, so a fixed instrumental bias is an unlikely cause. This is the strongest result in the paper.
- Outside the gap F* is 1 within a few percent (C-01), and the current at ±0.5 mV flows through the zero-bias peak (C-02). From the peak height, the estimated linewidth (about 1 µeV, a reviewer's estimate) is far below the bias, so an isolated Majorana mode would be expected to give F* ≈ 1 there.
- The descriptions of the earlier noise study match that study (A-04, A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The test is one-sided and conditional, not decisive (A-01, A-02, F-01, F-03)

The introduction says perfect Andreev reflection "uniquely" gives F* = 1. The cited work does not show this. Thupakula et al. (PRL 128, 247001; read as arXiv:2111.04749) find that for a lifetime broadening of 10 µeV the noise from a Yu-Shiba-Rusinov (YSR) state is already nearly Poissonian, F* = 1 [C-002]. Ohnmacht et al. find that resonant Andreev reflection through a YSR state can bring F* down to 1 [C-003]. Perrin et al., cited for the framework, propose mapping F spatially and call unity a necessary condition [C-001]. The Introduction itself raises that thermal mixing might give F* = 1 for trivial states, but the criterion and the Conclusions are not restricted to match. So F* = 1 decides nothing. F* ≠ 1 can speak against an isolated Majorana mode, provided the bias is far above the linewidth and the systematic error on F* is smaller than the deviation. A statement of these conditions, and an error budget, would turn the claim into one the data can carry.

#### I-2: The signature at defect #A is marginal on one side (C-03, E-02, E-03)

![Fig. 2b around zero bias](figures/fig2b_zero_bias.png)

*Noise power at position #1 (circles) and the F* = 1 curve (line). At 0 mV, where no current flows and F* cannot matter, the points fall below the curve. From Fig. 2b of Maiti et al., arXiv:2604.26002v1; cropped and enlarged.*

Reading the inset (10⁻⁶ V², ±2): the data lie about 8 above the curve near +0.7 mV, 2 to 3 below near −0.7 mV, and 6 to 14 below within 0.1 mV of zero. The difference at zero cannot come from F*, and the text does not discuss it. The F* asymmetry also depends on the current that enters the model: the measured noise is nearly symmetric in bias while the F* = 1 curve is not. By the reviewer's linear estimate, a current offset of order 20 pA would make F* the same on both sides, about 1.1 (still not 1, but without the opposite signs). This assumes the excess noise scales with the current and that the current zero is not fixed independently; the paper states neither. It is an estimate, not a finding that an offset exists. Point by point, F* near −0.5 mV is about 0.95 with error bars about ±0.1. The positive-side excess is visible, and defect #A is shown to be trivial by its conductance. "Unambiguously" holds better for defect #B than for #A. The F* = 1 curve does fail on the positive side (C-03, rated Minor for the unexplained residual). Showing the model, the 0 mV residual and the current uncertainty would settle this.

#### I-3: Generality and exclusion of artefacts rest on material not available (E-01, E-06)

The text states at least five defects, several cleaves, cooldowns, tips and two readout instruments, all with F* ≠ 1. Only two defects are shown. The Supplemental Material could not be obtained (no arXiv ancillary files; the publisher page refused the request; the URL in ref. [50] is a placeholder). Replication on one circuit design and analysis chain would also not exclude a systematic shared by all runs, although the reversal at defect #B argues against a fixed one. The five-defect statement itself (E-05) cannot be evaluated here and is rated Minor, since the results shown for #A and #B do not depend on it. The number of zero-bias defects examined and how those reported were chosen should be stated.

## 4. Minor and cosmetic points

- At ±0.5 mV, Fig. 2c shows about +30% and −5%, not the "∼40%" and "∼10%" of the text (C-04).
- "A YSR state exactly at zero should have F* = 1" does not follow from symmetry, which gives only F*(+V) = F*(−V). Perrin et al. find F > 1 for asymmetric zero-energy states [C-001]. A reviewer's calculation for one level without relaxation gives F* = 2 − T0, with T0 = 4ΓeΓh/(Γe+Γh)²: 1.04 for Γe/Γh = 1.5 and 1.25 for 3 (E-09).
- The cited single-tip framework is a spatial tomography test and a necessary condition (A-03).
- At position #2 the reduction on the negative side is within single-point error bars (C-06).
- The noise against current at fixed voltage is only in the Supplement (C-05).
- At the crossing of defect #B, the identification as a YSR pair rests on the dispersion with junction resistance more than on F* (D-04).
- The Andreev-versus-relaxation mechanism is argued, not fitted (E-04).
- Quasiparticle poisoning is named as ruled out, but no argument is given for it (E-07).
- Cosmetic: Fig. 3f is labelled 3.43 MΩ, outside the 1.2–3.28 MΩ range of Fig. 3c; "wright" for "weight" in the Fig. 3 caption.
- Error bars in Figs. 2 and 3 are not defined.

## 6. References

Chatzopoulos et al. and Uldemolins et al. support the tip-field tuning of sub-gap states. Ge et al. support the two statements made about them. Massee et al. support the instrument description. Perrin, Thupakula and Ohnmacht support parts of what they are cited for but not uniqueness of F* = 1. Ronen et al. support the Poissonian statement only loosely. All were read as arXiv versions. Other references were not read.

## 7. Methods

Sound: the conductance series against junction resistance, calibration on a separate gapped region, and the reversal control at defect #B. Gaps: the noise model and F* definition are not in the main text; current zero and its uncertainty are not stated; there is no sub-gap case with F* = 1 expected and measured; data are available only on request.

## 8. What would settle the open questions

The first two would resolve most of I-1 and I-2.

1. An F* error budget (circuit parameters, dynamical resistance, current offset), with the 0 mV point reproduced.
2. A statement of the linewidth, lifetime and bias conditions under which F* = 1 is expected, with the lifetime of these states fitted.
3. The test on a zero-bias peak that conductance cannot classify, or on a particle–hole-symmetric sub-gap resonance as a null.
4. F*(±V) for every zero-bias defect measured, including any with F* = 1.
5. Noise against current at fixed bias on both polarities, shown with the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: conductance alone can mislead | established |
| D-03: noise asymmetry follows conductance asymmetry at defect #B | established |
| E-01: noise consistently reveals particle–hole character across defects | established in part |
| E-03: noise unambiguously exposes the trivial nature | established in part |
| F-01: a single noise measurement reveals the trivial nature | established in part |
| F-03: shot noise is a decisive diagnostic | established in part (as a one-sided complementary test) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | F* = 1 as a unique Majorana signature | 2 | Contradicted | Major | High |
| A-02 | Trivial states give F* ≠ 1 | 2 | Partially Supported | Major | High |
| A-03 | Single-tip framework predicts a decisive diagnostic | 1 | Partially Supported | Minor | High |
| A-04 | Previous study saw F* = 1 | 1 | Supported | none | High |
| A-05 | Previous study saw no distinction for YSR | 1 | Supported | none | High |
| B-01 | Zero-bias resonance at high resistance | 1 | Supported | none | High |
| B-02 | Splitting above the impurity | 2 | Supported | none | High |
| B-03 | Conductance alone could mislead | 1 | Supported | none | High |
| C-01 | Calibration: F* = 1 outside the gap | 1 | Supported | none | Medium |
| C-02 | Bias of ±0.5 mV probes the zero-bias peak | 1 | Supported | none | High |
| C-03 | F* = 1 curve fails inside the gap | 2 | Partially Supported | Minor | Medium |
| C-04 | Sizes of enhancement and reduction | 2 | Partially Supported | Minor | High |
| C-05 | Current-dependent measurements | 2 | Cannot Evaluate | Minor | High |
| C-06 | Position #2 behaves the same way | 2 | Partially Supported | Minor | Medium |
| D-01 | Tuning through zero energy | 1 | Supported | none | Medium |
| D-02 | State is isolated | 1 | Supported | none | High |
| D-03 | Noise asymmetry flips with the conductance asymmetry | 2 | Supported | none | Medium |
| D-04 | Zero-bias peak at the crossing is a YSR pair | 2 | Partially Supported | Minor | Medium |
| E-01 | Noise consistently reveals particle–hole character | 2 | Partially Supported | Major | Medium |
| E-02 | Noise confirms a YSR pair at position #1 | 2 | Partially Supported | Major | Medium |
| E-03 | Trivial nature unambiguously exposed by noise | 2 | Partially Supported | Major | Medium |
| E-04 | Mechanism of enhancement and reduction | 2 | Partially Supported | Minor | Medium |
| E-05 | Five defects all show F* ≠ 1 | 2 | Cannot Evaluate | Minor | High |
| E-06 | Tip, contamination and instrumental artefacts ruled out | 2 | Partially Supported | Major | Medium |
| E-07 | Thermal noise and poisoning ruled out | 2 | Partially Supported | Minor | Medium |
| E-08 | Poissonian background dilutes toward 1 | 1 | Supported | none | High |
| E-09 | Symmetry requires F* = 1 at exactly zero energy | 2 | Contradicted | Minor | High |
| F-01 | A single noise measurement reveals the trivial nature | 2 | Partially Supported | Major | Medium |
| F-02 | Goes beyond previous work | 1 | Supported | none | Low |
| F-03 | A decisive diagnostic for ruling out false Majoranas | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Perrin et al., PRB 104, L121406 (arXiv:2011.06893v3) | full_text | confirmed |
| C-002 | Thupakula et al., PRL 128, 247001 (arXiv:2111.04749v1) | full_text | confirmed |
| C-003 | Ohnmacht et al., PRR 5, 033176 (arXiv:2305.04758v3) | full_text | confirmed |
| C-004 | Ge et al., Nat. Commun. 14, 3341 (arXiv:2205.10346v2) | full_text | confirmed |
| C-005 | Massee et al., RSI 89, 093708 (arXiv:1806.00372v1) | full_text | confirmed |
| C-006 | Chatzopoulos et al., Nat. Commun. 12, 298 (arXiv:2006.12840v1) | full_text | confirmed |
| C-007 | Uldemolins et al., Nat. Commun. 15, 8526 (arXiv:2310.06030v1) | full_text | confirmed |
| C-008 | Ronen et al., PNAS 113, 1743 (arXiv:1505.03147v3) | full_text | confirmed |
| C-009 | Journal version, Phys. Rev. B 114, 314507 (abstract only) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not obtained: arXiv has no ancillary files, the publisher's pages answered with a browser check (HTTP 403), and the HAL host was not reachable from this session.
- The journal version was not read. This review is of v1. The journal abstract, as indexed by OpenAlex, describes the method as a "complementary diagnostic"; other changes are unknown.
- All sources were read as arXiv versions, several only in the parts bearing on the claims.
- Values from plots were read by eye from enlarged renderings; noise data and fit code were not available.
- The current-offset, linewidth and zero-energy F* estimates are the reviewer's own calculations and have not been checked by an expert.
- The checklist's general benchmark sources were not opened in this run.
- The search for uncited prior work was brief.
