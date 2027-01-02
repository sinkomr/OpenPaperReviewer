# Phase 3: Group A, Concept and detector design

### A-01: Single-pair sensitivity by calorimetry near 20 mK

**Claim (verbatim).** "Here we introduce a cryogenic HPGe detector architecture that achieves single electron-hole pair sensitivity by calorimetrically measuring ionization at temperatures near 20 mK." (Abstract)

**Internal evidence.** Fig. 2 shows seven equally spaced, resolved peaks (0-6 pairs) from 0.78 eV laser photons at 50 V. Peak areas (height x width from Eq. 2: 58, 94, 79, 46, 21, 8, 3) give successive ratios consistent with a Poisson mean near 1.7, as stated. Fig. 3(b,c) shows single pairs in raw data and in a second analysis. A charge-scale check independent of the laser: integrating the 3-pair pulse of Fig. 5(d) gives about 3.4e-12 C, times 0.6 µV = 2.0e-18 J = 13 eV, against 3 x 0.087 x 50 V = 13 eV expected. The Ge is held below 20 mK with a 15 mK base (App. B).

**Literature.** Quantised laser peaks are the accepted demonstration, used for Si [C-002][C-003].

**Alternatives.** Noise or pickup making periodic peaks: excluded by Poisson weights, Fig. 7(b) intensity changes leaving positions fixed, and the ETF energy check.

**Standard practice.** Meets P-21. Laser data only for the quantised response; adequate. (P-10, P-13, P-21)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 3(b); Fig. 5(d); C-002
- **Summary:** Resolved Poisson-distributed laser peaks and an independent pulse-integral check establish single-pair response.

### A-02: Phonon energy concentrated near the TES

**Claim (verbatim).** "Owing to the point-contact geometry, most of the athermal phonon energy is deposited within approximately 1 mm of the TES" (Sec. II, p. 2; Fig. 1(c))

**Internal evidence.** Fig. 1(c) shows the 80% and 90% equipotentials close to the TES at 100 V; the caption states more than 80% of the drop within 1 mm. The simulation is of an ideal field; data are at 50-90 V, and App. D reports screening charge under the SU-8 that changes the field.

**Literature.** Point-contact field concentration is standard electrostatics.

**Alternatives.** Space or trapped charge could move the drop away from the TES; App. D reports a small effect (eps_NTL 0.095 to 0.08).

**Standard practice.** A simulation with stated geometry is ordinary support; field-model inputs (space charge, boundary conditions on free surfaces) are not given. (P-20)

**Strongest reading.** For the ideal simulated field, most of the NTL energy is released within about 1 mm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Summary:** The simulated potential distribution supports it; real-field departures appear modest.

### A-03: Localisation enables scaling to larger absorbers

**Claim (verbatim).** "This localization enables scaling of the Ge absorber to larger volumes while preserving the TES signal amplitude." (Sec. II, p. 2; also Sec. VI (kilogram-scale))

**Internal evidence.** One 40 g device; no second size, no field or transport simulation of a larger crystal. In this device, space charge builds up in about 3 h (Fig. 7a) and eps_NTL already depends on field-shaping screening. The flat eps_NTL line of Fig. 6 is not a measurement against distance: eps_NTL comes from laser events at one illumination point (App. D). The 9-10% widths of the uniformly distributed L and K lines limit non-uniformity in this crystal only, and include trapping and saturation.

**Literature.** No outside source is offered for kilogram scaling.

**Alternatives.** In a kilogram crystal, longer low-field drift increases trapping and drift time, electrode area raises leakage, and recoil-phonon loss is unchanged. Nothing shown excludes these.

**Standard practice.** A scaling claim normally includes at least a simulation at the target size with trapping and leakage estimates. (P-13, P-14, P-20)

**Strongest reading.** The NTL potential drop, and so the signal per collected pair, is expected from electrostatics to stay concentrated near a point contact in a larger crystal; that collection efficiency, leakage and resolution are preserved is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 7(a); App. D
- **Would settle it:** Operate a several-hundred-gram crystal with the same contact, or simulate field, drift and trapping at 1 kg with the measured impurity level.
- **Summary:** Electrostatics supports concentration of the field, but no data or simulation beyond one 40 g crystal shows amplitude and performance preserved.

### A-04: Sensitivity raised by more than 100x

**Claim (verbatim).** "the point-contact geometry efficiently concentrates a substantial fraction of the energy released during charge drift onto a millimeter-scale TES layer, enhancing its sensitivity by more than two orders of magnitude." (Sec. VI, p. 8)

**Internal evidence.** No baseline is named in Sec. VI. One can be inferred from Fig. 6 and App. D: the same TES collects eps_NTL = 0.085 of NTL phonons, but less than 1e-3 of phonons emitted more than about 6 mm away, which is where most of the crystal volume lies. Averaging the red curve of Fig. 6 over a 30 mm x 10 mm cylinder (this review's estimate; points beyond the plotted 9.8 mm set between zero and the last value) gives a mean eps_R of 7e-4 to 9e-4, so the ratio is about 100 to 130. This compares near-sensor emission with bulk emission into the same sensor, not with a conventional NTL detector with large sensor coverage.

**Literature.** No source is cited.

**Alternatives.** A comparison with a planar NTL detector with more sensor area would give a different factor.

**Standard practice.** An enhancement factor needs a stated baseline. (P-14, P-16)

**Strongest reading.** Relative to phonons emitted throughout the bulk and read by the same small TES, localising NTL emission next to the sensor raises collection about 100-fold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; Fig. 6; App. D
- **Would settle it:** State the baseline and the collection efficiency of both cases.
- **Summary:** Fig. 6 implies about 100 times more than bulk-emitted phonons in the same sensor; the baseline is not stated and no conventional design is compared.

### A-05: Fast pulses support about 10 kHz counting

**Claim (verbatim).** "The measured TES time response of approximately 10 µs supports counting rates up to ∼10 kHz when readout of the additional NTD-Ge thermal-phonon sensor is not required." (Sec. VI, p. 8)

**Internal evidence.** Rise about 10 µs and decay about 20 µs (App. C; Fig. 5d agrees). At 10 kHz with a 30 µs occupied window the probability of another pulse in the window is about 1-exp(-0.3) = 26%. No high-rate data; App. C says 'exceeding several kHz'. The 200 µs template window is longer than the mean spacing at 10 kHz.

**Literature.** Not applicable.

**Alternatives.** Baseline shift and SQUID or ETF limits at high rate are not examined.

**Standard practice.** A rate capability is normally shown with a rate scan. (P-16)

**Strongest reading.** The pulse width permits kHz-scale counting with appreciable pile-up near 10 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C; Fig. 5(d)
- **Would settle it:** A laser rate scan up to 10 kHz with measured efficiency and resolution.
- **Summary:** 10 kHz is an estimate from pulse width; pile-up would be about a quarter of events.

### A-06: Sensitivity set by the band gap

**Claim (verbatim).** "enabling eV-scale sensitivity ultimately set by the semiconductor band gap." (Abstract)

**Internal evidence.** 0.78 eV photons, just above the Ge gap, give one-pair signals resolved from zero by more than 10 sigma (Fig. 2). The smallest visible excitation is therefore one pair.

**Literature.** Standard for NTL detectors [C-002].

**Alternatives.** Recoils need about 3 eV per pair on average and nuclear recoils more; the statement is about the sensitivity floor, which the photon data show.

**Standard practice.** Adequate for electronic excitations. (P-13)

**Strongest reading.** As written, for electronic excitations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-002
- **Summary:** One-pair signals from near-gap photons are resolved, so the floor is one pair.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
