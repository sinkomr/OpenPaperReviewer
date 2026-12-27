# 03 Scrutiny, group C: Electrical resistivity

### C-01: The offset grows from 1.4 to 2.2 µΩ cm between 147 and 300 K; the slope is 1.4 times bulk.

**Claim (verbatim).** "For the thermally evaporated Al film, the measured resistivity follows the bulk temperature dependence with an approximately constant upward offset [Fig. 4(c)]" (Sec. III.C, p.16-17)

**Internal evidence.** Fig. 4(c): film minus bulk is about 1.41 µΩ cm at 147 K and 2.14 at 300 K (+50%). Fitted slope 0.0160 µΩ cm/K against 0.0115 for the bulk curve. The dashed model exceeds the data by 31% at 147 K.

**Literature.** Not needed.

**Alternatives.** Matthiessen deviation in films, thermometry or contact drift.

**Standard practice.** Fit slope and intercept and state them (P-15, P-16).

**Consequence.** At 147-150 K the dashed model exceeds the data by about 30% for thermal Al and 38% for e-beam Al, but only about 13% for sputtered Al. So the paper's statement that the offset model works for thermal Al and adds error mainly for sputtered Al (Secs. III.C, III.E) does not follow in relative terms.

**Strongest reading.** Resistivity rises roughly linearly, more steeply than bulk.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** A table of rho(T) with the fitted slope against bulk.
- **Summary:** The offset grows from 1.4 to 2.2 µΩ cm between 147 and 300 K; the slope is 1.4 times bulk.

### C-02: E-beam Al rises at 1.9 times the bulk slope; it is the least parallel Al film.

**Claim (verbatim).** "The e-beam-evaporated Al film shows similar behavior." (Sec. III.C, p.17)

**Internal evidence.** Fig. 4(c): 3.96 µΩ cm at 150 K to 7.18 at 295 K, slope 0.0224 µΩ cm/K, 1.94 times bulk and slightly above the sputtered film's 0.0213. The dashed model is 38% above the data at 150 K.

**Literature.** Not needed.

**Alternatives.** None within the paper's own data.

**Standard practice.** Same as C-01.

**Strongest reading.** E-beam Al does not follow bulk plus a constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** As C-01.
- **Summary:** E-beam Al rises at 1.9 times the bulk slope; it is the least parallel Al film.

### C-03: The sputtered Al ratio runs from about 10 at 150 K to 4.9 at 300 K, not four.

**Check.** 10.2/1.00 = 10.2 at 150 K; 13.34/2.73 = 4.9 at 300 K (Fig. 4(c)). The statement holds only roughly, near room temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** State the temperature and ratio.
- **Summary:** The sputtered Al ratio runs from about 10 at 150 K to 4.9 at 300 K, not four.

### C-04: Non-parallel to bulk (slope 1.85 times), as stated, but not different from e-beam Al (1.94 times).

**Claim (verbatim).** "The sputtered Al film exhibits a markedly different temperature dependence." (Sec. III.C, p.17)

**Internal evidence.** Fig. 4(c): slopes 0.0213 (sputtered), 0.0224 (e-beam), 0.0160 (thermal), bulk 0.0115 µΩ cm/K. The sputtered film is non-parallel to bulk, but no more so than the e-beam film. What differs is its larger offset.

**Literature.** Not needed.

**Alternatives.** The visual impression comes from the dashed model line, anchored at 300 K, lying farther above some data sets than others.

**Standard practice.** Compare slopes numerically (P-15).

**Strongest reading.** Against bulk, the sputtered film's temperature dependence is indeed different: the next sentence says it is non-parallel to the bulk reference. It is not different from the other Al films; that error is counted under C-01 and C-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Slopes with uncertainties for all films.
- **Summary:** Non-parallel to bulk (slope 1.85 times), as stated, but not different from e-beam Al (1.94 times).

### C-05: Film slope 0.196 against bulk 0.182 µΩ cm/K, a ratio of 1.08.

**Check.** Read from the vector figure over 150-295 K. The offset is large (about 33 µΩ cm) and nearly constant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(c)
- **Summary:** Film slope 0.196 against bulk 0.182 µΩ cm/K, a ratio of 1.08.

### C-06: Ratio 13 at 150 K and 10 at 300 K; slope eight times bulk.

**Check.** Fig. 6(c): 81.7 and 139 µΩ cm against 6.19 and 13.49; slope 0.40 against 0.049 µΩ cm/K. The description matches the plot; its physical plausibility is C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(c)
- **Summary:** Ratio 13 at 150 K and 10 at 300 K; slope eight times bulk.

### C-07: The magnitude is plausible; the steep positive dρ/dT is not addressed and is unlike reported beta-Ta.

**Claim (verbatim).** "Such high resistivity is consistent with values reported for β-Ta-rich sputtered films prepared under comparable conditions." (Sec. III.C, p.18)

**Internal evidence.** The Ta film rises 70% from 150 to 300 K, +0.40 µΩ cm/K (about +2900 ppm/K at 300 K). The paper notes steepness but offers no account.

**Literature.** Sputtered beta-Ta films of thickness 25 nm and above are reported with negative temperature coefficient [C-004]. The Mooij correlation puts the coefficient near zero towards 150 µΩ cm, with negative values above; below 100 µΩ cm it is positive [C-003]. It is a correlation, not a strict limit, and is stated for residual resistivity.

**Alternatives.** A real mixed alpha/beta film; thermometry lag or contact drift in the probe station; oxidation or temperature-dependent contact resistance. Nothing shown (heating and cooling sweeps, reciprocal configurations, repeat) excludes these.

**Standard practice.** Report cooling and heating sweeps, reciprocity and a second sample (P-23, P-25).

**Strongest reading.** The 300 K value is within the range of high-resistivity Ta; the temperature dependence needs verification, and L_app(T) for Ta depends on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c); C-003; C-004
- **Would settle it:** Repeat rho(T) on the Ta film from 80 to 300 K, up and down, with reciprocity checks, plus XRD.
- **Summary:** The magnitude is plausible; the steep positive dρ/dT is not addressed and is unlike reported beta-Ta.

### C-08: With ρ_b λ constant, Eq. (8) predicts a film slope within a few percent of bulk, not 1.9 times.

**Claim (verbatim).** "The MS model is therefore used here only as a qualitative framework for interpreting the observed non-parallel temperature dependence" (Sec. III.C, p.17)

**Internal evidence.** Calculation from the paper's Eq. (8): with α ∝ λ ∝ 1/ρ_b and fixed D and R, dρ_f/dρ_b = 1.00, 1.03 and 1.06 at α = 0.1, 1 and 10. Eq. (9) becomes ρ_b plus a constant. So grain-boundary scattering in this model keeps curves parallel while the ratio ρ_f/ρ_b falls with T. The observed slopes are 1.85 (sputtered Al) and 8.2 (Ta) times bulk.

**Literature.** Ref. 5 is the model's source [C-017].

**Alternatives.** Temperature-dependent R or D, electron-phonon coupling changed by disorder, or measurement error.

**Standard practice.** Test the model numerically before invoking it (P-15).

**Strongest reading.** MS explains a falling ratio, not a non-parallel absolute curve.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (7)-(9), Fig. 4(c)
- **Would settle it:** Evaluate Eq. (8) with the measured bulk curve and compare slopes.
- **Summary:** With ρ_b λ constant, Eq. (8) predicts a film slope within a few percent of bulk, not 1.9 times.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
