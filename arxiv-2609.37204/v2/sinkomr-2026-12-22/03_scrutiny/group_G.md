# Phase 3: Group G, Neural-network simulation

### G-01: Synthetic trajectories

**Claim (verbatim).** "we generated synthetic depression trajectories reproducing their characteristic shapes. We used monotonic empirical fits to the measured potentiation and depression curves to construct 100-state conductance lookup tables." (§III, p. 21, Fig. 7b, Eqs. S11-S15)

Eqs. S12-S13 follow the -1.6 and +1.3 V traces. Eq. S14 at n = 1, 2, 3, 4 gives 37.8, 35.5, 28.1, 19.5 mS, while Fig. 4b at -1.5 V reads about 38, 31, 17, 11 for pulses 0-3: the table lags the data by one to two pulses. Eq. S11 with the stated 'experimental' constants rises from 9.9 to 20.0 mS, which matches no train in Fig. 4a (about 23 or 32 mS). The potentiation profile used in the simulation was deliberately broadened, which the paper states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. S11, S14, Fig. 4
- **Would settle it:** Release the lookup tables and the fitted data.
- **Summary:** Shapes are qualitatively right; some constants do not match the measured curves.

### G-02: MNIST accuracies

**Claim (verbatim).** "For MNIST classification, the abrupt, gradual and broad depression regimes yielded mean accuracies of ≈ 50%, 85%, and 88%, respectively." (Abstract; §III; Fig. 7c,d)

Fig. 7c ends at about 0.50, 0.855 and 0.885, matching the table. These are outputs of the stated simulation; they could not be re-run. The paper words them as simulation results.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c,d
- **Summary:** Simulation outputs match the plots; code not available.

### G-03: Fashion-MNIST accuracy

**Claim (verbatim).** "The broad depression regime achieved the highest mean Fashion-MNIST classification accuracy in our simulations (approximately 72 %)." (Abstract; Fig. S11)

Fig. S11 ends at about 0.72, 0.69 and 0.47.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S11
- **Summary:** Matches the figure.

### G-04: Run-to-run spread

**Claim (verbatim).** "The abrupt response also exhibits substantially larger run-to-run variability, highlighting the functional penalty associated with coarse conductance updates." (Abstract; Figs. 7c, S11)

The spread is about 5-6 points for the abrupt table against 1.5-3 for the others. It is spread between simulation realizations, not device variability.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c, Fig. S11
- **Summary:** Spread of 5-6 points against 1.5-3.

### G-05: Coarse updates explain the ranking

**Claim (verbatim).** "The strong difference between the three MNIST results can be understood primarily in terms of the effective distribution and resolution of the synaptic updates." (§III, p. 22)

Review calculation: states differing from the floor by more than 1 % of the window number about 10 for the abrupt table, against about 33 in transit for the gradual one; the broad table changes at every step. The ranking survives window matching (Fig. S10). Ref. 7 reports that accuracy depends on the number of levels and nonlinearity [C-001]. 'Primarily' is reasonable; window size also matters for the gradual case (85 to 74 %), which the paper reports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, Fig. S10; C-001
- **Summary:** Effective state counts and the matched-window control support it.

### G-06: Ranking at matched window

**Check.** Fig. S10 shows it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the figure.

### G-07: Earlier Fashion-MNIST value

**Claim (verbatim).** "The 72% achieved with broad depression is below the approximately 87% obtained in our previous Fashion-MNIST simulations using more linear synthetic potentiation and depression curves [7]." (§III, p. 21, Fig. 7d)

The arXiv version of Ref. 7 (2511.03858v1) reports MNIST (about 97 %) and no Fashion-MNIST run [C-001]. The published version could not be opened and may contain it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Check the published article and its supplement.
- **Summary:** The accessible preprint of Ref. 7 has no Fashion-MNIST result.

### G-08: Functional connection

**Claim (verbatim).** "These simulations establish a direct functional connection between the stimulus-controlled electrical response of the AgNP-containing devices and their neuromorphic operation." (§III, p. 22; §IV)

The simulation uses three fitted depression shapes, a modified common potentiation curve and no device noise, drift or variability. It shows how those shapes affect this training rule. The paper says it is not a hardware demonstration (p. 24); the word 'neuromorphic operation' should be read that way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, §III p. 21, §IV p. 24
- **Would settle it:** Training with measured, repeated-cycle device statistics.
- **Summary:** Shown only for fitted depression shapes in an idealized simulation.

## Group G summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: G-05
- Registry changes made in this phase: none
