# Phase 3: Group D, Comparison and mechanism

### D-01: Experiments behave like the models

**Claim (verbatim).** "Despite quantitative differences, the experiments show the same overall behavior. At weak confinement, rightward edge swimming is favored, while the two directions become nearly equally probable at intermediate confinement." (Results, p.8, Fig. 4c)

**Internal evidence.** Experiment P_R: 0.54, 0.58, 0.52, 0.44; simulation: 0.81, 0.69, 0.43, 0.39. At C = 1.6 the simulation has reversed and the experiment has not. The rise from C = 0.4 to 0.8 is not resolved (p = 0.12).

**Alternatives.** Any bias that depends on channel width (event selection, linking) would also give a width trend.

**Standard practice.** A quantitative comparison with intervals and a radius distribution (P-2, P-4).

**Strongest reading.** Experiment and models share a falling P_R between C = 0.8 and 3.6 (difference 0.14, z = 6 for independent events).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Average the model over the measured p(R) and initial conditions and compare with intervals.
- **Summary:** End-point signs agree, but the experiment is non-monotonic, far weaker, and reverses at one width.

### D-02: Reversal originates from geometric filtering

**Claim (verbatim).** "we show that the reversal originates from a geometric filtering of bacterial trajectories reaching the edges." (Abstract)

**Internal evidence.** Eqs. 1-3 and the simulations show that geometry reverses the bias for circle swimmers. In the experiment, the incoming-angle histograms differ strongly from the model's (Fig. 6): at C = 3.6 the model peaks near −45° with a flat positive side, the data peak near −65° and +65°. Fig. 5b shows that measured outcomes by starting point follow the geometrical pattern, but no net P_R is predicted from those populations.

**Alternatives.** The measured reversal depends on |θin| > 60° events (B-03); the model reversal does not (re-implementation: P_R = 0.37 with |θin| ≤ 60°). Event selection or edge re-entry is not excluded.

**Standard practice.** A test that separates the mechanism: predict P_R per width from the measured initial conditions (P-4).

**Strongest reading.** Geometric filtering reverses the bias in the model and is a plausible contributor in experiment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 4, 6
- **Would settle it:** Weight the simulated P_R(d0, θ0) maps by the measured initial-condition histograms and compare with data.
- **Summary:** Shown for the model; the measured reversal sits in events the model does not reproduce.

### D-03: More complex distribution, edge residence

**Claim (verbatim).** "In the experiments, geometric filtering acts on a more complex distribution of bacterial trajectories than the uniform initial distributions considered in the theory and simulations, influenced by the prolonged residence of bacteria near the edges." (Abstract)

**Internal evidence.** Fig. 5b shows concentration near θ0 ≈ −90° close to both edges. No residence time or detachment statistics are given.

**Alternatives.** The concentration at d0 ≈ 5 µm, the zone boundary, is also what re-entry of wall-following cells, or the initial-point rule in unsupplied Supplementary Note 2, would produce.

**Standard practice.** Show residence or detachment data (P-5).

**Strongest reading.** The measured starting points are far from uniform.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** Supply Supplementary Note 2 and residence-time distributions; separate first arrivals from returns.
- **Summary:** Initial conditions are visibly non-uniform; the role of edge residence is not measured.

### D-04: Discrepancy explained by initial conditions

**Check.** Page 11 argues that one accumulation raises P_L and another raises P_R; the net is not computed. The ingredients for a test (simulated P_R(d0, θ0) and measured populations) are in hand. The broad radius distribution, which the paper notes, and measurement effects (B-03, A-04) are not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp.10-11, Fig. 5b
- **Would settle it:** Report the reweighted model P_R for each width.
- **Summary:** The argument is qualitative, with two opposing effects and no reweighting; other causes are not excluded.

### D-05: Positive peak agrees with simulation

**Check.** Measured positive maxima: 0.0105 (~35°), 0.0094 (~35°), 0.0076 (~55°), 0.0084 (~65-75°). In Fig. 6a the positive side at C = 3.6 is a flat tail near 0.005 with no peak. The rise from 0.0076 to 0.0084 is within counting noise (59 of 706 events in the top bin), so the amplitude trend alone would pass; it falls by about 20% against about half in the simulation, and the peak moves outward. This is a disagreement in the narrowest channel, where the reversal is claimed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Overlay data and simulation with intervals and reword.
- **Summary:** The measured positive peak falls little and moves out to +65° at 25 µm, where the simulation has only a flat tail; the claimed good agreement is not seen.

### D-06: C is the governing parameter

**Check.** In the noise-free model only R/L can matter. Experimentally L alone varied, and channel aspect ratio and the 5 µm zone share (2ε/L up to 0.4) change with it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Vary R (cell length or surface) at fixed L.
- **Summary:** True by construction in the model; experiments vary only L at one radius.

### D-07: Local edge interaction unchanged

**Check.** Same strain and material support unchanged chirality. The angle-to-direction mapping, a proxy for the local interaction, shifts with width (B-09). Transport direction here means arrival direction (E-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption
- **Would settle it:** Compare the edge response per width with intervals.
- **Summary:** Chirality is one strain and surface; the edge-response fit parameters do change with width.

### D-08: Interpretation of right-hand swimming

**Check.** DiLuzio et al. attribute the preference to cells swimming closer to agar than to PDMS [C-001, abstract only]. The paper's all-PDMS, smooth-swimmer experiment does not reproduce their conditions or compare widths and radii.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.13; C-001
- **Would settle it:** Show that the cited channels satisfy C > π/2 and that the effect remains with identical surfaces.
- **Summary:** The cited observation used swarmer cells and unlike surfaces and proposed that cause; it was not tested here.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
