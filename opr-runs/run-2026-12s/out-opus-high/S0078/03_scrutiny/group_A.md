# Group A: Clustering and the functional state space

Passages re-read: pp. 6–8 (Sec. II A), pp. 21–22 (clustering methods, Table I), Fig. 4 (page image), Fig. S1.

### A-01: 50,000 curves clustered into 1156 SOM neurons

**Check.** Sec. V B (p. 21) and Table I describe the preprocessing and a 34 × 34 = 1156-neuron SOM; Fig. 4a shows a 34 × 34 map. The count "50,000" is "more than 50,000" elsewhere (abstract, pp. 19, 21), a harmless difference. The method is described in enough detail to be followed in outline (P-9), although the CV objective is not stated (see A-03, Topic 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I and Fig. 4a show a 34 × 34 SOM trained on the stated data set; the method is standard and described.

### A-02: U-matrix is structured

**Check.** Fig. 4a (and Fig. S1) shows bright basins and dark ridges (mean distance up to 1.0 a.u.), and Fig. 4b's regimes occupy the bright basins. This is what a U-matrix shows by definition; the description is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a shows low-distance basins separated by high-distance ridges, as described.

### A-03: Seven emergent switching regimes

**Claim (verbatim).** "Hierarchical aggregation of this state space further condenses the observed variability into seven emergent switching regimes (Figure 4 b), each defined by distinct electrical response classes." (p. 7)

**Internal evidence.** Fig. 4b shows seven coloured domains and Fig. 4c shows that the centroids differ in shape. The aggregation procedure is described only as exploiting SOM ordering and being "guided by feature engineering" (p. 22); no linkage criterion, distance threshold, features or stopping rule is given, and no index (silhouette, gap statistic, resampling stability) supports seven rather than, say, five or ten. Several centroids in Fig. 4c differ mainly in hysteresis width (gradual vs abrupt; hysteretic resistive vs resistive). The brown regime is split into two patches (Fig. 4b), which the text acknowledges (p. 8).

**Literature.** The number of regimes is shared with [32], which uses the same seven classes [C-001]; this is the same group's taxonomy, not an independent confirmation.

**Alternatives.** The number seven may reflect the analysts' choice of interpretable classes rather than structure in the data; nothing in the paper tests this.

**Standard practice.** P-11, P-24: a stated aggregation rule and a robustness check against the number of classes. P-7: the aggregation was not blinded to the expected physical classes. The downstream analysis needs a taxonomy, not exactly seven classes, so this is a disclosure gap.

**Strongest reading.** The SOM neurons can be grouped into seven shape classes whose centroids are visibly distinct; the grouping is a supervised, author-defined taxonomy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 22 (aggregation "guided by feature engineering"); Fig. 4b
- **Would settle it:** the aggregation rule and a stability analysis of the class count under resampling
- **Summary:** Seven distinct centroid classes are shown, but they come from an unspecified, author-guided aggregation; "emergent" is not tested.

### A-04: 16.5 % and 17.1 % deviations support robustness

**Claim (verbatim).** "with mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid), supporting both the statistical robustness and physical interpretability of the derived regime taxonomy." (pp. 7–8)

**Internal evidence.** The metric is not defined: it is not said whether it is a mean absolute deviation on the min-max-normalized [0, 1] log-current scale, relative to what, or over which points. On a [0, 1] scale, a 16.5 % mean deviation of member curves from their centroid is a measure of within-class spread, not of robustness; a large within-class spread is compatible with a weak taxonomy. The simulation-centroid deviation of 17.1 % compares one hand-parameterized CIC curve per regime with the centroid ([32] calls each "one representative simulation" [C-001]); it is similar in size to the experimental spread, which says the simulation lies roughly within the cloud, nothing more. No baseline (e.g., deviation to the nearest other centroid) is given.

**Literature.** [C-001] shows "one representative simulation obtained using a physically plausible parameter set (Table 2)" per regime, and says of its barrier heights that their values "are chosen within physically reasonable ranges to reproduce the experimentally observed device characteristics"; agreement is therefore by construction for each regime.

**Alternatives.** Any partition into k classes yields some mean deviation; without a comparison to between-class distances the number does not discriminate.

**Standard practice.** P-3, P-17: defined metric and a baseline.

**Strongest reading.** Experimental curves and the chosen CIC curves lie, on average, within about 17 % (undefined metric) of their regime centroids.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7–8, Fig. 4c; C-001
- **Would settle it:** the metric's definition and the same metric computed between each curve and the nearest other centroid
- **Summary:** An undefined ~17 % within-class deviation, with no between-class baseline, does not show robustness; the simulation match is by construction.

### A-05: A continuous stochastic functional landscape

**Claim (verbatim).** "indicating that device variability is governed not by strictly discrete categories, but by a continuous stochastic functional landscape with manifold-like organization around a finite set of emergent switching regimes." (p. 8; abstract S4)

**Internal evidence.** The evidence is that "Transition zones between neighboring regimes emerge systematically (cf. Figure 4 a) and exhibit mixed electrical characteristics" (p. 8). Fig. 4a does show neurons whose centroid curves look intermediate between neighbouring regimes. But a SOM is built to produce exactly this: each neuron is pulled toward its neighbours through the Gaussian neighbourhood function (p. 22), so neurons between two populated basins become interpolations of them even where few or no data lie. The U-matrix itself shows strong ridges (dark, mean distance near 1.0) around parts of the map, which the paper reads as segregation (A-06); continuity and segregation are both read off the same map without a quantitative criterion. The paper does not report how many curves map to transition-zone neurons (neuron hit counts), which is what would separate populated intermediate states from interpolated empty neurons.

**Literature.** Kohonen's SOM is designed as a topology-preserving map [C-005, unverified, recalled]; the paper itself relies on this property (p. 21–22). No other source is cited for continuity.

**Alternatives.** (1) SOM interpolation artefact: not excluded (no hit-count map, no null). (2) Discrete classes plus measurement noise and per-curve min-max normalization, which smears classes into each other: not excluded. (3) Mixtures of protocols (U_sweep 1–1.8 V, t_measure 0.1–1 s, p. 20) producing shape continua unrelated to material states: not excluded; these are marginalized, not stratified.

**Standard practice.** P-24: a null comparison (SOM on synthetic data with known discrete classes plus noise) or a density/hit map; P-11: robustness to normalization. These are needed for the claim, not optional, because the method alone can produce the feature.

**Strongest reading.** I–V shapes in this data set are not cleanly separated into seven classes: there are curves of intermediate shape between neighbouring classes, and some neighbouring classes are close in SOM space. Whether the underlying distribution is continuous is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4a; p. 22 (Gaussian neighbourhood function)
- **Would settle it:** a SOM hit-count (data density) map, and the same pipeline applied to synthetic discrete classes with matched noise
- **Summary:** Intermediate shapes exist, but SOM neighbourhood smoothing produces apparent continuity by construction and no density map or null test separates the two.

### A-06: Capacitive switching is fundamentally distinct

**Claim (verbatim).** "capacitive-like switching remains strongly segregated by pronounced topological boundaries (i.e., high mean distance in Figure 4 a), identifying it as a fundamentally distinct operational regime, with leakage behavior constituting its primary transitional interface." (p. 8)

**Internal evidence.** In Fig. 4a/4b the capacitive (blue) domain is bordered by dark ridges toward the abrupt/hysteretic-resistive regions and adjoins the leakage (orange) region more smoothly; that much is shown. The capacitive centroid in Fig. 4c is nearly flat (≈0.75) with large noise, and the individual curves (grey) fill most of [0, 1]: these are low-current curves whose log-current, once min-max normalized per curve (p. 21), is dominated by noise. Noisy curves are far from every other prototype in Euclidean distance, so a high U-matrix distance around them is expected from the normalization alone.

**Alternatives.** Per-curve min-max normalization amplifying noise in low-current devices (near the 10⁻¹⁰ A floor, p. 21): not excluded.

**Standard practice.** P-9, P-11: showing absolute current levels for this regime, or repeating the clustering with a noise-aware normalization.

**Strongest reading.** Capacitive-type curves form a distinct cluster adjacent mainly to leakage-type curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–c; p. 21 (per-curve min-max normalization)
- **Would settle it:** the U-matrix recomputed with a normalization that does not amplify noise, or absolute current levels for the capacitive class
- **Summary:** The capacitive cluster is distinct and borders leakage, but "fundamentally distinct" may partly reflect noise amplified by per-curve normalization.

### A-07: 1156 neurons agrees with the 5√n heuristic

**Check.** 5√50,000 = 5 × 223.6 = 1118, against 1156 = 34²; the closest square grid to 1118 is 33² = 1089 or 34² = 1156, so the statement holds. (The √ sign is lost in the text extraction; the PDF prints it.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 5√50,000 ≈ 1118, close to the selected 34 × 34 = 1156 grid.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (C-01), A-05 (E-02)
- Registry changes made in this phase: none
