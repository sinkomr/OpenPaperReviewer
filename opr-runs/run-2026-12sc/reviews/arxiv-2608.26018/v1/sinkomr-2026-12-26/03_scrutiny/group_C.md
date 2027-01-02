# Group C scrutiny

### C-01: gain counteracts loss errors

**Claim (verbatim).** "engineer a frequency-selective gain channel that counteracts single-photon loss errors between the computational states." (Abstract)

**Internal evidence.** Fig. 3c: T1f rises from 0.077 ms with no gain to 2.2 ms. Figs. 2 and S7 show the e→f drive and its resonance.

**Literature.** Autonomous correction by engineered dissipation is established in related circuits [C-013, C-014].

**Alternatives.** A readout artefact or pump-induced frequency change would not give a resonant, gain-rate-dependent T1.

**Standard practice.** P-7: gain-off and detuned-pump comparisons are present.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3c, S7
- **Summary:** Gain-off, rate and pump-frequency dependence all show the correction acting.

### C-02: T1 rises with gain

**Check.** Fig. 3c: both rise from 48 to 192 kHz in data and simulation. Above about 65 kHz T1g lies well below the simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Rise is visible in data and simulation.

### C-03: agreement with Eq. (3)

**Claim (verbatim).** "Both measurement and simulations also initially follow a simple analytical expression (dotted line)" (p.3)

**Internal evidence.** Recomputed from Eq. (3): 1.07 ms at 48 kHz (measured 1.0), 0.21 ms at 21 kHz (measured 0.28), 1.96 ms at 65 kHz (measured 1.48), and zero at zero gain (measured 0.077).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** None.

**Strongest reading.** Eq. (3) gives the right size between about 20 and 50 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Table S3
- **Would settle it:** State the range of validity.
- **Summary:** Agreement holds only in a narrow intermediate range.

### C-04: maximum and decrease at large gain

**Claim (verbatim).** "Secondly, the measured T1g,f reach a maximum and start to decrease for large ggain ." (p.3)

**Internal evidence.** Read from Fig. 3c: T1f = 2.22, 2.26, 2.11 ms at 133, 161, 192 kHz (error about 0.06). T1g = 1.67, 1.52, 1.89 ms (error about 0.3): no decrease.

**Literature.** Not needed.

**Alternatives.** A plateau with scatter explains the T1f points equally well.

**Standard practice.** P-5.

**Strongest reading.** Both measured times stop rising as the simulation predicts; a clear turnover is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** More points above 200 kHz.
- **Summary:** Saturation is shown; a decrease rests on one T1f point and is absent in T1g.

### C-05: relaxation times at 133 kHz

**Check.** Fig. 3d shows both traces with exponential fits; the values match Table I. T1g has a large uncertainty because its contrast is only about 0.45 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values follow from the traces shown.

### C-06: simulated T1 limited by thermal excitation

**Check.** Reviewer solution of Eqs. (S80)-(S81): 2.99 ms at 133 kHz with nth = 0.025 and 6.9 ms with nth = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced: thermal excitation dominates the simulated value.

### C-07: thermal excitation limits the experiment

**Claim (verbatim).** "This indicates that thermal excitations also constrain our experimental relaxation times." (p.3; also p.5 and p.32, "dominant limitation")

**Internal evidence.** The support is that the simulation with nth = 0.025 gives a T1 near the measured one. The long-time level of Fig. 3d does not fit. Reading the 600 dpi panel, both traces end at −1.90 mV, with g at −2.37 and f at +1.2 mV, so the f population is about 0.12 ± 0.03. The same readout is linear enough that the echo trace (Fig. 3f) ends at the g-f midpoint. The paper's model, solved by the reviewer at 133 kHz, ends with f at 0.54 and g at 0.44. In two-level terms the measured level and T1f = 2.22 ms give an upward rate of about 0.12/2.22 ms ≈ 55 s⁻¹, against nth·κge ≈ 190 s⁻¹ assumed, and a downward rate of about 400 s⁻¹, against about 120 s⁻¹ in the model.

**Literature.** No outside source bears on this device.

**Alternatives.** (a) Extra pump-induced f→g relaxation. (b) Leakage to levels above f, which read unlike f. (c) Readout drift between the long pump and the references; the echo trace argues against a large effect. (a) and (b) are not thermal g→e excitation, and nothing in the paper excludes them.

**Standard practice.** P-9, P-25, P-27: the simulation was compared with decay times only, not with the steady state or level populations.

**Strongest reading.** Thermal excitation would limit T1 to about 3 ms if the model held; the data show that something else sets a large part of the decay.

**Defence (Phase 7).** The authors can reply that nth was measured independently, so some thermal excitation is certainly present; that the model has no free parameter and comes within a factor of 1.35 at 133 kHz; and that p.32-33 already puts the remaining gap down to excitations out of the g-f states. The first point makes thermal excitation a contributor, not a shown dominant one. The agreement of one time constant does not survive the steady-state mismatch. The third point is alternative (b), offered without a measurement, and if it carries the population out it also sets part of the decay. Verdict and severity stand.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 3f, Eqs. (S80)-(S81)
- **Would settle it:** State-resolved populations (g, e, f, h) against pump duration at 133 kHz, and T1 against a deliberately varied nth.
- **Summary:** The measured steady state is far from the thermal model's, so the stated limit is not shown.

### C-08: discrepancy attributed to unmodelled processes

**Claim (verbatim).** "We attribute the difference … to noise processes not included in our model, such as additional pump-induced heating or multi-photon transitions [37, 38]." (p.3)

**Internal evidence.** The difference (3 ms against 2.2 ms) is shown. Neither named mechanism is measured.

**Literature.** Drive-induced state transitions are documented [C-012]; whether they occur at this pump is not shown.

**Alternatives.** Miscalibrated κgain or slow resonance drift over four days would also lower T1.

**Standard practice.** P-9.

**Strongest reading.** The model misses something.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Would settle it:** Level populations and a pump-frequency scan at the operating point.
- **Summary:** A discrepancy is shown; the named causes are untested.

### C-09: multi-photon transitions explain T1f ≠ T1g

**Claim (verbatim).** "the latter is expected to affect the computational states differently, which could explain the measured difference between T1f and T1g" (p.3)

**Internal evidence.** At 133 kHz the difference is 1.6 σ. At 108 kHz it is 2.13 against 0.95 ± 0.17 ms, about 7 σ. In a Markovian g-f two-state model the relaxation time is the same from either start; different times need population elsewhere, slow drift or fit bias. No such analysis is given.

**Literature.** No source shows a state-dependent time constant here.

**Alternatives.** Fit bias from the small T1g contrast (Fig. 3d), slow leakage that gives multi-exponential decay, or drift.

**Standard practice.** P-16.

**Strongest reading.** A difference is seen at some gain values; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 3d
- **Would settle it:** Fit both traces jointly with a multilevel rate model.
- **Summary:** State-dependent transitions are not shown to produce two time constants.

### C-10: exponential and 1/e times differ little

**Claim (verbatim).** "Instead, we find that there is only a small difference in the extracted values, justifying the use of a single-exponential fit…" (p.22)

**Internal evidence.** Table S3: at 21 kHz, 0.279 ± 0.008 against 0.202 ± 0.010 ms (38 %, about 6 σ); T1g at 48 kHz, 0.966 ± 0.340 against 0.619 ± 0.091 ms (56 %). The other rows differ by 5-9 %. Only four gain values are tabulated.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-4, P-16.

**Strongest reading.** The two estimates agree to about 10 % for the T1f rows other than 21 kHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3
- **Would settle it:** Fit the bi-exponential of Eq. (S29) and report λ+.
- **Summary:** The paper's table shows differences up to 38 % (T1f) and 56 % (T1g).

### C-11: why Fig. S7 times differ

**Claim (verbatim).** "This explains the different relaxation times in Fig. S7 compared with those of the main text." (p.30)

**Internal evidence.** Fig. S7 peaks at 3.3 ms; the main text has at most 2.26 ms. The explanation offered is no interleaving and a small calibration detuning; Fig. S7 also uses 1/e times. None is tested.

**Literature.** Not needed.

**Alternatives.** Day-to-day changes in nth, pump power or two-level defects could equally explain it.

**Standard practice.** P-17.

**Strongest reading.** T1f differed by about 50 % between two sessions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.30
- **Would settle it:** Repeat both protocols back to back.
- **Summary:** The cause of the 50 % difference is asserted, not shown.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
