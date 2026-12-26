# Phase 3: Group D: Readout

### D-01: readout signal crosses zero and reverses

**Claim (verbatim).** "around 12.3 × 103 photons, the readout signal for all observed states suddenly crosses zero and subsequently recovers with opposite sign." (Results, p. 5; Fig. 4b)

**Internal evidence.** Fig. 4b shows the |1⟩ minus |0⟩ quadrature going from positive to negative through zero at 12.3e3; Fig. 4c and Fig. 14 are consistent. 'All observed states' relies on the histogram of |1⟩ preparation, which contains several states.

**Literature.** None needed.

**Alternatives.** Loss of state information would shrink the separation but not reverse it.

**Standard practice.** P-10 met: raw IQ histograms are shown.

**Strongest reading.** The separation reverses sign at the predicted drive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. 14
- **Summary:** Visible sign reversal in the data.

### D-02: agreement of simulation and data

**Claim (verbatim).** "there is a clear agreement between simulation and data." (Results, p. 5)

**Internal evidence.** One free vertical scale; an overall sign was also chosen (App. D 2 plots −Re α and calls the mirroring trivial, a suspicion). The released notebook divides the theory by 450 and reads n from a separate AC-Stark calibration [C-011].

**Literature.** None needed.

**Alternatives.** A global sign and scale cannot create the zero crossing or its position.

**Standard practice.** The sign convention would be fixed independently where possible (P-28).

**Strongest reading.** Shape and crossing point agree; absolute size and overall sign are not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, App. D; C-011
- **Summary:** Agreement in shape and crossing, with scale and sign free.

### D-03: integration in steady state

**Check.** Integration is over the last 600 ns after ring-up with 1/κ about 51 ns; Fig. 15 shows the time traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Timing is adequate for the stated linewidth.

### D-04: sign reversal as unequivocal evidence of inversion

**Claim (verbatim).** "The complete inversion of the readout signal, proportional to cos φ̂ according to Eq. (2), is a key signature of the localization of the transmon in the π-phase state, providing unequivocal evidence of the dynamical stabilization of the circuit in the inverted pendulum position." (Results, p. 5)

**Internal evidence.** Fig. 4b against Eq. (2): signal proportional to J1 ⟨cos φ⟩. J1 does not change sign near θac = 2.405, so the reversal is that of ⟨cos φ⟩.

**Literature.** Theory of the inverted regime and localisation at π exists [C-001].

**Alternatives.** A global demodulation sign or offset cannot produce a continuous crossing within one sweep. Referencing to |0⟩ removes the absolute displacement of |0⟩, so the evidence is relative between states. The assignment rests on the model of Eq. (2), which the zero position supports.

**Standard practice.** An independent probe of the phase localisation would strengthen it but is not required (P-13, P-29).

**Strongest reading.** Relative ⟨cos φ⟩ between dressed states changes sign, as expected for localisation around π.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Eq. (2); C-001
- **Summary:** Sign reversal at the predicted drive; 'unequivocal' is stronger than a model-based reading.

### D-05: stabilisation at the unstable equilibrium

**Claim (verbatim).** "The inversion corresponds to the stabilization of the transmon at its unstable equilibrium point, directly analogous to an inverted pendulum." (Abstract)

**Internal evidence.** Follows from the sign change of ⟨cos φ⟩ (Fig. 1c, Fig. 4).

**Literature.** Same interpretation in theory [C-001].

**Alternatives.** The statement is about the time-averaged potential; instantaneous potential still swings.

**Standard practice.** P-14.

**Strongest reading.** In the averaged description, low states localise around φ = π above the collapse.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 4; C-001
- **Summary:** Follows from D-04 and the averaged model.

### D-06: transfers at specific powers are extrinsic

**Claim (verbatim).** "population is transferred to other states, as a consequence of drive-induced transitions involving spurious extrinsic degrees of freedom" (Results, p. 5)

**Internal evidence.** App. G: with f_d = 8.054 GHz and f01 = 1.97 GHz, the labelled 1→0, 1→2, 0→1 and 0→2 dips are argued not to be intrinsic multi-photon processes. No drive-frequency dependence is measured, as the paper notes.

**Literature.** Classification follows Dai et al. [C-003].

**Alternatives.** Levels are renormalised with n, which the simple counting argument does not fully follow; the Floquet spectrum shows no resonance there.

**Standard practice.** Frequency dependence would identify the partner mode (P-30).

**Strongest reading.** Extrinsic origin is the likely reading for most labelled dips.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 19, App. G; C-003
- **Summary:** Argued from the Floquet spectrum and excitation counting.

### D-07: higher-state population understood through collapse

**Claim (verbatim).** "we observe an increase in the population of higher excited states, which can be well understood through the dynamical collapse of the potential" (Results, p. 5)

**Internal evidence.** Above n = 8e3, Fig. 19 shows growing population in other states, including |2⟩ from |0⟩ and |3⟩ from |1⟩. App. G calls the latter surprising and says successive Landau-Zener transitions 'could' explain it. App. D 3 offers thermal and Landau-Zener arguments without a quantitative prediction.

**Literature.** Ref. 32 gives a parity lifetime for a different parameter set [C-001].

**Alternatives.** Measurement-induced excitation through extrinsic modes is not excluded.

**Standard practice.** A simulated population against n would be needed (P-29).

**Strongest reading.** The collapse is a plausible cause; it is not shown to account for the populations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, App. D 3, App. G; C-001
- **Would settle it:** A simulation of ring-up through the collapse with offset-charge jumps, compared with Fig. 19.
- **Summary:** No quantitative account; the paper's own appendix is tentative.

## Group D summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
