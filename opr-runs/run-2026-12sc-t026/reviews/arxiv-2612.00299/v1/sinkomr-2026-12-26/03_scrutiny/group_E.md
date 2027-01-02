# Group E: Cut performance and significance

Notation: f = integrated passage fraction, A = bulk acceptance, R = surface rejection. For any one set of events with a fraction p inside the fiducial square, f = pA + (1 - p)(1 - R). Methods compared at the same f on the same events share p, so higher A forces higher R.

Values from Fig. 7 (embedded image, ±0.01).

| | 0 V | 100 V, 1 e-h | 2 e-h | 3 e-h |
|---|---|---|---|---|
| Analytic R at f=0.2 | 0.95 | 0.92 | 0.94 | 0.95 |
| Analytic R at f=0.5 | 0.80 | 0.76 | 0.80 | 0.81 |
| Analytic A at f=0.2 | 0.69 | 0.68 | 0.77 | 0.78 |
| Analytic A at f=0.5 | 0.72 | 0.76 | 0.79 | 0.80 |

### E-01: ML better than analytic at 0 V

**Claim (verbatim).** "the ML-based fiducial cut demonstrates enhanced bulk acceptance and surface rejection efficiency, the latter mostly near the detector edges, compared to the analytically derived methods in the 0 V data." (VII)

**Internal evidence.** At 0 V the ML acceptance is higher by about 0.05 for f of 0.2-0.7 and rejection is equal there and higher above f ≈ 0.6. No uncertainties. From the identity, the implied p differs between the two methods at f = 0.5 (about 0.58 analytic, 0.52 ML), so they may not be on identical events (P-17).

**Alternatives.** A difference in event sample rather than in method.

**Standard practice.** Same held-out events for both.

**Strongest reading.** The ML curves lie on or above the analytic ones at 0 V by a few points; the like-for-like basis is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 19
- **Would settle it:** Both cuts on one test set with bootstrap bands.
- **Summary:** A small advantage is plotted, but the two methods may not share an event set.

### E-02: ML superior rejection at high signal-to-noise

**Claim (verbatim).** "It also achieves superior surface rejection efficiency when the signal-to-noise ratio is high, as is the case for the higher quantized charge peaks." (VII)

**Internal evidence.** For the 3 e-h peak the ML curve has higher R but lower A than the analytic one: at f = 0.64, R = 0.68 against 0.61 and A = 0.72 against 0.79. On one event set this is impossible. The analytic point implies p = 0.63 (≈ f, as expected); the ML point implies p = 0.80.

**Alternatives.** Different event samples, a different weighting of f against that of A and R (per pixel or per event), or a plotting error. App. C picks each ML point where the passage fraction equals the fractional area of the square, which if events are uniform should give p = f; the analytic points do, the ML point does not. Section VII says ML was evaluated on the complete 100 V data set.

**Standard practice.** (P-17).

**Strongest reading.** The plotted comparison cannot be interpreted as it stands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 and the definitions in VII
- **Would settle it:** The counts of inside and outside events passing and failing, for both methods, at a few values of f.
- **Summary:** The higher rejection comes with lower acceptance at equal passage fraction, which one event sample cannot produce.

### E-03: ML degraded on the full 100 V data

**Claim (verbatim).** "the ML-based selection shows reduced bulk acceptance and surface rejection for the full 100 V dataset." (VII)

**Internal evidence.** In Fig. 19 (100 V, all peaks) ML acceptance is below analytic for f of about 0.35-0.7, but ML rejection is equal or slightly higher, not reduced. Fig. 7 likewise shows ML rejection at or above analytic.

**Alternatives.** As E-02: the curves may not be on a common event set.

**Standard practice.** (P-17).

**Strongest reading.** ML acceptance is lower at 100 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 19
- **Would settle it:** The same counts as for E-02.
- **Summary:** Acceptance is lower; rejection is not.

### E-04: train-test shift as the cause

**Check.** Fig. 10 shows the drift and training used only the first period. No evaluation on the first period alone is given, so the cause is not tested; the paper itself defers retraining to future work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: VII, App. C, Fig. 10
- **Would settle it:** The ML curves on held-out pre-drift data only.
- **Summary:** The explanation is untested.

### E-05: rejection and acceptance constant to 50%

**Claim (verbatim).** "both the bulk acceptance and surface rejection efficiency stay approximately constant out to integrated passage fractions of ∼50%" (VII)

**Internal evidence.** Rejection is not constant. Analytic R falls from 0.92-0.95 at f = 0.2 to 0.76-0.81 at f = 0.5, so the leaked fraction of outside events (1 - R) grows from 5-8% to 19-24%, a factor of 3 to 4. Acceptance is roughly level between f = 0.2 and 0.5 but climbs from zero below that.

**Alternatives.** None; this is a reading of the figure.

**Standard practice.** (P-10).

**Strongest reading.** Acceptance is 0.68-0.80 for f between 0.2 and 0.5; rejection declines steadily.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Nothing further; the figure decides it.
- **Summary:** Surface leakage rises three- to fourfold between passage fractions 0.2 and 0.5.

### E-06: 2.5 times the exposure

**Claim (verbatim).** "increasing the effective dark matter search exposure by a factor of ∼2.5 relative to the conventional approach." (VII)

**Internal evidence.** 2.5 is the ratio 50%/20% of passage fractions. Accepted inside events scale as f·A, which gives 2.6-2.8 between those points for the analytic curves, so the raw event gain is about right. The "conventional" 4 mm square comes from one example cut value (0.83), drawn to split the two populations in Fig. 5; a 4 mm square is 16% of the area, not 20%. "Effective" exposure for a search also depends on background passing the cut (E-10), which the factor ignores.

**Literature.** None.

**Alternatives.** The gain is a choice of operating point: a partition cut can be loosened along the analytic curve without position truth.

**Standard practice.** A figure of merit (signal/√background or a projected limit) for a stated background distribution (P-7). For a background spread uniformly outside the square, leaked events (1 - R)(1 - f) rise from about 4% to 10% of all events at 0 V, so signal/background stays similar while absolute background more than doubles; other background distributions give other answers.

**Strongest reading.** Relative to one example 4 mm cut, a 7 mm square accepts about 2.5 times more inside events.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-10
- **Basis:** paper: Figs. 5, 7
- **Would settle it:** A sensitivity figure of merit for a stated background at both cut settings.
- **Summary:** About 2.5 times more accepted events relative to an example cut, not a demonstrated gain in sensitivity.

### E-10: no loss of background rejection

**Claim (verbatim).** "the MEMS-informed cuts enable a significantly more permissive fiducial selection without sacrificing background rejection" (VII)

**Internal evidence.** Fig. 7 shows rejection falling from 0.92-0.95 at f = 0.2 to 0.76-0.81 at f = 0.5 (E-05), so 3-4 times as large a fraction of outside events passes. The text's argument that different methods give similar rejection at the same cut does not compare the two cut settings. The paper's case is edge-localized backgrounds, and the figure can bound that. Take the region outside the 7 mm square (half the area). At f = 0.5 the analytic cut leaks 1 − R = 19-24% of it. At f = 0.2 all leakage outside the 4.5 mm square is (1 − R) × 0.8 = 4-6% of events, so at most 8-13% of that region. The cuts are nested thresholds, so leakage from the same edge region grows by at least about 1.9-2.5 times (reviewer calculation, uniform events).

**Literature.** None.

**Alternatives.** A much narrower edge ring might leak little at both settings; the paper does not show it.

**Standard practice.** Leakage from a fixed background region (P-7).

**Strongest reading.** Different cut methods reject similarly at a given f; loosening f costs rejection.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: Fig. 7
- **Would settle it:** Leakage from a fixed edge ring at both settings.
- **Summary:** The paper's own rejection metric drops substantially for the looser cut.

### E-07: framework that maximizes effective exposure

**Claim (verbatim).** "By comparing multiple fiducial selection methods based on signal acceptance and surface-event rejection, we establish an optimization framework that maximizes effective exposure for future dark matter searches." (Abstract)

**Internal evidence.** Figs. 7 and 19 compare four cuts, and VII says how to pick an operating point for a known background volume. VII gives a selection rule (take the cut with the highest surface rejection at the excluded volume a known background occupies), but no exposure or sensitivity metric is maximized and none is computed for a background model. "Surface" here means lateral position: all calibration events come from LED photons absorbed near the illuminated face, so rejection of events at the faces or in depth is not measured (P-18).

**Alternatives.** None needed.

**Standard practice.** Figure of merit with a background model.

**Strongest reading.** A position-labelled way to compare lateral fiducial cuts by acceptance and rejection.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: VII, Figs. 7, 19
- **Would settle it:** An optimisation of a stated sensitivity metric, plus a statement of which surfaces the cuts address.
- **Summary:** It compares lateral cuts; it does not maximize exposure or test face-surface rejection.

### E-08: no dependence on knowledge of bulk events

**Claim (verbatim).** "This removes the dependence on knowledge of bulk events to understand cut efficiencies" (VI)

**Internal evidence.** The labels are beam positions of optical photons at one face. Science events such as recoils in the volume deposit energy at all depths, and their phonon partition may differ. The paper shows no comparison with bulk events.

**Alternatives.** None.

**Standard practice.** Validate transfer with a bulk source or simulation (P-18).

**Strongest reading.** Lateral dependence of efficiency for face-illuminated events is measured directly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: II, VI
- **Would settle it:** Cut efficiencies for simulated or calibrated volume events against the LED values.
- **Summary:** Face-illumination labels do not stand in for volume events without a transfer test.

### E-09: low-energy excess could be identified

**Check.** The wording is hedged. It can apply only to sources localized laterally; the paper's own introduction places the hypothesised stress sources near surfaces and edges, and depth is not reconstructed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: VII, VI
- **Would settle it:** A statement of which spatial components the method can reach.
- **Summary:** Holds for laterally localized backgrounds only.

## Group E summary

- Verdicts: 0 Supported, 6 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
