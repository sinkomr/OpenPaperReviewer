# Scrutiny, group B: Full-field deformation (DIC)

### B-01: Localization in compression, uniformity in tension

**Claim (verbatim).** "Digital image correlation (DIC) was employed to capture deformation fields, revealing pronounced strain localization during compression, whereas a more homogeneous deformation was observed under tension" (Abstract)

**Internal evidence.** Fig. 5a shows bands with increments reaching the 0.06 colour-scale limit from a strain of 0.1 upwards; Fig. 5b shows increments mostly near the global 0.01. Fig. 4 displacement fields agree.

**Literature.** Compaction banding in compressed foams is well established; Tao et al. (2026) treat it as a known complication for open-cell foams [C-001].

**Alternatives.** DIC decorrelation could mimic high local strain, but the bands are spatially coherent and move between frames.

**Standard practice.** No DIC noise floor is reported (P-7), and the tension panels use a 0-0.02 scale against 0-0.06 in compression, so the visual contrast flatters tension. The difference is large enough to survive both.

**Strongest reading.** As written, for the 28 °C, 10⁻¹ s⁻¹ specimen shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. 6
- **Summary:** Bands in compression and near-uniform increments in tension are directly visible.

### B-02: Localization causes asymmetry

**Claim (verbatim).** "whereas a more homogeneous deformation was observed under tension, leading to nonlinear tension–compression asymmetry." (Abstract)

**Internal evidence.** The asymmetry (Figs. 7 and 8) and the difference in homogeneity (Fig. 5) are both shown. No measurement links one to the other causally. Sec. 3.4 itself attributes both to different cell-level mechanisms (ligament buckling and collapse against wall stretching).

**Literature.** Landauer et al. (2019) model non-localizing open-cell foams in compression and tension, so the two-mode response can be described without bands (abstract) [C-002].

**Alternatives.** Cell-wall buckling produces both the plateau and the bands; bands are then a companion of the asymmetry, not its cause.

**Standard practice.** A causal statement needs a test that separates the two (P-3).

**Strongest reading.** Compression localizes and tension does not, and the two stress responses differ; both follow from different microstructural mechanisms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7, 8; Sec. 3.4
- **Would settle it:** A comparison of the asymmetry in a strain range or specimen without localization, for example below 0.05 strain or with a unit-cell model.
- **Summary:** Both effects are seen, but localization is not shown to cause the asymmetry.

### B-03: Local increments far above global

**Claim (verbatim).** "Local strain increments can exceed global strain increments by over one order of magnitude, and compression deformation becomes more" (Sec. 6, p. 23)

**Internal evidence.** Sec. 3.2 says the maximum increments 'can exceed 0.06', six times the global 0.01. The Fig. 6 curves are drawn out to 0.12, but their density beyond 0.10 is indistinguishable from zero on the axis. Headline is set to no: the conclusion's substance is the temperature dependence (B-04), not this factor.

**Literature.** Koohbor et al. (2018), cited in the introduction for a similar factor, was not opened [C-007].

**Alternatives.** Correlation errors at band edges and speckle distortion produce isolated large gradients.

**Standard practice.** Extreme values need a stated noise floor and outlier rule (P-7); neither is given.

**Strongest reading.** Local increments reach several times the global increment, occasionally about ten times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; Fig. 6
- **Would settle it:** A static or rigid-translation DIC test at each temperature giving the strain noise, and the fraction of points above 0.10.
- **Summary:** Only a very small tail exceeds 0.10, with no DIC noise floor given.

### B-04: More heterogeneity at low temperature

**Claim (verbatim).** "The distributions of axial strain increments at low temperatures (−20 ◦ C and 0 ◦ C) exhibit more pronounced high-strain tails than those at higher temperatures." (Sec. 3.2, p. 9; Sec. 6)

**Internal evidence.** Fig. 6a-c: the −20 °C curves lie above the 28 and 50 °C curves beyond about 0.035 at all three rates. The 0 °C curve does so at 1 and 10⁻² s⁻¹ but nearly coincides with 28 °C at 10⁻¹ s⁻¹.

**Literature.** No outside check needed.

**Alternatives.** DIC noise could grow at low temperature (frost, window condensation, stiffer coating); the paper reports no coating damage but gives no noise floor. Specimen-to-specimen scatter is not excluded: one test per condition.

**Standard practice.** A heterogeneity comparison normally repeats specimens and reports one scalar with its spread (P-2). This is a caveat, not a reversal: the −20 °C separation recurs in three independent tests.

**Strongest reading.** As written for −20 °C; weaker for 0 °C.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-c
- **Summary:** Heavier low-temperature tails are visible at -20 °C for all rates and at 0 °C for two of three.

### B-05: No rate dependence of localization

**Claim (verbatim).** "No rate dependence of strain localization was observed over the two decades of strain rate considered" (Sec. 6, p. 23)

**Internal evidence.** Fig. 6d, −20 °C: the lowest-bin density is about 58, 36 and 63 at 1, 10⁻¹ and 10⁻² s⁻¹ (read ±2), and the mid-range (0.02-0.06) curves separate. Those low-strain differences exceed the temperature differences in Fig. 6b; the high-strain tails differ less between rates than between −20 and 50 °C. There is no monotonic order with rate. Sec. 3.2: 'one representative test' per condition.

**Literature.** No outside check needed.

**Alternatives.** Specimen scatter and band position on the imaged face can both hide and mimic a rate effect.

**Standard practice.** A null result needs replicates and a stated smallest detectable difference (P-2).

**Strongest reading.** No monotonic rate trend is visible in single tests.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6d; Sec. 3.2
- **Would settle it:** Three or more specimens per condition with a scalar localization metric and its scatter, compared across rates.
- **Summary:** One test per condition cannot establish a null; no consistent rate trend is what the data show.

### B-06: Localization set by polymer state

**Claim (verbatim).** "which indicates that the degree of localization is governed by the temperature-dependent state of the cell-wall polymer rather than by the loading rate." (Sec. 6, p. 23)

**Internal evidence.** The inference rests on the absence of a rate effect (B-05). Headline is set to no: it is an explanatory rider on the observation.

**Literature.** The paper's own shift factors (Fig. 3a inset) fall by about 0.17 decade per °C near 0-28 °C (reading ±0.03), so two decades of rate correspond to roughly 12 °C. If polymer viscoelastic state governs localization, rate should act like a temperature shift of that size; the 20 to 28 °C steps tested would swamp it.

**Alternatives.** Friction, specimen geometry, structural buckling load relative to strength, and DIC noise at low temperature.

**Standard practice.** A mechanism claim needs a test that discriminates (P-3).

**Strongest reading.** Localization tails differ between the low and high temperature groups.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset; Fig. 6
- **Would settle it:** Replicated DIC at temperature-rate pairs chosen to be equivalent under the measured shift factors.
- **Summary:** The mechanism is inferred, and rate-temperature equivalence argues against separating the two.

### B-07: Transition temperature

**Claim (verbatim).** "the distributions in Figure 6 indicate the presence of a transition temperature at which the deformation behavior of the foam changes substantially" (Sec. 3.2, p. 9)

**Internal evidence.** The data group into two sets at −20/0 and 28/50 °C (imperfectly at 10⁻¹ s⁻¹). Nothing lies between 0 and 28 °C.

**Literature.** No outside check needed.

**Alternatives.** A gradual change sampled at four points looks the same.

**Standard practice.** Locating a transition needs sampling inside the bracket (P-6).

**Strongest reading.** Behaviour differs between 0 and 28 °C in a way that may be gradual.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Distributions at several temperatures between 0 and 28 °C.
- **Summary:** Four temperatures only bracket a change; a sharp transition is not resolved.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
