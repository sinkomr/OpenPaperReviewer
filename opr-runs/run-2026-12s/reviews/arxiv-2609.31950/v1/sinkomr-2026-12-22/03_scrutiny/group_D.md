# Group D: Prior work and significance

### D-01: Beyond the diffraction limit

**Claim (verbatim).** "we demonstrate the application of ND-based magnetometry for probing magnetic domain flips beyond the optical diffraction limit." (p. 3)

**Internal evidence.** Sensors are located and read out optically, several um apart (Fig. 2a). A nanometre-scale sensor samples the field at a point, but the point is known only to optical precision; the finer distances come from the simulation fit.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** A resolution claim needs a feature resolved below the optical limit.

**Strongest reading.** Each ND samples the field over about 140 nm; flips are detected by ND magnetometry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4c; p. 11
- **Would settle it:** Two NDs closer than the optical resolution giving different fields, or AFM-located sensors.
- **Summary:** Domain flips are sensed locally; no sub-diffraction resolution is demonstrated.

### D-02: Resolution comparable to scanning NV

**Claim (verbatim).** "Commercial NDs with diameters of only a few tens of nanometers therefore enable spatial resolution approaching that of NV-SPM." (p. 9)

**Internal evidence.** Only 140 nm NDs are used, randomly placed and optically located. Resolution of a mapping also needs known positions and sampling density, and small NDs carry fewer NV centres and give lower signal.

**Literature.** AFM-based placement would be needed [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate or label as expectation.

**Strongest reading.** Sensor size sets a lower bound on the sensing volume, not the achieved resolution.

**Severity.** The sentence is a prospect in the comparison section (p. 9). Neither the abstract nor the conclusions (p. 10, which report 140 nm NDs) rests on it, so a caveat is enough; the demonstrated-resolution claim is judged in D-01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** A measurement with ~30 nm NDs at AFM-verified positions.
- **Summary:** No small ND is used and no position or resolution measurement is shown.

### D-03: Simple, transferable, quantitative

**Claim (verbatim).** "Together, these results establish NV-ND magnetometry as a simple, transferable, and quantitative approach for characterizing spatially heterogeneous magnetic fields in thin-films and spintronic devices." (Abstract)

**Internal evidence.** Drop-casting and CW-ODMR are simple. One device, one sweep per direction, no uncertainties on field steps, no independent check of the fitted field apart from ND3, which is itself the calibrator. 'Transferable' is not tested.

**Literature.** Prior ND measurements on ferromagnetic structures exist [C-003, C-004].

**Alternatives.** Not applicable.

**Standard practice.** P-2, P-7.

**Strongest reading.** NDs give a convenient local readout of reversal-induced field changes on this strip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; p. 11
- **Would settle it:** Uncertainties, a known-field or known-geometry benchmark, and a second device.
- **Summary:** A simple ND measurement of local reversal fields is shown on one device; quantitative accuracy and transfer are not.

### D-04: Attribution of ND studies

**Claim (verbatim).** "To date, ND-based studies have focused mainly on domain wall oscillations, 17 ferromagnetic resonances, 26,37,38 and spin-waves. 18,39–41" (p. 9)

**Internal evidence.** The sentence attributes all listed works to ND-based sensing.

**Literature.** Du et al. position diamond nanobeams on YIG [C-005]; Lee-Wong et al. transfer a diamond nanobeam [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Citations match the technique named.

**Strongest reading.** The cited works use NV centres for these topics.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; C-006
- **Would settle it:** Replace or relabel refs. 40 and 41.
- **Summary:** Refs. 40 and 41 use NV centres in diamond nanobeams, not nanodiamonds.

### D-05: Prior ND work

**Claim (verbatim).** "Despite these advantages, the huge potential of ND-based sensing for probing field-driven magnetic dynamics remains largely unexplored, with only limited prior work on domain wall oscillations. 17" (p. 3)

**Internal evidence.** The paper describes ref. 17 only as work on oscillations.

**Literature.** Rable et al. track the NV transition of a positioned nanodiamond with increasing field and detect nucleation and the accompanying stray-field increase as a discontinuity (their Fig. 4a) [C-003].

**Alternatives.** Not applicable.

**Standard practice.** State what prior work did that overlaps.

**Strongest reading.** ND sensing of field-driven reversal has little prior work, including one direct precedent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Credit that measurement.
- **Summary:** Ref. 17 also detected domain-wall nucleation from a step in ND resonance during a field sweep.

### D-06: Prior NV work mostly static

**Check.** The present measurement is itself quasi-static, a sequence of spectra along a hysteresis loop. Broadway et al. imaged domain reversal after field steps [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Hedged by 'predominantly'; field-step imaging of reversal exists but is also snapshot-based.

### D-07: Widefield resolution

**Check.** 0.61 x 700 nm / NA of 0.7-0.9 is about 0.5 um; higher NA gives about 0.3 um.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9
- **Summary:** Standard for far-field optical readout without super-resolution.

### D-08: Device-level outlook

**Check.** The passage is an outlook; no current is passed through the strip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** A measurement separating current-induced and stray fields in a device.
- **Summary:** No electrically driven or neuromorphic device is measured.

### D-09: Domain-wall type by scanning NV

**Check.** Tetienne et al. identify Bloch walls in Ta/CoFeB/MgO and Neel walls in Pt/Co/AlOx [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Ref. 5 reports exactly this.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
