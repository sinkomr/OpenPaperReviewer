# Group A: Device data and functional classification

### A-01: Size of the data set

**Check.** The count is given four times (abstract; p. 6; p. 19; p. 21) as "50,000" or "more than 50,000", once of devices and twice of I-V characteristics, from 50 wafers; the statements agree in scale. The exact number, the number of curves per device and any exclusions are not stated, so the count cannot be recomputed (P-15, P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The size of the data set is stated consistently in scale throughout; the exact count and curves per device are not given.

### A-02: SOM with 1,156 nodes

**Check.** Table I and Fig. 4a show a 34 x 34 map; 34 x 34 = 1156, and the quoted heuristic 5·sqrt(50,000) = 1118 lies within 3 % of it (P-16). The number 1,156 is the map size selected by grid search (Table I), not a number of clusters found in the data; the cross-validation objective is not stated (P-9), and no quantization or topographic error is reported (P-25). The statement that the feature space is "203-dimensional" (p. 22) does not fit the removal of points with |V| < 0.1 V from curves of at most 203 points; this affects nothing downstream.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The map size and its heuristic check out; 1,156 is a chosen hyperparameter, and map-quality measures are not reported.

### A-03: Seven "emergent" regimes

**Claim (verbatim).** "Hierarchical aggregation of this state space further condenses the observed variability into seven emergent switching regimes (Figure 4 b), each defined by distinct electrical response classes." (Sec. II A, p. 7)

**Internal evidence.** Fig. 4b shows the 34 x 34 map partitioned into seven labelled regions and Fig. 4c their centroids, which differ visibly in shape (flat, U-shaped, V-shaped with and without hysteresis). The Methods describe the step in one sentence: the aggregation "exploited the topology-preserving ordering of the SOM representation and was guided by feature engineering" (p. 22). The features, the merging rule and the reason for seven are not given. "Hierarchical" is not explained: no dendrogram, linkage or cut level is shown.

**Literature.** None cited for the step. Ref. [32] uses the same seven labels (C-001).

**Alternatives.** A partition into five or nine classes drawn by the same procedure; nothing shown excludes it. The paper reports that k-means, spectral clustering and HDBSCAN "failed to produce physically interpretable and functionally coherent cluster representations" (p. 21), so the method and the number of classes were selected by interpretability, after seeing the results (P-7).

**Standard practice.** A class structure presented as emerging from the data normally comes with the criterion that fixes the number of classes and a stability test under resampling (P-11, P-25). The claim needs the criterion; the stability test is the natural way to supply it.

**Strongest reading.** The I-V curves can be sorted into seven labelled response types with visibly different mean shapes; the labels are an analyst's operational taxonomy, as the abstract's own wording ("operational switching types") says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 4c; Sec. V B p. 21-22
- **Would settle it:** The merging rule and features, with the class assignment repeated on bootstrap resamples and for neighbouring numbers of classes.
- **Summary:** Seven response types with distinct mean shapes are shown; that they are emergent is not, since the merging rule is unstated and guided by hand.

### A-04: 16.5 % and 17.1 % deviations

**Claim (verbatim).** "with mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid), supporting both the statistical robustness and physical interpretability of the derived regime taxonomy." (Sec. II A, p. 7-8)

**Internal evidence.** Fig. 4c overlays, per regime, 200 normalized experimental curves, the centroid and one simulated curve. The two percentages are not defined and carry no spread (P-3); they cannot be recomputed from the figure. The simulated "capacitive" curve is a noise-like trace covering the whole 0-1 range while the centroid sits near 0.7-0.85, and the simulated "leakage" curve also shows large excursions; for the five other regimes the simulated curve follows the centroid's shape. Curves are compared after per-curve min-max scaling of log current, so the comparison is of shape only; absolute currents, which span nine decades (p. 21), are not compared (P-10).

**Literature.** Ref. [32], read in full, states that each simulated curve is "one representative simulation obtained using a physically plausible parameter set" and lists nine quantities that differ between the seven sets, among them background conductivity (3e-6 to 4.1e-3 S/m), the Poole-Frenkel prefactor (2.4e-6 to 8.4e-2) and permittivity (5.97 to 16.5) [C-001].

**Alternatives.** A model with nine adjustable quantities per class that reproduces seven normalized shapes to about 17 % is flexible enough; that does not show its parameters are those of the devices. The simulated curve is about as far from the centroid as a typical single device.

**Standard practice.** Agreement in absolute units with fitted parameters and uncertainties (P-23, P-26), which physical interpretability needs; robustness needs a resampling test.

**Strongest reading.** The device model can reproduce the normalized shape of the class centroids to roughly the within-class scatter for most classes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Sec. V B p. 21; C-001
- **Would settle it:** Simulated and measured curves per regime in absolute current, with the definition of the deviation and its distribution.
- **Summary:** Shape-level agreement is shown for most regimes; the percentages are undefined and do not test robustness or physical uniqueness.

### A-05: Continuous state space of operational switching types

**Claim (verbatim).** "Data-driven clustering reveals a continuous functional state space composed of operational switching types" (Abstract, p. 2)

**Internal evidence.** Three things in the paper bear on continuity. First, Fig. 4a and Fig. S1: the U-matrix is light (small distances between neighbouring nodes) over most of the map, with dark bands only in two places, and the node centroids change shape gradually across the map. Second, Fig. 4c: the 200 gray curves in each panel spread widely, and the spreads of neighbouring classes overlap. Third, the Methods report that k-means, spectral clustering and the density-based HDBSCAN did not yield coherent clusters (p. 21); a density-based method failing to separate groups is what a continuum would produce. The "operational switching types" are the seven labels of A-03.

**Literature.** No outside source is needed for the observation. The benchmark for map validation used in the checklist could be confirmed only as a record [C-017].

**Alternatives.** (a) A SOM yields a smooth map for any data, because neighbouring nodes are trained together (Gaussian neighbourhood, initial width 10 nodes on a 34-node map, Table I); smooth variation of node centroids is partly a property of the method. The gray curves of Fig. 4c and the failed discrete clusterings are independent of that property and point the same way. (b) Per-curve min-max scaling of log current removes the current scale, which could be the variable that separates classes most clearly; the claim is about curve shape, and for shape the evidence stands. Nothing in the paper shows how many curves fall on each node, so the map could have sparsely occupied bridges between dense groups (P-25).

**Standard practice.** A node-occupancy map and quantization error would normally accompany a U-matrix (P-25). They are optional for the claim as the abstract words it, which says "operational" types and does not assert discrete clusters.

**Strongest reading.** In normalized shape, the measured I-V curves form a continuum without well-separated clusters, which the authors divide into seven operational types. That is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4c; Fig. S1; Sec. V B p. 21
- **Summary:** The U-matrix, the overlapping within-class spreads and the failure of discrete clustering together support a continuum of curve shapes divided into seven operational types.

### A-06: "Manifold-like organization around a finite set of emergent regimes"

**Claim (verbatim).** "device variability is governed not by strictly discrete categories, but by a continuous stochastic functional landscape with manifold-like organization around a finite set of emergent switching regimes." (Sec. II A, p. 8)

**Internal evidence.** The first half repeats A-05 and is supported there. The second half asserts structure: that the data concentrate around a finite set of regimes. Fig. 4a gives distances between nodes, not the number of curves per node, so it cannot show concentration; no occupancy map or density estimate in curve space is shown. "Transition zones ... emerge systematically" refers to regions of the map between labelled areas, which exist on any SOM.

**Literature.** None cited.

**Alternatives.** A featureless continuum, uniformly occupied, cut into seven parts by hand, would give the same Fig. 4a and 4b. Nothing shown distinguishes it from a continuum with seven dense cores.

**Standard practice.** Node occupancy (hit map) or a density estimate along the map is the usual evidence for cores and transition zones (P-25); the claim needs it.

**Strongest reading.** Variability is continuous in curve shape (A-05); organization "around" a finite set of regimes is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** A map of the number of curves assigned to each SOM node, overlaid on the regime boundaries.
- **Summary:** Continuity is supported; concentration around a finite set of regimes is not shown because node occupancy is not reported.

### A-07: Capacitive-like regime as "fundamentally distinct"

**Claim (verbatim).** "capacitive-like switching remains strongly segregated by pronounced topological boundaries (i.e., high mean distance in Figure 4 a), identifying it as a fundamentally distinct operational regime, with leakage behavior constituting its primary transitional interface." (Sec. II A, p. 8)

**Internal evidence.** Fig. 4a shows two dark (high-distance) bands, near the top of the map around x = 8-16 and at the right around y = 10-16; in Fig. 4b both lie on the border of the "capacitive" area (blue), towards the hysteretic-leakage and leakage areas at the top and towards the resistive-family areas at the right. The observation of a boundary is supported. In Fig. 4c the gray "capacitive" curves fill the whole normalized range and look like noise, unlike every other class.

**Literature.** Ref. [32] attributes these curves to displacement current under high Schottky barriers [C-001]; that is a model reading, not a measurement.

**Alternatives.** A curve whose current is at or near the instrument's noise floor becomes, after log transform and per-curve min-max scaling, a full-range noise trace. Such traces are far, in Euclidean distance, from any smooth V-shaped curve, which by itself produces a high-distance boundary. The paper gives no absolute current level for the class and no noise floor for the measurement (P-5, P-10), so a non-conducting or badly contacted device cannot be told apart from a device with a capacitive response.

**Standard practice.** The class in absolute current against the instrument floor, with its scaling with area and sweep rate (P-24); "fundamentally distinct" needs this.

**Strongest reading.** The capacitive-labelled curves are separated from the rest of the map by the largest inter-node distances, bordering mainly the leakage classes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b, 4c; Sec. V B p. 21
- **Would settle it:** The capacitive-class curves in amperes with the analyzer's noise floor, and their current against device area and sweep rate.
- **Summary:** The boundary on the map is real; that it marks a distinct physical regime, not noise-floor curves stretched by normalization, is not shown.

### A-08: Cu "pancake" particles in earlier work

**Check.** The abstract of Ref. [31] reports the "controlled thermal evolution of embedded copper into laterally extended, pancake‐like nanoparticles (Cu‐PCs)" observed by in situ transmission electron microscopy [C-003]. The full text could not be reached, so the diameter was checked indirectly: Ref. [32] quotes a representative projected area of 4.4e-3 µm^2 per particle [C-001], an equivalent diameter of 75 nm, which is of the order of 100 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work's abstract reports thermally formed pancake-like Cu particles, and a companion paper's numbers give a 75 nm equivalent diameter.

### A-09: Earlier device-level simulations

**Check.** Ref. [32], read in full, is a simulation study in which seven parameter sets differing in oxygen-vacancy density, Cu-related defect density and seven further quantities reproduce seven response types [C-001]. "Suggested" and "can strongly influence" are accurate descriptions of it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited simulation study does report response types changing with the vacancy and Cu parameters of the model.

## Group A summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04 (C-01); A-05 (headline)
- Registry changes made in this phase: none
