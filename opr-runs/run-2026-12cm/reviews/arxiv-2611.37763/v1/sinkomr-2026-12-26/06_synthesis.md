# Review of "Thermodynamic inference from excursions into hidden states: theory and quantum-dot experiment"

| | |
|---|---|
| Paper | arXiv:2611.37763, v1 |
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

The paper studies excursions from one visible state of a Markov network and, from the net count q and duration of each, gets a detailed-balance test, a cycle-affinity bound and an entropy-production bound, then applies them to a double-quantum-dot charge trace. The core theorems for a single visible state hold, and the reported numbers at positive bias recompute. Three things need narrowing. The observable applied to the data was built from the full four-state trajectory, so the experiment does not show inference by an observer who sees only the right dot. The statement that the bounds survive finite sampling is not proven and is false for the affinity bound in general. And the framework is a case of an earlier snippet framework; the text calls itself complementary but does not say which results follow from it.

**In plain language.** The authors propose ways to tell that a hidden process is being driven, by watching one part of it. The mathematics mostly works. In the experiment, though, the quantity counted needs knowledge of the part that was supposed to be hidden. Some assurances about measurement imperfections go further than what was shown.

## 2. What the paper establishes

- The detailed-balance symmetry (B-01), affinity bound under either stated condition (B-02) and entropy bound (B-03, B-05) for continuous-time Markov dynamics.
- On the processed +0.855 V trace: a strong frequency asymmetry (D-01), a duration asymmetry (D-02), early detection (D-03), and values 1.53 and 1.41 s⁻¹ (D-04, D-05) close to a generator fitted to the same trace (D-06).
- For one visible edge, the excursion estimator equals the frequency part of the transition-based estimator (A-02); I checked the algebra.
- Methods done well: samples taken during jumps are modelled; exact conservative limits are used where one count is 1; first-crossing p-values are flagged; ten emulations with known rates are reported, including how far below the true values the estimates fall (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The demonstrated observable needs the hidden left dot (C-06, D-08)

Q̂ counts 1→3 and 3→1, that is, crossings of the right barrier while the left dot is empty. An observer of the right dot sees it gain or lose a charge but not whether the left dot was involved. The paper says Q̂ is evaluated "from the reconstructed trajectory" calls resolving the right barrier a model assumption, and says the observer is emulated (p. 4; SM App. 6 B), yet the SM says the excursion quantities need only A-membership, and the conclusions drop the caveat, saying detection uses a single monitored dot without reconstructing the hidden dynamics. What stands: no rate model is needed once right-barrier crossings are labelled. Resolution: state in the conclusions and SM App. 6 that the barrier labels come from full-state reconstruction, or measure that channel.

#### I-2: Validity on sampled, noisy data is claimed more broadly than shown (C-02, C-03, C-04)

The paper argues that each sampled visit to state 3 is a renewal point and that "the bounds hold for the processed trajectory". Renewal holds for exact state samples; the labels here come from averaged, noisy, filtered samples, and no correlation test is given (finite bandwidth alters Markov character, C-006). The entropy bound then lacks its last step. The affinity bound by Amax(q) is not preserved even by ideal sampling: for off-diagonal rates (columns = initial state, s⁻¹) (·, 5.91, 0.59, 16.77), (11.84, ·, 2.41, 30.13), (0.66, 1.18, ·, 29.35), (4.85, 0.08, 0.01, ·), inside the ranges the SM calls data-like, the true Amax(+1) is 0.131, the continuous-time ln P(+1)/P(−1) is −0.63, and sampling at 17.2 ms gives +0.292 (here the true net current runs against q = +1; with q oriented along the true current I found no violation in 20000 such networks). Such cases are rare (8 to 13 per 20000 random data-like networks), were found only at log-ratios below 0.5, and these examples stay below the largest affinity over all cycles. So the measured 1.53 may well be a lower bound, but no argument in the paper guarantees it. Resolution: a serial-correlation test on the traces, and a stated regime (rates × Δt) for the affinity bound.

#### I-3: Robustness to processing is cited to a study that is not there (C-05)

The text says the near-saturation and asymmetries do not depend on processing choices, citing the SM. The SM varies none on the measured traces. Resolution: show n±, ratio and σ̂ for several filter lengths, level-4 thresholds and assignment rules.

#### I-4: The framework is not placed against the snippet framework (A-01)

An excursion from one visible state is a snippet between Markovian events. Ref. [19] (C-001) already proves an entropy-production bound for snippets with any extra observation, and Ref. [38] (C-002) bounds snippet log-ratios and hidden affinities. The paper calls its paradigm "complementary" and cites both (also [38] for affinity bounds and single-excursion entropy production), but does not say which of its results follow from them. What remains distinct: the reduction to (q, t), the duration test as used here, and the Condition 2 affinity proof. Resolution: say what follows from [19] and [38].

#### I-5: The negative-bias channel rests on unexamined level-4 samples (E-01)

The 33:1 pattern is statistically clear in the labelled trace. The events are one or two samples in a tail with no histogram peak, the only visits exempt from the short-visit filter, and they mostly form 2→4→3, extra high samples on a 2→3 step. That a transient produces them is speculation; the absence of a similar excess on the larger 1→3 step and the level seen at 0.705 V argue against it. Raw amplitudes, durations and a threshold scan would decide.

## 4. Minor and cosmetic points

- B-04: saturation needs an observable resolving the crossing and a single-path B; the introduction omits this, SM App. 4 states it.
- B-06: Eq. (S23) is wrong for |A|>1 (2.242 against 1.862 in a three-state example); a ln(π_start/π_end) term is missing and P(E)'s normalization compensates. Eq. (13) stands.
- C-01: the cotunneling regime is asserted; apparent two-step jumps may be missed intermediates.
- D-07: the fitted Amax is not independent of the excursion counts.
- E-04: data and code not opened in this review.
- Bias "0.855 V" is presumably a source setting, not the voltage on the device (methods topic 5).
- D-02: Fig. 2(b) peaks at about 0.083, text D ≃ 0.09.
- D-05: the formula for the conservative σ̂ limit should be written out.
- Integration time 5 ms against full-interval averaging in the emulation.

## 6. References

Deep-dived sources support the statements they are cited for. The problem is positioning, not misquotation: [19] and [38] (I-4). Not cited and relevant: Naaman and Aumentado on finite-bandwidth detection (C-006).

## 7. Methods

Level assignment is described and emulated, but the miss rate and discarded-sample handling are not given. The observable uses full-state information. Tests are careful about small counts but assume independence. Benchmarks share the data, and no null (zero-bias) record is shown. Operating voltages and run selection are under-specified. Data availability was not checked.

## 8. What would settle the open questions

No Critical finding. In order of weight:

1. Serial correlation of (q, t) and block-bootstrap intervals on the measured traces.
2. Processing-variation table, including the level-4 threshold at negative bias.
3. Raw amplitude and dwell distributions of the level-4 events.
4. A proof or stated regime for the affinity bound on sampled data.
5. An observer model (or channel) that yields Q̂ without the left dot.
6. A zero-bias null trace; stability diagram and divider ratio.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: new inference paradigm | established in part |
| B-01: detailed-balance symmetry | established |
| B-02: affinity lower bound | established |
| B-03: entropy lower bound | established |
| D-03: detection within 1 % | established |
| D-06: bounds close to fitted values | established |
| D-08: single visible state, no reconstruction | established in part |
| E-01: rare directed channel at negative bias | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A new inference paradigm | 2 | Partially Supported | Major | Medium |
| A-02 | Recovery of part of the visible-transition bound | 2 | Supported | none | High |
| A-03 | Faster accumulation of samples | 1 | Supported | none | Medium |
| B-01 | Detailed-balance symmetry | 2 | Supported | none | High |
| B-02 | Affinity lower bound | 2 | Supported | none | High |
| B-03 | Entropy-production lower bound | 2 | Supported | none | High |
| B-04 | Saturation on unicyclic networks | 1 | Partially Supported | Minor | High |
| B-05 | Entropy bound for several visible states | 2 | Supported | none | High |
| B-06 | Decomposition used in the |A| > 1 proof | 1 | Contradicted | Minor | High |
| C-01 | Cotunneling regime | 2 | Unsupported | Minor | Medium |
| C-02 | Renewal and independence after processing | 2 | Unsupported | Major | Medium |
| C-03 | Entropy bound for the processed trajectory | 2 | Partially Supported | Major | Medium |
| C-04 | Affinity bound under sampling | 2 | Contradicted | Major | High |
| C-05 | Insensitivity to processing choices | 2 | Unsupported | Major | High |
| C-06 | What the excursion side requires | 1 | Contradicted | Major | High |
| D-01 | Frequency asymmetry | 1 | Supported | none | High |
| D-02 | Duration asymmetry | 2 | Supported | none | Medium |
| D-03 | Detection within 1% of the record | 1 | Supported | none | Medium |
| D-04 | Affinity value from excursions | 1 | Supported | none | High |
| D-05 | Entropy-production value from excursions | 1 | Supported | none | High |
| D-06 | Closeness to the fitted generator | 1 | Supported | none | High |
| D-07 | Independence of the benchmark | 1 | Partially Supported | Minor | High |
| D-08 | Detection without reconstructing hidden dynamics | 2 | Partially Supported | Major | High |
| E-01 | Directed channel at negative bias | 2 | Partially Supported | Major | Low |
| E-02 | The fourth state is a charge state | 1 | Supported | none | Medium |
| E-03 | Emulation benchmark | 1 | Supported | none | High |
| E-04 | Availability of data and code | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. van der Meer, doi:10.1103/PhysRevLett.130.257101 | full_text | confirmed |
| C-002 | J. Degünther, doi:10.1103/PhysRevResearch.6.023175 | full_text | confirmed |
| C-003 | J. van der Meer, doi:10.1103/PhysRevX.12.031025 | full_text | confirmed |
| C-004 | P. E. Harunari, doi:10.1103/PhysRevX.12.041026 | full_text | confirmed |
| C-005 | J. Pitman, arXiv:1603.09017 | full_text | confirmed |
| C-006 | O. Naaman, doi:10.1103/PhysRevLett.96.100201 | full_text | confirmed |
| C-007 | G. Fiusa, doi:10.1103/1blp-2b27 | full_text | confirmed |
| C-008 | G. Fiusa, doi:10.1103/jydr-1853 | full_text | confirmed |
| C-009 | G. Fiusa, arXiv:2605.20166 | full_text | corrected |
| C-010 | D. Jirovec et al., doi:10.1038/s41563-021-01022-2 | full_text | confirmed |

## Appendix C: Limits of this review

- The authors' data and code (Ref. [66]) were not opened: attaching the repository was refused by the tool's permission check, and no other route was tried. No result was reproduced from raw traces.
- Cited works were read as arXiv versions, in the relevant passages; published versions were not opened.
- Most background references were not looked up or opened.
- Numerical checks use the printed generators (rounded) and our own simulations; the counterexample assumes noiseless instantaneous sampling.
- The statement on typical charging energies is from background knowledge.
