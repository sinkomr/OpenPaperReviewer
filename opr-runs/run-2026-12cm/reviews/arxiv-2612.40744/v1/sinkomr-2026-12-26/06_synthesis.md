# Review of "An Event-based Interpretation of the Strain Driven Kovacs Effect in Disordered Materials"

| | |
|---|---|
| Paper | arXiv:2612.40744, v1 |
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

The paper reports two-step strain relaxation on polycarbonate film and a knitted polyamide fabric, and an elastoplastic model with direction-dependent thresholds. The non-monotonic (Kovacs-type) response in both materials is clearly shown, and the model produces the same qualitative behaviour. The agreement claimed between model and experiment does not extend to the scaling: digitized from the paper's own Fig. 3, the model peak time grows about as the waiting time squared (exponent 1.96 ± 0.03), while the measured exponents are about 1.0 and 1.17. The abstract also states the directions of barrier aging and rejuvenation the wrong way round, and the step-amplitude dependence called close to linear is strongly super-linear.

**In plain language.** Stretch a plastic film or a knit, wait, relax it a little, and the force first climbs back before falling again. The experiments show this well. The computer model shows a similar bump, but its timing does not follow the same rule as the real materials. So the model's explanation is a plausible picture, not yet a demonstrated one.

## 2. What the paper establishes

- Both materials show a stress peak after an unloading step, absent for zero or loading steps (A-01), moving later with waiting time (A-02). No earlier fabric study was found (A-03, low confidence).
- α_K rises roughly logarithmically with waiting time (B-04). Ref. [21] does include a polymer (A-04).
- In the model, peak height and time increase with waiting time and step (C-03), the two mean gaps merge (D-01), reverse triggers dominate after the step (D-03, D-06), and the peak arises from the direction-dependent barrier evolution (D-08).
- Done well: zero and positive steps as built-in nulls; strain measured on the knit by imaging; repeated knit runs with a reset protocol; 500-realization model averages.

## 3. Main problems

### 3.2 Major

#### I-1: The model does not reproduce the measured waiting-time scaling (C-01, C-02, C-04)

Fig. 3, bottom right, gives Δt_P = 0.07 to 2.06 for t_W = 0.5 to 2.75, with Δt_P/t_W rising from 0.14 to 0.75. The log-log exponent is 1.96 ± 0.03, and the rescaled curves in Fig. 2 do not collapse. The text says both "approximately linearly" and "slightly faster than linear". No event-to-laboratory time mapping is shown (C-04). The simplest one implied by the α_K trends (exponential) would give an even steeper law: Δt_lab/t_W,lab = exp(cΔn) − 1, with Δn growing with n_W (this review's derivation, assuming one global mapping). The companion [62] shows mean-field peak times, under another protocol, that are not proportional to waiting time either [C-004]. What stands is qualitative agreement. To resolve: longer simulated waits, a fitted exponent, and an explicit time mapping.

#### I-2: The abstract swaps aging and rejuvenation (D-07)

The abstract has aging along the loading direction and rejuvenation opposite to it. The body, Fig. 5 and its caption show aging opposite to loading (reverse) and rejuvenation along it (forward). A one-line correction; p. 9 has a related slip ("rejuvenated low-lying reverse barriers").

#### I-3: Stated experimental similarity is stronger than the data (B-01, B-05)

The waiting-time exponents (about 1.0 and 1.17) have no uncertainties; both are roughly linear, but the knit curves do not collapse. The Discussion calls the responses similar quantitatively. At matched step relative to loading strain (0.14 to 0.31), peak time over waiting time still differs by a factor of about 2 to 3 and α_K by about 1.5, and the step dependences differ (local exponents near 2.7 and 1.5). To resolve: fits with errors, repeated polymer runs, a common dimensionless step Δλ/(λ1−1).

#### I-4: The mechanism is not isolated for the materials (C-05, E-01)

Directional barriers produce the peak in this model (D-08), but independent relaxation modes without direction also produce one, with peak time linear in waiting time [C-001, C-002]. No measurement isolates rearrangements, which the paper itself calls a hypothesis in the body but states as fact in the abstract. The knit response could include viscoelasticity of the filament. A rough logarithmic linear-response estimate for these loading strains gives Δt_P/t_W of 0.17 (polymer, Δλ = 0.005) and 0.11 (knit, 0.01) against measured values near 1.8 and 0.5; with the empirical prefactor 2.6 reported in [C-001] it gives 0.43 and 0.29, so a proper superposition test is needed. It assumes linear stress-strain and logarithmic relaxation.

## 4. Minor and cosmetic points

- Peak time is far from linear in step amplitude (B-02): 37 to 750 s for a threefold step (polymer), 2.6 to 76 s for a tenfold step (knit). No conclusion rests on the linear form; the growth with step (p. 2) stands.
- Polymer α_K is flat then falling with step amplitude, not growing (B-03).
- Fig. 4 jumps (+0.085, −0.275) do not equal the stated ±0.20 (D-02).
- Peak formation at cavity clearance is asserted, not plotted (D-04).
- The population said to grow linearly is not plotted (D-05).
- The companion shows the mean-field effect qualitatively, not a reproduction of the data (E-02).
- Listed waiting times and steps differ from those plotted, and the model step range is inconsistent (methods, Topic 3).
- Fig. 2 uses ΔF_W where Eq. (1) has ΔF_K; the model waiting time is once given in seconds; reference [3] prints an author as "C. E."; the arXiv comment says 5 figures and there are 6.

## 6. References

[21], [22], [23], [33], [35], [44], [52] support their use as far as read; [33] was read as an abstract and opening; [35] concerns events during loading. [62] supports the model statements and only qualitative similarity to experiment. The other references were not checked.

## 7. Methods

Measurements: usable and with internal nulls, but polymer replication, rates and temperature are missing. Analysis: no fits, uncertainties or superposition baseline. Consistency: run lists do not match figures. Mechanism: no material control. Simulation: clearly specified, short range of waits, no scalar control. No data or code statement.

## 8. What would settle the open questions

1. Fit the model peak time against waiting time over two or more decades, and map event time to laboratory time explicitly. (Smallest set for I-1, with no new experiments.)
2. Compare both materials with a superposition prediction built from their own single-step relaxation.
3. Run the model with direction dependence removed.
4. Relax the bare filament under the same protocol; track stitch slips during holds.
5. Vary temperature; repeat polymer runs; report exponents with errors.
6. Correct the abstract and reconcile the run lists.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: both materials show the Kovacs relaxation | established |
| B-01: same peak-time scaling | established in part |
| C-01: model reproduces the experiments | established in part |
| C-05: temperature and barrier times not essential | established in part |
| D-07: aging and rejuvenation by direction | established in part |
| D-08: direction dependence responsible | established (for the model) |
| E-01: rearrangements control relaxation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Non-monotonic relaxation in both materials | 2 | Supported | none | High |
| A-02 | Peak time grows with waiting time | 1 | Supported | none | High |
| A-03 | First demonstration in a knit | 2 | Supported | none | Low |
| A-04 | Polymer results in ref. [21] | 1 | Supported | none | High |
| B-01 | Same peak-time scaling | 2 | Partially Supported | Major | Medium |
| B-02 | Peak time linear in step amplitude | 2 | Contradicted | Minor | High |
| B-03 | alpha_K grows with waiting time and step | 2 | Partially Supported | Minor | High |
| B-04 | alpha_K logarithmic in waiting time | 2 | Supported | none | Medium |
| B-05 | Quantitatively similar responses | 2 | Partially Supported | Major | Medium |
| C-01 | Model reproduces the experiments | 2 | Partially Supported | Major | High |
| C-02 | Model peak time linear in waiting time | 2 | Contradicted | Major | High |
| C-03 | Model alpha_K increases | 1 | Supported | none | High |
| C-04 | Material and laboratory time | 2 | Unsupported | Major | Medium |
| C-05 | Temperature and barrier times not essential | 2 | Partially Supported | Major | Medium |
| D-01 | Equal gaps (isophragmic aging) | 2 | Supported | none | High |
| D-02 | Gap shifts at the step | 1 | Partially Supported | Minor | Medium |
| D-03 | Reverse events dominate after the step | 2 | Supported | none | Medium |
| D-04 | Peak at cavity clearance | 2 | Unsupported | Minor | Medium |
| D-05 | Low reverse population grows linearly | 2 | Unsupported | Minor | Medium |
| D-06 | Step destabilizes reverse sites | 2 | Supported | none | Medium |
| D-07 | Which barriers age and which rejuvenate | 2 | Partially Supported | Major | High |
| D-08 | Direction dependence causes non-monotonicity | 2 | Supported | none | Medium |
| E-01 | Localized rearrangements control relaxation | 2 | Partially Supported | Major | Medium |
| E-02 | Mean-field model reproduces experiments | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lahini et al. 2017 | full_text | confirmed |
| C-002 | Murphy et al. 2020 | full_text | confirmed |
| C-003 | Tong et al. 2023 | full_text | confirmed |
| C-004 | Mungan and Vandembroucq 2026 | full_text | confirmed |
| C-005 | Poincloux et al. 2018 | full_text | confirmed |
| C-006 | Hem et al. 2021 | full_text | confirmed |
| C-007 | Kumar et al. 2022 | full_text | confirmed |
| C-008 | Amir et al. 2012 | abstract | confirmed |

## Appendix C: Limits of this review

- Numbers from Figs. 3 and 4 are digitized from the PDF; no raw data or code are available.
- Journal versions of [22], [23], [44], [52] were not opened (arXiv copies read); [52] by searched passages; [21] from a truncated PubMed Central page covering the main body.
- The companion [62] is long and was read in part; its mean-field results use other protocols than this paper's lattice runs.
- The novelty of the fabric observation was checked by one web search.
- Most background references were not checked.
