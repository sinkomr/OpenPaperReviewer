# Phase 3: Group F, Hall effect

### F-01: Surface-dominated below 3.5 K

**Check.** The inset bulk line leaves the plotted range well above the ~1.5 kΩ plateau. Eo et al. [C-003] report activated bulk conduction with no impurity channel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Extrapolated activated bulk resistance far exceeds the plateau.

### F-02: Curvature against temperature

**Claim (verbatim).** "the Hall effect shows a low field curvature, which increases with decreasing temperature below 3.5 K." (p.5, Fig. 4b)

**Internal evidence.** A = 3.3±0.5, 9.0±1.2, 12.5±1.5, 7.7±0.7 mΩ at 3.5, 3.0, 2.5, 1.8 K (read from Fig. 9c).

**Literature.** No outside source bears on this verdict.

**Alternatives.** Fig. 9c gives the amplitude only. Low-field curvature also depends on Bs, which is not given per temperature, so curvature could still grow at 1.8 K.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** The curvature grows from 3.5 to 2.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9c
- **Would settle it:** State the non-monotonic temperature dependence and Bs at each T.
- **Summary:** Growth holds from 3.5 to 2.5 K; at 1.8 K the Fig. 9c amplitude falls.

### F-03: Amplitude on cooling

**Claim (verbatim).** "Its amplitude grows on cooling" (p.6; App. D)

**Internal evidence.** As F-02: 12.5±1.5 mΩ at 2.5 K against 7.7±0.7 mΩ at 1.8 K, outside the plotted errors. App. D also calls the nonlinearity largest at the lowest temperature.

**Literature.** No outside source bears on this verdict.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** A is larger at 1.8–3 K than at 3.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9c
- **Would settle it:** Explain or correct the 1.8 K point.
- **Summary:** The amplitude grows from 3.5 to 2.5 K, then falls at 1.8 K.

### F-04: Bulk minority channel

**Check.** exp[73 K (1/1.8 − 1/3.5)] = 3.6×10^8, and 7×10^5 with T0 = 50 K, against a fitted variation of about 2.5. Activated bulk conduction [C-003]; bulk mobilities of order 0.2–2.8 m²/Vs [C-007] match the fitted values. The argument rests on extrapolating bulk behaviour below the crossover.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A T-independent minority conductance is incompatible with activated bulk carriers.

### F-05: Anomalous Hall consistency

**Claim (verbatim).** "that is consistent with an anomalous Hall contribution" (Abstract)

**Internal evidence.** R0 B + A tanh(B/Bs) fits with χ² ≈ 1.06; no hysteresis is resolved, as the paper says. The main text calls the fit function a Langevin function, App. D and the caption a tanh; Fig. 4b labels Rxy in Ω cm, Fig. 9 in Ω.

**Literature.** No outside source bears on this verdict.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A saturating term fits; the claim is only consistency.

### F-06: Two-carrier description

**Claim (verbatim).** "is difficult to reconcile with a classical two-carrier description." (Abstract)

**Internal evidence.** App. D: free two-carrier fits reproduce the curvature (B* 0.6–1.9 T, f ~10^-5, µ 0.5–1.7 m²/Vs), and the tanh model fits "equally well". The test that fails is the constraint that the minority channel is bulk (F-04).

**Literature.** No outside source bears on this verdict.

**Alternatives.** A second surface channel, e.g. another face, a second surface pocket, or a subsurface crack path, need not be activated and is not tested. The companion study describes the surface as a hopping layer [C-005].

**Standard practice.** Gate, thickness or Corbino measurements to separate channels.

**Strongest reading.** The curvature is not explained by thermally activated bulk carriers in parallel with one surface channel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. D, Fig. 9
- **Would settle it:** Hall on surfaces of different preparation, or to higher fields to separate two-band from saturating forms.
- **Summary:** Only a bulk minority carrier is excluded; free two-carrier fits describe the data as well.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
