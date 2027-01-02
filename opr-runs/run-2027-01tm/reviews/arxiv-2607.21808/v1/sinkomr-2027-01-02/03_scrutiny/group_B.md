# Phase 3: Group B: Isolating the intrinsic signal

### B-01: The 2ω normalization matches the gradients of the two heaters but not the flake temperature rise

**Claim (verbatim).** "exploiting the directional nature of linear thermoelectric effects, we effectively isolate the intrinsic nonlinear response" (Sec. II, p. 3; SI VI.B)

**Internal evidence.** The idea is sound: a term odd in the gradient cancels on reversal. But the odd term is A0·A1·dS/dT (Eq. 16): A1 sets the gradient and A0 the flake temperature rise. The 2ω ratio measures A1 only. After normalizing, the remainder is (r-1)/2 times the odd term, with r = (A0/A1 for heater 2)/(A0/A1 for heater 1). In Fig. S6 (TaIrTe4 NLS, 292.5 K) the symmetrized part is 0.205 µV and the antisymmetrized 8.65 µV, a ratio of 2.4%, so r = 1.047 reproduces all of it. The two heaters are visibly not equivalent at the flake: Fig. S6c gives 360 µV at 2.45 mA and 345 µV at 2.30 mA, 60 and 65 µV/mA² (9±3% apart); in the NLN device the ratio is about 1.8 (Fig. S7c), and in the forbidden-test device about 5 (Fig. S10c). The symmetrized part is proportional to I⁴ like the odd part, so its linearity in gradient squared (Figs. 1h-j, 2e-g) does not discriminate.

**Literature.** A two-heater phase-shift method is used by Arisawa et al. [C-007], which the paper cites as equivalent.

**Alternatives.** Unequal flake temperature rise (not excluded); unequal heater resistance nonlinearity (Pt rises reported equal within an unstated sensitivity, SI XII.A). Where dS/dT vanishes the odd term vanishes: for the WTe2 NLS device S_bb peaks near 35 K (Fig. S2a) and Fig. S9a shows a small antisymmetrized signal there, so the 35 K WTe2 NLS value is protected from this mechanism.

**Standard practice.** Measure the flake temperature rise per heater (flake resistance, as in Fig. S19d) and normalize both A0 and A1, or null the linear term with two phase-shifted heaters (P-12).

**Strongest reading.** Symmetrization removes the odd term to the accuracy with which the two heaters heat the flake equally, which is not measured. It is adequate where dS/dT is near zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI VI.B, Eq. 16, Fig. S6; C-007
- **Would settle it:** Flake resistance thermometry under each heater, giving r with an uncertainty below 1%, compared with the symmetrized/antisymmetrized ratio for every device and temperature.
- **Summary:** The 2ω normalization matches the gradients of the two heaters but not the flake temperature rise; a 5% mismatch would give the whole remainder in Fig. S6f.

### B-02: Cancels like the other odd term, so it is removed only as well as the two heaters match

**Claim (verbatim).** "We additionally rule out contributions to the measured response arising from the temperature dependence of the heater resistance" (Sec. II, p. 3; SI VI.C)

**Internal evidence.** The heater term produces a 4ω gradient and therefore an odd voltage; the same reversal removes it. It is not "ruled out": Fig. S9b shows it is a noticeable part of the raw signal, and its removal depends on the two heaters having the same nonlinearity, which SI XII.A reports as equal within an unstated sensitivity.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-8, P-12.

**Strongest reading.** The heater term is suppressed by symmetrization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI VI.C, XII.A
- **Would settle it:** Quote the measured difference in the two heaters' resistance nonlinearity.
- **Summary:** Cancels like the other odd term, so it is removed only as well as the two heaters match.

### B-03: No such analysis is shown, and the TaIrTe4 NLN 4ω/2ω ratio matches that of a temperature-dependent linear signal

**Claim (verbatim).** "This enables an analysis analogous to that described above to isolate the intrinsic nonlinear thermoelectric response, namely the NLN effect." (SI VI.B, p. 21)

**Internal evidence.** In the TaIrTe4 NLN device both heaters give positive 2ω and 4ω (Fig. S7c,d), so the parasitic along-strip gradient does not reverse, and its dS/dT term does not reverse either; symmetrization keeps it. The SI says the whole signal "could be incorrectly attributed" and proposes separating the channels with the field-induced Nernst voltage, but shows no result. Estimate: V4/V2 for this device is 0.61/17 = 0.036 (heater 1, 2.17 mA) and 0.67/12.7 = 0.053 (heater 2, 2.52 mA). In the TaIrTe4 NLS device, where the 4ω signal is 98% temperature-dependent linear response, V4/V2 = 11.5/360 = 0.032 and 9.3/345 = 0.027. Parasitic voltage along the strip is S_bb times grad_b T, the same coefficient as in the NLS device. The NLN 4ω signal therefore has the size expected from the temperature dependence of the parasitic Seebeck voltage. The comparison is between two devices with different heating, so it is an order-of-magnitude argument (readings ±10%).

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** Temperature-dependent parasitic Seebeck response: not excluded. The argument offered against parasitic NLS (different temperature dependence of coefficients) does not address this term.

**Standard practice.** Show the separation, or a device in which the along-strip 2ω signal is null.

**Strongest reading.** A non-reversing 4ω voltage exists in the TaIrTe4 NLN channel at 292.5 K; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S7, SI VI.B
- **Would settle it:** Measure flake temperature rise per heater and dS_bb/dT, and subtract the predicted parasitic term; or repeat on a device with no resolvable parasitic 2ω signal.
- **Summary:** No such analysis is shown, and the TaIrTe4 NLN 4ω/2ω ratio matches that of a temperature-dependent linear signal.

### B-04: A transverse Seebeck voltage must reverse with the gradient

**Claim (verbatim).** "including the geometry used to measure the nonlinear Nernst effect wherein we attribute the second-harmonic voltage response to the transverse Seebeck effect as explained earlier." (SI VI.B, p. 20 (also Sec. II, p. 3, for WTe2))

**Internal evidence.** Eq. 9 gives a voltage linear in grad_a T, so it must change sign when the other heater reverses the gradient with the voltage leads unchanged (stated convention, SI VI.B; Fig. S7a,b). Fig. S7c shows a positive 2ω voltage for both heaters, and the text of p. 20 says it "does not change sign". The dominant transverse linear signal in the TaIrTe4 NLN device is therefore not the transverse Seebeck effect; an along-strip gradient (contacts, heater geometry) is the obvious candidate, which the SI itself raises. For WTe2 the swap data of the NLN device are not shown. There, Table S1 gives an offset below 0.5 degrees, and the 2ω ratio in Fig. 1g (about 0.047 µV/K) would need |S_aa - S_bb| of about 5 µV/K, larger than the roughly 3 µV/K seen in another device (Fig. S5).

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** A sign convention reversed between the two heater runs would contradict the SI statement that it is unchanged.

**Standard practice.** Show the 2ω heater-swap data for every device.

**Strongest reading.** Part of the transverse 2ω signal may be transverse Seebeck; in TaIrTe4 most of it is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S7a-c; paper: SI I.B, Eq. 9
- **Would settle it:** Heater-swap 2ω data for the WTe2 NLN device and a decomposition of both devices into reversing and non-reversing parts.
- **Summary:** A transverse Seebeck voltage must reverse with the gradient; in Fig. S7c it does not.

### B-05: Swapping the probe pair flips the 4ω sign while swapping the heater does not

**Check.** Fig. S8c shows C1 and C2 of opposite sign and C2 and C3 of the same sign. This shows that an along-channel gradient can dominate the 4ω voltage in a nominally transverse channel, which is the concern raised under B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Summary:** Swapping the probe pair flips the 4ω sign while swapping the heater does not.

### B-06: In Fig. S13 the 4ω signal at 17.777 Hz is about 28% larger than at 7.777 and 11.111 Hz

**Claim (verbatim).** "since the voltage responses are independent of the driving frequency of the heater current, the capacitive coupling between the heater electrode and the voltage detection channel as described in Sec. VIII does not contribute to the measured thermoelectric voltage responses" (SI IX, p. 27)

**Internal evidence.** Read at 300 dpi from Fig. S13 (silica WTe2 NLS device, 5 K): |V4| at I⁴ about 3.2×10⁻⁷ is 0.29, 0.29 and 0.37 µV (±0.01) at 7.777, 11.111 and 17.777 Hz, and the fitted slopes differ in the same ratio; the x ranges are equal. The 2ω panels agree. 17.777 Hz is the frequency used for the measurements (p. 7). The Si/SiO2 device (Fig. S14) shows agreement within noise. The signal at 5 K is mostly raw and unsymmetrized, so the difference may sit in the odd term, but the statement of frequency independence does not hold for it. The SI's thermal-time-constant inference (f < 1/tau_th) rests on the same statement.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Reply from the paper.** SI VIII states that capacitive pickup of the heater voltage appears in the odd harmonics (Fig. S12), and on Si/SiO2 the 2ω and 4ω signals agree from 7.777 to 107.777 Hz (Fig. S14). The exclusion of capacitive coupling therefore stands; the silica difference calls for a caveat.

**Alternatives.** Drift between runs, or a frequency-dependent parasitic coupling or thermal lag; none is tested.

**Standard practice.** A frequency sweep of the symmetrized 4ω signal on the silica devices with repeats (P-13).

**Strongest reading.** The 2ω signal is frequency independent; the 4ω signal is independent on Si/SiO2 but not shown to be on silica.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S13, Fig. S14, SI VIII
- **Would settle it:** Repeated frequency sweeps of the symmetrized 4ω signal on the silica devices.
- **Summary:** In Fig. S13 the 4ω signal at 17.777 Hz is about 28% larger than at 7.777 and 11.111 Hz.

### B-07: Eq. 14 gives about 13%

**Claim (verbatim).** "a direct estimate based on Eq. 14 shows that the sixth-order contribution to the fourth-harmonic voltage amounts to only about 4% of the fourth-order contribution" (SI IX.B, p. 29)

**Internal evidence.** Eq. 14: V6 = I⁶R6/(4√2), and the R6 part of V4 has magnitude 3 I⁶R6/(2√2) = 6 V6. Fig. S15 at 7 mA: V4 = 2.1 µV, V6 = -0.044 µV. 6 × 0.044 / 2.1 = 0.126. The quoted 4% corresponds to a factor 2 instead of 6. The conclusion that fourth order dominates survives; the dc-offset estimate (about 8.5 mA) checks.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-2.

**Strongest reading.** Sixth-order terms are about 13% of V4 at the largest current.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 14, Fig. S15
- **Would settle it:** Correct the number.
- **Summary:** Eq. 14 gives about 13%.

### B-08: Plausible for a thin, well-conducting flake on silica under the model used

**Check.** A 20 nm flake with conductivity some 30 times that of the substrate carries little vertical flux. This is a model result and assumes no interface resistance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S20d
- **Summary:** Plausible for a thin, well-conducting flake on silica under the model used.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
