# Phase 3: Group E, Vortex regime

### E-01: Signal clusters around zero above −1 dBm

**Claim (verbatim).** "Above −1 dBm, the data points lose their coherent power dependence and cluster around zero within statistical error, indicating a return to a noise-dominated regime (Fig. 2B)." (Vortex Breakdown, p. 6)

**Internal evidence.** Apart from +1 and +3 dBm, the referenced values from −0.5 to +4 dBm lie between −0.002 and 0.107 nV, within about 1 propagated standard error of zero. Referenced zero means the raw signal is back at its −4.5 dBm level of about 0.9 nV.

**Literature.** No outside source is needed.

**Alternatives.** The points below −1 dBm are also within 2 standard errors of zero (C-04), so a change of regime is not needed.

**Standard practice.** None beyond propagated errors.

**Strongest reading.** As written, with 'zero' meaning the −4.5 dBm level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A, 2B
- **Summary:** The referenced points are compatible with zero apart from the two named peaks.

### E-02: Collapse when the self-generated field exceeds Bc1

**Claim (verbatim).** "At higher microwave powers, the signal collapses when the self-generated field exceeds Bc1 , marking the onset of a vortex phase-slip regime" (Abstract; p. 6)

**Internal evidence.** The 'collapse' is the raw signal returning from 0.84 to 0.95 nV, about its −4.5 dBm value. Bc1 = 0.82 µT is given without formula. No ambient-field shielding or cooling procedure is stated; an unshielded laboratory has tens of µT, above this value. No longitudinal voltage is shown for the phase-slip regime.

**Literature.** Field-cooled thin strips keep vortices above about Φ0/w² [C-012]; for w = 18 mm that is 6e-12 T (the measurement was on narrow Nb strips, so this is a scaling estimate). A film cooled in any ordinary residual field therefore already holds vortices.

**Alternatives.** Noise returning to the baseline; drift; vortices present at all powers.

**Standard practice.** Zero-field cooling in a shield, a measured entry field and longitudinal resistance (P-11).

**Strongest reading.** The referenced excursion is not seen between −1 and +0.5 dBm.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2A, 2B; paper: Methods p. 8; C-012
- **Would settle it:** Longitudinal and Hall data in a shielded cryostat with a known applied field stepped through the claimed entry value.
- **Summary:** No shielding, an underived Bc1 far below ambient field, and no vortex signature measured.

### E-03: Simulated field crosses Bc1 at the suppression point

**Claim (verbatim).** "This quantitative alignment confirms that the optomagnetically generated field is sufficiently intense to self-nucleate a vortex lattice." (Vortex Breakdown, p. 6)

**Internal evidence.** The paper notes that β comes from low-power data, so the crossing looks like an independent check. But β is poorly fixed (D-01): consistent refits put the crossing anywhere from about −1 to −7 dBm. Bc1(T) values are unsourced. Film screening would lower the generated field by many orders (D-03).

**Literature.** No outside source is needed.

**Alternatives.** The agreement follows from the choice of β and Bc1.

**Standard practice.** An independent field measurement.

**Strongest reading.** With β = 5.40 and the quoted Bc1, the curves cross at −1.25 dBm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2B, 2C
- **Would settle it:** Consistent refit and a stated Bc1 calculation.
- **Summary:** The crossing depends on a poorly constrained fit and an unsourced threshold.

### E-04: Two distinct re-emergent peaks at +1 and +3 dBm

**Claim (verbatim).** "Notably, this suppressed baseline is interrupted by two statistically distinct, re-emergent peaks at +1 and +3 dBm that rise well above noise and track the unattenuated continuation of the Meissner transport curve (Fig. 2B)." (Vortex Breakdown, p. 6)

**Internal evidence.** With propagated errors, +3 dBm is 0.325 ± 0.108 nV (3.0σ) and +1 dBm 0.179 ± 0.111 nV (1.6σ). The curve reads about 0.26 and 0.41 nV there. Outside Fig. 2B, the same subtraction gives 0.16 nV at +5.5, 0.24 at +6.5 and 0.19 at +10 dBm.

**Literature.** No outside source is needed.

**Alternatives.** +3 dBm is one low point among 30 powers; its chance of a 3σ excursion somewhere is small but not negligible, and it was not predicted blind.

**Standard practice.** Repeat the two powers with finer spacing (P-7).

**Strongest reading.** One point at +3 dBm stands out at about 3σ; +1 dBm does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A, 2B
- **Would settle it:** Repeated fine-step sweeps around +1 and +3 dBm.
- **Summary:** One 3σ point and one 1.6σ point, with similar excursions elsewhere in the sweep.

### E-05: Peaks are the n = 3 and 4 washboard harmonics

**Claim (verbatim).** "subsequently re-emerges at mode-locked vortex-washboard harmonics." (Abstract; pp. 6-7, Fig. 2C)

**Internal evidence.** In Fig. 2C the order steps to 3 at +0.75 and to 4 at +3.25 dBm, near the +1 and +3 dBm points (grid 0.5 dB). The velocity-versus-power relation behind the steps is not given. n = 1 needs v = a0 fmw = 125 m/s. A 1 mA current over 18 mm × 300 nm is 19 A/cm²; free flux flow with ρn ≈ 100 µΩ cm and Bc2 ≈ 10 T (assumed) gives about 0.02 m/s, before pinning. **Authors' reply.** p. 7 attributes the velocity to η(T) and the microwave-induced current density Jmw(T), not the bias, with details in the missing Supplementary Information. An alternating current gives no net drift over a period, and the cited washboard experiment used a dc drive; no velocity is shown.

**Literature.** The washboard effect was seen by mixing dc and ac currents in an untwinned crystal with a depinned lattice [C-008]. [30] notes that in planar films locking relies on an ordered lattice, typically with periodic pinning [C-007]; this film has random Y2O3 pinning.

**Alternatives.** Noise (E-04); any other power-dependent pickup.

**Standard practice.** Voltage steps in the I-V curve at v = n a0 fmw and their shift with frequency (P-13).

**Strongest reading.** Two excursions lie near powers at which an unexplained model places n = 3 and 4.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 2B, 2C; paper: Methods p. 7; C-007; C-008
- **Would settle it:** I-V curves showing locking steps that move with drive frequency.
- **Summary:** No measured velocity, no locking steps, and a dc drive far too small for the required vortex speed.

### E-06: n = 5 absent and n = 6 weak

**Claim (verbatim).** "Consequently, the n = 5 harmonic (+5.2 dBm) is entirely suppressed, while the n = 6 harmonic at +6.5 dBm exhibits only a weak, attenuated re-emergence." (Vortex Breakdown, p. 6)

**Internal evidence.** Fig. 2B stops at +4 dBm. Applying its subtraction to Fig. 2A: +5.0 dBm 0.06, +5.5 dBm 0.16, +6.5 dBm 0.24 ± 0.11 nV. The +6.5 dBm excursion is larger than the +1 dBm 'peak' (0.18 nV), but the unattenuated continuation would be about 0.9 nV there, so "weak, attenuated" holds relative to it. No point lies at +5.2 dBm.

**Literature.** No outside source is needed.

**Alternatives.** These are scatter of the same size as the named peaks.

**Standard practice.** Show the full range under one processing (P-4).

**Strongest reading.** Against the dashed continuation (Fig. 2B caption; p. 6), +5.0 to +6.5 dBm are strongly attenuated. A re-emergence at n = 6 (2.3σ, like scatter elsewhere) and suppression specific to n = 5 are not shown. The n = 3, 4 claim does not rest on this.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A
- **Would settle it:** Fig. 2B over the full power range.
- **Summary:** High-power points are far below the model continuation, but no n = 6 re-emergence is resolved from scatter.

### E-07: n = 1 and 2 lie below the Bc1 threshold

**Check.** Read as the onset powers of each order, n = 1 and n = 2 (onset −2.75 dBm) lie below the −1.25 dBm crossing in Fig. 2C. The n = 2 step itself extends to +0.75 dBm, so the reading as onsets is needed. This is a statement about the model's curves only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C
- **Summary:** As onset powers in Fig. 2C, both lie below the plotted crossing.

### E-08: Thermal loading above +4 dBm

**Claim (verbatim).** "At higher powers (> +4 dBm), local thermal loading begins to set in, as evidenced by the downward trend in the linear polarization control data (Fig. 2A)." (Vortex Breakdown, p. 6)

**Internal evidence.** From +4 to +10 dBm the control's weighted slope is −0.005 ± 0.010 nV/dB, compatible with zero (from +4.5 dBm, −0.012 ± 0.012); the whole series is compatible with a constant.

**Literature.** No outside source is needed.

**Alternatives.** Scatter.

**Standard practice.** A film thermometer or resistance monitor.

**Strongest reading.** The hedged wording "begins to set in" (p. 6) and a slightly negative slope do not conflict with the data, but no trend is resolved. It serves only the account of n = 5; no headline claim depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Would settle it:** R or temperature monitored during the sweep.
- **Summary:** The cited downward trend is not resolved in the control data.

### E-09: Vortex lattice mode-locks into a sliding state

**Claim (verbatim).** "At these resonant thresholds, the vortex lattice mode-locks into a highly ordered, synchronously sliding state [33]." (Discussion, p. 7)

**Internal evidence.** No measurement of lattice order or motion. At 0.82 µT the mean vortex spacing would be about 50 µm, 2000 times a0 = 25 nm, so locking would concern isolated vortices rather than a lattice on the pinning scale.

**Literature.** [33] reports x-ray evidence for a Bragg glass in the charge-density-wave material PdxErTe3; it is not about moving vortices [C-010].

**Alternatives.** As E-05.

**Standard practice.** As E-05.

**Strongest reading.** It is a proposed picture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; C-010
- **Would settle it:** Imaging or noise spectroscopy showing ordered vortex motion.
- **Summary:** No evidence is offered and the cited work concerns a charge-density wave.

### E-10: Pinning spacing a0 = 25 nm

**Claim (verbatim).** "Using the characteristic pinning spacing a0 = 25 nm, determined from the matching field (BΦ ) plateau in critical current measurements (Jc (B)) [32]" (Discussion, p. 7)

**Internal evidence.** 25 nm corresponds to a matching field Φ0/a0² = 3.3 T. The measurement is not on the paper's device.

**Literature.** [32] is a figshare dataset of Jc versus temperature, field and angle for a Ceraco M-type film; only its description was read, which mentions no matching plateau [C-009].

**Alternatives.** Random nanoparticle pinning need not give a single spacing or period.

**Standard practice.** Jc(B) of the film used, with the plateau marked.

**Strongest reading.** Not determined from the material read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 7; C-009
- **Would settle it:** The Jc(B) curve and the analysis giving 25 nm.
- **Summary:** The source data were not reachable and no plateau is shown.

### E-11: Threshold should shift to +3.25 dBm at 65 K

**Claim (verbatim).** "the threshold power required for vortex nucleation must shift upward (from −1.25 dBm at 80 K to a predicted +3.25 at 65 K; Fig. 2C)." (Discussion, p. 7)

**Internal evidence.** The value follows from the Fig. 2C curves. It inherits β and the unsourced Bc1(T).

**Literature.** No outside source is needed.

**Alternatives.** Not applicable to a prediction.

**Standard practice.** State the inputs.

**Strongest reading.** A conditional, testable output of the model as plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C
- **Would settle it:** The proposed temperature-dependent sweeps.
- **Summary:** It follows from the plotted model but not independently of its unestablished inputs.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
