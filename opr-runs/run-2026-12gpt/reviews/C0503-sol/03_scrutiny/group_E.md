# E Lobe shape and current–phase relation

### E-01: Diffusive CPR

**Claim (verbatim).** "For diffusive junctions and low-transparency ballistic junctions, the CPR is essentially sinusoidal" (7 Results)

**Internal evidence.** The blanket p7 statement fixes all diffusive harmonics above the first to negligible size. Fig. 5e imposes this input, so the panel cannot show how often the approximation holds.

**Literature.** In C-044 Sec. III.B the T→0 limit of Eq. 11 gives a dirty transparent contact with low-T product cos(φ/2)atanh(sin(φ/2)). Writing u = φ/2, integration over positive frequency gives a factor atanh(sin u) by integrating 1/√(cos²u + y²) from y = 0 to sin u. At φ = π/2 the slope in units of its zero-phase slope is 1−sin(π/4)atanh(sin(π/4)) ≈0.38, versus zero for a sine. Even in the long diffusive limit, C-045 reports a zero-temperature maximum at 1.27π/2 (after Eq. 2), about 24° beyond the sine maximum.

**Alternatives.** A near-transition diffusive link can indeed be sinusoidal. The required temperature and transparency inequalities are untested here.

**Standard practice.** P-30. The general implication fails because the regime changes the harmonics. This does not prove the specific sample diffusive.

**Strongest reading.** A sinusoidal comparator describes low transmission and certain thermally smoothed dirty limits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: 7 Results; C-044; C-045
- **Would settle it:** Restrict the reference case and simulate transparent diffusive CPRs at the measured thermal scale.
- **Summary:** A sinusoidal comparator describes low transmission and certain thermally smoothed dirty limits.

### E-02: Sine family

**Claim (verbatim).** "the simulated interference patterns exhibit rounded lobes irrespective of the supercurrent density profile" (7 Results, Fig 5e)

**Internal evidence.** Fig. 5e has rounded maxima through all rows. A bounded local distribution of finite support gives analytic Fourier amplitude, hence smooth modulus away from zeros. Cusps at nodes need not be smooth.

**Literature.** C-043 treats the sine limit.

**Alternatives.** No claim of rounded nodes is required. Variations in lobe widths do not remove smooth positive maxima.

**Standard practice.** P-17, P-32. The plotted family tests this forward limit, even without Note 7.

**Strongest reading.** Rounded maxima follow for the prescribed sinusoidal profiles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 7 Results, Fig 5e; C-043
- **Summary:** Rounded maxima follow for the prescribed sinusoidal profiles.

### E-03: Sawtooth limit

**Claim (verbatim).** "in the long ballistic limit, we expect a sawtooth CPR" (7 Results, Fig 5f)

**Internal evidence.** The interval in the text defines an ideal low-T periodic ramp, whose nth harmonic is proportional to (−1)^(n+1)/n. Length and elastic cleanliness alone do not fix occupation or contact reflection.

**Literature.** C-044 Eqs. 95–97 distinguish thermal damping from a clean cold sawtooth.

**Alternatives.** A hot clean link can lose higher harmonics. Interface reflection can round level crossings.

**Standard practice.** P-28, P-30. The experiment spans distinct temperatures, so specify the hierarchy explicitly.

**Strongest reading.** Cold, long, clean links with transparent interfaces can approach this limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: 7 Results, Fig 5f; C-044
- **Would settle it:** Give kBT, flight energy and interface transparency for each CPR comparison.
- **Summary:** Cold, long, clean links with transparent interfaces can approach this limit.

### E-04: Triangular simulation

**Claim (verbatim).** "which leads to triangular lobes" (7 Results, Fig 5f)

**Internal evidence.** In Fig. 5f straight segments join pointed extrema. For two equal ideal ramps separated in phase by 2πf with f in [0,1], the extremal sum just before either reset gives normalized max(f,1−f). It is one at zero and one half at half flux, as in the separated-path limit.

**Literature.** C-044 supplies the cold ramp.

**Alternatives.** Unequal weights or finite widths alter minima. These are examples.

**Standard practice.** P-17, P-32. An elementary two-path calculation validates the limiting shape.

**Strongest reading.** A periodically reset linear phase law produces angular lobes in this model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 7 Results, Fig 5f; C-044
- **Summary:** A periodically reset linear phase law produces angular lobes in this model.

### E-05: Observed shape

**Claim (verbatim).** "triangular interference lobes" (2 Abstract, Fig 5b,c)

**Internal evidence.** In Fig. 5b several neighboring maxima point up with roughly straight flanks. In 5c the middle is visibly tent-shaped on the 0.38 ±0.04 T scale. For two comparable sawtooth paths the half-period trough can retain ~1/2 of the maximum by E-04. Near zero the modulation is even to graphical resolution as allowed by reversing phase and field and taking the critical magnitude. The lobes are tens to ~130 nA in height, commensurate with the ~126 ±6 nA zero-field current. Broad transitions in c limit precision and its satellite tops look rounder. No fitted apex slopes are reported.

**Literature.** C-044 gives a physical limit producing sharp response.

**Alternatives.** Thresholding can sharpen the outline. The low-resistance regions themselves carry the visible tendency.

**Standard practice.** P-3, P-18. Qualitative shape requires no proof of a mathematical cusp. Fine CPR inference would require a trace with resolution.

**Strongest reading.** Dev 3 has conspicuously triangular central structure and repeated pointed perpendicular lobes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 2 Abstract, Fig 5b,c; C-044
- **Summary:** Dev 3 has conspicuously triangular central structure and repeated pointed perpendicular lobes.

### E-06: Sawtooth diagnosis

**Claim (verbatim).** "sharp interference lobes indicative of a sawtooth current–phase relation" (8 Discussion, Fig 5)

**Internal evidence.** The most informative feature is a change in slope near a positive peak, where an ideal sine aperture would be smooth. Fig. 5 compares two endpoints only. A periodic ramp weights high harmonics as 1/n. Even a rounded CPR approximated with finitely many harmonics can be indistinguishable within a pixel. A phase change 2π across paths over ~0.71 mT means a 0.02 mT blur already spans ~0.18 rad. This is an illustrative resolution requirement, since the sampling is undisclosed. Dev 3 has the sharpest structures, with no equivalent CPR comparison on Dev 1 or 2.

**Literature.** C-044 shows a range of short- and long-link shapes. C-043 discusses the inability to identify the underlying phase from maxima.

**Alternatives.** Skewed transparent conventional modes or switching dynamics can alter slopes. The two ideal columns do distinguish shapes within that model family.

**Standard practice.** P-8, P-30, P-32. A phase reference or a likelihood test against rounded skewed relations is needed for functional identification.

**Strongest reading.** The maps favor a sharp response over the chosen pure sine example and are compatible with substantial higher harmonics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: 8 Discussion, Fig 5; C-044; C-043
- **Would settle it:** Measure the phase-biased CPR on Dev 3 at the map temperature.
- **Summary:** The maps favor a sharp response over the chosen pure sine example and are compatible with substantial higher harmonics.

### E-07: Perpendicular resemblance

**Claim (verbatim).** "The interference pattern for Bz qualitatively resembles the simulated profiles for W = 0.5-1.0" (7 Results, Fig 5b,f)

**Internal evidence.** Fig. 5b retains closely spaced lobes with finite valleys and a slow envelope, as in the upper f rows. The common property is a pair separated relative to component width.

**Literature.** C-043 limits precision of a profile assignment.

**Alternatives.** Other separations can rescale the abscissa. The paper uses a qualitative qualifier.

**Standard practice.** P-11, P-32. A fit is optional for resemblance. W is dimensionless in this comparison.

**Strongest reading.** The large-W examples capture the broad modulation envelope and recurring maxima qualitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 7 Results, Fig 5b,f; C-043
- **Summary:** The large-W examples capture the broad modulation envelope and recurring maxima qualitatively.

### E-08: In-plane resemblance

**Claim (verbatim).** "the experimentally observed interference pattern (Fig. 5c) is similar to the simulations for W = 0.2-0.3" (7 Results, Fig 5c,f)

**Internal evidence.** Panel c has a central peak about twice the adjacent height. Middle rows of f capture this ordering. The W = 0.3 and 0.2 shapes differ, particularly near the first trough. The data are a resistance map without a fitted Ic cut.

**Literature.** C-043 explains the profile ambiguity.

**Alternatives.** Field damping and a continuum of widths change ratios. Absolute flux scaling from Note 5 is missing.

**Standard practice.** P-11, P-32. The text acknowledges a puzzle and the closeness is visual. Report a normalized comparison to give the range numerical meaning.

**Strongest reading.** Middle rows reproduce the in-plane hierarchy without identifying a preferred W interval.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: 7 Results, Fig 5c,f; C-043
- **Would settle it:** Overlay the extracted trace and uncertainty on calibrated, normalized candidate curves.
- **Summary:** Middle rows reproduce the in-plane hierarchy without identifying a preferred W interval.

### E-09: Identical patterns in caption

**Claim (verbatim).** "produces the same interference pattern as a centrally peaked supercurrent profile" (8 Fig 5 caption)

**Internal evidence.** Fig. 5d outlines a box of width about 0.50 ±0.03 on the normalized x axis and shows a much narrower smooth centre. In the sine column a rectangular profile has amplitude sinc(qw/2), vanishing at q=2π/w. A Gaussian of even the same variance σ²=w²/12 gives exp(−q²σ²/2) ≈0.19 at that point. More generally, symmetric finite real profiles with identical normalized Fourier magnitudes have transforms whose squares agree everywhere. Analyticity and positive zero-field normalization fix the same sign by continuation, hence identical profiles. These two drawn profiles differ. The bottom row displays one curve per CPR.

**Literature.** C-043 concerns ambiguity with relaxed phase assumptions. It does not make these symmetric forward problems identical.

**Alternatives.** An approximate resemblance over a restricted field span is plausible, especially after rescaling.

**Standard practice.** P-17, P-32. State the flux convention. Equality in the ordinary fixed-axis sine model is testable without the supplement.

**Strongest reading.** A central maximum can occur in either case. Exact equality as stated conflicts with the sine forward transform.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 8 Fig 5 caption; C-043
- **Would settle it:** Provide the two normalized forward curves on one common field scale.
- **Summary:** A central maximum can occur in either case. Exact equality as stated conflicts with the sine forward transform.

### E-10: Hinge proposal

**Claim (verbatim).** "higher-order topological hinge states at the intersection of the b-c and c-a facets" (7–8 Results, Fig 5c)

**Internal evidence.** The partly merged pattern motivates the hypothesis, and p8 expressly limits identification. No symmetry-selective gap measurement occurs. The intersection is parallel to c and therefore compatible with current direction.

**Literature.** C-025 requires specific masses. C-026 constructs symmetry-protected insulating hinges. Neither predicts hinges for this contacted flake solely from its outline.

**Alternatives.** Ordinary strips on the two side faces also have upper and lower edges. Surface currents are explicitly acknowledged.

**Standard practice.** P-8, P-35. The conditional proposal may remain as a hypothesis if its extra microscopic conditions are specified.

**Strongest reading.** A hinge contribution is conceivable under additional gapping conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: 7–8 Results, Fig 5c; C-025; C-026
- **Would settle it:** Map a hinge-localized branch while independently resolving gaps on both adjoining faces.
- **Summary:** A hinge contribution is conceivable under additional gapping conditions.

### E-11: Acknowledged ambiguity

**Claim (verbatim).** "we cannot unambiguously distinguish between hinge modes and surface states." (8 Results, Fig 5)

**Internal evidence.** The two projections in Fig. 5 supply marginals. Even exact marginals leave a joint density undetermined. Add εf(a)g(b) with each function integrating to zero to a positive sheet. Both projections stay fixed for sufficiently small ε.

**Literature.** C-043 adds a second loss of information from Fourier phase.

**Alternatives.** A strong parametric prior could choose a solution, but would add information beyond interferometry.

**Standard practice.** P-13, P-32. The explicit qualification on p8 correctly reflects this degeneracy.

**Strongest reading.** These data alone cannot distinguish hinge and sheet models uniquely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: 8 Results, Fig 5; C-043
- **Summary:** These data alone cannot distinguish hinge and sheet models uniquely.

## Group E summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-10
- Registry changes made in this phase: none
