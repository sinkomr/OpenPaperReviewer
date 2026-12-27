# Group A: Functional state space from I–V clustering

### A-01: size and origin of the dataset

**Check.** The count (more than 50,000 devices, 50 wafers) is given in the Methods and repeated in the companion paper (C-001, "approximately 50 wafers"). Nothing in the paper lets a reader check it, and the data are "available … upon reasonable request" (p. 30), against the FAIR expectation of an archived dataset. The paper also uses "50,000 devices" (abstract), "50,000 individual I–V characteristics" (p. 6) and "more than 50,000 experimentally measured I–V characteristics" (p. 21); whether each device gave one curve is not stated. This claim is only about the dataset's size and origin, and it is stated plainly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine description of the dataset, consistent between the two papers; not independently checkable, and the device-versus-curve count is unclear.

### A-02: SOM with 1,156 neurons

**Claim (verbatim).** "50,000 individual I–V characteristics were analyzed using self-organizing maps (SOMs), yielding 1,156 representative variability clusters that capture the intrinsic organization of the switching landscape." (Section II A, p. 6)

**Internal evidence.** Table I and the Methods (pp. 21–22) describe the SOM: 34 × 34 neurons on a rectangular grid, Euclidean distance, η = 0.01 (the lower edge of the searched range [0.01, 10]), σ = 10 (a neighbourhood about 30 % of the map width), 10⁵ iterations (the upper edge of [10³, 10⁵]). The number of neurons follows a heuristic, 5√n ≈ 1118 for n = 50,000. The "five consecutive 5-fold cross-validated grid searches" do not name their metric, and a metric such as quantization error would favour the largest map in the range (5776), not 1156. So the neuron count was fixed by the heuristic, not by the search. What the 1,156 neurons are is clear: prototype curves of a 2D topology-ordered quantization. That they "capture the intrinsic organization of the switching landscape" is not tested: the 2D layout is imposed by the method, and no repeat with other seeds, map sizes or σ is shown.

**Literature.** Kohonen's SOM (the paper's [52]) orders prototypes on a fixed grid by construction. Stability of a clustering over resamplings is the usual check for whether a partition reflects the data (C-008, abstract).

**Alternatives.** The map organization reflects the method (grid topology, large σ) and the preprocessing (log-current, min–max scaling, which turns noise-level curves into full-range traces, Fig. 4c, Fig. S1). Nothing in the paper excludes either.

**Standard practice.** P-11 and P-24 ask for stability across seeds, map sizes and preprocessing; none is shown.

**Strongest reading.** A 34 × 34 SOM was trained on the processed curves and yields 1,156 prototype curves ordered on a plane. Whether the order is intrinsic is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I and pp. 21–22; C-008
- **Would settle it:** repeat the clustering over seeds, map sizes and σ and report the stability of the regime assignment.
- **Summary:** The SOM and its prototypes are described; "intrinsic organization" is imposed by the method and not tested.

### A-03: U-matrix

**Claim (verbatim).** "The resulting U-matrix (inter-neuron distance map; Figure 4 a) reveals a highly structured functional state space, in which contiguous low distance regions (bright) correspond to related switching responses, while pronounced high distance boundaries (dark) separate functionally distinct behavioral domains." (Section II A, p. 7)

**Internal evidence.** Fig. 4a and the enlarged Fig. S1 show a map in which most neurons carry V-shaped prototypes that change slowly across the map (distance ≈ 0.2–0.5 on the colour scale), with a dark band near neurons (x 20–34, y 10–18) and a dark patch near (x 8–14, y 28–33). In Fig. S1 the darkest cells are the neurons whose prototype curves are noise-like, not neurons separating two clean shapes. Two neighbouring neurons that each carry noise have a large mutual distance, so a dark patch is expected there without any physical boundary. Neighbouring low-distance cells being similar is what a SOM produces.

**Literature.** None needed beyond the SOM definition.

**Alternatives.** The largest distances occur among noise-dominated prototypes (an effect of min–max normalization of low-signal curves); the smoothness elsewhere follows from σ = 10.

**Standard practice.** P-25, P-26: a distance map should be read together with the cluster quality, not alone.

**Strongest reading.** Fig. 4a shows a map with slow variation over most of its area and two zones of high distance, one of which coincides with the noise-like prototypes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. S1 (p. 39)
- **Would settle it:** the U-matrix recomputed after excluding noise-dominated curves or with a noise-robust distance.
- **Summary:** Structure is visible, but the dark "boundaries" coincide with noise-like prototypes and cannot be read as boundaries between functional domains.

### A-04: seven regimes

**Claim (verbatim).** "Hierarchical aggregation of this state space further condenses the observed variability into seven emergent switching regimes (Figure 4 b), each defined by distinct electrical response classes." (Section II A, p. 7)

**Internal evidence.** Fig. 4c shows seven regime centroids with visibly different shapes (flat noisy, U-shaped, loop-like, V-shaped). The aggregation of 1,156 neurons into seven regimes was "guided by feature engineering" (p. 22), which the paper does not define; no criterion or stability test fixes the number seven. The paper also says the regimes are not "strictly discrete categories" (A-06), and the "hysteretic resistive" regime is not contiguous on the map (p. 8). "Emergent" overstates a hand-drawn partition. The seven classes are used consistently in the companion paper (C-001, Section 1).

**Literature.** For choosing the number of clusters, stability or gap-statistic analyses are the norm (C-008, abstract).

**Alternatives.** A different number of classes (five or ten) would give a different taxonomy and different yields; none is shown.

**Standard practice.** P-7, P-11, P-22, P-24.

**Strongest reading.** The authors partitioned the SOM into seven groups with visibly different centroid shapes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; p. 22 ("guided by feature engineering")
- **Would settle it:** the aggregation rule stated, and the yields in Fig. 5 recomputed for five and ten regimes.
- **Summary:** Seven shapes are visible, but "emergent" overstates a hand-guided grouping with no criterion for the number.

### A-05: agreement of centroids with experiment and simulation

**Claim (verbatim).** "mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid), supporting both the statistical robustness and physical interpretability of the derived regime taxonomy." (Section II A, p. 7)

**Internal evidence.** The deviation is not defined (which norm, normalized by what, over which curves) and has no baseline (what a random neuron, a neighbouring regime or an unnormalized comparison would give). In Fig. 4c the gray experimental curves of the capacitive, leakage and hysteretic leakage regimes fill the whole 0–1 range, and the black "simulation" trace for the capacitive regime is a noisy trace spanning most of that range, so a deviation of ≈ 17 % for those regimes carries little information. For the four conductive regimes the black curves follow the centroids closely in shape.

**Literature.** The companion paper reports "accurately reproduce" for seven responses with 25 experimental curves each, from a model with nine or more tuned parameters per response (C-001); agreement in shape is then partly a consequence of tuning.

**Alternatives.** Agreement of min–max normalized shapes can be reached with different parameter sets; it does not show that the regime taxonomy is robust.

**Standard practice.** P-3, P-23, P-24.

**Strongest reading.** For four of seven regimes the simulated shape follows the experimental centroid; for the other three the comparison is dominated by noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** the definition of the deviation, with a baseline from random pairing of curves and regimes.
- **Summary:** An undefined deviation without a baseline; informative only for the four conductive regimes.

### A-06: a continuous functional landscape

**Claim (verbatim).** "device variability is governed not by strictly discrete categories, but by a continuous stochastic functional landscape with manifold-like organization around a finite set of emergent switching regimes." (Section II A, p. 8; abstract: "a continuous functional state space composed of operational switching types")

**Internal evidence.** The evidence is the smooth appearance of the U-matrix and "transition zones" with "mixed electrical characteristics" (Fig. 4a,b). A SOM places similar vectors on neighbouring neurons and, with σ = 10 on a 34 × 34 grid, interpolates between prototype groups; a smooth map is therefore the expected output whether the data form a continuum or several clusters. The paper tests neither (no density profile along paths between regimes, no comparison with a non-topological method, no variation of σ). Within the paper there are statements to the contrary: "pronounced high distance boundaries … separate functionally distinct behavioral domains" (p. 7), "capacitive-like switching remains strongly segregated" and "a fundamentally distinct operational regime" (p. 8), and the non-contiguous "hysteretic resistive" regime. The gray curves in Fig. 4c show wide scatter inside each regime, which is a continuum within a regime, not between them.

**Literature.** The companion paper treats the seven responses as distinct classes with an interface or filamentary type each (C-001, Section 1).

**Alternatives.** (i) Discrete regimes with smooth SOM interpolation; (ii) a continuum in protocol (sweep amplitude, step time) and device area mapped onto the curve shape; (iii) a continuum in a single parameter such as oxide thickness. None is excluded.

**Standard practice.** P-8, P-11, P-24, P-25: a claim about the structure of a distribution needs a test that the method cannot satisfy by construction.

**Strongest reading.** The SOM shows gradual change between neighbouring prototype curves in most of the map, with a few sharp boundaries; whether the underlying distribution is continuous is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b, Table I, p. 7–8 (the statements on distinct domains)
- **Would settle it:** a density-based analysis of the curves along paths between regime centres, repeated over σ and map size, or a method without topological smoothing.
- **Summary:** A smooth SOM is expected either way; the continuum claim is untested and sits beside the paper's own statements of distinct domains.

### A-07: capacitive regime segregated

**Check.** Fig. 4a and Fig. S1 show the highest inter-neuron distances at the boundary of the capacitive region, which the paper reads from the map. The observation holds as read from the figure (the dark band near x 20–34, y 10–18 and the patch near x 8–14, y 28–33 border the blue region in Fig. 4b). As found in A-03, the high distances are located at neurons with noise-like prototypes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The segregation is visible in the map; what it means is judged in A-08.

### A-08: "fundamentally distinct operational regime"

**Claim (verbatim).** "identifying it as a fundamentally distinct operational regime, with leakage behavior constituting its primary transitional interface." (Section II A, p. 8)

**Internal evidence.** The capacitive regime is the group of low-signal curves whose min–max normalized, log-scaled traces are flat and noisy (Fig. 4c, Fig. S1). The distinctness in the SOM follows from that shape. The label "capacitive" is not tested here: there is no capacitance, frequency or sweep-rate dependence. The companion paper identifies the capacitive response by a "non-zero current at V = 0" in the sweep (C-001, Section 8), which falls inside the |V| < 0.1 V window that this paper removes before clustering (p. 21). A rough estimate of a displacement current for the device sizes and sweep rates of the companion paper (C = ε₀ε_rA/d with ε_r = 6–16, A = 100–2500 µm², d = 9.2 nm, dV/dt ≈ 0.12 V/s) gives about 0.07–5 pA (up to about 7 pA at dV/dt = 0.18 V/s, 4·V_max·f for 1.8 V at 0.025 Hz); the paper's data span "approximately 10⁻¹⁰ A to 10⁻¹ A" (p. 21) and the current of the capacitive class is not given. On the map, the capacitive region borders the leakage, hysteretic leakage, hysteretic resistive and abrupt regimes (Fig. 4b), so leakage is one interface among several.

**Literature.** C-001 (as above).

**Alternatives.** A noise-floor or instrument-limited class (very high resistance devices); a class defined by the preprocessing.

**Standard practice.** P-8, P-26.

**Strongest reading.** Flat, noise-dominated normalized curves form a region of the SOM that is separate from the others. Whether the devices are capacitive is not shown here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c, p. 21; C-001
- **Would settle it:** the unnormalized current level and a frequency or sweep-rate dependence for devices of this class.
- **Summary:** The class is separate on the map; its physical label and the claim of leakage as its main interface are not established here.

### A-09: other clustering methods failed

**Claim (verbatim).** "Multiple clustering approaches were considered but failed to produce physically interpretable and functionally coherent cluster representations." (Section V B, p. 21)

**Check.** Five methods are named (k-means, spectral, HDBSCAN, with and without PCA and with different scalings); no result, metric or figure is given, and the criterion is "physically interpretable", which was judged by the authors after seeing the output. The choice of SOM among methods by interpretability is a flexibility in the analysis that the paper discloses but does not document (P-7, P-22).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 21
- **Would settle it:** the results of the other methods in the Supplementary Information, with the criterion for "interpretable".
- **Summary:** Asserted with no results; the interpretability criterion is subjective.

### A-10: convergence

**Claim (verbatim).** "Lower training iterations (e.g., 5 × 10⁴) produced equivalent clustering results, indicating convergence of the trained representation." (Section V B, p. 22)

**Check.** Stated without data; the selected t = 10⁵ lies at the upper edge of the searched range [10³, 10⁵]. With 50,000 curves, 10⁵ iterations is about two passes over the data. No measure of "equivalent" is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 22
- **Would settle it:** the quantization and topographic error against iterations, and the adjusted Rand index between the two trained maps.
- **Summary:** Asserted without evidence; the iteration count sits at the edge of the search range.

### A-11: normalization

**Check.** Each curve is min–max normalized after the logarithm (p. 21), so absolute current cannot affect the clustering and the shape does; the statement is true by construction. A cost is that low-signal curves are rescaled to the full range (see A-03, A-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The preprocessing does what the sentence says.

## Group A summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06
- Registry changes made in this phase: A-04 set to non-headline (the abstract does not name the number of regimes).
