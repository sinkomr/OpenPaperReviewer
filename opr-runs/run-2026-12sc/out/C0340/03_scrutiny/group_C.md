# Group C: quantification

### C-01: simulated intensity scales with count

**Check.** Fig. 2d shows an increase from 1 to 5 O that is close to linear for each dz, for contiguous clusters at one depth in a 10 nm model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The simulation shows the stated monotonic scaling.

### C-02: five Oi as bright as apical oxygen

**Claim (verbatim).** "The image intensity produced by five Oi along z appears as strong as that of the apical oxygens" (p.2)

**Internal evidence.** Fig. 2d gives IOi/IOap at five O of 0.79 (dz = 5 Å), 0.65 (8 Å) and 0.55 (10 Å), read ± 0.01. The inset peak is about 0.8 against about 1.0 for apical O.

**Literature.** Not needed.

**Alternatives.** A visual impression from the colour map of Fig. 2a.

**Standard practice.** Text matches the plotted values (P-17).

**Strongest reading.** Five Oi approach, but do not reach, the apical intensity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d and inset
- **Would settle it:** state the ratio instead.
- **Summary:** The plotted ratio is 0.55–0.79, not 1.

### C-03: single Oi resolvable

**Claim (verbatim).** "a single Oi is barely visible but can be resolved from the line profile in Fig. 2(c)" (p.2–3)

**Internal evidence.** Fig. 2c,d separate one O from none in the simulation. The simulation's dose is not stated, and p.5 gives a two-atom limit for the experiment and says about 80 times more dose would be needed for one.

**Literature.** Low dose raises background scatter and can hide weak defects [C-002].

**Alternatives.** Noise-free or high-dose simulation conditions.

**Standard practice.** Simulate at the experimental dose and thickness (P-26).

**Strongest reading.** One O is separable in the idealized simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, p.5; C-002
- **Would settle it:** the same profile with noise at 1.2 × 10^5 e/Å^2.
- **Summary:** Holds only for the simulation conditions, which are not stated.

### C-04: smaller dz gives higher ratio

**Check.** Fig. 2d orders 5 Å above 8 Å above 10 Å at every count.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 2d.

### C-05: relative intensity more reliable than phase

**Claim (verbatim).** "The relative intensity thus offers a more reliable means to quantify the number of Oi than the absolute reconstructed object phase." (p.3)

**Internal evidence.** The ratio itself changes with dz by a factor of about 1.4 at five O and 2.7 at one O (Fig. 2d). Absolute phase is not plotted against dz or count, so no comparison is made.

**Literature.** Normalizing to host columns in the same slice is used in [36] [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Show both estimators and their scatter.

**Strongest reading.** Normalizing to apical O is a reasonable choice.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** bias and scatter of both estimators on simulations over dz, dose and thickness.
- **Summary:** No comparison with absolute phase is shown.

### C-06: quantification method

**Claim (verbatim).** "We develop a method for quantification of oxygen dopants by referencing them with apical oxygen of the host lattice." (p.1)

**Internal evidence.** The calibration (Fig. 2d) is for 1–5 contiguous O at one depth in a 10 nm slab, at dz = 5, 8, 10 Å. The experiment is about 20 nm thick (Figs. 1c, 3c–e) and uses dz = 4, 6, 8 Å (Fig. 3b). The calibration is never tested on data with known counts, and no uncertainty on a count is given. The non-integer values in Fig. 3b run from 1.2 to 5.

**Literature.** Ref. [36] uses per-slice normalization and states that site-phase scatter limits detection [C-002].

**Alternatives.** The ratio also depends on cluster length, gaps within the cluster, depth, dose and partial occupancy.

**Standard practice.** Calibration matched to thickness, dose and dz, with scatter propagated to the count (P-3, P-5, P-26).

**Strongest reading.** In simulation, the Oi to apical ratio tracks cluster size; applied to experiment it gives a semi-quantitative ranking.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b,d; Fig. 3b,c–e; C-002
- **Would settle it:** calibration curves at the experimental thickness, dose and dz, with scatter, including clusters at other depths.
- **Summary:** Calibration does not match the experimental conditions and carries no uncertainty.

### C-07: counts from the Fig. 2d calibration

**Claim (verbatim).** "The number of Oi at each site is estimated according to the calibration in Fig. 2(d)." (p.4)

**Internal evidence.** Fig. 2d contains curves for dz = 5, 8 and 10 Å only. Fig. 3b reports counts from 4, 6 and 8 Å reconstructions. Only the 8 Å data can use a plotted curve.

**Literature.** Not needed.

**Alternatives.** Curves for 4 and 6 Å may exist in the unavailable supplement, or the legend of one figure may be wrong.

**Standard practice.** The curve used is shown for each dz (P-5, P-16).

**Strongest reading.** The 8 Å counts follow Fig. 2d, and the 8 Å points in Fig. 3b show the trend on their own by eye, so the statement holds for that series. 6 Å lies between plotted curves; 4 Å lies outside them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d legend against Fig. 3b legend
- **Would settle it:** the calibration curves for 4 and 6 Å, or a corrected legend.
- **Summary:** Holds for 8 Å; the 4 and 6 Å reconstructions have no shown calibration.

### C-08: similar correlations across dz

**Claim (verbatim).** "Reconstructing the same 4D-STEM dataset with dz = 4, 6, 8 Å yields similar correlations between doping and strain." (p.4)

**Internal evidence.** The three symbol sets in Fig. 3b overlap broadly. One common line is fitted; no per-dz fit or coefficient is given. The three sets are the same sites from the same data, so they are not independent points, although the single fit and its band appear to treat them together.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Separate fits; one point per site for inference (P-11, P-20).

**Strongest reading.** The trend is visible for each dz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** slope with uncertainty for each dz separately.
- **Summary:** Similarity is judged by eye; the sets are not independent.

### C-09: δ ≈ 0.005

**Claim (verbatim).** "MEP results suggest that δ ≈ 0.005 for this Sr2CuO3+δ film" (p.5, "Away from the interface")

**Internal evidence.** No derivation is given. Estimate from the paper's figures (speculative inputs flagged): Fig. 3a has about 33 marked sites in the upper four layers (8, 13, 5, 7). Filled symbols in Fig. 3b have a typical count near 2.2 (range about 1.2–3.6), giving about 73 O. Each layer row is about 8.85 nm long, about 25 Cu columns; with about 20 nm depth (Figs. 3c–e) and 3.9 Å repeat along the beam, about 51 Cu per column. Four layers hold about 4 × 25 × 51 ≈ 5100 Cu. δ ≈ 73/5100 ≈ 0.014. Top three layers only: 57/3800 ≈ 0.015. To give 0.005 the thickness would have to be near 55–60 nm, or the mean count near 0.75, below the smallest plotted value. The estimate counts one cluster per column, so it is if anything low.

**Literature.** Not needed.

**Alternatives.** A different region, thickness or counting rule, none stated.

**Standard practice.** State numerator, denominator and uncertainty (P-3, P-4, P-17).

**Strongest reading.** δ for the marked sites is of order 0.01. The value is used only for the comparison with oxidized films (p.5), which still holds at 0.015 (C-10), and it appears in neither abstract nor summary.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b, 3c–e depth axis
- **Would settle it:** the δ calculation: sites, counts, Cu columns, thickness.
- **Summary:** The paper's own sites and counts imply about three times the quoted value.

### C-10: small compared with annealed films

**Check.** Ref. [7] reports hole doping of 9–40% by interstitial O in the related Ba2-xSrxCuO3+δ, that is δ of about 0.05–0.2 [C-001]; ref. [38] (abstract) converts Sr2CuO3 to a superconducting tetragonal phase by ozone [C-004]. A value of 0.005 or 0.015 is below that range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ordering holds even with the larger δ implied by Fig. 3.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07
- Registry changes made in this phase: none
