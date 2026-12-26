# Phase 3: Group D, Cooldown results

### D-01: Three transitions

**Claim (verbatim).** "Distinct superconducting transitions were observed near the expected critical temperatures of Nb3 Sn, pure niobium, and aluminum." (Abstract; Sec. V A, Fig. 6, Table IV)

**Internal evidence.** Fig. 6 shows steps beginning near 19, 7.4 and 1.2 K in several modes, with loaded as well as unloaded Q changing. The middle step is about 2 K below niobium’s 9.2 K, which the authors attribute to the rod lagging the cavity thermometer.

**Literature.** Godeke [C-004] puts the Nb3Sn maximum Tc at 18.3 K.

**Alternatives.** The NbTi output lines also go superconducting near 9 K; that would change transmitted amplitude and baselines rather than a linewidth, and the field ramp separately removes a loss near niobium’s critical fields.

**Standard practice.** P-8: rod thermometry is absent.

**Strongest reading.** As written, with "near" covering offsets of up to about 2 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Table IV, Fig. 9
- **Summary:** Three sharp Q steps are plain in Fig. 6; the niobium assignment is supported by the field response, despite a 2 K offset.

### D-02: Early onset of the Nb3Sn step

**Claim (verbatim).** "begins slightly above its expected critical temperature, likely due to variation in said critical temperature with the exact stoichiometry and thickness of the coating" (Sec. V A, p. 9)

**Internal evidence.** The paper argues the rod is warmer than the cavity thermometer during cooling; the rod was then at or above 19.2 K at onset. S-parameters were taken only every 10 minutes and the whole transition lasted 0.3 h, about two scans, while temperature fell quickly.

**Literature.** Godeke [C-004]: maximum Tc 18.3 K, at the Sn-rich limit.

**Alternatives.** Timestamp mismatch between temperature (20 s) and VNA (10 min) records; thermometer calibration at high temperature.

**Standard practice.** P-8.

**Strongest reading.** The onset is consistent with 18 K within an unquantified temperature or timing error.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; paper: Table IV, p. 6
- **Would settle it:** Time-aligned temperature and sweep records for the 16-20 K window.
- **Summary:** Nb3Sn Tc does not exceed about 18.3 K at any composition, so a 19.2 K onset with a lagging rod points to thermometry or timing.

### D-03: Improvement factors through the niobium transitions

**Claim (verbatim).** "The TM010 mode exhibited a factors of improvement in quality factor of 1.86 and 2.87 through the two niobium transitions" (Abstract; Table V)

**Internal evidence.** 12260/6590 = 1.860; 18900/6590 = 2.868. The second is cumulative: the niobium step alone is 1.54.

**Literature.** Not needed.

**Alternatives.** Coupling change: the loaded Q also rises at both steps, so the factors are not an artefact of the β correction.

**Standard practice.** P-9: statistical errors only.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table V, Fig. 6
- **Summary:** Recomputed 1.86 and 2.87 from Table V; both are cumulative from the all-normal state.

### D-04: Which modes gained least

**Claim (verbatim).** "whereas the two highest-frequency modes, TM012 and TE111 , see a small decrease (factor 0.94) and a very slight increase (factor 1.09)" (Sec. V A, p. 11)

**Internal evidence.** Table I: TE111 5.69, TE110 5.82, TM012 5.90 GHz. Table V: TE111 2.17, TE110 0.94, TM012 1.09. The "initial jump then drop" described next is that of TM012; TE110 shows the drop but no initial jump in Fig. 6.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** TE110 and TM012 gained little at the Nb3Sn step.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables I, V; Fig. 6
- **Would settle it:** Correct the labels throughout Sec. V.
- **Summary:** The two highest modes are TE110 and TM012; 0.94 belongs to TE110, not TE111.

### D-05: Mode dependence explained by geometry

**Claim (verbatim).** "This aligns well with the geometric factor predictions of Table II, with these two higher order modes having the largest tuning rod geometric factors." (Sec. V A, p. 12)

**Internal evidence.** Predicted factor (rod resistance from 46.7 mΩ to zero, cavity 16.8 mΩ, copper tabs): TM010 2.95, TM011 2.80, TE111 3.17, TE110 2.78, TM012 2.98. Observed: 1.86, 2.17, 2.17, 0.94, 1.09. The model also misses the normal state (TE110 predicted 5,600, measured 1,930). The aluminium resistance implied by the Al step differs by mode: 11, 57, 29, 20 and 42 mΩ for the five modes in that order, which one surface at nearby frequencies cannot have.

**Literature.** Not needed.

**Alternatives.** Extra mode-dependent loss (seam, antennas, mounting, coupling to a spurious resonance) or misidentified modes; none is tested.

**Standard practice.** P-5, P-10.

**Strongest reading.** TE110 and TM012 gain less than the others at the Nb3Sn step, for a reason not yet identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables II, III, V
- **Would settle it:** Field-resolved simulation including seam, ends and antennas, tested against the normal-state Q of all five modes.
- **Summary:** Table II predicts nearly the same gain for every mode (2.8 to 3.2), not 0.94 against 2.17; the loss model misses something large.

### D-06: Cause of the Q dip near 10 K

**Claim (verbatim).** "The most probable cause is proximity interactions between thinner regions of the Nb3 Sn coating and the Nb bulk" (Sec. V A, p. 11)

**Internal evidence.** The dip is real in Fig. 6 (TE110 to about 1,650 near 11 K). No estimate of a proximity contribution is given.

**Literature.** None offered.

**Alternatives.** Temperature-dependent normal-state niobium resistivity, thermal transient (raised by the authors), a mode crossing.

**Standard practice.** Alternatives tested by measurement.

**Strongest reading.** A reproducible-looking dip of unknown origin, seen once.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. V A
- **Would settle it:** Repeat cooldown with rod thermometry and slow sweep through 7-12 K, or a rod without the defect.
- **Summary:** No measurement or calculation distinguishes a proximity effect from other causes.

### D-07: Rod resistance and comparison with copper

**Claim (verbatim).** "one can estimate that Rrod = 2.68 mΩ, 16% that of aluminum, and 79% that of copper at cryogenic temperatures." (Sec. V A, p. 11; Abstract; Sec. VI)

**Internal evidence.** Method reproduced: 1/12260 = 16.8 mΩ/237 + Rrod/327 + 3.38 mΩ/1355 gives 2.68 mΩ. It is a small difference of large terms: G of the cavity is quoted to 18%, so the cavity term alone is uncertain by more than the whole rod term, and no error is given. With the square-root scaling (C-03) it gives 5.4 mΩ. The data fix the aluminium term directly: the loss removed at the Al transition is 1/18900 - 1/163000 = 4.68e-5, independent of any cavity G (R about 11 mΩ). Using it, the rod in the Nb3Sn-only state has R = 327 × (8.157e-5 - 4.678e-5 - 0.249e-5) = 10.6 mΩ (±1.9 from the rod G), 3.1 times copper. After the niobium step the same subtraction gives 1.2 mΩ (0.35 of copper). This assumes the loss removed at the Al transition is the same at 10 K (normal alloy resistance is temperature-independent there) and copper tabs as modelled.

**Literature.** No outside source needed.

**Alternatives.** Extra loss that vanishes with the aluminium transition does not change the result, since the subtraction removes whatever it is. Larger tab loss lowers the rod value slightly (tab term doubled: 9.8 mΩ).

**Standard practice.** P-7, P-9, P-10, P-12.

**Strongest reading.** At zero field, with rod and cavity superconducting, the rod is less lossy than copper (at most about 2 mΩ from 1/163000); while niobium is still normal it is about three times more lossy than copper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables II, V; Eq. 10
- **Would settle it:** Report Rrod from state differences with errors, for the Nb3Sn-only and all-superconducting states, or measure the rod in a host cavity of known loss.
- **Summary:** The paper's own Al transition shows the assumed aluminium value is too high; the rod was about 3 times copper in that state, and below copper only after niobium turns superconducting.

### D-08: Q above the model ceiling

**Claim (verbatim).** "this is unsurprising given our geometric factor model does not account for the thin or exposed regions of pure niobium that could be present." (Sec. V A, p. 12)

**Internal evidence.** Table III’s 13,600 is the Q with a lossless rod. Measuring 18,900 means total loss is below the assumed cavity-plus-tab loss: R(Al) must be at most 237 × (1/18900 - 3.38e-3/1355) = 11.9 mΩ (scales with the cavity G). Niobium regions can only lower Q. The superconducting-niobium state lowers rod loss but not below zero.

**Literature.** Not needed.

**Alternatives.** A cavity G higher than simulated (18,900 needs about 1.4 times 237, above the +1σ value of 279); either way the fault is in the cavity term, not the niobium.

**Standard practice.** P-3, P-5.

**Strongest reading.** The model over-predicts loss in this state.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables II, III, V
- **Would settle it:** Redo Table III with an in-situ aluminium resistance.
- **Summary:** Exposed niobium adds loss and cannot lift Q above the zero-rod-loss ceiling; the excess shows the assumed aluminium resistance is too high.

### D-09: Shortfall in the fully superconducting state

**Check.** The estimate omits coating residual resistance and depends almost entirely on the assumed tab resistance, so a measured value 2.3 times lower is unremarkable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables III, V
- **Summary:** 163,000 against 3.8e5 is explicable by residual and tab losses the estimate omits or poorly knows.

### D-10: Effect of niobium transition: defects or flux penetration

**Claim (verbatim).** "This transition could imply either the presence of imperfections (scratches, thinner regions, etc.) in the tuning rod coating or a higher amount of flux penetration between the two layers than expected." (Sec. V A, p. 10)

**Internal evidence.** With the in-situ aluminium term (D-07) rod resistance falls from about 10.6 to 1.2 mΩ at this step. Against 57 mΩ for normal niobium (C-04) that suggests roughly a sixth of the H²-weighted rod surface behaves as niobium (estimate).

**Literature.** Not needed.

**Alternatives.** Residual flux expulsion (D-11), which is too small.

**Standard practice.** P-3.

**Strongest reading.** As written, as a possibility; imperfections are favoured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table V, Sec. II A
- **Summary:** A 3 µm coating should screen the substrate, so a large loss change at niobium’s transition implies RF access to niobium; no inspection localises it.

### D-11: Residual-flux explanation

**Claim (verbatim).** "it is possible this observed transition is due to the dispelling of residual flux in the Nb3 Sn coating by means of the Meissner effect of the niobium substrate" (Sec. V A, p. 11; Sec. VI)

**Internal evidence.** The step needs a rod-loss change of several milliohms (D-07).

**Literature.** Estimate R ≈ Rn × B/Bc2 = 56 mΩ × 50 µT / 30 T ≈ 90 nΩ (assumes a 50 µT field, all flux trapped and fully depinned; 10 mT of remanence would give about 20 µΩ, still far too small). Niobium trapped-flux sensitivity of a few nΩ/µT [C-007] gives the same order.

**Alternatives.** Exposed or thinly covered niobium.

**Standard practice.** P-5: order-of-magnitude check.

**Strongest reading.** Not a viable explanation unless the trapped field were of order a tesla.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-007; paper: Table V
- **Would settle it:** An estimate of the background field and the trapped-flux loss it would cause, or a zero-field-cooled repeat.
- **Summary:** Trapped-flux loss at ambient-size fields is of order 100 nΩ, about five orders below the milliohm change to be explained.

### D-12: Q after the aluminium transition

**Check.** Table V and Fig. 6 agree; point scatter in Fig. 6 is about ±10%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table V
- **Summary:** Matches Table V and Fig. 6.

### D-13: Uncertainty of improvement ratios

**Claim (verbatim).** "the factor improvement vs. the no SC material state Q/Qi" (Table V caption, p. 12)

**Internal evidence.** Quadrature gives 1.86±0.024 (printed ±0.01), 24.7±0.7 (±0.3), 19.54±0.30 (±0.03), 35.2±0.6 (±0.2), 29.8±0.5 (±0.1). Table VII prints ±0.02 to ±0.03 for the same Nb3Sn ratios. The central values all recompute.

**Literature.** Not needed.

**Alternatives.** Correlated numerator and denominator errors, which the fit-window method does not suggest.

**Standard practice.** P-9.

**Strongest reading.** Central values are right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables V, VII
- **Would settle it:** Propagate both Q errors in quadrature.
- **Summary:** Several ratio errors are about half to a twentieth of what the tabulated Q errors propagate to, and differ from Table VII.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
