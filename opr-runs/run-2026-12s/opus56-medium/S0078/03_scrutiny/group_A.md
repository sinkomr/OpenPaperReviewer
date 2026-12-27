# Group A: Data set and clustering

### A-01: Size of the data set

**Claim (verbatim).** "By combining large-scale statistical analysis of more than 50,000 experimentally characterized devices with physics-based plasma and atomistic simulations" (Abstract; Sec. V A, p. 19)

**Internal evidence.** Sec. V A gives more than 50,000 devices on 50 wafers; Sec. V B gives "more than 50,000 experimentally measured I–V characteristics". Sec. II A says 50,000 characteristics. The counts agree.

**Literature.** Ref. [32] repeats the count for the same study: "more than 50,000 TiN/SiOx/Cu/SiOx/TiN devices fabricated across approximately 50 wafers" [C-001]. It is not an independent count.

**Alternatives.** None needed for a count.

**Standard practice.** The unit of replication for a process setting is the wafer or run, not the device (P-12). Fifty wafers over eight varied parameters is a much smaller sample than 50,000 suggests. The number of wafers per setting is not given. That bears on B-02, B-05 and D-06, not on this count.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Secs. V A and V B; C-001
- **Summary:** The device and wafer counts are stated consistently; note that wafers (50), not devices, are the independent units for process effects.

### A-02: Map size

**Check.** Five times the square root of 50,000 is 1118, and 34 × 34 = 1156, so the size follows the stated rule.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 5√50,000 = 1118, close to the 34 × 34 = 1156 neurons used.

### A-03: Convergence of the map

**Claim (verbatim).** "produced equivalent clustering results, indicating convergence of the trained representation" (Sec. V B, p. 22)

**Internal evidence.** Asserted; no comparison is shown. Table I puts both training parameters at the edge of their search ranges: η = 0.01 at the lower limit of [0.01, 10], and t = 10⁵ at the upper limit of [10³, 10⁵]. With about 50,000 curves, 10⁵ iterations is about two presentations of each curve. An optimum on a boundary means the search did not bracket it.

**Literature.** Not needed.

**Alternatives.** Halving the iterations at a very small learning rate changes little whether or not the map has converged.

**Standard practice.** Show a stability measure between runs with different seeds (P-15).

**Strongest reading.** The map changes little between 5 × 10⁴ and 10⁵ iterations at the chosen learning rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 22; Sec. V B, p. 22
- **Would settle it:** cluster assignments compared across seeds, longer training and smaller learning rates
- **Summary:** Equivalence is asserted, not shown, and the chosen learning rate and iteration count both sit on the edges of the search range.

### A-04: Continuous functional state space

**Claim (verbatim).** "Data-driven clustering reveals a continuous functional state space composed of operational switching types" (Abstract; Secs. II A, III)

**Internal evidence.** Fig. 4a shows a map with smooth regions and some dark ridges; Fig. 4b shows seven hand-aggregated domains. Contiguity and gradual transitions are the evidence for a "continuous" space.

**Literature.** Stochastic switching in oxides is well known, and the paper cites it. No outside source is needed for the verdict.

**Alternatives.** The method was chosen for "topology-preserving clustering capabilities" (p. 21): a SOM with a Gaussian neighbourhood (σ = 10 neurons on a 34-neuron side) makes neighbouring neurons similar whatever the data. Contiguous domains and mixed boundary neurons are therefore expected even for discrete classes. No null data set is tested. The seven types come from an aggregation "guided by feature engineering" (p. 22) with no rules given, so the number seven is a choice, not a result.

**Standard practice.** Compare with shuffled or synthetic data and with a method that does not impose topology (P-15). The paper reports that k-means, spectral clustering and HDBSCAN "failed to produce physically interpretable and functionally coherent cluster representations" (p. 21) but shows none of their output (P-14). HDBSCAN is the one that could have shown whether the density of curves is continuous.

The per-curve normalisation removes absolute current, which spans 10⁻¹⁰ to 10⁻¹ A (p. 21). The space is one of curve shapes only. The paper says so in the methods, not in the abstract.

**Strongest reading.** The normalised curve shapes can be arranged on a map with gradual transitions, and seven useful shape classes can be defined on it. That the underlying state space is continuous has not been separated from the smoothing built into the method.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b; paper: Sec. V B, pp. 21–22
- **Would settle it:** the same SOM run on data built from discrete classes, plus a density-based analysis of the curves without a map
- **Summary:** Seven useful shape classes are shown, but contiguity is built into a SOM, the seven are hand-aggregated, and no null or alternative clustering is reported.

### A-05: Robustness and interpretability of the seven regimes

**Claim (verbatim).** "supporting both the statistical robustness and physical interpretability of the derived regime taxonomy" (Sec. II A, pp. 7–8)

**Internal evidence.** The support is two mean deviations, 16.5 % (curves from centroid) and 17.1 % (simulation from centroid). The first measures the spread inside a class. A class average is always reasonably close to its members, so this does not test whether the classes are robust. No reference value is given, such as the deviation from the wrong centroid. In Fig. 4c the capacitive simulation is a noisy trace over almost the full 0–1 range, while the centroid is nearly flat at about 0.75: agreement there means both are noise after normalisation.

**Literature.** Ref. [32] shows that each simulated curve uses its own set of more than ten parameters, chosen to represent that class [C-001]. Agreement of such a curve with the centroid shows the model is flexible enough, not that the class is a distinct physical state.

**Alternatives.** Any reasonable partition of the curves into seven groups, each with its own fitted model curve, would give similar numbers. Nothing excludes this. Three other algorithms did not reproduce a coherent partition (p. 21).

**Standard practice.** Between-class against within-class distance, stability under resampling, and agreement between methods (P-15).

**Strongest reading.** The device model can produce curves of all seven shapes to about the scatter of the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; paper: Sec. V B, p. 21; C-001
- **Would settle it:** the full matrix of deviations between each class's curves and every centroid and simulation, with a resampling test
- **Summary:** Within-class deviations of about 17 % with no reference value do not test robustness, and three other clustering methods are said to have failed.

### A-06: Capacitive curves are set apart

**Check.** In Fig. 4a the darkest ridges (distance above 0.8) run along much of the edge of the blue capacitive region of Fig. 4b, at x ≈ 20–34, y ≈ 11–16 and at x ≈ 8–18, y ≈ 28–32.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The high-distance ridges of Fig. 4a follow much of the capacitive region's boundary in Fig. 4b.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
