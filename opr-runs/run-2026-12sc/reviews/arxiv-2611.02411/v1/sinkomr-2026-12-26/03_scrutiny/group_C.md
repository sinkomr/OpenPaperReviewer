# Phase 3, group C: Weak coupling and transition

### C-01: narrow and soft gap at high gate

**Claim (verbatim).** "increasing the gate voltage drives the system toward the weak coupling regime, where the gap becomes narrow and soft." (Abstract)

**Internal evidence.** At 5 V the gap is 0.15-0.17 meV and filled in. At 4 V, which the text also calls weak, Δ is 0.23-0.30 meV against 0.30-0.36 meV at 'strong' settings, and Fig. 1c at 4 V shows a gap as clean as at low VSG in absolute terms.

**Literature.** Consistent in kind with [C-005].

**Alternatives.** Gate noise and barrier changes at 5 V.

**Standard practice.** Δ and hardness at matched barrier settings.

**Strongest reading.** The gap is clearly narrow at 5 V and soft in most measures there; at 3.45-4 V, where the informative absence of robust ZBPs is shown, it is moderately smaller and softer on average, with individual spectra inside the strong-coupling range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2d, S5
- **Would settle it:** Δ and hardness at several VTG for each VSG.
- **Summary:** Clear at 5 V; only moderate and on average at 3.45-4 V, where robust ZBPs are already absent.

### C-02: robust ZBPs gone at high gate, non-robust stay

**Claim (verbatim).** "robust ZBPs disappear while non-robust ones persist." (Abstract)

**Internal evidence.** Field scans at VSG 3.45 V (S5a), 4 V (2d, S5b) and 3.5 V (S6k) show crossings but no long flat peak; near-zero spans are at most 44 mT (deposit). Fig. S6g-i gate sweeps show no stable peak near 3.0-3.6 V.

**Literature.** None.

**Alternatives.** Unexplored VTG windows could hide robust peaks; 5 V data are too noisy to count.

**Standard practice.** A systematic set of weak-coupling scans (P-4). Only a few gate settings were sampled.

**Strongest reading.** As written, for the settings sampled at VSG 3.45-4 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, S5a,b, S6g-k
- **Summary:** Contrast holds in the informative weak-coupling scans shown.

### C-03: no robust ZBPs at 4 V

**Check.** Re-processed Fig. 2d has at most a 40 mT stretch with a maximum within 25 µV of zero; crossings are visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Reproduced from the raw data.

### C-04: µ raises the onset field

**Claim (verbatim).** "In a Majorana interpretation, an increase in VSG elevates µ, thereby raising the onset field for the topological transition." (Sec. on Fig. 2d)

**Internal evidence.** Follows from EZ > sqrt(Δ² + µ²) if VSG raises µ. Neither µ nor a critical field is measured. The explanation removes robust ZBPs through µ with no change of coupling, so it competes with the coupling link (E-01).

**Literature.** Standard criterion [1,2].

**Alternatives.** Coupling change, g change, disorder or dot configuration.

**Standard practice.** Lever arm and µ estimate.

**Strongest reading.** A possible explanation, conditional on the Majorana reading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. on Fig. 2d
- **Would settle it:** µ(VSG) from a lever arm or simulation, and the measured critical field.
- **Summary:** Offered without any measure of µ.

### C-05: everything vanishes at 5 V

**Claim (verbatim).** "Both robust ZBPs and fine-tuned dot states disappear in this regime." (Sec. on Fig. 2e)

**Internal evidence.** The 5 V maps (2e, S5c-e) are dominated by switching noise and a high background; features of the size seen elsewhere would be hard to detect.

**Literature.** None.

**Alternatives.** Instability of the device at these voltages.

**Standard practice.** Stable data before reading an absence.

**Strongest reading.** No ZBPs can be identified in the 5 V data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, S5c-e
- **Would settle it:** Low-noise scans at 5 V.
- **Summary:** Absence in noisy data is weak evidence.

### C-06: gradual degradation

**Claim (verbatim).** "the robust ZBP gradually degrades, splits, and eventually vanishes as VSG increases." (Sec. on Fig. 4)

**Internal evidence.** S6 sweeps move VSG and VTG together along different lines, with shifts from hysteresis noted in the caption. The one intermediate field scan (S6j, VSG 2.48 V, VTG 3.10 V), marked on the S6d,f trajectory, shows branches crossing zero near 0.16 T and no flat peak; re-processing gives at most a 48 mT near-zero span (deposit). The near-zero peak those sweeps show at 0.16 T therefore need not be a robust one. The split is in S6e (the line along which VTG rises) above 2.2 V; S6d,f still show a near-zero peak at 2.6-2.8 V; S6g-i show none at 3.0-3.6 V. All at one field, 0.16 T.

**Literature.** None.

**Alternatives.** A peak can leave a fixed field because its field window moves, or because of a particular dot resonance.

**Standard practice.** Field scans at several intermediate VSG on one trajectory; only one is given (2.48 V).

**Strongest reading.** At 0.16 T a near-zero peak is seen on some trajectories up to about 2.8 V and not at 3.0 V and above. A gradual degradation of the field-robust peak is not traced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6
- **Would settle it:** A series of B scans at stepped VSG with compensated VTG.
- **Summary:** Sweeps at one field on differing gate paths; the one intermediate field scan shows only a crossing.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06
- Registry changes made in this phase: none
