# Group C

### C-01: Six-fold noise maps

**Claim (verbatim).** "The sixfold symmetry in the autocorrelation maps [Fig. 3b, inset] suggests that the vortices spatially modulate the amplitude of magnetic noise." (Sec. IV, p. 2)

**Internal evidence.** The two insets carry red guide dots on weak, partly stripe-like maxima. No significance measure, peak spacing or comparison with a0 (about 1.26 µm at 15 G, calculated) or with the static vortex map is given.

**Literature.** None cited.

**Alternatives.** Pixel noise, scan lines or optical non-uniformity can give autocorrelation structure.

**Standard practice.** A null map (off flake or above Tc) and a registered static map would be expected (P-6).

**Strongest reading.** The noise maps are not inconsistent with vortex-scale modulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3b
- **Would settle it:** Cross-correlate the noise map with the static vortex positions and show an off-flake autocorrelation.
- **Summary:** Six-fold structure is judged by eye in noisy autocorrelations.

### C-02: Signatures in both bands

**Check.** Fig. 3c,d show Γ1 and Γ2 rising and falling with temperature at five or six fields, well above the scatter at low and intermediate fields.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both rates show clear temperature dependence at several fields.

### C-03: Hopping and jitter description

**Claim (verbatim).** "which we describe using models of thermally activated flux hopping and viscous jitter of vortices" (Abstract)

**Internal evidence.** The joint fit follows the broad Γ1 and Γ2 curves. The construction is more flexible than the text suggests: Γ2 hopping has a log-normal barrier spread and lower cutoff that Γ1 hopping does not (Methods VII); the two bands have separate amplitude scales (log10 C1 = 8.91, C2 = 11.93); the abrupt Γ2 drop is produced by an inserted switch C(T − T*) of fitted width (Eq. S21); the jitter drag is 41 ± 12 times Bardeen–Stephen. Methods VII says the barrier goes as (1 − T/Tm0); Methods IX calls the hopping-model dependence two-fluid (1 − (T/TU)^4), and ED Fig. 9 writes (1 − T/Tc) with U0 = 614 K against 624 K in Table II.

**Literature.** Basis models [C-001, C-009, C-013, C-014, C-015] are standard; only abstracts or records were read.

**Alternatives.** A second pinning population, or another MHz-band source that stops at melting, could give the Γ2 plateau; no fit with an alternative is reported for this part (only the free-vortex term is tested, Table IV).

**Standard practice.** An independent test of one mechanism (frequency dependence at fixed T, B) would separate them (P-13).

**Strongest reading.** The data can be described by hopping plus a term that is switched off at the melting line.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods VII, VIII, X; Table II; Fig. 4c
- **Would settle it:** Measure the noise spectrum at several frequencies at fixed T and B and compare with the predicted Lorentzian corner frequencies.
- **Summary:** A flexible 22-parameter construction fits; the two mechanisms are not isolated.

### C-04: Single mechanism for both bands

**Claim (verbatim).** "This model explains how a single mechanism manifests as a temperature-dependent noise spectrum, which produces features in different frequency bands at different temperatures." (Sec. IV, p. 3)

**Internal evidence.** Common Γ0 and U0 place the Γ2 and Γ1 features at their temperatures. The amplitudes are free and separate (C1, C2) and only Γ2 gets a barrier distribution, so the relative size of the two bands is not tested (C2/C1 is about 1000; their units are not given, so whether this is a unit conversion cannot be checked). The claim itself is about where features appear: Γ0 and U0 are shared, and Methods X says Γ2 fixes Γ0 for both probes. The separate scales and the Γ2-only spread are stated in Methods VII and Table II.

**Literature.** Hopping noise with a distribution of barriers is established in flux-noise work [C-010, abstract].

**Alternatives.** Two separate fluctuator populations would fit equally with two amplitudes.

**Standard practice.** A single spectrum S(Ω) with one amplitude and one distribution would be fitted to both bands.

**Strongest reading.** One Arrhenius rate law can place features in both bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Methods VII, X; Table II
- **Would settle it:** Refit with one amplitude and one barrier distribution for both bands, or show that C2/C1 equals the predicted transfer-function ratio.
- **Summary:** Shared rate law places both features; band amplitudes and barrier spread are fitted separately, as the paper states.

### C-05: Cutoff follows melting line

**Check.** Recomputed T* = 94.06 K × [1 − (B/1044 G)^(1/1.55)] gives 88.5, 82.5 and 69.6 K at 13, 40.4 and 129.1 G, matching the dots of Fig. 5b. Tm0 and B0 are fitted and α is taken from [8]; agreement of B0 with [8] is judged under E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d inset, Fig. 5b
- **Summary:** Five cutoffs follow the melting form with two fitted constants.

### C-06: Static pattern disappears at the cutoff

**Claim (verbatim).** "we observe a sharp disappearance of the static vortex pattern at the cutoff temperature [33, Extended Data Fig. 14]" (Sec. IV, p. 3)

**Internal evidence.** In ED Fig. 14b,c the static vortex peak falls to noise between 80 and 81 K and Γ2 drops between 81 and 82 K, so the two nearly coincide in that data set (17.6 G), which is what the claim says. The paper's melting line for the noise sample gives T*(17.6 G) = 87.3 K (calculated from Tm0 = 94.06 K, B0 = 1044 G, α = 1.55), about 6 K higher. The sample of ED Fig. 14 is not named. It could be the Tc = 86.4 K flake, which would explain the difference.

**Literature.** Loss of vortex contrast at melting is reported [C-004, abstract].

**Alternatives.** Motional averaging from depinned vortices also erases a time-averaged pattern.

**Standard practice.** The sample and its Tc should be stated, and static and noise data shown on the flake of Fig. 3 (P-15).

**Strongest reading.** In one flake, static contrast and Γ2 fall together.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 14; Fig. 3d; Table II
- **Would settle it:** Name the sample of ED Fig. 14; if it is the Tc = 95.4 K flake, explain the 6 K difference from Fig. 3d.
- **Summary:** Coincidence shown in one unnamed flake; its 81 K drop differs from the noise flake's fitted 87 K.

### C-07: MHz noise tied to the vortex solid

**Claim (verbatim).** "From these observations, we conclude that the MHz band noise is associated with the vortex solid/glass phase." (Sec. IV, p. 3)

**Internal evidence.** Fig. 3d shows the sharp Γ2 drop moving down in temperature with field, on a line of melting form (C-05). ED Fig. 14 shows Γ2 and static order falling together.

**Literature.** Consistent with melting seen by local probes [C-004, abstract].

**Alternatives.** A depinning line rather than melting would give a similar drop; the claim says only solid/glass.

**Standard practice.** A second probe of the transition on the same flake would be stronger (P-13).

**Strongest reading.** Strong MHz noise is present below a field-dependent line and absent above it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 5b, ED Fig. 14
- **Summary:** Γ2 collapses along a field-dependent melting-like line.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
