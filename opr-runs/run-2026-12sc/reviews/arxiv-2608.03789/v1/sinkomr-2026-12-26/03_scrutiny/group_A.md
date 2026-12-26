# Phase 3: group A, Instrument and integration

### A-01: three devices installed

**Check.** Figs. 1 and 5 show the array mounted; Fig. 6 shows resonances in all three pixels at 90 mK. "Commissioned" is read as installed and read out cold; on-sky use of the side pixels is judged in F-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Photographs and resonator sweeps of all three pixels show installation and cold operation.

### A-02: resolving power

**Claim (verbatim).** "The instrument was sensitive to 190–300 GHz with a spectral resolution of R∼ 200." (Sec. 2, p.2)

**Internal evidence.** No filter profile, channel width or measured R appears. Figs. 9-10 show channels from about 198 to 297 GHz, which covers the band.

**Literature.** Ref 6 was not found. Karkare 2020 reports R ∼ 275 for a 50-channel SuperSpec device [C-004], a different chip.

**Alternatives.** R may differ between devices and cryostats; nothing here measures it.

**Standard practice.** The channel width is needed to read Fig. 11 (P-26). (P-5, P-26)

**Strongest reading.** Channels span about 198-297 GHz; R ∼ 200 is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p.2
- **Would settle it:** FTS profiles of the devE channels, or the median measured width.
- **Summary:** The filter response is in a companion paper that was not found; no profile or R value is shown.

### A-03: operating temperature

**Check.** Stated consistently in Sec. 2, footnote † and Fig. 6. Karkare 2020 operated a SuperSpec device at 230 mK [C-004], close to the quoted 250 mK. Fig. 3 labels the stage 100 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Temperature is stated consistently (90 mK closed, about 95 mK on sky).

### A-04: lower intrinsic noise

**Claim (verbatim).** "Compared to the originally-planned deployment in a different cryostat, the intrinsic detector noise was lower due to MUSCAT’s dilution refrigerator operating at 95 mK vs 250 mK.21" (Sec. 5, p.12-13; also Sec. 2, p.5)

**Internal evidence.** No dark noise spectrum, no noise at two bath temperatures and no TiN Tc for these devices is given. Sec. 2 states the mechanism (less generation-recombination noise) without data.

**Literature.** Ref 21 measured a 50-channel device at 230 mK only, with Tc ∼ 0.93 K [C-004]: dark noise was generation-recombination dominated, and under 0.7-1.2 pW loads photon noise was comparable or larger. It reports nothing at 95 mK. From its NEPs, sqrt(3.4² - 2.6²) = 2.2e-16 W/Hz^0.5 of non-photon noise against 3.4e-16 total at 0.7 pW, so removing all of it would lower NEP by at most about 25% there. Ref 16 finds two-level-system frequency noise rising as temperature falls (Nb resonators) [C-005], which the paper itself mentions as a counter-effect.

**Alternatives.** At fixed optical load, photon and optically generated quasiparticle noise do not depend on bath temperature; lower temperature can raise TLS noise. Which wins is a measurement.

**Standard practice.** A dark noise comparison at the two temperatures, or a model with Tc and loading (P-6). (P-6, P-10)

**Strongest reading.** The array ran colder; if its Tc is as low as in ref 21, thermal generation-recombination noise should be lower by an amount not measured here.

**Phase 7.** Severity lowered from Major. Sec. 5 (p.13) goes on to say that the optics and the missing chopper “counteracted the sensitivity gains”, so no net gain is claimed and no reported number rests on this sentence; wording it as an expectation leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; C-004; C-005
- **Would settle it:** Dark and loaded noise PSDs of devE at about 250 mK and 95 mK.
- **Summary:** No noise measurement at 250 mK or of these devices dark is shown, and ref 21 has no 95 mK data.

### A-05: resonator counts

**Check.** The counts agree between text and caption. The dev A range does not: 84-149 MHz in the text, 84-119 MHz in the caption; the panel shows narrow dips beyond 119 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2, p.6
- **Would settle it:** The dev A resonator list.
- **Summary:** The dev A range is 84-149 MHz in the text and 84-119 MHz in the Fig. 6 caption.

### A-06: dip depths

**Check.** Read from Fig. 6 at 300 dpi (±1 dB), the deepest devE and devB dips are about 17-20 dB below the local baseline. "Very similar" holds for the S21 pattern, not for responsivity (A-07).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p.6
- **Would settle it:** A histogram of fitted dip depths.
- **Summary:** Several dips in Fig. 6 are about 17-20 dB deep, beyond the stated 15 dB.

### A-07: two devices performed well

**Claim (verbatim).** "Two 110-channel devices performed well, with deep resonances and high signal-to-noise measurements." (Sec. 5, p.13)

**Internal evidence.** Fig. 6 shows deep dips in devE and devB. Fig. 7c shows |df/dT| up to about 7700 Hz/K for devE and about 2300 Hz/K for devB. Fig. 8 does not say it includes devB; no devB on-sky data appear.

**Literature.** None needed.

**Alternatives.** Lower devB response could be optical alignment, lens or filterbank efficiency, or drive level; none is examined.

**Standard practice.** Per-device NET would support "performed well" (P-16). (P-13)

**Strongest reading.** Both devices have deep resonances and a measurable optical response; devE responds several times more strongly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5, p.13
- **Would settle it:** Lab NET for devB.
- **Summary:** Deep resonances are shown for both, but dev B responds about three times less and has no noise or sky data shown.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
