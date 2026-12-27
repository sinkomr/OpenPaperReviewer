# Phase 3: Group C

### C-01: loop sense at 2 K

**Check.** Fig. 3a, b arrows and Fig. 2g, h labels agree: outward sweeps are high current. The 3.5 nm difference is small (insets). One loop each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b
- **Summary:** Shown for both thicknesses.

### C-02: loop sense reverses at 400 K

**Check.** Fig. 3c, d show the return sweep from +3 MV/cm higher than the outward sweep, a small split. Single loops; no repeat or drift control is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, d
- **Summary:** Visible as plotted, though small and shown once.

### C-03: switching at fast sweeps

**Check.** Fig. S13e, f show switching peaks near ±0.5-0.8 V at 213 K for 100 and 1000 V/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S13
- **Summary:** Peaks are clear in the plotted data.

### C-04: switching present in slow sweeps

**Claim (verbatim).** "The sweep rate used for J-E measurements in Fig. 2a were lower than the lowest rates in Figs. S10-15, suggesting that the ferroelectric switching was present at high temperatures." (p. 4)

**Internal evidence.** Figs. S10-S15 show no switching feature from 0.1 to 10 V/s and clear features from 100 V/s. The slower dc sweeps show none either.

**Literature.** No outside source used.

**Alternatives.** The inference rests on slower sweeps having a lower coercive voltage (expected for nucleation-limited switching), with the switching current too small to see against leakage. It is plausible but is not a measurement; domains could also relax or be pinned.

**Standard practice.** Read the polarization state after a slow sweep with PUND.

**Strongest reading.** Switching is expected to occur in slow sweeps if the bias exceeds the quasi-static coercive voltage; it is not observed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S10-S15
- **Would settle it:** PUND read of the remanent state before and after one slow dc sweep.
- **Summary:** The conclusion is inferred from the absence of data at the slow rate used.

### C-05: switching unrelated to low-T hysteresis

**Claim (verbatim).** "Thus, the ferroelectric switching is unrelated to the hysteresis in the 5 nm HZO at low temperatures." (p. 5)

**Internal evidence.** The argument is that the dc bias stayed below the coercive field. Fig. 1c at 10 K shows the 5 nm loop crossing zero polarization near -2.4 MV/cm (+3.6 on the other side), measured at 25 kHz. The dc loops span ±3 MV/cm (Fig. 3a) at about 0.05 V/s, far slower, where the coercive field should be lower still. So the dc range is not below the coercive field, at least for negative bias. The paper's own 10 K estimate, up to 3.5 MV/cm (p. 3), is above 3, but that is the positive side.

**Literature.** No outside source used.

**Alternatives.** The paper's other grounds answer much of this: the loop sense is opposite to that usual in FTJs (p. 4), and screening by the symmetric metal electrodes makes the polarization effect on the barrier very small (Sec. IV, p. 5). Partial switching is not excluded.

**Standard practice.** A minor-loop or prepoled measurement separates the two (P-6).

**Strongest reading.** Switching is unlikely to be the main cause of the loop. That it plays no part, on the coercive-field argument, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3a
- **Would settle it:** Repeat the 2 K loops after prepoling up and down, and with amplitudes well below the negative coercive field.
- **Summary:** The coercive-field premise conflicts with the 10 K loop; loop sense and symmetric electrodes still make switching an unlikely main cause.

### C-06: trap occupation explains the loop

**Claim (verbatim).** "The above picture explains the clockwise hysteresis loop observed at low temperatures." (p. 6)

**Internal evidence.** The explanation is verbal: a high field fills traps near one interface and leaves fewer at the centre. No rate, time constant or calculation is given; Eq. 10, used in the fits, is odd in E with no history term. A paragraph earlier the text argues that because the sweep is slow 'we expecte no charge accumulates in the barrier', which conflicts with an explanation by history-dependent trap occupation. Symmetry also needs checking: the loop has the same sense on both polarities.

**Literature.** [19] (Cheng et al. 1988) treats trap-assisted tunneling in nitrided SiO2 [C-014, abstract only]; it is not evidence of hysteresis here.

**Alternatives.** Slow ionic (vacancy) motion, dielectric relaxation current, charging of the amorphous interfacial layer, and contact or thermal drift are not tested.

**Standard practice.** Sweep-rate and hold-time dependence at 2 K (P-6).

**Strongest reading.** Trap charging is a reasonable candidate for the low-temperature loop.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Eqs. 9, 10; Fig. 3
- **Would settle it:** Loops against sweep rate and dwell time at 2 K, with a trap-kinetics calculation.
- **Summary:** The account is untested and conflicts with the paper's own no-charge-accumulation statement.

### C-07: TER values small

**Claim (verbatim).** "It is seen that the TER ratios are small for both devices at almost all temperatures" (SM Sec. 12)

**Internal evidence.** Table S4 gives 1.01-2.04, so 'small' holds. At 2 K it lists 1.13 for 5 nm and 2.04 for 3.5 nm. Fig. 2g, h at E = +1 MV/cm give high/low = 4.55e-4/2.2e-4 = 2.1 (5 nm) and 5.2e-4/4.0e-4 = 1.3 (3.5 nm), and Fig. 3a, b and the main text say the 5 nm hysteresis is much the larger. The rows appear to be interchanged. (The 5 nm entry, 1.13, would fit (2.1 - 1)/1, but then 3.5 nm should read about 0.3, not 2.04.) The abscissa definition is also unclear: values near 1 look like JON/JOFF, not (JON - JOFF)/JOFF as defined on p. 1. With symmetric dc sweeps these ratios are hysteresis ratios, not electroresistance from set polarization states.

**Literature.** No outside source used.

**Alternatives.** Not applicable.

**Standard practice.** Define TER and give the states (P-18).

**Strongest reading.** Current ratios between sweep directions are below about 2.1 at +1 MV/cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S4; Figs. 2g, h, 3a, b
- **Would settle it:** Recompute Table S4 from the Fig. 3 data with a stated definition.
- **Summary:** The ratios are small, but the 5 nm and 3.5 nm entries conflict with the figures and are not ferroelectric TER.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
