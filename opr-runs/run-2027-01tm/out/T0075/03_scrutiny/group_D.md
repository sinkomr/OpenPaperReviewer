# Phase 3: Group D, Acquisition landscape and importances

### D-01: Plateau of Success

**Claim (verbatim).** "the landscape reveals a ”Plateau of Success”–a well-defined, robust thermodynamic window centered around a filament power of approx 3.6 W and a Fe:Sn atomic flux ratio of approx. 0.8" (Sec. III B, p. 6)

**Internal evidence.** Fig. 3(c) colours expected improvement, which is high where the model expects gain or is uncertain. The colour bar reaches about 0.38, which is small beside a model error of 10 if it is in score points. No growth in Fig. 3(b) lies between 3.50 and 4.10 W, so the upper part of the box, including its 3.6 W centre, is untested. The best film of the campaign (84.8, 3.50 W, flux near 0.78) does lie inside the box; one film does not show a plateau, and films at its lower edge (3.40–3.46 W) score between 48 and 79, with flux not paired to score in the paper. The model has no cross-validated skill (C-05).

**Literature.** Not needed.

**Alternatives.** High EI in an unsampled gap reflects uncertainty; the sharp rectangular edges are those of tree splits.

**Standard practice.** Measured quality with replicates (P-8, P-12). Checklist: P-2, P-6, P-12.

**Strongest reading.** The best film was grown inside the box, and the acquisition function favours trying a region near 3.6 W and flux 0.8. Neither establishes a robust window.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3(c); paper: Fig. 3(b)
- **Would settle it:** Grow repeated films inside and around the box and plot measured scores with their scatter.
- **Summary:** The map shows expected improvement, not measured quality; no growth lies at its 3.6 W centre, though the best film is inside the box.

### D-02: Quality robust in window

**Claim (verbatim).** "within this specific optimal window, the crystalline quality of Fe3 Sn thin films is robust to minor fluctuations in deposition parameters" (Sec. III B, p. 6)

**Internal evidence.** Fig. 3(b): at 3.40 W scores 48.0, 66.8, 75.8, 79.3; at 3.46 W 62.6 and 73.5. Fig. 3(c) puts the 3.40 W growths at flux ratios of about 0.69, 0.74, 0.78 and 1.11, and the 3.46 W growths at about 0.69 and 0.77. The box spans about 0.73–0.95, so some of these lie outside it, and the paper does not say which score belongs to which. The low scores may therefore be outside the window: the data neither show nor refute robustness. No growth inside the box is repeated.

**Literature.** Not needed.

**Alternatives.** Flux differences or uncontrolled substrate quality could explain the spread at fixed power.

**Standard practice.** Replicates (P-8). Checklist: P-8.

**Strongest reading.** No robustness is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3(b); paper: Fig. 3(c)
- **Would settle it:** Report scores of repeated growths at fixed conditions inside the window.
- **Summary:** No repeat growths; scores at 3.40–3.46 W run from 48 to 79 but cannot be assigned to flux inside or outside the box.

### D-03: Human guidance to the plateau

**Claim (verbatim).** "human involvement, based on the analysis of crystallographic and stoichiometric film data, successfully guided the growth conditions toward the Plateau of Success using 17 growth iterations only." (Sec. III B, p. 6)

**Internal evidence.** The circles' powers match the 21 points of Fig. 3(b) with the four above 4.7 W (4.93 and 5.41 W) left out. The scores of Runs 18–21 in Fig. 4(a) (47.9, 75.7, 73.4, 62.5) occur in Fig. 3(b) only at 3.40 and 3.46 W, which are among the circles.

**Literature.** Not needed.

**Alternatives.** Fig. 3(b) powers could be wrong for some points.

**Standard practice.** Growth order shown (P-7). Checklist: P-7.

**Strongest reading.** Many growths cluster near 3.4–3.5 W.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3(b); paper: Fig. 3(c)
- **Would settle it:** Number the growths on the map.
- **Summary:** The 17 circles appear to be the 21 growths minus four above the axis range, so they include loop runs.

### D-04: Loop will go to the plateau

**Claim (verbatim).** "our active learning loop will autonomously guide subsequent experiments onto this plateau" (Sec. III B, p. 6)

**Internal evidence.** Matching scores places Runs 18–21 at 3.40, 3.40, 3.46 and 3.46 W, which is at the box's lower edge in power (3.40 W); their flux ratios are not identified, so whether they fall inside it cannot be told. Their scores, 47.9, 75.7, 73.4, 62.5, do not exceed the historical 84.8. The paper does not list what EI proposed for each run.

**Literature.** Not needed.

**Alternatives.** The proposals may have changed after each retraining; not reported.

**Standard practice.** Proposal-versus-result table (P-12). Checklist: P-12.

**Strongest reading.** Four further growths were made at powers at the lower edge of the box, possibly inside it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3(b); paper: Fig. 4(a)
- **Would settle it:** List the proposed and executed conditions and scores of Runs 18–21.
- **Summary:** Runs 18–21 appear at 3.40–3.46 W, not at the starred 3.6 W, and do not beat the earlier best.

### D-05: Temperature and substrate dominate

**Claim (verbatim).** "Substrate filament power (Importance ≈ 0.41) and the initial substrate RHEED quality (0.37) dominate over the Fe/Sn flux ratio, which exerts a comparatively minor influence (0.22)." (Sec. III C, p. 6)

**Internal evidence.** The three values sum to 1.00, as impurity importances do whether or not any input is informative. The model does no better than the mean (C-05). No spread over seeds or resamples.

**Literature.** Impurity-based importances can be biased between predictors of different scale or number of distinct values [C-013]; [39] proposes a permutation test for such bias [C-009].

**Alternatives.** A continuous predictor with many distinct values collects more splits; power and substrate quality are nearly unique per run.

**Standard practice.** Permutation test (P-11). Checklist: P-2, P-11.

**Strongest reading.** The fitted forest split more on power and substrate quality than on flux.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3(d); paper: Fig. 4(a); C-013
- **Would settle it:** Permutation importance on held-out data with intervals, from a model that beats the mean.
- **Summary:** Importances from a model with no cross-validated skill, without uncertainty, do not rank physical causes.

### D-06: Low and high temperature failure modes

**Claim (verbatim).** "temperatures that are too high cause volatile Sn desorption and parasitic phase formation as well as alloying with the Pt buffer layer [33]." (Sec. III C, p. 6)

**Internal evidence.** No XRD or EDS of a high-power growth is shown. The highest stated temperature is about 215 °C.

**Literature.** The preprint of [33] main text studies Fe3Sn2 growth from room temperature to 200 °C and picks 100 °C by roughness and XRD [C-008]; Sn desorption and Pt alloying were not found there (supplement not read).

**Alternatives.** Roughening or changes in kinetics.

**Standard practice.** Phase identification (P-13). Checklist: P-6.

**Strongest reading.** Growth temperature may matter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; C-008
- **Would settle it:** Show diffraction or composition evidence of these phases from hot growths.
- **Summary:** The paper shows no hot-growth phases, and the cited main text read does not report them.

### D-07: Substrate cannot be compensated

**Claim (verbatim).** "no amount of post-deposition parameter tuning can compensate for a poor starting surface." (Sec. III C, p. 6)

**Internal evidence.** Rests on the 0.37 importance. No controlled substrate series is shown.

**Literature.** Not needed.

**Alternatives.** Substrate quality may track time or chamber state (drift).

**Standard practice.** Controlled comparison (P-4). Checklist: P-4.

**Strongest reading.** Initial surface quality may be worth controlling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Grow on deliberately poor and good buffers across a grid of power and flux.
- **Summary:** An importance score cannot show that no tuning compensates.

### D-08: Robust to flux fluctuations

**Claim (verbatim).** "the crystalline and stoichiometric properties of the Fe3 Sn film are robust against minor stoichiometric fluctuations in the atomic beam fluxes" (Sec. III C, p. 6)

**Internal evidence.** No EDS ratio against flux ratio is plotted. Only one sample composition (3.06 at flux 1.27) is given.

**Literature.** Not needed.

**Alternatives.** Noise hiding a real flux dependence.

**Standard practice.** Direct series (P-8). Checklist: P-3, P-8.

**Strongest reading.** None beyond the fitted importance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** A flux-ratio series at fixed power with EDS ratio and XRD of each film.
- **Summary:** Low importance in an unskilled model is not evidence of robustness; no composition data are shown.

### D-09: Importance measure

**Claim (verbatim).** "Figure 3(d) quantifies the relative influence of the three input parameters on the holistic film quality using Gini impurity reduction [39]." (Sec. III C, p. 6)

**Internal evidence.** The target is continuous, so a regression forest would use variance reduction (expert knowledge).

**Literature.** The abstract of [39] introduces a permutation-based correction of importance bias [C-009].

**Alternatives.** A classification forest on binned scores may have been used; not stated.

**Standard practice.** Correct description (P-11). Checklist: P-11.

**Strongest reading.** Impurity-based importances were computed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); C-009
- **Would settle it:** State the split criterion used by the regression forest.
- **Summary:** [39] proposes a permutation correction for biased importances; Gini impurity is a classification criterion.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 8 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
