# Group B: Drive, calibration and theory

### B-01: The algebra is right: |A| is largest, 1/3, at V2/V1 = 0.5.

**Check.** Re-derived: A(k) = −k for k < 1/4 and (1 − 8k)/(4k+1)² above; the derivative vanishes at k = 0.5. Whether the junction actually received this ratio is B-02 and B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5; SI 4
- **Summary:** The algebra is right: |A| is largest, 1/3, at V2/V1 = 0.5.

### B-02: Calibration shown for f on Device 1; 2f and phase calibration not reported.

**Claim (verbatim).** "We calibrated the effective AC voltage drop across the junction using standard monochromatic photon-assisted tunneling measurements" (p.5; SI 3)

**Internal evidence.** Fig. 10a shows the gap closing linearly in √Pmw at 1.405 GHz on Device 1. The 2.81 GHz map (Fig. 10b) is from a different device and closes near 0.135 √W against 0.235 √W in Fig. 10a, so the two frequencies (or devices) couple differently. No procedure is given for setting V2 = V1/2 at the Device 1 junction, or for the phase θ at the junction. SI 3 states P*mw = 0.23 W, but the axis is in √W and the intercept is 0.23 √W (P* ≈ 0.053 W).

**Literature.** The linear closing is the standard photon-assisted tunnelling calibration.

**Alternatives.** Unequal line transmission at f and 2f would change both the ratio V2/V1 and the effective θ.

**Standard practice.** Per-frequency calibration on the measured device and a phase reference (P-4, P-15).

**Strongest reading.** The fundamental amplitude is calibrated on Device 1; the ratio V2/V1 and the phase offset are not documented. Rectification and its reversal are relative observations, and η_S in Fig. 3c vanishes near θ = 0, ±π and peaks at ±π/2, so a large phase offset is not indicated. The amplitude mismatch itself is rated under B-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 3; Suppl. Fig. 10
- **Would settle it:** Single-tone dI/dV maps at both f and 2f on Device 1, and the phase calibration.
- **Summary:** Calibration shown for f on Device 1; 2f and phase calibration not reported.

### B-03: Labelled 2.10 Δ/e drive would give several hundred nA at zero bias; data show none.

**Claim (verbatim).** "Drive amplitudes Vac = V1 = 2V2 are normalized to the superconducting gap" (Fig. 2 caption)

**Internal evidence.** Fig. 2a,b label the diode traces 2.10 Δ/e, so V1 ≈ 397 µV, V2 ≈ 198 µV and a waveform peak 1.5 V1 ≈ 595 µV, above 2Δ/e = 378 µV. The paper's own Eq. (43) then gives a negative turn-on voltage, about −217 µV. Averaging a BCS I–V (Δ = 189 µeV, Γ = 0.02 Δ, RN = 160 Ω, 80 mK) over that waveform gives |I(V=0)| ≈ 560 nA. Figs. 2b, 2c have I ≈ 0 at V = 0. SI 6 requires V1 = 4Δ/3e = 1.33 Δ/e for zero turn-on.

**Literature.** Quasi-static averaging is used by the paper itself (SI 6); the reviewer checked that it agrees with Eq. (4) with the sign of B-06 corrected.

**Alternatives.** Vac may denote something else (total peak, or a generator-referred value), or V2/V1 at the junction may differ from 1/2. A total peak of 2.10 Δ/e still gives about 140 nA at zero bias.

**Standard practice.** One definition of Vac used throughout (P-8).

**Strongest reading.** The diode traces are real; their amplitude label, as defined, is not consistent with them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption and panels b, c; p.5; SI 6, Eqs. (43)–(45)
- **Would settle it:** State the junction-level V1 and V2 for every trace.
- **Summary:** Labelled 2.10 Δ/e drive would give several hundred nA at zero bias; data show none.

### B-04: Plotted breakdown is near 150 µV and SI 6 derives 190 µV.

**Claim (verbatim).** "breakdown occurs at VBD = 2∆/e + min[Vdrive (t)] ≈ 100 µV" (p.5)

**Internal evidence.** Fig. 2c data reach −0.05 µA at about −150 µV; current departs from zero near −120 µV. SI Eq. (46) gives 190 µV. With the labelled 2.10 Δ/e amplitude the formula gives 378 − 298 = 80 µV. The shaded boundary in Fig. 2c sits near −100 µV, inside the flat region.

**Literature.** Quasi-static threshold argument is standard.

**Alternatives.** Soft onset could move the visible breakdown by the broadening, a few µV to tens of µV.

**Standard practice.** One value with a stated criterion (P-8).

**Strongest reading.** A reverse window of roughly 100–150 µV is visible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 2c; SI Eq. (46)
- **Would settle it:** A stated breakdown criterion and junction amplitude.
- **Summary:** Plotted breakdown is near 150 µV and SI 6 derives 190 µV.

### B-05: pn differs from p−n except at θ = 0 or π.

**Check.** From Eq. (4), |Q−n(φ)| = |Qn(π − φ)| with φ = θ − π/2, so pn = p−n generically only when θ = 0 or π (mod π).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6
- **Summary:** pn differs from p−n except at θ = 0 or π.

### B-06: As written, Eqs. (3)–(4) predict the mirror-image diode polarity.

**Claim (verbatim).** "In the classical Tien-Gordon framework [32], these additional transition rates effectively modify the voltage biased unperturbed BCS density of states" (p.20, SI 5 (Eqs. 3–4, 17–21))

**Internal evidence.** With Eq. (1)'s drive, direct evaluation of Σ pn I0(V + nhf/e) with pn from Eq. (4) gives a characteristic of polarity opposite to the time average of I0(V + Vdrive(t)). Replacing V + nhf/e by V − nhf/e restores agreement (median difference below 3 nA with 3 µV broadening, against 150 nA or more as printed). From Eq. (30), the harmonic e^{+inωt} lowers the energy by nħω, but Eq. (20) attaches D0(E + nhf) to it. Fig. 2c's model curve has the correct polarity.

**Literature.** No outside source is needed; this follows from Eqs. (1), (23) and (30).

**Alternatives.** A different sign convention for the charge or voltage would have to be applied to Eq. (1) too; none is stated.

**Standard practice.** A self-consistent sign convention (P-9).

**Strongest reading.** The framework is right; one sign (and the p±n assignment in SI 5.4) needs correcting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (3), (4), (30); Fig. 2c
- **Would settle it:** Correct Eq. (3)/(18) or (30) and check SI 5.4.
- **Summary:** As written, Eqs. (3)–(4) predict the mirror-image diode polarity.

### B-07: One trace compared, with drive parameters unlike the experiment's.

**Claim (verbatim).** "The numerical results obtained from this extended Tien-Gordon framework (Fig. 2c,d, blue curves) show remarkable agreement with the experimental data across all operating regimes of the quasiparticle diode." (p.6)

**Internal evidence.** Only the θ = −π/2 trace at one amplitude is compared (Fig. 2c,d); 'all operating regimes' can at most mean its forward, reverse and breakdown ranges. Fig. 2c calls the curve a 'Numerical fit'. SI Fig. 12 uses V1 = 291 mV, V2 = 58 mV (presumably µV), T = 200 mK, RN = 155 Ω; the experiment states V1 = 2V2 = 2.10 Δ/e (397 and 198 µV), 80 mK, 160 Ω. The reviewer's calculation with 291 and 58 µV gives onset and breakdown near the data (+24 to +35 µV and −116 to −150 µV, depending on the Dynes width); with the stated amplitudes it does not (560 nA at zero bias).

**Literature.** Tien-Gordon theory is established.

**Alternatives.** Agreement obtained by adjusting V1 and V2 tests the waveform threshold picture, not the calibration.

**Standard practice.** Declare fitted parameters; compare several amplitudes and phases (P-16).

**Strongest reading.** The model reproduces one diode trace when V1 and V2 are free (V2/V1 ≈ 0.2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6; Fig. 2c legend; Suppl. Fig. 12 caption
- **Would settle it:** Model curves at the calibrated amplitudes for all traces of Fig. 2a,b.
- **Summary:** One trace compared, with drive parameters unlike the experiment's.

### B-08: Single-tone traces are symmetric, a useful control.

**Check.** Ext. Data Fig. 6 shows symmetric I–V at 2.81 GHz for four amplitudes, matching Jn² = J−n². No single-tone data at 1.405 GHz are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.3
- **Summary:** Single-tone traces are symmetric, a useful control.

### B-09: Classical averaging reproduces the calculated rectification; no interference-specific signature is tested.

**Claim (verbatim).** "By leveraging multi-photon quantum interference, the relative drive phase θ breaks time-reversal symmetry electrodynamically" (p.9, Conclusions; title)

**Internal evidence.** The phase does control rectification (Figs. 2, 3). Single-tone photon steps of hf/e are resolved (Suppl. Fig. 10d), so photon-assisted tunnelling itself is observed. But the diode traces show no such feature attributed to two-tone interference. In the reviewer's calculation (quasiparticle channel, Γ = 0.02 Δ, 3 µV broadening) the classical time average of the static I–V matches the sign-corrected multi-photon sum to a median of 3 nA or less, and at most about 30 nA, on currents of hundreds of nA. The SI's low-order interference picture (α ≪ 1, Fig. 13) is far from α1 ≈ 50–70. The supercurrent is modelled only quasi-statically (SI 7, ω = 0.001).

**Literature.** Photon-assisted tunnelling equals classical rectification when the nonlinearity is broad compared with ħω/e (C-005, C-006). Here the gap-edge width (a few µV) is comparable to hf/e = 5.8 µV, where C-006 expects deviations; the calculation shows they are small after the stated broadening. The biharmonic theory cited is for supercurrents (C-003).

**Alternatives.** Classical ac rectification by an asymmetric waveform, which the paper's data do not separate from 'interference'.

**Standard practice.** A test needing hf comparable to the nonlinearity scale (P-14).

**Strongest reading.** A phase-controlled biharmonic drive rectifies; the Tien-Gordon sum is a valid description, but the rectification does not require its quantum character.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (4); SI 6, SI 7; Suppl. Fig. 10d; C-005; C-006
- **Would settle it:** Show a feature of the biharmonic data that the classical average cannot reproduce, for example at higher f.
- **Summary:** Classical averaging reproduces the calculated rectification; no interference-specific signature is tested.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines
- Registry changes made in this phase: none
