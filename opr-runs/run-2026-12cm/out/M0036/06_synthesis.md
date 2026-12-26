# Review of "Confinement reverses chirality-induced edge transport in swimming Escherichia coli bacteria"

| | |
|---|---|
| Paper | arXiv:2612.38811v1 |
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

The paper says that clockwise circling biases which way E. coli turn on reaching a channel edge, and that narrowing the channel reverses the bias through geometric filtering. The geometry and simulations hold: they were re-derived or reproduced here. The experiment shows a fall in the rightward share from 0.58 (106 µm) to 0.44 (25 µm). The weak points are on the experimental side. No counts, replicates or uncertainties are given; at 206 µm the preference is not distinguishable from 50:50; and the leftward majority at 25 µm disappears if near-grazing arrivals (|θin| > 60°) are left out. The model's reversal survives the same cut, so the measured and modelled reversals are not yet shown to share a mechanism.

**In plain language.** Swimming bacteria that reach the corner of a tiny channel turn one way or the other. The theory for why a narrow channel flips the favoured direction works on paper. The measurements lean the same way, but the flip rests on a modest majority in one channel and on a class of arrivals that could be partly an analysis artefact. That needs checking.

## 2. What the paper establishes

- Surface-swimming cells circle clockwise (A-01), and arrival angle sets the turn direction (B-07). Arrival-angle histograms are bimodal (B-04); C = 1.6 shows no clear preference (B-02).
- For noise-free circles, P_R = 1 − 1/π, then 1 − C/π, reversing at C = π/2, and staying left-biased for C > 2 (C-01, C-02, C-03). Monte Carlo agrees.
- Noisy simulations reproduce the reversal at the stated noise level (C-04, C-05), and match the analytical angle distribution at C = 0.8 (C-06).
- Bacteria reach an edge from both surfaces (E-01), and perpendicular surfaces give opposite directions for the same handed arrival (E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured reversal and its mechanism are not secured (B-03, D-01, D-02)

The paper gives no event counts. Fig. 2 is vector graphics, and its bar heights give integers: N = 458, 1166, 1374, 706. The same counts return all eight fitted θc and Δθ values in the caption, which checks the recovery.

| L (µm) | C | P_R | 95% interval (independent events) | P_R, events with abs(θin) ≤ 60° | Simulation, all / ≤ 60° (this review) |
|---|---|---|---|---|---|
| 206 | 0.4 | 0.537 | 0.49-0.58 | 0.66 | 0.81 / 0.77 |
| 106 | 0.8 | 0.580 | 0.55-0.61 | 0.81 | 0.69 / 0.66 |
| 56 | 1.6 | 0.523 | 0.50-0.55 | 0.77 | 0.43 / 0.41 |
| 25 | 3.6 | 0.438 | 0.40-0.48 | 0.57 | 0.39 / 0.37 |

At 25 µm, 395 of 706 events have |θin| > 60°. They carry the whole leftward excess. With a 70° cut the split is even (0.50). Such events are the ones most exposed to two effects: a cell already following the wall that re-enters the 5 µm zone, and an angle measured over 0.2 s (about 5.6 µm of travel) after entry. A ~50 µm linking limit at 10 frames/s is also unvalidated (A-04). These are not shown to be the cause; the grazing arrivals may be real, and the cut is a sensitivity test. The rightward share still falls from 0.81 to 0.57 within the cut, so a width trend is present.

The model and data also differ in shape: at C = 3.6 the simulated peak is near −45° with a flat positive side, the measured peaks near −65° and +65°.

**What would resolve it.** Stricter arrival definition, θin measured before entry, per-experiment P_R, and the model reweighted by measured initial conditions.

#### I-2: Rightward preference at weak confinement is established at one width only (B-01)

At 206 µm, 246 of 458 events go right (p = 0.12, even assuming independence). At 106 µm the preference is clear. **Resolve:** replicates with intervals.

#### I-3: The claimed agreement in the positive-angle peak is not seen (D-05)

The text reports good agreement in how the positive peak evolves. Measured maxima are 0.0105, 0.0094, 0.0076 and 0.0084 per degree (the last step is within counting noise), a fall of about 20% against about half in the simulation. At 25 µm there is a clear peak near 60-80°, where the simulation (Fig. 6a) has only a flat tail. **Resolve:** reword and overlay data with simulation.

#### I-4: The explanation through initial conditions is not tested (D-03, D-04)

Fig. 5b shows non-uniform starting points. The text then argues that one accumulation raises P_L and another raises P_R, without computing the net. Edge residence is not measured, and the accumulation at the zone boundary could also come from the event rules. **Resolve:** weight the simulated P_R(d0, θ0) by the measured histogram; publish Supplementary Note 2 and residence data.

#### I-5: Control of transport and the 3D route go beyond the measurements (E-03, E-04)

What is measured is the direction of qualifying arrivals, between 0.44 and 0.58 rightward in the bacterium's frame. No flux, distance travelled or residence time per direction is given, and opposite walls carry opposite laboratory directions. The 3D data are three example trajectories; the paper words the enhancement only as a possibility. **Resolve:** per-wall flux against width; surface-resolved statistics with unequal L and H.

## 4. Minor and cosmetic points

- A-02: Rt = 45 µm is one tall histogram bin; the lognormal fit peaks near 30 µm.
- A-03: DR rests on unsupplied Fig. S1b.
- A-04, A-05: linking limit unvalidated; counts and independence unstated.
- B-05: the positive peak does not "nearly disappear" at 25 µm (0.0084 per degree against 0.0105 at 206 µm), although the positive share does fall (Contradicted).
- B-06: positive share is not monotonic at the first step (0.53, 0.55).
- B-08: θc range is about −7° to −27°, slightly wider than the quoted −5° to −25°.
- B-09: fit parameters are not "essentially independent" of width (θc −6.8 to −26.9°); the conclusion survives.
- B-10: rotational diffusion gives about 5° of the 10-22° width.
- B-11: the 6° curvature estimate matches only C = 0.4.
- C-07: simulation speed 25 µm/s against a measured 28 ± 1.
- D-06, D-07: C as governing parameter and unchanged edge interaction are not tested experimentally.
- D-08: the reading of DiLuzio et al. is untested; that work proposed a surface-material cause [C-001, abstract].
- References [11]/[23] and [22]/[38] are duplicates.

## 6. References

[22] (abstract only) supports the reported right-wall preference; its proposed cause differs. [39] (full text) supports the "similar considerations" statement and already analyses circle geometry between sidewalls in three width cases. [14] (preprint) supports clockwise circles. [26] (preprint) supports wall currents set by chirality; its left/right convention was not re-derived.

## 7. Methods

The analytical and simulation work is sound and reproducible. Gaps: unvalidated linking; event and angle definitions that reach into the wall zone; no replication or uncertainty; data and supplementary notes not available.

## 8. What would settle the open questions

No Critical findings. In order of decisiveness:

1. Re-analyse arrivals with a stricter definition and θin measured before the 5 µm zone (I-1).
2. Per-experiment P_R and bootstrap over cells for each width (I-1, I-2).
3. Model P_R reweighted by measured radii and initial conditions (I-1, I-4).
4. Narrower channels or a second width below 40 µm, to show the reversal twice.
5. Per-wall flux measurements (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: rightward preference when weakly confined | established in part |
| B-03: reversal in the narrowest channel | established in part |
| D-01: experiments behave like models | established in part |
| D-02: reversal from geometric filtering | established in part (model yes, experiment not shown) |
| D-03: more complex distribution, edge residence | established in part |
| E-03: 3D route to enhanced anisotropy | established in part |
| E-04: strategy to control transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Clockwise surface circles | 1 | Supported | none | High |
| A-02 | Typical radius 45 µm | 1 | Partially Supported | Minor | Medium |
| A-03 | Rotational diffusion coefficient | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Tracking ensures identification | 1 | Unsupported | Minor | Medium |
| A-05 | Large statistics | 1 | Partially Supported | Minor | Medium |
| B-01 | Rightward preference when weakly confined | 2 | Partially Supported | Major | Medium |
| B-02 | No clear preference at C = 1.6 | 1 | Supported | none | High |
| B-03 | Reversal in the narrowest channel | 2 | Partially Supported | Major | Medium |
| B-04 | Bimodal incoming angles | 1 | Supported | none | High |
| B-05 | Positive peak nearly disappears | 1 | Contradicted | Minor | High |
| B-06 | Positive angles become rarer | 1 | Partially Supported | Minor | High |
| B-07 | Arrival angle sets direction | 1 | Supported | none | High |
| B-08 | Range of transition midpoints | 1 | Partially Supported | Cosmetic | High |
| B-09 | Mapping independent of confinement | 2 | Contradicted | Minor | High |
| B-10 | Width from rotational diffusion | 1 | Partially Supported | Minor | High |
| B-11 | Shift from residual curvature | 1 | Partially Supported | Minor | High |
| C-01 | Weak-confinement probabilities | 2 | Supported | none | High |
| C-02 | Linear fall and critical confinement | 2 | Supported | none | High |
| C-03 | Strong confinement | 2 | Supported | none | High |
| C-04 | Simulations reproduce the transition | 2 | Supported | none | High |
| C-05 | Noise does not remove reversal | 2 | Supported | none | High |
| C-06 | Analytical angle distribution | 1 | Supported | none | Medium |
| C-07 | Simulation inputs from experiment | 1 | Partially Supported | Cosmetic | High |
| D-01 | Experiments behave like the models | 2 | Partially Supported | Major | Medium |
| D-02 | Reversal originates from geometric filtering | 2 | Partially Supported | Major | Medium |
| D-03 | More complex distribution, edge residence | 2 | Partially Supported | Major | Medium |
| D-04 | Discrepancy explained by initial conditions | 2 | Unsupported | Major | Medium |
| D-05 | Positive peak agrees with simulation | 2 | Contradicted | Major | High |
| D-06 | C is the governing parameter | 2 | Partially Supported | Minor | Medium |
| D-07 | Local edge interaction unchanged | 2 | Partially Supported | Minor | Medium |
| D-08 | Interpretation of right-hand swimming | 2 | Unsupported | Minor | Medium |
| E-01 | Two surfaces feed one edge | 1 | Supported | none | High |
| E-02 | Perpendicular surfaces compensate | 1 | Supported | none | High |
| E-03 | Route to enhanced anisotropy | 2 | Partially Supported | Major | Medium |
| E-04 | Simple strategy to control transport | 2 | Partially Supported | Major | Medium |
| F-01 | Reported right-hand preference | 1 | Supported | none | Medium |
| F-02 | Circle-swimmer model prediction | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | DiLuzio et al. 2005 | abstract | confirmed |
| C-002 | Yue et al., eLife | full_text | confirmed |
| C-003 | Lauga et al. 2006 | full_text (preprint) | confirmed |
| C-004 | Caprini and Marconi 2019 | full_text (preprint) | confirmed |
| C-005 | Jaqaman et al. 2008 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Notes 1-2 and Figs. S1-S3 were not available.
- No raw trajectories: event counts come from Fig. 2 bar heights; independence of events could not be assessed.
- DiLuzio et al. read as abstract only; Lauga and Caprini as preprints.
- References [44], [47] and others without identifiers were not opened or record-checked.
- The simulation check is this review's own re-implementation; its initial-condition and wall rules may differ in detail.
