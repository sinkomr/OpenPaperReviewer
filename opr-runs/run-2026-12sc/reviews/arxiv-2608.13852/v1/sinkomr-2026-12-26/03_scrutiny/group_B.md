### B-01: Grid snapping puts aliases on nulls

**Claim (verbatim).** "By snapping every probe tone, in software, to the nearest multiple of ∆fnull before synthesis, we ensure that the aliases from spectral folding lands on a boxcar null where it is rejected." (Sec. 3.3, p.6; Sec. 6)

**Internal evidence.** Eqs. 1-2 are correct: the boxcar has nulls at multiples of 488.28125 Hz. But Eq. 1 is periodic in f_bin = 500 kHz = 1024 null spacings, so multiples of 500 kHz are main lobes, not nulls. Derivation: a tone p bins away with the same bin-centre offset as the wanted tone differs from the DDC frequency by exactly p x 500 kHz and lands at 0 Hz. With d = offset/500 kHz, the FFT bin admits it with amplitude ratio |d/(p+d)|. A direct numerical simulation of the 2048-point FFT, DDC and 1024-sample average reproduces this: at d = 0.25, -9.5 dB (p = -1), -14.0 dB (p = +1), -46 dB (p = 50); at d = 0.1, about -20 dB (p = 1); at d = 0 the leakage vanishes. Tones at different offsets are nulled, as claimed. With 1024 tones on 1024 possible offsets, about 63 % of tones share theirs with at least one other (1 - (1023/1024)^1023), mostly at large p.

**The paper's own caveats.** Sec. 3.3 says suppression is not perfect and Sec. 5.3 names equal offsets as a concern, but Sec. 3.3 and Sec. 6 still state that aliases land on nulls and are suppressed. In Fig. 9b the nearest channels sit at the zero-tone level; under Sec. 3.3 that requires zero offset there (any non-zero grid offset predicts -60 dBc or more) or removal by PCA, so Fig. 9 does not test the worst case.

**Literature.** FFT bins leak into one another with a sinc response [C-004]. The Gen1 design paper notes high side lobes of a plain FFT bin and suggests windows or PFBs for some uses [C-003].

**Alternatives.** None; this is arithmetic on the stated parameters. It fails only if the receiver differs from Sec. 3.3.

**Standard practice.** P-10: quantify the response for equal-offset pairs, or assign offsets to exclude them (impossible above 1024 tones).

**Strongest reading.** Aliases from tones at a different bin-centre offset are rejected; those from tones at the same offset are not and add to the wanted channel at 0 Hz, attenuated only by the FFT-bin side lobe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.3, Eqs. 1-2
- **Would settle it:** Two loopback tones p x 500 kHz apart: modulate one and measure the other I/Q; the model predicts a response |d/(p+d)|.
- **Summary:** Tones sharing a bin-centre offset alias exactly to the carrier, not to a null.

### B-02: Simulation confirms suppression

**Claim (verbatim).** "DSP simulation confirms that this effectively suppresses inter-bin aliases." (Sec. 3.3, p.6; Fig. 3)

**Internal evidence.** Fig. 3 follows one channel of one 1024-tone comb. In panel d the carrier is near 135 dB and a residual at 0 Hz near 73 dB (62 dB down, as the caption says), far above the roughly -40 dB floor. The source of that residual is not identified.

**Literature.** No external source needed.

**Alternatives.** The residual could be an alias of a comb tone; the figure does not decide.

**Standard practice.** P-10: a worst case (two tones at equal offset in neighbouring bins) should be simulated.

**Strongest reading.** For the simulated channel and comb the residual is 62 dB below the carrier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Simulation over all channels, including equal-offset pairs.
- **Summary:** One channel of one comb does not show general suppression.

### B-03: Cause of scalloping

**Claim (verbatim).** "Because the ∆fnull grid does not align with FFT bin centers, probe tones experience up to about 4 dB of interchannel variations in attenuation" (Sec. 3.3, p.8)

**Internal evidence.** 500 000 / 488.28125 = 1024 exactly, so every FFT bin centre lies on the null grid. The up to 3.92 dB variation arises because tones are generally away from bin centres (Eq. 3, which is correct).

**Literature.** Scalloping loss of signals near channel edges is standard [C-004].

**Alternatives.** Possibly the sentence means that snapped tones need not sit at bin centres; as written the stated cause is wrong.

**Standard practice.** P-7.

**Strongest reading.** Tones away from bin centre are attenuated by up to 3.92 dB.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Eq. 3
- **Would settle it:** Rewording the sentence.
- **Summary:** The grids are commensurate; the roll-off comes from off-centre tones.

### B-04: Scalar correction leaves SNR unchanged

**Check.** Multiplying signal and noise by one number leaves their ratio unchanged; sinc(1/2) = 2/pi gives -3.92 dB (Fig. 4). This says nothing about SNR already lost at the FFT (B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct for the scalar correction itself.

### B-05: PFB not needed

**Claim (verbatim).** "We argue that, under appropriate constraints, both functions can be achieved without a PFB." (Sec. 3.3, p.6)

**Internal evidence.** Gain flatness is restored in software (Fig. 4). Signal-to-noise flatness is not: derivation: the noise summed over all alias images is independent of the offset d (sum of sinc^2(p+d) = 1) while the signal is scaled by sinc^2(d), so for white noise entering before the FFT the SNR falls by 0 to 3.9 dB with offset (mean signal-power loss 1.1 dB). A flat-passband PFB avoids most of this. Alias suppression fails for equal offsets (B-01).

**Literature.** The Gen1 design paper says a PFB recovers bin-edge attenuation and lowers side lobes, at a resource cost [C-003].

**Alternatives.** The penalty is absent for noise that passes through the same response as the tone (for example transmit phase noise close to the carrier).

**Standard practice.** P-10: compare readout noise against bin offset for both receivers.

**Strongest reading.** A plain FFT saves resources and is adequate where equal-offset pairs are absent and up to 3.9 dB of offset-dependent noise penalty is acceptable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; C-003
- **Would settle it:** Loopback noise floor against bin-centre offset, Gen1 and Gen2.
- **Summary:** Dropping the PFB costs offset-dependent SNR and leaves equal-offset aliases.

### B-06: Residual blamed on jitter and resolution

**Claim (verbatim).** "clock jitter, finite frequency resolution, and imperfect operating conditions can push an alias slightly off its null ... the residual is visible in the crosstalk measurement of Sec. 5.3" (Sec. 3.3, p.8)

**Internal evidence.** The sentence offers clock jitter, frequency resolution and imperfect conditions for a residual seen in Fig. 9. In loopback the tone grid and the nulls derive from the same digital clock, and no test separates these causes. Which Fig. 9 channels carry the residual does not follow the expected pattern (F-01).

**Literature.** No source cited.

**Alternatives.** Equal-offset aliasing (B-01), analog intermodulation or noise in a single DC sample; none excluded.

**Standard practice.** P-4.

**Strongest reading.** A residual above the zero-tone level is seen; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Fig. 9
- **Would settle it:** Repeat Fig. 9 digitally looped back and with different offsets.
- **Summary:** The named causes are not tested.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
