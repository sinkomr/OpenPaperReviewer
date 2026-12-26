# Phase 3: group B, Lifetimes and loss extraction

### B-01: T1 rises with spacing

**Claim (verbatim).** "As we move the electrodes farther from the resonant mode, external coupling decreases, and the total phonon lifetime rises from 5 µs to 4.9 ms" (Sec. I, p. 2)

**Internal evidence.** Fig. 1b shows near-exponential decays over one to two decades with fits; Fig. 1c shows the same ordering across all devices (360 nm one point; 2800 nm cluster; 4760 nm 1.8–4.9 ms). 4.9 ms is the best 4760 nm device.

**Literature.** Not needed for the observation.

**Alternatives.** A slowly leaking drive or instrument ringing is unlikely: T1 scales with design and the fastest decay is 5 µs.

**Standard practice.** Ringdown data are shown (P-10); drive phonon numbers are given for these three.

**Strongest reading.** As written, for the three devices shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; paper: Table I
- **Summary:** Three clean ringdowns show it directly.

### B-02: κe extraction under dephasing

**Claim (verbatim).** "the slow time-averaged VNA response retains the Lorentzian form of Eq. B1 with κtot = κ + 2Γϕ , and κe is extracted correctly from the fit even though the apparent linewidth is inflated by dephasing." (App. B, p. 9)

**Internal evidence.** The argument assumes a noise correlation time short against 1/κ and 1/Γϕ, and the simulation takes it much shorter than both. Only the 2800 nm spectrum is shown (Fig. 5). At 4760 nm the dip depth is 2κe/κtot = 2×25/34 000 ≈ 1.5×10^-3 in amplitude (about 0.013 dB), and no such trace is shown.

**Literature.** Ref. 10 reports that frequency noise in this group's LN resonators is mainly telegraph switching of single TLS [C-005]; the fitted switching-rate parameters there are of order kHz, which is not fast against Γϕ of 17–60 kHz. Diameter-corrected circle fits are a standard robust route to external Q [C-008].

**Alternatives.** For slow noise the averaged line is an average of shifted Lorentzians: its area still scales with κe, but a Lorentzian fit to a non-Lorentzian shape can misjudge the area. A background ripple of 10^-3 would also bias a dip this shallow.

**Standard practice.** The fit for the device that carries the headline should be shown with its residuals (P-25).

**Strongest reading.** For fast noise, and as illustrated at 2800 nm, κe can be recovered despite dephasing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B; C-005; C-008
- **Would settle it:** Show the 4760 nm spectrum and fit with residuals, and repeat the simulation with telegraph noise at the measured switching rates.
- **Summary:** Shown for fast white noise and one 2800 nm spectrum, not for slow TLS noise or the 4760 nm fit.

### B-03: phonon-number calibration

**Claim (verbatim).** "This calibration requires only the known input power and the spectroscopically determined κe, with no assumptions about the cavity dynamics, frequency noise model, or nonlinearity." (App. C, p. 10)

**Internal evidence.** Eq. C2 follows from input–output theory when SOFF ≪ SON; units check (Pin/ħω0κe is a number). The input power at the sample is called known; the setup gives nominal attenuation only.

**Literature.** None needed.

**Alternatives.** An error of a few dB in line loss scales every n, including the "single-phonon" label. It does not change T1.

**Standard practice.** Line-loss calibration is normally stated (P-5).

**Strongest reading.** n(t) follows from Pin and κe; its absolute accuracy is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C
- **Would settle it:** The line-loss calibration and its uncertainty.
- **Summary:** The algebra holds, but how input power at the device was calibrated is not given.

### B-04: 21 ms internal lifetime

**Claim (verbatim).** "T1,in = 21(6) ms and a corresponding Qi = 5(1) × 108" (Sec. II, p. 3)

**Internal evidence.** Calculation: κi/2π = 32.5(7) − 25(2) = 7.5 ± 2.1 Hz, so T1,in = 1/(2π·7.5 Hz) = 21 ms, matching. Sensitivity: κe 20 % lower or higher gives κi/2π = 12.5 or 2.5 Hz, i.e. 13 or 64 ms. The coverage of the κe uncertainty is not stated for κe itself; the Fig. 1 caption calls the stated lifetime uncertainties 95 % confidence intervals. If the (2) is one standard deviation, a 95 % interval is about 14–47 ms; if it is already a 95 % interval, the quoted 21(6) ms is one. Reading Fig. 1c for the other five 4760 nm devices (Te, T1 in ms: (6.2,3.4), (6.3,3.1), (6.4,2.8), (5.2,2.5), (6.0,1.8); ±10 %) gives 1/(1/T1 − 1/Te) = 7.5, 6.1, 5.0, 4.8, 2.6 ms. Their mean T1/Te with the best device is 0.50, matching Table IV.

**Literature.** No outside check possible.

**Alternatives.** Device-to-device scatter in κe or κi; a κe bias from the shallow-dip fit (B-02). Neither is excluded.

**Standard practice.** A headline value should come with the distribution over devices and a confidence level (P-26). The abstract does say "up to".

**Strongest reading.** One 4760 nm device gives an inferred internal lifetime of about 21 ms at high phonon number, with large model-dependent uncertainty; typical devices give about 5 ms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Fig. 1c
- **Would settle it:** κe with a full uncertainty budget for this device, confirmed by a second method (for example a coupling sweep on matched devices).
- **Summary:** One best device, a small difference of two rates; the other five at this spacing give about 3–8 ms.

### B-05: internal lifetime above 10 ms

**Claim (verbatim).** "the internal phonon lifetime T1,in of our LN resonators exceeds 10 ms at gigahertz frequencies and millikelvin temperatures" (Sec. II, p. 3)

**Internal evidence.** The 2800 nm bound: κi/2π = 236(1) − 230(10) = 6 ± 10 Hz; "<16 Hz" is the central value plus the quoted uncertainty. Its confidence level is not stated. The Fig. 1 caption calls the stated lifetime uncertainties 95 % confidence intervals; if that covers the 230(10) Hz, the bound is at least a 95 % one. If the 10 Hz is one standard deviation, a one-sided 95 % limit is about 6 + 1.645×10 = 22 Hz, i.e. T1,in > 7 ms. The 4760 nm devices other than the best give about 3–8 ms (B-04).

**Literature.** None.

**Alternatives.** As B-04.

**Standard practice.** Bounds are normally quoted with a confidence level (P-26).

**Strongest reading.** The tabulated 2800 nm resonator (bound) and the best 4760 nm resonator have inferred T1,in above 10 ms; the other 4760 nm resonators do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Fig. 1c
- **Would settle it:** Stated confidence levels and per-device κi for all main-text resonators.
- **Summary:** Shown for one or two tabulated devices, with no stated confidence level for the bound; the other 4760 nm devices give about 3–8 ms.

### B-06: Qi and f·Qi bounds

**Claim (verbatim).** "corresponding to Qi > 4 × 108 and a frequency–quality factor product f ·Qi > 1018" (Sec. II, pp. 3–4 (and Abstract))

**Internal evidence.** Calculation: the 10 ms bound at 3.35 GHz gives Qi > 2π·3.35×10^9·0.010 = 2.1×10^8, as Table II says, not 4×10^8. 4×10^8 is 5(1)×10^8 minus its quoted uncertainty, at a confidence level that is not stated. If the κe uncertainty is one standard deviation, a 95 % upper κi of about 11.6 Hz (B-04) gives Qi ≈ 3×10^8 and f·Qi ≈ 1.1×10^18. At single phonons Table III gives 2.43×10^8, f·Qi = 8.7×10^17.

**Literature.** Ref. 9 finds an intrinsic bulk TLS loss tangent near 8.7×10^-8 in LN bulk resonators at 4–8 GHz [C-003], which would give a low-power Q of order 10^7. The values here are about 20–45 times higher and the paper does not discuss this. The source ties that bulk loss tentatively to defects in congruently grown LN, while these films are MgO-doped (Sec. II), so the benchmark may not transfer. A phononic bandgap, small mode volume and TLS saturation may also account for it; none is tested (P-15).

**Alternatives.** Power saturation of TLS raises the high-power Qi.

**Standard practice.** State drive power and confidence level with a bound.

**Strongest reading.** One device has Qi ≈ 5×10^8 at high power (about 3–10×10^8 allowing for κe uncertainty); 2.4×10^8 is quoted at single phonons.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Table III; C-003
- **Would settle it:** Qi with a stated confidence level and drive power, over several devices.
- **Summary:** 4×10^8 is the lower uncertainty edge of one device at high power; the 10 ms bound implies 2×10^8 and the single-phonon value is 2.4×10^8.

### B-07: T1 close to Te at wide spacings

**Claim (verbatim).** "For the two widest spacings, the measured T1 is either consistent with or close to the external coupling limit Te" (Sec. II, pp. 3–4)

**Internal evidence.** Table IV: T1/Te = 0.86(15), n = 16, at 2800 nm; 0.50(16), n = 6, at 4760 nm; best 4760 nm device 4.9/6.4 = 0.77.

**Literature.** None.

**Alternatives.** A κe overestimate or underestimate would shift all 4760 nm ratios together.

**Standard practice.** Quote the population, not the best device (P-21).

**Strongest reading.** 2800 nm devices are near the coupling limit; 4760 nm devices lose on average about half their energy by other channels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table IV; paper: Fig. 1c
- **Would settle it:** Report T1/Te per device with uncertainties for both spacings.
- **Summary:** True at 2800 nm (mean ratio 0.86); at 4760 nm the mean is 0.50.

### B-08: lifetime set by external coupling

**Claim (verbatim).** "we demonstrate that the measured lifetime is set by external coupling between the device and the measurement circuit rather than material loss" (Abstract (also "tracking the external coupling limit at each point", p. 2; "remain limited by external coupling", Sec. V))

**Internal evidence.** T1/Te: 0.37 at 360 nm (63 % of the decay rate is not external); 0.86 at 2800 nm; 0.50 mean at 4760 nm. So T1 does not track the limit "at each point". At 4760 nm the internal rate is, on average, as large as the external one.

**Literature.** None.

**Alternatives.** Internal loss (material, metal, radiation) accounts for the rest and is not identified.

**Standard practice.** A coupling-limited claim needs κi ≪ κe across the set (P-8).

**Strongest reading.** At 2800 nm the lifetime is mostly set by external coupling; elsewhere internal loss contributes a large or dominant share.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table IV; paper: Table I
- **Would settle it:** A gap sweep on matched resonators showing T1 = Te within uncertainty at the widest gap.
- **Summary:** External coupling dominates at 2800 nm only; at 360 nm and typical 4760 nm devices much loss is internal.

### B-09: extra loss at 360 nm

**Claim (verbatim).** "The implied internal lifetime of T1,in = 8.0(3) µs for this device likely reflects loss associated with the metal–LN interface" (Sec. II, p. 3)

**Internal evidence.** n = 1 at 360 nm (Table IV). Its defect size and frequency differ from the others.

**Literature.** Ref. 12 found aluminium on the defect limits Qi through ohmic, quasiparticle and metal mechanical loss [C-004].

**Alternatives.** Ohmic or quasiparticle loss in the metal, not only the interface; geometry-dependent radiation.

**Standard practice.** A mechanism needs a test that separates it (P-8).

**Strongest reading.** Electrodes close to the mode probably add loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table IV; C-004
- **Would settle it:** Several gaps at fixed geometry, with temperature and power dependence.
- **Summary:** Metal loss is plausible and hedged, but rests on one device that also differs in size and frequency.

### B-10: millisecond lifetimes at single phonons

**Claim (verbatim).** "external-coupling dominance and millisecond phonon lifetimes across multiple devices are retained even at single-phonon occupation levels" (Sec. II, p. 3)

**Internal evidence.** Fig. 1c has two green points: about (690, 580) µs and (6.3, 4.0) ms. So one device has a millisecond lifetime at single phonons and one has about 0.6 ms. No decay curve, occupation number or uncertainty is given. The second point implies T1,in ≈ 11 ms, the value used in Table III and Fig. 6.

**Literature.** None.

**Alternatives.** An occupation above one (input power not calibrated, B-03) would leave TLS partly saturated.

**Standard practice.** Power dependence down to n ~ 1 is the standard TLS test (P-24).

**Strongest reading.** Two resonators keep most of their high-power T1 at nominal single-phonon drive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Single-phonon ringdowns and T1 against phonon number for several devices.
- **Summary:** Only two single-phonon points are plotted, one below 1 ms, with no ringdowns shown.

### B-11: few intrinsic defects

**Claim (verbatim).** "We attribute the long T1 at single-phonon drive powers to a low number of intrinsic defects in these devices." (Sec. II, p. 3)

**Internal evidence.** Asserted. The measured dephasing, Γϕ/2π = 17–58 kHz (Table II), shows that fluctuating environments remain.

**Literature.** Ref. 10 attributes frequency noise in such devices to individual TLS [C-005].

**Alternatives.** TLS decay suppressed by the phononic bandgap; residual saturation; few resonant but many off-resonant TLS.

**Standard practice.** As P-24.

**Strongest reading.** A low number of near-resonant defects is one possible reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Power and temperature dependence of loss and frequency noise.
- **Summary:** No defect count, TLS spectroscopy or power and temperature dependence is shown.

## Group B summary

- Verdicts: 1 Supported, 9 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-06, B-10
- Registry changes made in this phase: none
