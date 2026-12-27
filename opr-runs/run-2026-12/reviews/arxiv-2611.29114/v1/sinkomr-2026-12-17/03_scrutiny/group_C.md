# Group C: First experiments

### C-01: Deployment at SNS and HFIR on three beamlines

**Claim (verbatim).** "This setup has been successfully deployed in experiments at both the Spallation Neutron Source and the High-Flux Isotope reactor across three different beamlines" (Sec. II.C, p. 2)

**Internal evidence.** Fig. 2A is a photograph of the setup on WAND2 at HFIR; Fig. 2B-D are HYSPEC data at SNS. Nothing is shown or named for the third beamline, and no neutron data come from HFIR. The same section says that "the accompanying presentation will demonstrate the first measurements" (Sec. I), so the paper itself defers part of the evidence. "Successfully" is not defined (no laser-on neutron result from WAND2).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A deployment claim is normally supported by one dataset per beamline or a clear statement that only mounting was achieved (P-12, P-13).

**Strongest reading.** The platform was mounted on WAND2 at HFIR and used to take laser-pumped data on HYSPEC at SNS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.C p. 2, Fig. 2A, Fig. 2B-D, Sec. I
- **Would settle it:** a named list of the three beamlines with one result or log per beamline.
- **Summary:** Mounting at HFIR and data at SNS are shown; the third beamline and any HFIR result are not.

### C-02: Reference [2] for the platform

**Claim (verbatim).** "has developed a new fiberoptic platform [2] for nonequilibrium measurements of the momentum and energy-resolved magnetic correlation functions" (Sec. I, p. 1); the same [2] follows "Yb-based quantum materials" in Sec. II.C.

**Internal evidence.** Ref. [2] is a Nature Communications paper by the same group on spinons in YbAlO3. Ref. [6], "Unpublished", carries the title of the platform ("A fiberoptic platform for laser-pumped neutron-probed magnetooptic measurements ...") and is never cited in the text.

**Literature.** The full text of [2] was opened [C-002]. It reports inelastic neutron scattering on YbAlO3 at the SNS CNCS instrument between 2 and 100 K, with no laser, no photoexcitation, no fibre and no time-resolved measurement; the only mention of fibre is "highly efficient high-power crystal and fiber lasers" as background on rare-earth ions. It does not describe or use the platform and does not measure under laser excitation. This is "Does not support" for both uses of [2]. The platform itself is therefore described only in this paper; the intended reference is presumably [6].

**Alternatives.** A mis-numbered citation: [6] was probably meant, which would leave the platform's source unpublished.

**Standard practice.** A cited work should contain the statement attached to it (P-1, P-13).

**Strongest reading.** [2] is a prior neutron-scattering paper by the same group on the Yb spin-chain material; it is not a source for the platform or for laser-pumped measurements.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: Sec. I p. 1, Sec. II.C p. 2, ref. list [2], [6]
- **Would settle it:** the correct reference for the platform (probably [6]), made available.
- **Summary:** The cited paper [2] reports no fibre platform and no laser excitation; the intended source appears to be the unpublished [6].

### C-03: Fig. 2B, C as HYSPEC measurements

**Check.** Fig. 2B and 2C are S(Q,E) maps along [0,0,L] at "6K" and "10K"; the instrument is named only in the text, and the maps are consistent with a time-of-flight direct-geometry measurement. Whether they were taken with the laser off is not stated; this does not affect the claim as written. Observed: gapped bands at about 0.8-1.05 meV (6 K) and 0.4-0.65 meV (10 K), with their energy-gain counterparts, in agreement in position and temperature trend with the published YbFeO3 spectra [C-003]. The panels cover different L ranges (to about 1.7-2.0 and 2.8) and are not copies of each other (different features, different noise).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two different S(Q,E) maps are shown, consistent with published YbFeO3 spectra; the instrument is named only in the text.

### C-04: "Quantum spinon excitations" in YbFeO3

**Claim (verbatim).** "of quantum spinon excitations in the spin-chain material YbFeO3" (Sec. II.C, p. 2)

**Internal evidence.** Fig. 2B, C show gapped dispersive bands along [0,0,L]; no fit, no continuum width or lineshape analysis and no model is given. The identification is asserted.

**Literature.** Nikitin et al. (opened) find quasi-1D Yb chains along c in YbFeO3 whose spectrum changes at T_SR = 7.6 K: below it a sharp single-magnon mode near 1 meV with two-magnon features; above it a "gapped broad spinon-like continuum" at about 0.6 meV [C-003]. The paper's 6 K map (single sharp band near 0.8-1.05 meV) corresponds to the magnon-like regime, and the 10 K map to the spinon-like regime. The cited [2] concerns spinons in YbAlO3, not YbFeO3.

**Alternatives.** Magnon-like excitations of the Yb chains in the field of the ordered Fe sublattice at 6 K.

**Standard practice.** A fractionalised-excitation label is normally backed by a lineshape or continuum analysis (P-7, P-17).

**Strongest reading.** The 10 K map shows the spinon-like continuum of the Yb chains; the 6 K map shows the magnon-like mode of the same chains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, C; C-003
- **Would settle it:** a lineshape analysis of the two maps against the spin-1/2 chain model, or a citation to the one that established it for YbFeO3.
- **Summary:** "Spinon-like" fits the 10 K map in the literature, the 6 K map is the magnon-like regime, and no analysis is given.

### C-05: Magnetic transition near 8 K

**Check.** Nikitin et al. report the spin-reorientation transition of YbFeO3 at 7.6 K [C-003], which "near 8K" matches to about 5 percent; the Fig. 2 caption calls it the "spin-reorientation transition". The two maps at 6 K and 10 K lie on either side of it. No source is cited in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The literature value is 7.6 K for the spin-reorientation transition; "near 8K" is a fair rounding.

### C-06: Fig. 2D-G as the time evolution under periodic pumping

**Claim (verbatim).** "Figs. 2 D-G demonstrate the time evolution of such spectra under periodic laser pumping every 8 neutron pulses (spaced 16 ms apart), integrated along the wave-vector direction and taken as a difference over the last neutron pulse before the next firing of the laser." (Sec. II.C, p. 2)

**Internal evidence.** The figure has panels A to D; E, F and G do not exist. Fig. 2D shows eight traces labelled 0 to 112 ms in 16 ms steps. The 112 ms trace is zero at every energy with error bars, as expected if it is the reference frame; the text does not say so, nor what is subtracted from what ("a difference over the last neutron pulse"). Recomputed: SNS pulses at 60 Hz are 16.67 ms apart, so 8 pulses span 133 ms and 7 intervals 116.7 ms, against 112 ms in the labels (4 percent, 4.7 ms; likely rounding, or labels at 16 ms nominal). Not stated: sample temperature, laser wavelength, power, pulse length and position in the cycle, integration range, number of cycles, normalisation.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** The reference frame and integration range must be stated for a difference spectrum (P-8, P-21).

**Strongest reading.** Fig. 2D shows eight wave-vector-integrated spectra, one per neutron frame of an 8-frame laser cycle, as differences from the last frame.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.C p. 2; Fig. 2 (panels A-D only), Fig. 2D
- **Would settle it:** the missing panels or a corrected reference, and a statement of the subtraction, integration range, and laser timing.
- **Summary:** Only panel D exists, with the difference reference unstated and the delays labelled in 16 ms rather than 16.67 ms steps.

### C-07: Time evolution of the integrated magnetic spectrum

**Claim (verbatim).** "Time evolution of magnetic spectrum integrated along wave-vector between pulses" (Fig. 2 caption, D)

**Internal evidence.** In Fig. 2D (read at 4 times enlargement, ±0.05 meV on energy) the 16 to 80 ms traces show a progressive, structured change at 0.5-0.9 meV with lobe amplitude about 0.0004-0.0007 (±0.0001) in plotted units and error bars of about 0.0002-0.0003 on the peak bins; adjacent traces change smoothly, the pattern flips sign between 64 and 80 ms, and the 96 and 0 ms traces are within noise. A systematic evolution across several adjacent delays is hard to produce from noise alone. Features near ΔE = 0 are noisy in all traces.

**Literature.** None needed.

**Alternatives.** Noise in the shared reference frame (the same frame is subtracted in every trace, so errors are correlated; but the sign change with delay is not what common noise would give). A frame-dependent instrument background rather than the sample (would need a laser-off run with the same cycle). The caption says only that the spectrum evolves, not that the laser caused it.

**Standard practice.** A laser-off run with the same frame cycling (P-6, P-27); not required for the observation as stated.

**Strongest reading.** The wave-vector-integrated Yb mode spectrum differs between neutron frames within the cycle, with a delay dependence larger than the error bars at 32-80 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A delay-dependent spectral change exceeding the error bars is shown; attribution to the laser needs a laser-off control.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07 (D-01, F-04), C-01 (F-01)
- Registry changes made in this phase: none
