# Group E: Context, novelty and implications

### E-01: a new stochastic sensing paradigm

**Claim (verbatim).** "we introduce a stochastic magnetic sensing paradigm that exploits the thermally activated switching of STT-MTJs to directly encode magnetic stimuli into neural-compatible spikes." (Sec. 1)

**Internal evidence.** The implementation in a foundry STT-MTJ is shown. Sec. 2.5 goes further: the results "establish stochastic switching as a new paradigm for programmable magnetic sensing".

**Literature.** Sensing a field from the excitation-driven switching probability of a nanomagnet was already demonstrated with spin-orbit torque [C-001], which the paper cites only among low-power approaches. STT-MTJ field sensors exist in analogue-conditioned forms [C-002] [C-003].

**Strongest reading.** A foundry STT-MTJ version of switching-probability field sensing, used as a clocked spike encoder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Severity note:** The Sec. 1 sentence names STT-MTJs and spikes, which ref. 27 (cited on p. 3) does not cover; only the wider Sec. 2.5 wording needs the precedent acknowledged.
- **Basis:** paper: Sec. 1, Sec. 2.5; C-001
- **Would settle it:** An explicit account of what differs from ref. 27.
- **Summary:** Field encoding in switching probability has a published precedent; the STT spike-encoder form is the narrower novelty.

### E-02: sensing-to-spike interfaces largely unexplored

**Check.** The sentence is hedged ("largely unexplored") and combines transduction with array-level computing. Two web searches found no earlier work doing both for magnetic fields; this is limited evidence of absence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No counter-example found in a limited search.

### E-03: scalable, MRAM-compatible route

**Claim (verbatim).** "These results establish a scalable, MRAM-compatible route towards integrated sensing and neural processing for magnetic edge intelligence." (abstract)

**Internal evidence.** The junction comes from an MRAM process (A-01). The measurements are on what appears to be one junction under bench instruments at room temperature; no array, no second junction, no temperature series.

**Literature.** MTJ switching probability depends on temperature, and a thermometer based on it has been proposed and evaluated in simulation with measured device parameters [C-007]; junction-to-junction variation is a recognized challenge [C-008].

**Alternatives.** For sensing, what works for memory does not automatically carry over: MRAM writes far above threshold to suppress errors, while this scheme sits on the steepest, most sensitive part of the curve. Rough estimate (assumptions: τ0 = 1 ns, barrier independent of T): at Psw = 0.5 and 500 ns, dPsw/dT ≈ 0.35 × 6.6 / 300 K ≈ 0.8%/K, or about 0.26 mT per kelvin at 2.9%/mT. A temperature-dependent anisotropy would add to this.

**Standard practice.** Spread across junctions, temperature dependence and calibration plan (P-19, P-20, P-22).

**Strongest reading.** The device is MRAM-process compatible and the principle is promising; scalability as a sensor array is a projection.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Methods; C-007; C-008
- **Would settle it:** Psw(B, V) for many junctions across temperature, and the calibration an array would need.
- **Summary:** Process compatibility is shown; scalability for sensing is not.

### E-04: citation for artificial sensory neurons

**Claim (verbatim).** "artificial sensory neurons have emerged in edge intelligence systems to directly encode physical stimuli into spike trains for downstream neuromorphic computing,[6,7]" (Sec. 1)

**Literature.** Ref. 6 is about the cellular composition and energy cost of the human brain [C-014] and ref. 7 about brain metabolism and imaging [C-015]; neither concerns artificial sensory neurons. The same sentence cites refs 9-14 for examples; they were not opened, so their support is not judged. The numbering may be shifted (speculation).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-014; C-015
- **Would settle it:** Corrected reference numbers.
- **Summary:** Refs 6 and 7 do not concern artificial sensory neurons.

### E-05: prior uses of stochastic switching

**Claim (verbatim).** "an STT-MTJ switches probabilistically between its magnetic states, a behavior previously exploited for Ising machines,[29] true random number generators (TRNGs),[30] and neuromorphic computing.[31]"

**Literature.** Ref. 29 reports an STT-MTJ Ising processor [C-016]. Ref. 30 uses spin-orbit-torque junctions, not STT [C-017]. Ref. 31 was checked by record only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-016; C-017
- **Would settle it:** An STT-MTJ random-number-generator reference.
- **Summary:** Ref. 30 concerns SOT, not STT, junctions.

### E-06: non-contact sensing through nonmagnetic materials

**Check.** Elementary magnetostatics for static fields and nonmagnetic, non-conducting or slowly varying conditions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established physics.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
