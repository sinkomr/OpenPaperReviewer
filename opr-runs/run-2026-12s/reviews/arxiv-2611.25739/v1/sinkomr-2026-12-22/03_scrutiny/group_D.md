# Phase 3: Group D

### D-01: Power law in jump sizes

**Claim (verbatim).** "the cumulative distributions N (∆R/R300K ) for samples of various thicknesses exhibit a robust linear trend on a log-log scale, confirming the power-law behavior." (p.6; Fig. 4a)

**Internal evidence.** Fig. 4a is roughly linear from about 1e-3 to 1e-2 and bends down above; the dashed fits span about one decade. Fit method, range, event numbers and goodness of fit are not given.

**Literature.** Least-squares fits to log-log cumulative plots can give substantial systematic errors and do not show that a power law holds [C-006].

**Alternatives.** A lognormal, stretched-exponential or truncated distribution could look linear over one decade; none is compared. The low end may be set by the step-detection threshold, which is not stated.

**Standard practice.** P-13, P-12, P-7.

**Strongest reading.** Jump sizes are broadly distributed and approximately power-law over about one decade.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-006
- **Would settle it:** Maximum-likelihood fits with xmin, KS test and likelihood ratios against lognormal and truncated forms on the raw step lists.
- **Summary:** About one decade of linearity with no statistical test.

### D-02: Independence of ramp rate and direction

**Claim (verbatim).** "this scaling persists regardless of variations in temperature ramp rates and thermal cycling direction (Supplementary Fig. 3)." (p.6)

**Internal evidence.** Rests wholly on Supplementary Fig. 3.

**Literature.** None needed.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-2.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Fig. 3 (not supplied)
- **Would settle it:** Supplementary Fig. 3.
- **Summary:** Evidence is only in missing supplementary material.

### D-03: Four size definitions agree

**Check.** Fig. 4b shows parallel fits for the four definitions at 52 nm; other thicknesses are in Supplementary Fig. 4, not seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for 52 nm.

### D-04: Agreement shows intrinsic feature

**Claim (verbatim).** "This consistency underscores an intrinsic dynamic feature of the system." (p.6)

**Internal evidence.** For steps of a few per cent or less, dG/G equals dR/R to first order, and normalising by R300K instead of local R changes sizes by a factor that varies slowly. The four distributions must nearly agree for any data set.

**Literature.** None needed.

**Alternatives.** Algebraic near-identity of the four definitions.

**Standard practice.** P-8.

**Strongest reading.** The exponent does not depend on these normalisations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** A comparison that could fail, for example between samples or protocols.
- **Summary:** The agreement follows from algebra and says nothing about origin.

### D-05: Domain volume estimate

**Claim (verbatim).** "we estimate an effective “domain volume” V by assuming that each resistance jump ∆R is proportional to the volume of the region undergoing the stacking transition" (p.6; Note 2)

**Internal evidence.** The text states only that dR is proportional to volume; the conversion constants are in Note 2. As described, V is dR times a per-sample constant, so it adds no information beyond step size. In a thin conductor dR from a changed region also depends on its shape and position relative to current flow.

**Literature.** None needed.

**Alternatives.** Non-proportional current redistribution; steps from non-volume events.

**Standard practice.** P-2, P-3.

**Strongest reading.** A rescaling of step size.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6; Supplementary Note 2 (not supplied)
- **Would settle it:** Note 2 with constants, geometry and an uncertainty, and a check against imaged domain sizes.
- **Summary:** Method is in missing supplementary material.

### D-06: Universal collapse

**Claim (verbatim).** "the data across all nanoflake thicknesses collapse onto a single universal power-law curve, N (V ) ∝ V −(α−1)" (p.6; Fig. 4c; Abstract 5)

**Internal evidence.** Fig. 4c overlays six of the measured flakes (45 nm, shown in Fig. 4a,d, is absent; 10 and 4.7 nm are not analysed). The ordinate is called normalised without saying how; the curves part by several-fold at large V, each turning down at a different place. With a free vertical factor and a per-sample horizontal factor (D-05), overlap of similar slopes follows.

**Literature.** A collapse with scaling of both cutoff and amplitude is the stronger test of universality [C-007].

**Alternatives.** Alignment by choice of normalisation.

**Standard practice.** P-13, P-14.

**Strongest reading.** Six flakes have similar approximate slopes at small jump sizes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-006
- **Would settle it:** A stated normalisation and a finite-size scaling collapse with fitted exponent and uncertainty, including all flakes.
- **Summary:** Similar slopes, not a demonstrated single universal curve.

### D-07: Four orders of magnitude

**Claim (verbatim).** "spanning four orders of magnitude (Fig. 4c)." (p.6 and p.2; Fig. 4c)

**Internal evidence.** The data in Fig. 4c run from about 1.1e-3 to about 0.75 um^3: log10(0.75/0.0011) = 2.8 decades, and the axis itself covers under three. Not marked headline: the number is in the Introduction and Results, not the title, abstract or Discussion. The ordinate also covers about three. No single flake spans more than about 1.8 decades, and the power-law part is shorter.

**Literature.** None needed.

**Alternatives.** No reading of the figure gives four.

**Standard practice.** P-11.

**Strongest reading.** Pooled over flakes, the estimated volumes span a little under three decades.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Correcting the number, or showing the missing decade.
- **Summary:** The figure shows under three decades.

### D-08: Exponent range 1.8-2.0

**Claim (verbatim).** "the extracted scaling exponents α consistently fall within the range of 1.8 to 2.0." (p.6; Fig. 4d)

**Internal evidence.** Fig. 4d shows about 1.80-1.96, and a slope read from the 132 nm fit (0.88, so α about 1.9) agrees. No error bars, fit range or estimator. The local slope steepens above about 1e-2, so α depends on where the fit stops.

**Literature.** Least-squares on cumulative data is biased [C-006]; cutoffs can distort fitted exponents, which is why scaling collapses are used [C-007].

**Alternatives.** Cutoff and range choice.

**Standard practice.** P-3, P-13.

**Strongest reading.** Low-size slopes of the cumulative plots correspond to α near 1.8-2 for the chosen fit windows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,d; C-006; C-007
- **Would settle it:** Maximum-likelihood α with uncertainty and sensitivity to range.
- **Summary:** Values match the plot but carry no range or uncertainty.

### D-09: Cutoff attributed to finite size

**Claim (verbatim).** "N (V ) exhibits a downward deviation from the power-law scaling as each curve reaches a sample-specific volume limit, a behavior primarily attributed to finite-size32,40" (p.6)

**Internal evidence.** Cutoffs are not compared with flake or channel volume.

**Literature.** Cutoffs can also be set by the distance from a critical drive (stress), not by sample size [C-007].

**Alternatives.** Drive-controlled cutoff; finite number of events.

**Standard practice.** P-14.

**Strongest reading.** The distributions roll off at sample-dependent sizes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-007
- **Would settle it:** Cutoff volume plotted against measured channel volume.
- **Summary:** No test of the cutoff against sample size.

### D-10: Consistency with other systems

**Claim (verbatim).** "these values in Pb(TaSe2 )2 are highly consistent with those reported for a wide array of physical systems exhibiting avalanche dynamics" (p.6; Fig. 4e)

**Internal evidence.** The paper's own Fig. 4e puts 3R-MoS2 at about 1.55 and two of three vortex points at about 1.4 and 2.2, outside its 1.8-2.0 band. Slip points are plotted near 1.8-2.1.

**Literature.** Ref. 33 reports about 1.8 [C-005]. The theory paper cited for Ni-Fe lists 1.73-2.1 for one loop-integrated 81% NiFe experiment, while size exponents of other experiments, not loop-integrated, span 1.33-1.88 [C-004]. Slip in nanocrystals follows κ = 1.5, with 2 for the stress-integrated distribution [C-007]. Ref. 28's 1.55 is for domain sizes left by exfoliation, not a thermally driven sequence [C-003].

**Alternatives.** Agreement by choice of which exponent (drive-integrated or not) and which experiments.

**Standard practice.** P-14.

**Strongest reading.** The values lie in the general range seen for avalanche exponents, near drive-integrated mean-field and some experiments. Fig. 4e itself shows the spread, and α rests on Fig. 4a,d, not on this comparison.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-003; C-004; C-005; C-007
- **Would settle it:** A table stating for each value whether it is integrated, its uncertainty and its source figure.
- **Summary:** Mixes integrated and non-integrated exponents and includes values outside the band.

### D-11: Collective avalanche behaviour

**Claim (verbatim).** "Statistical analysis of the jumps reveals collective avalanche behavior of domain dynamics" (Abstract 5)

**Internal evidence.** Broadly distributed discrete steps are shown (D-01). Collectivity, cooperative triggering among walls, is inferred from the distribution shape alone; no waiting times, durations or avalanche shapes.

**Literature.** Heavy-tailed step sizes can be compared with crackling-noise theory only with more than a size exponent over one decade [C-006].

**Alternatives.** Independent depinning of regions with a broad size spread.

**Standard practice.** P-8, P-13.

**Strongest reading.** The transition proceeds in discrete steps of widely varying size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Temporal statistics, scaling relations between exponents, or imaging of single events.
- **Summary:** Discrete broad steps shown; collective mechanism inferred.

### D-12: Quantifying domain motion

**Claim (verbatim).** "quantifying the domain motion." (Abstract 5)

**Internal evidence.** No domain position, size or speed is measured. V is assumed proportional to dR (D-05).

**Literature.** None needed.

**Alternatives.** Steps from events other than domain motion.

**Standard practice.** P-8.

**Strongest reading.** The statistics quantify resistance-step sizes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Imaging that relates step size to switched volume.
- **Summary:** Step sizes are quantified; domain motion is not measured.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
