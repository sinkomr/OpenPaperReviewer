# Group C: Threshold and force

### C-01: threshold-like rise and plateau

**Claim (verbatim).** "The mean upstream velocity exhibits a threshold-like increase before reaching a plateau" (Abstract)

**Internal evidence.** Fig. 2A: ⟨vx⟩ ≈ 0 up to ~10 µm/s, about 0.1-0.2 near 2-5×10² µm/s, then 0.1-0.8 above 10³ µm/s. The rise is gradual, over about a decade, which 'threshold-like' allows. Above 10³ µm/s the scatter is large (two open points near 0.05-0.1 at 2-4×10⁴), so the plateau is a description, not a tight measurement.

**Literature.** None needed.

**Alternatives.** A smooth saturating response with no threshold would also fit; the paper's words do not exclude it.

**Standard practice.** Meaning of the error bars and number of cells are missing (P-2, P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A
- **Summary:** Mean vx rises between about 10² and 1.5×10³ µm/s and then scatters about a level value.

### C-02: transition position

**Claim (verbatim).** "The transition, centered around ũ ≃ 102 µm/s" (p. 3)

**Internal evidence.** The text prints 10² µm/s (superscript lost in extraction). With U = 238 and σU = 500 µm/s, the Eq. 7 ratio is 0.11 at ũ = 100 µm/s, 0.50 at 442 µm/s and 0.99 at 1.5×10³ µm/s. The same page gives U = 238 and ⟨Ui⟩ = 499 µm/s.

**Literature.** None needed.

**Alternatives.** The sentence may mean the onset, not the centre.

**Standard practice.** P-8.

**Strongest reading.** The onset is near 10² µm/s and the midpoint near 4×10² µm/s. The force estimate uses the fit, so it is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 7 and fit values; paper: Fig. 2A
- **Would settle it:** Quote the fitted median.
- **Summary:** The paper’s own fit puts the midpoint near 440 µm/s; at 100 µm/s it is about 11% of the plateau.

### C-03: population-model fit

**Claim (verbatim).** "A best fit of Eq. (7) to the experimental data yields V = 0.37 ± 0.03 µm/s, U = 238 ± 100 µm/s, and σU = 500±200 µm/s." (p. 3)

**Internal evidence.** Eqs. 7 and 8 are correct for a Gaussian truncated at zero; ⟨Ui⟩ recomputes to 498.8 µm/s. The curve follows the data. σU is twice U, so the threshold distribution is very broad and largely set by the truncation. Which points are fitted and how is not said, and the two heights differ at mid-range (A-03).

**Literature.** Model is the paper's own.

**Alternatives.** Any saturating sigmoid would likely fit these data as well; the fit does not show that cells have individual step thresholds, which the paper offers only as a possibility.

**Standard practice.** P-2, P-6.

**Strongest reading.** V ≈ 0.37 µm/s summarises the plateau; U and σU are rough scales, subject to the abscissa question (A-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A; paper: Eqs. 5-7
- **Would settle it:** State the fitted points and weights; fit each H separately and compare with a no-threshold saturating form.
- **Summary:** The curve describes the trend, but data used, weighting and the meaning of the uncertainties are not given.

### C-04: characteristic load of about 20 pN

**Claim (verbatim).** "with a characteristic hydrodynamic load of approximately 20 pN" (Abstract; p. 3, Eq. 9)

**Internal evidence.** 6πηRU with η = 1 mPa·s, R = 5 µm, U = 238 µm/s gives 22.4 pN, and ⟨Ui⟩ = 499 µm/s gives 47.0 pN: the arithmetic is right. The abstract quotes only the first. The ± 9 pN carries only U's uncertainty, not R's. Eq. 9 is drag in unbounded fluid. For a sphere held on a wall in shear the force is 1.7005 × 6πηaγ̇h at contact [C-004]. With ũ ≈ 0.93 γ̇R at H = 100 µm, the factor on Eq. 9 is about 1.8, giving about 41 pN (from U) and 86 pN (from ⟨Ui⟩), before the shear torque on the contact. The abscissa question (A-01) could lower values by up to 1.5.

**Literature.** [C-004] gives the contact value of the shear-drag coefficient, citing Goldman et al., which was not opened.

**Alternatives.** Cells are not rigid spheres touching the wall; a gap or cilia drag changes the number by factors of order one.

**Standard practice.** P-11: include the wall correction and state the uncertainty in R.

**Strongest reading.** The load at the transition is of order tens of pN, about 2×10¹ to 10² pN.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 9; C-004; paper: Fig. 2A
- **Would settle it:** Eq. 9 with a near-wall shear-drag coefficient and a stated statistic, after A-01 is resolved.
- **Summary:** Only an order of magnitude of tens of pN is established: statistic, wall drag and abscissa each move it.

### C-05: comparable to adhesion forces

**Claim (verbatim).** "comparable to the forces involved in cilia-mediated surface adhesion." (Abstract)

**Internal evidence.** p. 3 states the estimates are 'approximately two orders of magnitude smaller than the ciliary detachment forces of 1–3 nN' [28], and comparable to the gliding force of [30] and the beating force of [19]. The Discussion says 'forces involved in ciliary adhesion during gliding [30]'.

**Literature.** [30] reports a ≈20 pN threshold for gliding displacement [C-002], a motor force, not an adhesion strength. [28] was not opened [C-006].

**Alternatives.** Tangential peeling of a cilium may need far less force than normal pull-off; the paper does not argue or measure this.

**Standard practice.** P-7.

**Strongest reading.** The load is comparable to forces reported for gliding traction and ciliary beating, not to the measured adhesion forces the paper itself quotes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; C-002
- **Would settle it:** Reword to gliding traction force, or measure tangential detachment forces.
- **Summary:** The load matches a gliding motor-force threshold, but the paper says adhesion forces are 100 times larger.

### C-06: far below detachment forces

**Check.** 1-3 nN over 22-47 pN is a factor of 20-140, so 'approximately two orders' is loose but fair. The source value could not be checked [C-006].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** The text of [28].
- **Summary:** The cited source could not be opened.

### C-07: comparable to gliding and swimming forces

**Check.** [C-002] reports a gliding threshold of about 20 pN, and [C-001] 26 ± 5 pN for beating. 'Farez' is a misspelling of Fares.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-001
- **Summary:** The source reports a ≈20 pN gliding threshold; the 26 ± 5 pN beating value is also confirmed.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05
- Registry changes made in this phase: none
