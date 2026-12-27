# Group A: data, clustering and regimes

### A-01: dataset size

**Check.** Section II A speaks of 50,000 I-V characteristics and V B of more than 50,000 curves from 50 wafers, while V A says devices; whether repeated cycles or degradation times are counted is not said. No count per process condition is given (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated; devices and curves are used interchangeably but nothing depends on the distinction.

### A-02: continuous functional state space

**Claim (verbatim).** "Data-driven clustering reveals a continuous functional state space composed of operational switching types" (Abstract; II A; III)

**Internal evidence.** Fig. 4a shows regions of similar shape and some dark boundaries; Fig. 4c shows broad overlap of the gray curves between classes.

**Literature.** No source is offered that a U-matrix of this kind establishes continuity.

**Alternatives.** A SOM places neighbouring neurons close by construction (topology preservation), so smooth transitions on the grid appear even for separable data. Per-curve min-max normalization removes current magnitude and stretches noise to full range (capacitive and leakage panels), which also blurs classes. Nothing in the paper separates these from a physical continuum.

**Standard practice.** No stability over seed or map size is shown apart from the iteration count, and no cluster-validity measure (P-15).

**Strongest reading.** On shape alone, the normalized curves can be arranged into neighbouring families, with gradual transitions on the map.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. V B clustering
- **Would settle it:** A stability and null test: cluster a different SOM size/seed and a surrogate set with known discrete classes; report within- and between-class distances.
- **Summary:** The curve shapes form a map with identifiable regions; continuity is partly built into a SOM and was not tested.

### A-03: seven regimes

**Claim (verbatim).** "Hierarchical aggregation of this state space further condenses the observed variability into seven emergent switching regimes (Figure 4 b), each defined by distinct electrical response classes." (II A, p. 7)

**Internal evidence.** Fig. 4b shows seven colored regions. Section V B says aggregation "was guided by feature engineering"; no features, thresholds or linkage are given, and Section II A calls it hierarchical.

**Literature.** None cited.

**Alternatives.** The number seven may reflect the chosen features rather than the data.

**Standard practice.** A reproducible rule is normal (P-2, P-14).

**Strongest reading.** The authors partitioned the map into seven named classes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V B, last clustering paragraph
- **Would settle it:** Publish the aggregation rules (features and thresholds) or the labels per neuron.
- **Summary:** Seven classes are drawn, but the aggregation rule is not given.

### A-04: deviations support robustness

**Claim (verbatim).** "with mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid), supporting both the statistical robustness and physical interpretability of the derived regime taxonomy." (II A, p. 7)

**Internal evidence.** The metric is not defined. In Fig. 4c the capacitive and leakage simulation curves are noise traces after min-max normalization, and the abrupt-switching simulation departs visibly from the centroid on the left branch.

**Literature.** [C-001] states that the parameter values were chosen to reproduce the responses, so agreement with the centroids is by tuning.

**Alternatives.** Any model with about seven free parameters per class can follow a normalized V shape.

**Standard practice.** A comparison needs a baseline and a definition (P-3, P-16).

**Strongest reading.** Tuned simulations can imitate the class shapes to within the quoted, undefined, deviation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Sec. II A; C-001
- **Would settle it:** Define the metric and give per-class values against a baseline (for example the deviation of another class centroid), with a fit-uniqueness test.
- **Summary:** Undefined metric with no baseline; the simulation curves were tuned to the classes.

### A-05: capacitive segregation

**Claim (verbatim).** "capacitive-like switching remains strongly segregated by pronounced topological boundaries (i.e., high mean distance in Figure 4 a), identifying it as a fundamentally distinct operational regime, with leakage behavior constituting its primary transitional interface." (II A, p. 8)

**Internal evidence.** Enlarged Fig. 4a shows high distances around an island near the top left and along the lower edge of the blue region near x 20-34, y 10-16; the long blue-orange border at x about 20 is pale. Some switching-like shapes also sit inside the blue region.

**Literature.** None.

**Alternatives.** High distances may come from noise-dominated normalized curves.

**Standard practice.** Boundary distances could be quantified.

**Strongest reading.** Parts of the capacitive region are sharply separated; its border with leakage is soft.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Report mean U-matrix distance along each boundary of the capacitive region.
- **Summary:** Dark boundaries lie along part of the capacitive region, not all around it.

### A-06: one non-contiguous regime

**Check.** Fig. 4b shows the brown class in separate strips and the others largely contiguous.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 4b.

### A-07: other clustering methods failed

**Claim (verbatim).** "Multiple clustering approaches were considered but failed to produce physically interpretable and functionally coherent cluster representations." (V B, p. 21)

**Internal evidence.** Named methods and scaling options are listed with no result.

**Literature.** Method references only.

**Alternatives.** "Interpretable" may mean agreement with prior expectations.

**Standard practice.** At least one comparison figure or metric.

**Strongest reading.** The authors preferred the SOM.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V B; no result shown
- **Would settle it:** Show the k-means, spectral and HDBSCAN outputs and the criterion used to reject them.
- **Summary:** Asserted; no output or criterion shown.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
