# Group E: Abstract and conclusions

### E-01: New model explains the observations

**Claim (verbatim).** "we present a new pulse shape model which provides an explanation to these observations" (Abstract)

**Internal evidence.** The pulse-shape observation: see B-05. The missing band: no light-yield data or prediction (A-04, C-02).

**Literature.** The COSINUS remoTES paper (ref. [19]) already states that a partly absorbing carrier adds a power input and that the pulse is a superposition of scintillation and thermal signals, citing a 2020 thesis [C-003]. "New" applies to the three-node analytical form at most.

**Alternatives.** Phonon barriers at the interface, which [19] lists first, also cost signal and resolution.

**Standard practice.** Predict both observations from fitted parameters and compare (P-7).

**Strongest reading.** A three-node model with a light source term can reproduce example pulses of the two modules and offers a plausible reading of the observations.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 4.1, 5; C-001; C-003
- **Would settle it:** Quantitative prediction of the average pulse of [16] and of the light-yield plane.
- **Summary:** A candidate explanation is offered; neither observation is tested quantitatively, and the idea was published before.

### E-02: Foundation for remoTES

**Claim (verbatim).** "that laid the foundation for the development of the final COSINUS phonon detector design named remote TES (remoTES)." (Abstract; Sec. 1, p.2)

**Internal evidence.** Asserted with a pointer to [19].

**Literature.** [19] says remoTES "prevents the undesirable collection of scintillation light in the carrier", and attributes the concept to Pyle et al. (2015), with acoustic mismatch as a main motivation [C-003].

**Alternatives.** Acoustic mismatch and ease of fabrication.

**Standard practice.** Credit the concept source (P-8).

**Strongest reading.** The understanding of carrier absorption was one reason for COSINUS to adopt remoTES.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** State the remoTES concept source and the role of this analysis in the decision.
- **Summary:** Carrier light absorption is named as a drawback remoTES avoids, but the design concept is credited elsewhere in [19].

### E-03: Light-enhanced phonon detector demonstrated

**Claim (verbatim).** "We demonstrate that the first COSINUS detector prototypes featured a phonon channel with signal enhancement by light absorption in the carrier" (Abstract)

**Internal evidence.** A fast component with tens-of-µs rise appears beside a slow one; it is relatively larger on the CdWO4 carrier, which absorbs more; the neutron tags show a lower ratio.

**Literature.** The time scale fits undoped NaI emission [C-004], which supports a light origin. The superposition idea appears in [19] [C-003].

**Alternatives.** Energy deposits or luminescence in the CdWO4 carrier; direct light absorption in the W film or NTD; readout artefacts. The NTD, said to be less affected, is never shown.

**Standard practice.** A control where absorption is absent (reflective or transparent carrier, blocked light) or the NTD trace for the same events (P-4).

**Strongest reading.** Likely that carrier light absorption contributes a fast component, especially in NaIce2; "demonstrate" is stronger than the evidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; C-003; C-004
- **Would settle it:** Same events in NTD and TES, or a module with the carrier face made reflective.
- **Summary:** Well motivated, but no control or independent measurement isolates the light contribution.

### E-04: First single-channel discrimination

**Claim (verbatim).** "This design offers for the first time the chance to use a single channel phonon detector for particle discrimination." (Abstract)

**Internal evidence.** No survey of earlier work is given.

**Literature.** Arnaboldi et al. show particle identification in scintillating bolometers "just by pulse shape analysis, without the requirement of a double readout" (α against β/γ) [C-005].

**Alternatives.** A narrower priority (nuclear against electron recoils, via carrier light absorption, in NaI) might hold; it was not checked and is not what is written.

**Standard practice.** Compare with prior pulse-shape discrimination (P-7).

**Why not marked headline.** The abstract's results do not depend on priority; the discrimination capability itself is judged as E-08.

**Strongest reading.** A NaI composite module may offer single-channel discrimination of nuclear recoils; it is not the first single-channel phonon approach to particle discrimination.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Restate the novelty narrowly and cite heat-only discrimination work.
- **Summary:** Pulse-shape discrimination from the heat channel alone was reported in 2010–2011 for scintillating bolometers.

### E-05: BAT.jl fitting method used

**Check.** Fig. 5 and Tables 3–4 are results of such fits. The method itself is not documented (footnote 2 defers it); see topic 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fits with BAT.jl are shown; details are deferred.

### E-06: Both observations explained by light absorption

**Claim (verbatim).** "We showed that both can be explained by partial absorption of NaI scintillation light in the carrier crystal." (Sec. 6, p.15)

**Internal evidence.** Sec. 4.1 states that the second thermal component is predicted even with a fully transparent carrier (B-06). So the first observation is attributed to the third thermal body, not to absorption. For the second, NaIce6 has A/B ≈ 1–2 for neutrons, which by the paper's own Eq. 4.18 reduces but does not remove the particle dependence (C-02).

**Literature.** None.

**Alternatives.** Resolution and carrier-event background (A-04).

**Standard practice.** Conclusions matching results (P-8).

**Strongest reading.** Light absorption may explain the loss of the band, mainly for strongly absorbing carriers; the added thermal node may explain the pulse shape.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.1, Table 3, Fig. 6a
- **Would settle it:** Separate the two explanations and compute the expected light-yield bands.
- **Summary:** The extra thermal component does not need light absorption, and the band loss is not quantified.

### E-07: Fits validate the model

**Claim (verbatim).** "Bayesian fits to the data recorded with two detector modules validate the model and provide physically interpretable parameters, including phonon collection efficiencies and scintillation fractions." (Sec. 6, p.15–16)

**Internal evidence.** Fig. 5 shows one event per case, no residuals, goodness of fit or simpler-model comparison. With 13 parameters, a three-fold degeneracy and an unconstrained τn′ (C-01), agreement by eye is weak validation, and the collection efficiencies are not determined; in Fig. 5c the signal is below the noise.

**Literature.** [16] compared models by residuals on a high-statistics average pulse [C-001].

**Alternatives.** A two-node Pröbst model with two source terms may fit as well.

**Standard practice.** Residuals, model comparison, recovery of injected parameters (P-15, P-16).

**Strongest reading.** The model reproduces the three shown traces and gives a stable peak ratio A/B. Efficiencies, S and time constants are conditional on unstated priors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Tables 2–4
- **Would settle it:** Residuals on average pulses, comparison with simpler models, and simulation-recovery tests.
- **Summary:** The model can follow the example pulses; this does not validate it or fix several parameters.

### E-08: Pulse shape alone can discriminate

**Claim (verbatim).** "Together with the NTD-validated separation observed in NaIce6, this demonstrates that pulse shape fitting of the TES signal alone can provide particle discrimination." (Sec. 6, p.16)

**Internal evidence.** NaIce6 separation is confounded with energy (D-01); NaIce2 outlier is untagged and its two "consistent" observables are one (D-02, D-04). No discrimination power, threshold or misidentification rate is given; the paper defers these to future work.

**Literature.** None.

**Alternatives.** Energy or signal-to-noise dependence of the fitted ratio.

**Standard practice.** Matched-energy test with leakage and acceptance (P-17).

**Strongest reading.** A promising indication that the fitted A/B could discriminate; not yet a demonstration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, p.13–15
- **Would settle it:** A blind matched-energy sample with leakage and acceptance.
- **Summary:** Shown only as a separation between two sets at different energies; the NaIce2 outlier adds nothing.

## Group E summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
