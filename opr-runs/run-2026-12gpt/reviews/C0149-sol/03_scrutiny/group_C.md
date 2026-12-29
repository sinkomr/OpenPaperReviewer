# Group C scrutiny

### C-01: Setpoint proxy

**Claim (verbatim).** "normal-state conductance 1/𝑅𝑁 ~ 2.67 μS" (p. 12, Fig. 2 caption)

**Internal evidence.** 80 nA/30 mV=2.667 µS (Fig.2 caption). This averages the occupied window, of which the reported gaps occupy a third to half.

**Literature.** [C-019] checks junction resistance outside the gap.

**Alternatives.** Different orbitals in the window can give different low-energy transparencies at equal current.

**Standard practice.** P-16, P-26 require a local conductance reference for the normal-state label.

**Strongest reading.** The arithmetic gives a setpoint proxy for conductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12, Fig.2 caption; C-019
- **Would settle it:** Measure the normal-state differential map at the same heights.
- **Summary:** The arithmetic gives a setpoint proxy for conductance.

### C-02: Bond locations

**Claim (verbatim).** "maxima at nearest-neighbour Fe–Fe bond centres" (p. 3, introduction and junction)

**Internal evidence.** The square overlay in Fig.2a puts top Se on one lattice and Fig.2b has four bright regions on the connecting Fe square edges. Fig.2e resolves pronounced zero-bias peaks at the labelled bonds. From Fig.2f the Se repeat ~0.38 ±0.02 nm implies a Fe spacing 0.38/√2≈0.27 nm. A bond centre is ~0.135 nm from Fe, resolvable at several pixels per interval in Fig.3a. An even point response permits maxima between like atoms. At 2.67 µS Fig.1d suggests order 100 nS for strong coupling as observed.

**Literature.** [C-022, C-032] contextualize the film. [C-041] distinguishes sublattices and [C-045] concerns defects. None measures this offset.

**Alternatives.** Smooth drift can shift the overlay. Simultaneous lattice registration and repetition over the field constrain large shifts. Matrix weights may generate maxima at those very positions.

**Standard practice.** P-5, P-18, P-26 support the stated approximate registry. An independent defect anchor would sharpen placement.

**Strongest reading.** Visible maxima lie near the assigned bonds in the field shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4, Fig.2a,b,e; C-022; C-032; C-041; C-045
- **Summary:** Visible maxima lie near the assigned bonds in the field shown.

### C-03: Point spectra

**Claim (verbatim).** "the Josephson peak and dips are nearly absent at the Fe and Se sites" (p. 4, junction and imaging)

**Internal evidence.** In Fig.2e all site traces cluster near baseline around zero versus bond peaks of order 25–60 ±5 nS. Their finite peaks remain visible. The coloured bond curves differ in height and dip depth.

**Literature.** [C-019] separates subgap structures by position.

**Alternatives.** Uniform detector failure cannot explain the surviving side peaks.

**Standard practice.** P-9 and P-21 support selected-site contrast only.

**Strongest reading.** The selected Fe and Se spectra strongly suppress the central structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig.2e; C-019
- **Summary:** The selected Fe and Se spectra strongly suppress the central structure.

### C-04: Literal zeros

**Claim (verbatim).** "a periodic sequence of pronounced maxima and zero minima" (p. 4, junction and imaging)

**Internal evidence.** Fig.2f troughs read ~0 ±3 nS with 20 nS ticks. Fig.2b includes −2.2 nS on the scale. A positive square law without offset cannot generate negative values.

**Literature.** [C-013] gives a nonnegative ideal zero-bias pair contribution.

**Alternatives.** Noise, subtraction or residual current could all place a point near the axis.

**Standard practice.** P-3, P-11, P-21 require a floor for exact language.

**Strongest reading.** Multiple minima approach the plotted zero within reading resolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig.2f; C-013
- **Would settle it:** Publish repeated unsmoothed minima with calibrated background.
- **Summary:** Multiple minima approach the plotted zero within reading resolution.

### C-05: Low line

**Claim (verbatim).** "along the Fe–Se direction (orange line), the Josephson response is strongly suppressed and nearly zero." (p. 4, junction and imaging)

**Internal evidence.** Fig.2f spans over two Se repeats. Orange stays within ~5 nS of baseline against cyan maxima ~35–70 ±5 nS. The dip map offers an independent bias check in the same scan.

**Literature.** [C-015] allows directional suppression.

**Alternatives.** A selected path may emphasize contrast, but map b also shows repeated channels.

**Standard practice.** P-12 and P-21 permit the descriptive near-zero statement.

**Strongest reading.** The selected Fe–Se path has little peak response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig.2f; C-015
- **Summary:** The selected Fe–Se path has little peak response.

### C-06: Robust lines

**Claim (verbatim).** "robust nodal lines along the Fe–Se directions" (p. 3, introduction and junction)

**Internal evidence.** Fig.2b has dark tracks through multiple cells, with matching registration in c and the rotated detail of Fig.3a. Suppression along both diagonals is compatible with mirrors exchanging x and y bonds. The arrows in b are parallel displaced cuts as captioned. For a smooth odd amplitude at a mirror the measured square should rise quadratically transverse to it. A 70 nS crest and a 5 nS residual imply amplitude ratio √(5/70)=0.27 under p.16. Even this strong contrast allows appreciable residual coupling. This estimates the accessible scale. A statistical bound needs repeat noise data. p.4 cites absent repeat maps.

**Literature.** [C-015] illustrates ideal lines. [C-041] gives reason to check sublattice dependence.

**Alternatives.** The lattice argues against arbitrary scan stripes. Position-dependent sensitivity could follow the same lattice. The dip channel shares those weights.

**Standard practice.** P-4, P-20, P-22 and P-26 require repeat registrations with tip counts to infer robustness across measurements.

**Strongest reading.** A lattice-aligned network of deep minima is resolved within the supplied field. Reproducible zeros across tips remain open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig.2b,f and Supplementary Fig.4; C-015; C-041
- **Would settle it:** Provide Supplementary Fig.4 with per-tip residuals and registration errors.
- **Summary:** A lattice-aligned network of deep minima is resolved within the supplied field. Reproducible zeros across tips remain open.

### C-07: Unequal lobes

**Claim (verbatim).** "which may reflect either tip-dependent tunnelling details or intrinsic symmetry breaking" (p. 4, junction and imaging)

**Internal evidence.** Fig.2f gives a peak ratio around two. p.4 qualifies the attribution.

**Literature.** [C-015] explicitly includes filtering, [C-041] describes distinct local spectra.

**Alternatives.** Local defects and height can also vary. The text proposes possibilities.

**Standard practice.** P-8, P-27 leave both possibilities open.

**Strongest reading.** The intensity variation plausibly depends on the junction or sample symmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig.2 and Supplementary Fig.4; C-015; C-041
- **Summary:** The intensity variation plausibly depends on the junction or sample symmetry.

### C-08: Dip inversion

**Claim (verbatim).** "exhibits approximately reversed contrast relative to 𝑔0 (𝒓)" (p. 5, control and origin)

**Internal evidence.** Fig.2c dark spots align with b bright spots. Negative conductance grows in magnitude where positive peaks grow.

**Literature.** [C-013] Eq.2 predicts opposite derivative signs.

**Alternatives.** A shared gain factor also inverts a negative trace. This leaves the descriptive relation intact.

**Standard practice.** P-18 and P-19 distinguish simultaneous channels from repeats.

**Strongest reading.** The dip map approximately reverses the central contrast.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Fig.2c; C-013
- **Summary:** The dip map approximately reverses the central contrast.

### C-09: Finite-bias texture

**Claim (verbatim).** "The Josephson and Andreev responses thus exhibit similar spatial patterns within the unit cell." (p. 5, control and origin)

**Internal evidence.** Fig.2d shows many corresponding maxima and dark rows. In e the weakest central sites retain finite side peaks, so the correspondence is qualitative.

**Literature.** [C-042] addresses spectral processes without predicting this texture.

**Alternatives.** Changing transparency accounts for similarity as well as interference could.

**Standard practice.** P-18, P-19, P-26 support resemblance.

**Strongest reading.** Both bias channels favor similar bonds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Fig.2b,d,e; C-042
- **Summary:** Both bias channels favor similar bonds.

### C-10: Finite reference

**Claim (verbatim).** "The corresponding line profiles remain finite with no nodal minima" (p. 5, control and origin)

**Internal evidence.** Fig.2i stays about 35–47 ±3 nS. Fig.2h shows isolated dark areas but no connected nulls across the cuts. Its motif differs visibly from b.

**Literature.** [C-051] supplies bands only.

**Alternatives.** Other paths could differ. This claim explicitly names the displayed profiles.

**Standard practice.** P-6, P-17, P-19 give 10 nA/5 mV=2 µS for this separate sample.

**Strongest reading.** Both reference cuts stay finite.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Fig.2i; C-051
- **Summary:** Both reference cuts stay finite.

### C-11: Reach of control

**Claim (verbatim).** "This result rules out a generic modulation imposed by the superconducting tip, atomic corrugation or the vacuum tunnelling geometry" (p. 5, control and origin)

**Internal evidence.** Same configuration and visible corrugation test an obligatory lattice artefact. The conductance ratio squared (2/2.67)²≈0.56 and the energy windows differ sixfold.

**Literature.** [C-019] checks parking dependence within a material.

**Alternatives.** A fixed instrumental grid is disfavoured. A common height law acting on different orbital spectra remains possible.

**Standard practice.** P-6, P-8 and P-26 need a within-sample test for broader exclusion.

**Strongest reading.** A material-independent requirement for dark lines is disfavoured. Junction-dependent modulation survives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig.2g–i; C-019
- **Would settle it:** Repeat at several feedback heights with one apex on the same FeSe cell.
- **Summary:** A material-independent requirement for dark lines is disfavoured. Junction-dependent modulation survives.

### C-12: Intrinsic assignment

**Claim (verbatim).** "identifies the nodal Josephson pattern as an intrinsic property of monolayer FeSe." (p. 5, control and origin)

**Internal evidence.** FeSe and NbSe2 contours differ despite the control. Fig.2d also loses signal along the same directions. Fig.1 varies transparency at one point.

**Literature.** [C-015] explicitly includes intervening layers. [C-019] varies parking.

**Alternatives.** A uniform background cannot pick Fe–Se lines. A sample-specific vacuum projection can. Equal integrated currents do not fix a single orbital channel.

**Standard practice.** P-8, P-13, P-27 require a junction-sensitive control for an intrinsic phase inference.

**Strongest reading.** The pattern is specific to the measured FeSe junction. Its attribution to the condensate alone needs more evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, Fig.2; C-015; C-019
- **Would settle it:** Map the contrast versus height with independent apex preparations and a measured local transmission reference.
- **Summary:** The pattern is specific to the measured FeSe junction. Its attribution to the condensate alone needs more evidence.

## Group C summary

- Verdicts: 5 Partially Supported, 7 Supported
- Claims that other groups depend on: C-02, C-05, C-06, C-10
- Registry changes made in this phase: none
