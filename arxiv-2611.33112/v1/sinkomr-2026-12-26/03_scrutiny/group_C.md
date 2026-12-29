# Group C: Temperature dependence

### C-01: TLS model describes D5 below 300 mK

**Check.** Fig. 4a curves follow the data, with a few low-power points near 35 mK off by about 5%. Quasiparticle loss is negligible here: exp(-Δ0/kBT) with Δ0/kB = 1.764×4.27 K = 7.5 K is about 10⁻¹¹ at 300 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curves follow the data over power and temperature.

### C-02: TLS plus quasiparticles up to 1 K

**Claim (verbatim).** "the temperature dependence of Qi can be described by including both TLS contributions and thermally generated quasiparticles"

**Internal evidence.** Fig. 4b,c and S10 fits follow the data. Recomputed at 1 K with αk = 0.025, f = 5.5 GHz, Tc = 4.27 K: QQP ≈ 2×10⁵ and δf/f0 ≈ -18 ppm, matching the panels. αk from loss and from shift agree within about 10% (Fig. S11e).

**Literature.** Mattis-Bardeen forms as cited.

**Alternatives.** A second mechanism with similar temperature dependence; the matching αk values argue against a large one.

**Standard practice.** Eq. 4 omits the film-thickness factor between surface and bulk limits, so αk is an effective value (P-14).

**Strongest reading.** Standard TLS plus equilibrium quasiparticles account for D2, D3 and D5 up to 1 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4b,c, S10, S11e
- **Summary:** Magnitudes recompute from Eqs. 4-6.

### C-03: Extra activated loss in high-temperature and long-BOE films

**Claim (verbatim).** "temperature-dependent measurements reveal that high-temperature-grown films and films subjected to extended buffered-oxide etch treatment exhibit additional temperature activated loss"

**Internal evidence.** D6-D9 (three wafers, three treatments) and D4 show Qi falling below 200 mK, which quasiparticles cannot do. For BOE on seeded films the only long-etch chip is D4; its same-wafer partner D2 (1 min) shows none. Two of the four high-temperature chips also had 30 min BOE, so the abstract's second group, apart from D4, is inside the first.

**Literature.** Bahrami et al. report activated loss with activation temperatures down to 0.3 K in Ta resonators [C-003].

**Alternatives.** Trapped flux or setup: D10 in fridge C and D1-D3 in fridge A show none, which argues against a setup cause for the high-temperature chips but does not test D4 against a repeat.

**Standard practice.** An effect of a treatment needs more than one chip (P-17, P-26).

**Strongest reading.** All high-temperature (111) chips made here, and one seeded chip after 30 min BOE, show activated loss.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S12; Table S2
- **Would settle it:** A second and third 30 min BOE chip on a Ti-seeded wafer, with its control, cooled in the same run.
- **Summary:** Solid for the four high-temperature chips; for prolonged BOE on seeded films it is one chip.

### C-04: Growth route and processing set the behaviour

**Claim (verbatim).** "highlighting the role of growth route and post-processing in microwave performance."

**Internal evidence.** The high-temperature films differ from the seeded ones in temperature, texture (111 against 110), absence of seed, system for D1-D4, and fridges (B, C for D6-D8). D4 against D2 isolates etch time with one chip each.

**Literature.** Bahrami et al. tie the activated loss to vortex pinning set by film cleanliness [C-003], which growth changes; Lozano et al. show acid exposure can add loss through hydrogen, but of a power-independent kind [C-002].

**Alternatives.** Residual-field differences between cooldowns; cleanliness or mean free path, not measured here (no RRR).

**Standard practice.** Attribution needs one factor varied (P-9).

**Strongest reading.** The behaviour differs between these sets of films and, in one pair of chips, with etch time.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S2; Fig. 4d
- **Would settle it:** RRR for each wafer and a matched set varying one factor, cooled together.
- **Summary:** Growth temperature is confounded with texture and system; processing rests on one chip.

### C-05: All high-temperature resonators show activation

**Claim (verbatim).** "All resonators using high-temperature-grown α-Ta(111) films show activated loss regardless of cleaning condition"

**Internal evidence.** Fig. S12 shows seven resonators for D6 and D7, two for D9, and Fig. 4d and S12i one for D8.

**Literature.** Not applicable.

**Alternatives.** Other resonators may not have been measured.

**Standard practice.** Say which were measured (P-3).

**Strongest reading.** Every high-temperature resonator shown has activated loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4d, S12
- **Would settle it:** State which D8 and D9 resonators were measured.
- **Summary:** Only one D8 and two D9 resonators are shown.

### C-06: TLS and quasiparticle models cannot fit it

**Check.** Below 200 mK equilibrium quasiparticles are negligible for Tc ≈ 4.2 K and TLS loss falls with temperature, while Qi drops by up to a factor of ten.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The loss rises where both models give no rise.

### C-07: Frequency shift has the same activation scale

**Claim (verbatim).** "The accompanying frequency shift follows an activated temperature dependence with the same activation scale as the dissipative response."

**Internal evidence.** Eq. 8 fixes Tact from the loss fit and frees only a prefactor, so a common scale is assumed, not tested. At the highest temperature (Fig. 4e, data/curve, ppm): D4 -5.4/-4.4, D6 -15.4/-8.9, D7 -8.6/-5.8, D8 -21.5/-16.2. The loss data also exceed their curves there for D4 and D6, but match for D7 and D8. Slopes between the last two points give, for shift/loss: D4 0.79/0.88 K, D6 0.77/0.61 K, D7 0.74/0.42 K, D8 1.10/0.87 K.

**Literature.** Bahrami et al. report activation temperatures from both quality factor and frequency shift [C-003].

**Alternatives.** A second activated channel, a prefactor that depends on temperature, or a response not of simple Arrhenius form.

**Standard practice.** Testing a common scale needs Tact fitted independently to the shift (P-4, P-16).

**Strongest reading.** Loss and shift are both strongly temperature activated, on scales of the same order; D4 is consistent with one scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4e, S12e-h; Eq. 8; Fig. S12i
- **Would settle it:** Fit Tact to δf/f0 with it free and compare with the loss value, per resonator.
- **Summary:** The common scale is imposed by the fit; some devices, notably D7, show a steeper shift than loss.

### C-08: Consistent with vortex creep

**Claim (verbatim).** "The activated behavior observed here is consistent with a vortex-creep picture"

**Internal evidence.** The support is an Arrhenius rise of loss. No field dependence, pinning geometry or cleanliness measurement; a common scale for loss and shift is assumed, not shown (C-07). The paper says confirmation needs field measurements.

**Literature.** Bahrami et al. identify vortex motion with magnetoresistance, XRD and patterned pinning [C-003].

**Alternatives.** Other thermally activated channels, including hydride-related or TLS-like states.

**Standard practice.** A diagnostic test is field cooling (P-9).

**Strongest reading.** Activated loss of this form has been explained by vortices elsewhere; here it is a candidate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; C-003
- **Would settle it:** Cooldowns at controlled residual fields.
- **Summary:** Arrhenius behaviour is compatible but does not single out vortices.

### C-09: Not due to BOE alone

**Check.** D6 (no BOE) shows activated loss, so long BOE is not necessary for it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The unetched control D6 shows it.

### C-10: Absent in cleaning-optimized seeded films

**Claim (verbatim).** "activated dissipation channel in high-temperature-grown films and after extended buffered-oxide treatment, which is absent in the cleaning optimized Ti-seeded films"

**Internal evidence.** Only D5 is a seeded chip with the optimized clean; it shows none up to 1 K (Figs. 4b, S10). The plural overstates the sample.

**Literature.** None.

**Alternatives.** Chip-to-chip variation.

**Standard practice.** Count of chips (P-17).

**Strongest reading.** It is absent in one optimized seeded chip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2
- **Would settle it:** A second optimized seeded chip.
- **Summary:** One chip, D5.

### C-11: Onset above about 150 mK

**Claim (verbatim).** "For these samples, Qi degrades above ∼ 150 mK"

**Internal evidence.** Fig. 4d: D6 Qi falls from about 7×10⁵ to 5×10⁵ by 75 mK and below 2×10⁵ by 106 mK; D7 falls by 100 mK. Sec. 4 says "above ∼ 100 mK". Only D8 and D4 start near 100-150 mK.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** One onset range for the paper (P-3).

**Strongest reading.** Onsets range from about 60 to about 140 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d; Sec. 4
- **Would settle it:** State the onset per device.
- **Summary:** D6 and D7 degrade well below 150 mK.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
