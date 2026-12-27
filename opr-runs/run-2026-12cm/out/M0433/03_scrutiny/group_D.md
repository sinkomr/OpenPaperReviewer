# Group D: current during and after irradiation

### D-01: current increases and spikes during irradiation

**Check.** Fig. 3 shows a step from about 0.012 to about 1.2 nA at beam-on, isolated spikes of several nA, steps to about 8 and 22 nA late in the first exposure and excursions to the 100 nA limit in the second. The observation is direct; what produces the 1 nA plateau is judged in D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plainly visible in the time record.

### D-02: the initial step attributed to collected electron–hole pairs

**Claim (verbatim).** "Upon the first beam exposure, the current increases abruptly from its pre-irradiation level, consistent with the generation and collection of electron–hole pairs during electronic stopping of the Au ions." (p. 6)

**Internal evidence.** The plateau is about 1.2 nA (digitized median, 215–780 s). The arrival rate is 10.1 s⁻¹ (A-03). With a pair-creation energy of 11.24 eV (calculated value [C-006]; a larger energy lowers the current), even collecting the whole 2.95 GeV of every ion gives 10.1 × (2.95×10⁹/11.24) × 1.60×10⁻¹⁹ C = 0.43 nA. Collecting only what is deposited in 12 µm at 66.6 MeV cm²/mg (ρ = 5.88 g/cm³), about 0.47 GeV, gives 0.07 nA, about 18 times below the plateau. Direct generation and collection cannot supply the step.

**Literature.** Not needed beyond the pair-creation energy.

**Alternatives.** (i) Internal gain. This is the authors' most direct reply: p. 9 and Fig. 5b–c have trapped holes thin the barrier. The paper offers that for further increases; for the immediate step (p. 6; p. 9, Fig. 5a) it names collection only. Gain from states filling over the 30–200 s of Fig. 4 would ramp, but the step is abrupt and then flat for about 570 s. Gain from much faster states is not excluded and would need to be stated and shown. (ii) Current outside the junction: the test is in air with exposed bond wires and pads (Fig. 1b–d). Each ion ionizes air at about 100 MeV/cm (assumed from a LET near 80 MeV cm²/mg), about 0.45 pC per cm of path with W ≈ 34 eV [C-007, the electron value]; at 1.4×10⁴ cm⁻² s⁻¹ that is about 6 nA per cm³ of air swept by the bias field, so a fraction of a cm³ would give the plateau. This is a hypothesis; the collecting volume is unknown. It is consistent with the second exposure starting at about 1.0 nA, much the same level as the first, although the diode had already received 1×10⁷ cm⁻². (iii) Surface conduction on the beam-exposed die. None is tested.

**Standard practice.** A dummy or unbiased channel, or beam on with the diode disconnected (P-5, P-17).

**Strongest reading.** A beam-correlated current of about 1 nA appears; its origin is not established, and pairs collected from the ions themselves are too few.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 3, p. 6; C-006
- **Would settle it:** the same beam run with the bonded diode replaced by a bonded dummy pad, at the same bias.
- **Summary:** Ion-generated pairs give at most 0.4 nA against 1.2 nA seen.

### D-03: two-stage recovery after the first exposure

**Check.** Fig. 3b shows a fast then slower fall from about 22 nA to about 0.015–0.02 nA by 2100 s, about 1200 s after beam-off, close to the 0.012 nA starting level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted record.

### D-04: permanent degradation from accumulated damage

**Claim (verbatim).** "This incomplete recovery indicates permanent degradation of the β-Ga2O3 SBD, attributable to accumulated irradiation damage." (p. 7)

**Internal evidence.** Leakage is still high 24 h later (Fig. 2f), so it persists on that scale. No longer wait or anneal is reported. The second exposure drove the diode to the 100 nA limit; the current stayed there for about 190 s with bias on.

**Literature.** Persistent leakage after heavy ions is reported [C-001, C-003].

**Alternatives.** Damage from the high-current excursion itself (electrically or thermally assisted), rather than the added 2.8×10⁶ cm⁻² alone; long-lived trapped charge. The summary (p. 11) itself allows "persistent degradation and/or long-lived trapped charge".

**Standard practice.** Re-measure after longer storage or anneal (P-6, P-9).

**Strongest reading.** Degradation persisting at least 24 h after the second exposure; cause (accumulated damage or the current excursion) and permanence not separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 3; p. 11
- **Would settle it:** leakage after weeks or a mild anneal, and a second diode exposed without reaching the current limit.
- **Summary:** Persistent for 24 h; permanence and cause not separated.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
