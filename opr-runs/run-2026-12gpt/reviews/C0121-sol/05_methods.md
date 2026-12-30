# Methods assessment

The benchmarks below are specific tests of these measurements. Requirements for separating mechanisms exceed those for describing a trace. The transport comparisons in C-004 are abstract-level. Numerical checks use graph reading limits from the evidence map. They do not estimate measurement noise.

## Topic 1: Stack, device and normalization

**What the paper does.** Fig. 1a and p2 specify a transverse four-terminal wire, nominal dimensions, preparation and layer order. These determine a polar axis and allow the bias conversion. Figures imply the same nominal stack throughout. S2 uses total current. S3 changes the notation from J to I.

**What standard practice requires.** Describe the section used for J and any reference current by field, angle, direction and temperature. For interpreting a depth gradient establish its profile, as the distinction between density and geometric thickness in [C-046] illustrates.

**Assessment.** Gap. Bias conversions under uniform flow are consistent. The 120 nm × 30 μm section gives 20 µA at 556 A/cm², 2.00 mA at 55.6 kA/cm² and 0.101 mA at the S10 setting. The S2 maximum gives 93.3 kA/cm², broadly compatible with Fig. 2a near 1.4 T. Apex positions at 0.95Ic in S3 can be compared as fixed current only if the same reference was used. Taking a fraction of the zero-field value at each sign could introduce unequal biases. Recomputing Ic as a function of the running field would change the sweep path. Nominal periodicity establishes the repeat symmetry, while the current distribution and structural homogeneity need separate characterization.

**Claims affected.** A-01, A-02, C-01, E-02, E-04, F-02, F-13.

**What would close it.** Supply device IDs with section estimates, drive in mA for each scan and exact Ic normalization. Add a depth profile for quantitative orbital arguments.

## Topic 2: Common transport boundary

**What the paper does.** pp2–5 and C-042 S10 state directional subtractions and RN/2. Field crossings use interpolation. Current and temperature crossings use discrete first hits. S10 provides a roughly twentyfold change in drive. The temperature peak falls from about 38 mK to a trace within roughly 4 mK, with a different sampled transition path.

**What standard practice requires.** Compare like criteria on a common grid. C-047 illustrates a resistive field midpoint. C-034 Fig. 1 and C-033 depairing calculations motivate directional contours, and C-046 discusses why entry can limit current before depairing. The direct test here is whether all three inferred boundaries predict one another in overlapping regions.

**Assessment.** Gap. Let r=R/RN−1/2. At matched coordinates the difference in first-order crossing shifts along u is −(r+−r−)/∂u rmean. This reduces to E-04 for the J and T cuts. The field difference in 1d first requires matching reversed-field and reversed-current branches. For the observed magnitudes, heating, direction-dependent vortex entry and boundary shifts can give coherent contrasts in all three cuts. For example a small sweep lag τ at rate vT biases one scan by τvT. A difference of 38 mK would require a differential lag of 38 s if the rate were 1 mK/s. This is a conditional sensitivity calculation, with neither rate nor lag reported. Equal Joule heating under exactly symmetric electrical conditions cancels. Bias-dependent contact heating and time drift need their own checks. S10 is a useful partial null. It cannot supply high-current noise bars.

**Claims affected.** A-03, C-01, D-10, E-01, E-02, E-03, E-04, E-05, E-07, E-08, F-09, F-15.

**What would close it.** Record R for all four current and field signs, in interleaved order, through selected common coordinates. Measure both sweep directions and dwell times. State RN(B,T,J) and evaluate a midpoint with several neighboring fractions. Report local gradients and the predicted versus observed signed offsets, including a thermometer check under reversed drive.

## Topic 3: Angular zero, projection and decomposition

**What the paper does.** S2 scans at 1.4 T. S3–S4 show field contrasts and both current signs, S5 checks the spline by direct pairs and S6 translates the angle origin. S9 varies tilt for current scans. The direct point calculation and offset test address different numerical failure modes.

**What standard practice requires.** C-009 published Notes 2–4 combine a false-positive test, current suppression and compensation across fields. Require an origin and uncertainty relevant to each sweep. Require an independent model or null to turn parity into a mechanism fraction.

**Assessment.** Gap. S2 reads ≈3.36 ±0.02 mA at 99.59°, 2.65 and 2.43 ±0.02 mA at the displayed flanks. Percent fall measures sensitivity. The method needs transfer from that field and temperature to 0.14 T under high current and to about 0.5 T at 3 K. At 0.5 T even the quoted 0.1° tolerance projects to 0.87 mT. For comparison the characteristic turnover in C-009’s V device occurs on a ≈0.25 mT scale. Material and geometry differ. Current reversal helps with common offsets. A static laboratory field can also be tested by the current-even part of the field contrast. At zero angle (−12+17)/2≈+2.5 mT from S4, reading uncertainty about 1 mT. This is a diagnostic residual. Scatter, field offsets and current mismatch remain candidates.

For D evaluated at θ and −θ, even and odd estimates have variances (v₁+v₂±2cov)/4. At the origin one reading appears twice and the odd value is forced to zero. The shifted-origin analysis bounds visual changes over its selected interval. Near the central slope that interval allows a roughly 20% change in even amplitude. Residual geometric angle, instrumental field offset and local vortex field are three different quantities. In the simplest apparatus model Bnormal=B sin(θ+δ)+h, use a compensating field versus signed B to estimate slope and intercept separately. Even a perfectly aligned field allows a response depending on both components, as C-11 shows.

**Claims affected.** B-06, B-07, B-08, B-09, C-01 through C-13, D-11, D-13, F-04, F-05.

**What would close it.** Register an independent normal-field measurement at both edges with both field polarities. Randomize fine tilts, compare opposite rotations, pair at actual angles and publish spline settings. Estimate local normal-field transfer in the same current scans. A vortex-sensitive measurement should predict the signed contrast if the parity assignment is to be used quantitatively.

## Topic 4: Fits and dimensional inference

**What the paper does.** Fig. 1b–c, SM I and S1 show temperature and angle limits. Two separate windows permit visual comparison across regimes, and a near-transition trace supplies a control.

**What standard practice requires.** C-041 Eqs. 1–4 and 9–10 distinguish angular limits and give a concrete competing-limits model. Use angle magnitudes for the cusp, consistent field units, endpoint constraints, identifiable parameters and a specified range for the GL expansion.

**Assessment.** Gap. The perpendicular slope implicit in 12.7 nm is about 2.04/3.57=0.57 T/K. This checks the length scale. The parallel track alone constrains an effective thickness times coherence length in the thin orbital law. With Bparallel≈0.28 T at 3.4 K, ξ(T)≈12.7/√(1−3.4/3.57)=58 nm and the p6 expression would give d≈70 nm. Even this near-transition estimate has d/ξ≈1.2 and so lacks a clear asymptotically thin hierarchy. For the full nominal stack d/ξ≈2.1 there. This is a check on using the formula quantitatively. An effective thickness can differ from physical thickness.

The angular windows exclude intermediate points between 1.5 and 1.8 T. Fitting the outer and inner limits independently emphasizes a reproducible shape difference but leaves fitted intercepts and x coupled. At θ=0 the perpendicular terms vanish for every x. At 90° both perpendicular powers equal one at the endpoint. Only intermediate angles anchor their relative weights. The signed linear term as printed also requires an explicit reflection convention. At small parallel tilt a magnetic response or transition-criterion shift might be important even without a magnetic layer. Treat B as an applied-field label.

**Claims affected.** A-04 through A-12, B-02 through B-05, F-11, F-13.

**What would close it.** Release angular and temperature points with fit weights and endpoint treatment, compare absolute-value x=1, x=0 and free x on identical windows and estimate profile intervals under shifted origins. Test across bias, thickness and independent probes.

## Topic 5: Subtraction, differentiation and moving peaks

**What the paper does.** Fig. 2b differentiates the positive branch. S7 adds the opposite one. Figs. 2c,d and S8 report paired differences on a temperature series. S9 shows ± offsets. Fig. 3 independently displays both temperature branches and their difference.

**What standard practice requires.** C-004 documents a field crossing precedent. The following checks follow from the finite differences. Preserve field registration across polarities, show resolution near narrow peaks and compare the feature with the moving boundary. C-009 motivates signed normal-field controls at matched conditions.

**Assessment.** Gap. At 3 K the 190 kA/cm² fall over 0.75 T averages 2.5 GA m⁻² T⁻¹. Panel 2b gives similar numbers under a cm⁻² label, inconsistent by 10⁴. An independent scale check on the 3 K signal uses that slope. A relative field registration error of 3.4 mT times 253 kA cm⁻² T⁻¹ gives 0.86 kA/cm². For 8.6 kA/cm² one needs 34 mT at the mean slope, or roughly 20 mT at the local slope in D-10. A 2 mT shift yields about 0.8 kA/cm² at 4 GA m⁻² T⁻¹, since 1 GA/m²=100 kA/cm². Displacement of a nearby boundary over the 0.05 T grid remains quite capable of amplifying a threshold shift. The signed extrema on both sides in Fig. 2c support an edge signal even if the absolute heights are step sensitive.

A paired contrast taken on the same noiseless increasing regular grid differs from its underlying continuous contrast by at most one grid spacing when the first crossing rule applies. Unmatched grids, sweep history or choosing a maximum over many fields need separate bounds. A derivative of adjacent noisy points has scatter proportional to 1/ΔB, and a spuriously large difference can coincide with a derivative extremum through a shared current reading. No derivatives of the negative branch appear. S9 lacks registered Jc± and their boundary shifts under tilt. A single peaked trace can lose its largest sampled value when a small tilt shifts the edge.

**Claims affected.** D-01 through D-11, D-13 through D-15, E-03, F-05, F-17.

**What would close it.** Show raw transition curves, refine around outer extrema, use the same interpolation for all polarities, report sign brackets with intervals and plot against distance from the measured boundary at each angle. Publish derivative stencil and integrated trace. Supply the 3.4 K difference or qualify S8.

## Topic 6: Repetition, provenance and access

**What the paper does.** p6 gives request-based access. C-042 supplies ten extra plots including sensitivity controls. Reused curves can be followed from 2c through S8 and the on-axis S9 3 K trace. Fig. 1d, S4 and S5 share angular inputs. S7 resembles 2a on its full vertical scale, consistent with the small subtraction. S3 signs have different point positions. S10 has a different zero-field intercept and scatter from Fig. 3. No clear visual instance of unrelated runs with identical fine structure emerged.

**What standard practice requires.** To compare variations between sweeps and wires, separate repeated measurements from transformed views of the same data. C-009 distinguishes films and device geometries. The uncertainty requirement follows from the paired comparisons and finite differences in Topics 2–5.

**Assessment.** Gap. One nominal design is specified. The number of samples, thermal cycles, repeated sweeps, direction ordering, filtering, noise budget and exclusions cannot be reconstructed. Marker scatter provides graphical reading precision only. A steeper response increases vulnerability to field registration. Subtraction followed by selecting the highest point also amplifies uncertainty. The figures establish several recognizable trends without establishing population prevalence, exact extrema or bounds on competing mechanisms.

**Claims affected.** A-01, B-08, C-08, D-05, D-06, D-09, D-10, E-01, E-05, E-08.

**What would close it.** Provide a manifest of runs and devices with polarity, timestamp, exclusions, sweep settings, units and raw V,I,T,B,θ. Include the script, paired repeat plots and separate within- and between-device intervals. Link directly to inputs for each replot.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw sweep reuse | not enough detail to tell | Topic 6 |
| P-2 | Code and analysis reproducibility | departs | Topic 4, 6 |
| P-3 | Extrema and fit intervals | departs | Topic 4, 5 |
| P-4 | Propagation of paired errors | departs | Topic 2, 3 |
| P-5 | Instrument and angular calibration | not enough detail to tell | Topic 2, 3 |
| P-6 | Null and reversal contrasts | complies | Topic 2, 3, S10 |
| P-7 | Acquisition order and blinding | not enough detail to tell | Topic 2, 6 |
| P-8 | Mechanism-selective control | departs | Topic 3, C-11 |
| P-9 | Extraction and derivative specification | departs | Topic 2–5 |
| P-10 | Raw transitions beside differences | departs | Topic 2, 5 |
| P-11 | Robustness to processing variations | complies | Topic 3, C-08, C-13 for tilt, open for J and T |
| P-12 | Independent evidence across modalities | departs | Topic 2, E-04 |
| P-13 | Scope of abstract and conclusion | departs | Topic 3, C-11, F-09 |
| P-14 | Dimensional and geometric plausibility | complies | Topic 1, 4, F-13 for scales only |
| P-15 | Sample identity and matched conditions | not enough detail to tell | Topic 1, 2 |
| P-16 | Independent conversion of quantities | departs | Topic 1, 3–5, A-07, D-12, D-15 for checks possible |
| P-17 | Panel and text agreement | departs | Topic 5, C-06, D-14, D-15 |
| P-18 | Independent traces versus replots | not enough detail to tell | Topic 6 |
| P-19 | Number of independent units | not enough detail to tell | Topic 6 |
| P-20 | Effect sizes with intervals | departs | Topic 2, 6 |
| P-21 | Selection and exclusion rules | not enough detail to tell | Topic 4–6 |
| P-22 | Noise relative to observed scatter | not enough detail to tell | Topic 5, 6 |
| P-23 | Absolute tilt reference check | departs | Topic 3, B-08 |
| P-24 | Edge and tilt mixing | departs | Topic 3, C-11 |
| P-25 | Reversal and boundary tracking | complies | Topic 5, D-09 and D-10 visually, no normalized fit |
| P-26 | Relation to intrinsic limit | not enough detail to tell | Topic 2 |
| P-27 | Angular fit parameter identifiability | not enough detail to tell | Topic 4 |
| P-28 | Resolution of derivative features | not enough detail to tell | Topic 5 |

The direct angular and qualitative tracking tests pass at the descriptive level. Where a separate inferential step is needed, the corresponding entry in Topics 2–5 specifies the open test. P-16 flags the derivative conversion. The geometric conversions and ξ estimate agree within their stated assumptions. P-6 concerns the existence of controls. Their adequacy for source assignment is handled in P-8.

## Effect on verdicts

No verdict changed.
