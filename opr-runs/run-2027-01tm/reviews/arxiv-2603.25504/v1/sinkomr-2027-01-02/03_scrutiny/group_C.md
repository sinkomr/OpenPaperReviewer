# Group C: ac susceptibility and glassy state

### C-01: which ac peak moves with frequency

**Check.** Fig. 2c (3.4 T) shows an upper peak near 6 K that does not move and a lower peak that moves up with frequency, but the lower peak is at about 4.07 to 4.25 K (inset and S10d), not 3.5 K as the text says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. S10d; p. 5
- **Would settle it:** correcting the stated temperature.
- **Summary:** The shift is shown, but the peak is near 4.1 K rather than 3.5 K.

### C-02: no shift at 0, 1.7 and 3.95 T

**Check.** S10a-c show no visible shift at these fields. This is a useful control: the dispersion appears only near HC2. No numerical bound on the shift is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The control fields show no visible dispersion.

### C-03: Tg taken from a linear fit of Tf against log f

**Claim (verbatim).** See registry (p. 5).

**Internal evidence.** A line Tf = T0 + s log10 f has no finite limit as f goes to 0, because log f goes to minus infinity. Refitting the four points read from S10d (4.09, 4.14, 4.20, 4.25 K at 13, 43, 123, 317 Hz) gives s = 0.117 K per decade and T0 = 3.956 K. That is the value at log f = 0, which is f = 1 Hz. It reproduces the quoted 3.96 K.

**Literature.** The cited method [C-009] obtains TSG by extrapolating Tf to zero frequency, not by reading a logarithmic fit at 1 Hz.

**Alternatives.** Not applicable: this is an arithmetic step.

**Standard practice.** Fit Tg, z nu and tau0 together with uncertainties, or take Tg from an independent dc or nonlinear-susceptibility measurement.

**Strongest reading.** 3.96 K is the fitted Tf at 1 Hz. The freezing temperature in the static limit is lower or undetermined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5 and Fig. S10d; C-009
- **Would settle it:** a joint three-parameter fit over a wider frequency range.
- **Summary:** The quoted Tg is the value at 1 Hz, not the zero-frequency limit.

### C-04: relaxation time and exponent

**Claim (verbatim).** "yielding τo ≈ 4.21 × 10-8 s and zν = 4.24" (p. 5)

**Internal evidence.** The data are four frequencies over 1.4 decades and a total shift of 0.16 K, with Tg fixed beforehand (C-03). Refitting log10 f against log10(Tf/Tg - 1) with points read from S10d: Tg = 3.96 K gives z nu = 3.9 and tau0 = 1.2x10^-7 s; 3.8 K gives 7.2 and 7x10^-10 s, with a smaller residual; 3.6 K gives 11 and 2x10^-11 s; 3.0 K gives 23 and 6x10^-12 s. The differences from the paper at 3.96 K reflect reading accuracy. tau0 spans more than four orders of magnitude over choices of Tg that the data allow.

**Literature.** The relative shift per decade, 0.117/4.17 = 0.028, lies between the canonical spin glass (0.005) and cluster glass (0.086) examples in [C-009] and far below the superparamagnet value 0.28; it is within the 0.001-0.08 range for spin glasses in [C-011].

**Alternatives.** Domain-wall or phase-boundary dynamics at a first-order transition, which is where 3.4 T sits, also give a frequency-dependent peak; a power law is not a test against it.

**Standard practice.** Several decades of frequency, chi'', uncertainties on Tf (P-19, P-25).

**Strongest reading.** Slow dynamics with a weak frequency dependence; tau0 and z nu are not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2c, Fig. S10d; C-009; C-011
- **Would settle it:** chi'(T) and chi''(T) from about 0.1 Hz to 1 kHz or more, fitted with Tg free.
- **Summary:** With Tg free, tau0 varies by more than four orders of magnitude.

### C-05: no superparamagnetism

**Check.** The small relative shift (0.028 against about 0.3 for superparamagnets [C-009]) argues against independent superparamagnetic particles. Micrometre-scale EDX maps cannot exclude nanoscale inclusions, so "exclude the possibility of any" goes further than the evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. S2; C-009
- **Would settle it:** a local probe, or magnetization scaling above TN.
- **Summary:** Superparamagnetism is unlikely but not excluded by EDX.

### C-06: spin-cluster glass from noncollinear textures

**Claim (verbatim).** "ac susceptibility measurements, and Hall analysis, reveals the formation of a spin-cluster-like glassy magnetic phase attributed to noncollinear spin textures." (Abstract)

**Internal evidence.** A small frequency shift of one chi' peak at 3.4 T, absent at 0, 1.7 and 3.95 T. The type of cluster rests on tau0 (C-04), and the link to textures on the Hall residual (D-06).

**Literature.** MFM at these fields reports stripe domains and domain walls, densest near 3.4 T [C-002], and discusses domain orientation [C-003]. Neither establishes a spin glass or noncollinear spin structure.

**Alternatives.** Domain-wall motion and phase coexistence at the first-order transition explain dispersion at HC2 without a glass. Nothing in the paper separates them. Charge-density-wave changes with magnetic state are also reported for this compound [C-004].

**Standard practice.** chi'', a wider frequency span, relaxation or memory effects (P-25).

**Strongest reading.** There are slow magnetic dynamics near 4 K around HC2. A glass, spin clusters and noncollinear textures are possibilities.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, S10; C-002; C-004
- **Would settle it:** chi'' and memory or relaxation measurements at 3.4 T, plus a magnetic-structure probe.
- **Summary:** Slow dynamics are seen; glass, clusters and noncollinearity are not shown.

### C-07: what the MFM studies observed

**Claim (verbatim).** See registry (p. 8).

**Internal evidence.** None; the claim is a report of other work.

**Literature.** [C-002] states that stripe-domain density is largest at the transition near 3.40 T: supported. [C-003] (read as its arXiv version) discusses more randomized domain orientation and topological spin textures at the second transition; the word "bubble" is not in its main text and its supplement was not available. The same study [C-002] reports no detectable domain walls on the plateau.

**Alternatives.** Stripe domains and domain walls are not by themselves topological textures.

**Standard practice.** Not applicable.

**Strongest reading.** Domains are densest near 3.4 T; topology is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** the published text and supplement of [16].
- **Summary:** The stripe-domain report is confirmed; bubble domains could not be checked.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
