# Group D: Model

### D-01: Steps in δε

**Claim (verbatim).** "The model reproduces commensurability effects through step-like anomalies seen in the incremental vortex addition energy" (p. 7; Fig. 4a)

**Internal evidence.** This review re-ran the stated model (12×12, V = 5K0(r/4), U0 = 10, periodic, simulated annealing; script in 05_methods.md, one seed). Step positions and sizes are reproduced (p = 3: a step of about 19 at 16→17 vortices; p = 4: about 14 at 9→10; p = 2: at 36→37). The plotted values are not: the computed δε starts at −10 (= −U0) for all p; Fig. 4a matches p = 2 as computed, but p = 3 only after adding +30 and p = 4 after adding +60. The log axis hides p = 2's negative points. No offset is stated. Steps at half filling of the pins are small or not evident.

**Literature.** Matching configurations in such arrays are known [C-002].

**Alternatives.** Not applicable.

**Standard practice.** State offsets; show negative values on a linear axis (P-8).

**Strongest reading.** The model has a clear step at one vortex per pin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, SI-8
- **Would settle it:** Replot without shifts, with code.
- **Summary:** Curves are vertically shifted without saying so.

### D-02: Configurations

**Claim (verbatim).** "A minimal interacting-vortex model captures primary, fractional and interstitial configurations" (Abstract; p. 7; Fig. 4b-e)

**Internal evidence.** Fig. 4b-d show ordered configurations for p = 3 at f = 1/18, 1/9, 2/9. The model is a square array of point pins, while the measured modulation is one-dimensional along b; no model of stripes is run. Panel (e) is captioned p = 2 but draws the p = 3 squares.

**Literature.** Square pinning arrays give such states [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Model the measured geometry.

**Strongest reading.** As written: a square array of point pins gives primary, fractional and interstitial states. The paper calls the model minimal and aimed at generic commensurability physics (p. 7). Its relation to the measured fields is judged in D-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, SI-8
- **Summary:** The configurations are shown for a generic periodic array, which is what the claim says.

### D-03: Correspondence with experiment

**Claim (verbatim).** "establishes their geometrical correspondence with the observed hierarchy" (Abstract; p. 8; SI-7)

**Internal evidence.** The paper equates experimental r = λsm/a0 with model fillings: r ≈ 1/81 = (1/9)(1/3²). But r is a length ratio and f a number density; f = H/Hφ ∝ r². With Hφ = Φ0/λsm² ≈ 250 T, the peak called 1/82 (0.039 T) has f ≈ 1/6400 and the peak called 1/10 (3.09 T) has f ≈ 1/80. With smaller cells p′a the fillings are smaller still. No model filling near these was computed; a 12×12 lattice at f ≈ 1/6400 would hold less than one vortex.

**Literature.** Filling fraction is defined by field over matching field [C-001], as the paper itself does on p. 2 (f = H/Hφ).

**Alternatives.** Not applicable.

**Standard practice.** Compare like quantities (P-11, P-14).

**Strongest reading.** None: the numbers agree only by comparing different quantities.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 2, p. 4, p. 8, SI-7; C-001
- **Would settle it:** Express each observed field as f = H/Hφ for a stated pinning cell and compare with computed anomalies.
- **Summary:** A length ratio is matched against a density ratio.

### D-04: p′a spacings

**Claim (verbatim).** "This correspondence supports a connection between the intrinsic structural modulation and the fractional commensurate pinning." (p. 8)

**Internal evidence.** p′ = 2 and 3 give 11 and 16 Å, called about half of 28 Å; p′ = 5 is 27 Å (printed as 29). η and p′ are chosen after the fact, p′a has no measured pinning feature, and the construction inherits D-03.

**Literature.** None needed.

**Alternatives.** Any period can be related to some multiple of a.

**Standard practice.** An independently measured pinning period.

**Strongest reading.** Some multiples of a are near λsm or half of it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, SI-7
- **Would settle it:** Measured periodicity at p′a.
- **Summary:** Numerical coincidence among chosen values.

### D-05: Model does not explain the lowest states

**Claim (verbatim).** "does not fully account for the persistence of the lowest-filling states" (Abstract; p. 8)

**Internal evidence.** Computed steps shrink or vanish below one vortex per pin, and nothing near the experimental fillings is computed; this review's rerun agrees.

**Literature.** Fractional states weaker than the primary one are usual [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Adequate as a statement about the model's limits (P-18). That the states exist is judged in B-08.

**Strongest reading.** The model gives no account of features at very low filling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The model indeed does not explain them.

### D-06: Additional collective physics

**Claim (verbatim).** "This points to additional collective physics governing the stability of very low-density vortex configurations" (Abstract; pp. 8-9)

**Internal evidence.** The argument is a discrepancy between data and model; phase slips and domain walls are named but not tested.

**Literature.** Domain walls appear at fractional fillings of order 1/2 to 1/5 in patterned films [C-001]; this does not reach the present densities.

**Alternatives.** Features that are not matching effects (instrument, other length scales) remove the discrepancy.

**Standard practice.** Establish the states first (P-6, P-9).

**Strongest reading.** The simple model does not explain the features.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 8; C-001
- **Would settle it:** Confirm the low-field features and tie them to a measured period, then test a specific mechanism.
- **Summary:** The discrepancy rests on features not shown to be matching states and a mismatched comparison.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
