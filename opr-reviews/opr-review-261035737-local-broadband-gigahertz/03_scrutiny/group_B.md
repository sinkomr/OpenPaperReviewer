# Group B: Shapiro-step detection and coupling mechanism

Passages re-read: Sec. 2 pp. 4–5; Fig. 1b–d (zoomed at 300 dpi); SI 7.2 (Fig. 6), SI 7.4 (Fig. 9); Sec. 4 p. 7; Fig. 2d,e. Deep-dives [64], [65], [62] were completed before these verdicts.

### B-01: step voltages equal nΦ0f

**Claim (verbatim).** "Gray lines in Figure 1c corresponding to Vn = nΦ0fac, with n an integer, show perfect correspondence between the expected step height and the experimental value." (Sec. 2, p. 5)

**Internal evidence.** At 2.873 GHz, Φ0f = 5.94 µV, so V1–V3 = 5.9, 11.9, 17.8 µV. The grey lines and the plateaus in Fig. 1c sit at about 6, 12 and 18 µV. The IV curves were obtained "by integrating the corresponding dV/dI curves" (SI 7.2), so the voltage scale depends on the lock-in amplitude dI = 48 nA and the integration, not on an independent DC voltmeter; this is a mild caveat on "perfect". Fig. 2e shows up to n = 7 steps at 4.10 GHz, a second frequency. No uncertainty on step voltages is given.

**Literature.** The relation V = nΦ0f is the ac Josephson effect [C-013, metadata only]; it is not in question.

**Alternatives.** Steps from internal resonances (as in [C-007]) occur at fixed voltages independent of drive frequency; the steps here sit at nΦ0f at the drive frequency, which excludes that.

**Standard practice.** An independent DC voltage readout and two or more frequencies would be usual (P-26); the second frequency is present in Fig. 2e.

**Strongest reading.** As written, within the resolution of the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, SI Fig. 6, Fig. 2e

### B-02: flux drive gives only even steps

**Claim (verbatim).** "Solutions of the RSJ model (see SI 7.4) show that only even Shapiro steps (V2n) would be present if the coupling were determined by a microwave field threading the SQUID." (Sec. 2, p. 5)

**Internal evidence.** SI 7.4 Eqs. 5–6 write Ic,eff = 2Ic cos(πΦ(t)/Φ0) with Φ(t) = ΦDC + ΦAC sin 2πft. For ΦDC = 0 the modulation contains only even harmonics of f, so only even steps follow. For ΦDC ≠ 0 the same equation contains odd harmonics. Fig. 9 does not state the ΦDC used.

**Literature.** Both cited sources qualify the statement. Kondo et al. [C-006]: "even order steps are dominant in the absence of DC magnetic field", while a DC field of half a flux quantum "dominantly enhances odd order steps". Mizugaki et al. [C-005]: the step order "can be controlled by external dc field".

**Alternatives.** A SQUID with junction asymmetry or loop inductance (Fig. 1b's Ic minimum is about 11 µA, not zero) also yields odd components under flux drive.

**Standard practice.** The condition on ΦDC and symmetry should be stated (P-28).

**Strongest reading.** For a symmetric SQUID at zero DC flux, a pure flux drive gives predominantly even steps.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 7.4 Eqs. 5–6; C-005; C-006
- **Would settle it:** RSJ flux-drive simulation at the measured ΦDC and junction asymmetry, showing the odd-step weight expected.

### B-03: the SQUID is driven by a microwave current (headline H-4)

**Claim (verbatim).** "In contrast, the curves in Figure 1c exhibit both even and odd steps, as would be the case for a SQUID driven by a microwave current." (Sec. 2, p. 5), with SI 7.4: "the device is predominantly driven by an oscillating microwave current flowing through the SQUID."

**Internal evidence.** Fig. 1c, at By = 0 mT, shows a clear n = 1 step of width comparable to n = 2 and 3. Fig. 1b places the Ic maximum within about 1 mT of By = 0, i.e. ΦDC ≈ 0.04 Φ0, where the cited flux-drive models give even-step dominance [C-005, C-006]. A second, independent signature supports the same conclusion: near an Ic maximum a flux drive suppresses Ic quadratically for small amplitude, whereas Fig. 1d shows Ic falling linearly with √P above threshold (B-07), as the current-drive RSJ predicts. Fig. 2e at 4.10 GHz also shows a full ladder of odd and even steps.

**Literature.** The current-driven RSJ has been used for SNS Shapiro response [C-004, supports in part]. Odd steps can arise under flux drive with an offset or asymmetry (B-02), but a prominent first step at near-zero offset is not what those models predict.

**Alternatives.** (1) Asymmetric SQUID under flux drive: gives weak odd steps near zero flux; not excluded quantitatively, but the linear Ic suppression argues against flux dominance. (2) Electric-field (capacitive) pickup by the leads also produces a microwave current; this does not contradict the claim, which concerns the drive's form, not its source.

**Standard practice.** A field sweep of the odd/even step weights (as in [C-006]) would make the case quantitative; the evidence shown is the usual kind.

**Strongest reading.** At By ≈ 0 the SQUID response is dominated by a microwave current through the junctions, not by flux modulation of the loop.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c, 1d; Fig. 2e; C-005; C-006

### B-04: leads act as antennas

**Claim (verbatim).** "We propose that the superconducting leads contacting the SQUID act as antennas and convert the incident microwave field into an AC current through the SQUID" (Sec. 2, p. 5)

**Internal evidence.** Stated as a proposal, then tested in Sec. 4–5: a flux-through-leads model reproduces the broadening and asymmetry of the maps qualitatively (E-01, E-02); SI Fig. 8 shows the resonator line even with the tip above the feedline (C-07), consistent with long-range pickup.

**Literature.** The AC-susceptibility analogy [48] is background only.

**Alternatives.** Capacitive coupling of the leads or cantilever to the electric field; pickup by wiring along the probe. The open end of the λ/4 resonator, where the electric field is largest, was not mapped (see D-02), so electric pickup is not excluded.

**Standard practice.** Mapping the E-field maximum, or comparing probes with different lead geometries, would separate magnetic from electric pickup (P-7).

**Strongest reading.** The microwave current through the SQUID is induced by pickup over an extended region of the probe, consistent with inductive coupling to the leads.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4 Fig. 3d,e; Sec. 5 Fig. 4; SI Fig. 8
- **Would settle it:** a ΔIc map at the open end of the resonator compared with the flux model and an electric-field model.

### B-05: detection threshold −31.8 dBm (0.5 µT)

**Claim (verbatim).** "A measurable suppression of Ic is first observed at an input power of −31.8 dBm (0.5 µT), indicated by the gray dashed line in the figure." (Sec. 2, p. 5)

**Internal evidence.** In Fig. 1d the dashed line lies at √P ≈ 0.93×10⁻³ √W, i.e. about −30.6 dBm, against 0.81×10⁻³ √W for −31.8 dBm: agreement within about 1 dB. "Measurable" is not defined (no noise level on Ic, no criterion). The threshold was measured at 2.873 GHz, chosen because a probe self-resonance gives "a high response" (SI 7.3), so it is not representative of other frequencies. The 0.5 µT conversion inherits A-04.

**Literature.** None cited for the number.

**Alternatives.** The onset point depends on the Ic determination criterion and on averaging.

**Standard practice.** A detection limit is normally given with the noise on the readout and the criterion used (P-12, P-21).

**Strongest reading.** At 2.873 GHz, on a probe self-resonance, Ic suppression becomes visible at about −31 to −30 dBm delivered to the feedline.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; SI 7.3; Table 1
- **Would settle it:** the Ic noise per point and the threshold criterion, repeated at a frequency away from the probe resonances.

### B-06: below threshold Ic is set by thermal fluctuations

**Claim (verbatim).** "Below the detection limit of −31.8 dBm, the critical current is determined by thermal fluctuations, not included in the simulations" (Sec. 2, p. 5)

**Internal evidence.** The only evidence is the mismatch between the noise-free RSJ and the data in Fig. 1d (onset at higher drive in experiment). No temperature dependence of the threshold, no switching-current distribution and no RSJ with noise is shown. The probe runs at 2.9 K with a sample at 870 mK; the thermal energy relative to the Josephson energy (EJ = Φ0Ic/2π ≈ 0.16 eV, about 1800 K, against kBT ≈ 0.25 meV at 2.9 K) is small, so a thermal-noise explanation needs at least an estimate.

**Literature.** [49]–[51] were not opened; they concern escape dynamics and phase slips in weak links. Thermal rounding of IV curves in SNS junctions is plausible, but the claim needs its own support here.

**Alternatives.** Rounding of Ic by electronic noise reaching the SQUID through 1 kHz filters (SI 7.2); low-frequency noise in the PID or lock-in; heating; a non-sinusoidal current–phase relation (noted for SNS arrays in [C-004]).

**Standard practice.** Threshold vs probe temperature, or RSJ with Johnson noise at 2.9 K reproducing the onset (P-24).

**Strongest reading.** The onset of Ic suppression is delayed relative to a noise-free RSJ model; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Sec. 2 p. 5
- **Would settle it:** the detection threshold measured at two or more probe temperatures, or an RSJ simulation with thermal noise matching the onset.

### B-07: linear Ic suppression consistent with current-driven RSJ

**Check.** Fig. 1d (zoomed): above √P ≈ 0.001 √W, Ic falls from 76.5 to about 67.5 µA at 0.0045 √W, close to linear; the simulated left edge falls from i = 1.0 to about 0.88 at iµw = 0.125, also linear. Fig. 2d gives an independent check: ΔIc on resonance goes from about 5.6 to 12.6 µA between −33 and −26 dBm, a factor of 2.25 against √(10^0.7) = 2.24. The mapping between the √W axis and iµw is not stated (P-22), which matters for B-09 but not for linearity.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: quantitative frequency and excitation-strength measurement using only DC readout (headline H-1)

**Claim (verbatim).** "The nonlinear Josephson response converts local GHz excitations into Shapiro steps, enabling quantitative measurements of microwave frequency signals and their excitation strength using only DC readout." (Abstract)

**Internal evidence.** Frequency: established by B-01 at two frequencies, read out with DC and 123 Hz lock-in electronics only. Excitation strength: what is measured is ΔIc, converted to a microwave current amplitude in the SQUID by comparison with the RSJ (Fig. 1d, B-09). The paper itself states that the conversion from field at the sample to current in the SQUID is "an a priori unknown coupling factor" that "is difficult to estimate accurately" (B-10); SI 7.3 shows this coupling varies strongly with frequency (probe self-resonances 2–3.1 GHz) and with position (non-local pickup, Sec. 5). No uncertainties are attached to Iµw, Bµw or thresholds (P-12). The ΔIc-to-Iµw mapping across the threshold offset in Fig. 1d is not described.

**Literature.** DC-readout Shapiro-step detection of microwaves is established on chip [C-008]; low-frequency readout of rectified microwave signals in scanning SQUIDs was reported by Black et al. [C-009], who also met substrate resonances.

**Alternatives.** Part of the Ic reduction could come from microwave heating of the probe (probe at 2.9 K, sample 870 mK), which reduces Ic without steps and would bias the Iµw estimate upward; not tested.

**Standard practice.** "Quantitative" normally means a calibrated transfer from the measured quantity to the physical one, with an uncertainty (P-13, P-27).

**Strongest reading.** Shapiro steps give an exact, DC-read measure of frequency; ΔIc gives a monotonic, approximately linear measure of the microwave current amplitude through the SQUID, usable for relative comparisons at fixed frequency and probe geometry. The local field amplitude at the sample is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2 p. 5 (unknown coupling factor); SI 7.3 Fig. 8; Fig. 1c,d; C-008
- **Would settle it:** a calibration of ΔIc against a known local field (e.g. a reference line of known current) across frequency, with uncertainties.

### B-09: 12.3 µA reduction ↔ 13.9 µA microwave current

**Claim (verbatim).** "we find that a reduction in Ic of 12.3 µA corresponds to a maximum detected microwave current amplitude of 13.9 µA in the SQUID." (Sec. 4, p. 7)

**Internal evidence.** 76.5 − 64.2 = 12.3 µA, consistent. The RSJ simulation at 4.1 GHz is not shown, nor how the threshold offset of Fig. 1d is handled, nor an uncertainty. Two tensions: (1) Fig. 3b's colour bar tops out near 11 µA, not 12.3 µA; (2) the map was taken at −29 dBm, whereas Fig. 2d gives 12.6 µA at −26 dBm and, by its own linear scaling (B-07), about 8.9 µA would be expected at −29 dBm. Frequency, position or drift may explain this; the paper does not say.

**Literature.** None.

**Alternatives.** The PID set point (V1/2) is not Ic; its reading differs from Ic by an amount that depends on step shape.

**Standard practice.** Show the simulation used and propagate uncertainties (P-3, P-22).

**Strongest reading.** The maximum microwave current through the SQUID in the map is of order 10–15 µA.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4 p. 7; Fig. 3b colour bar; Fig. 2d
- **Would settle it:** the 4.1 GHz RSJ curve used for the conversion, and the drive frequency of the Fig. 3 map relative to Fig. 2d.

### B-10: unknown coupling factor

**Check.** A stated limitation, supported by SI 7.3 (frequency-dependent coupling) and Sec. 5 (position-dependent coupling).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04 (D-02, E-04, E-05), B-06 (F-01), B-07 (B-09)
- Registry changes made in this phase: none in this group
