# Group C: Temperature dependence

### C-01: HR bulk temperature rise

**Check.** Low-power fits: 168000 at 25 mK, 431000 at 300 mK, 19100 at 500 mK; thermal TLS saturation then quasiparticles is the standard reading [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deposited fits give 431000 at 300 mK.

### C-02: Quasiparticle gap fit

**Claim (verbatim).** "We found a good agreement with experimental data with ∆0 /h = 95 GHz, which is comparable to the gap estimated from the critical temperature using the BCS formula (∆0 /h = 132 GHz)." (Sec. IV, p12)

**Internal evidence (calculation).** The deposited notebook fits two parameters, Qi,sat and Δ0, not Δ0 alone as the text says; it returns Qi,sat = 173000 (Table II: 245000) and Δ0/h = 94.5 GHz. The BCS value for Tc = 3.7 K is 1.764 × 20.84 GHz/K × 3.7 K = 136 GHz (paper: 132). Eq. 4 at 500 mK gives Qi,QP = 2.3e4 with 94 GHz and 8.5e5 with 132 GHz; measured 1.9e4. The code also evaluates K0 and sinh at k_BT/(πhf) instead of hf/(2k_BT) as in Eq. 4; with the correct argument Δ0/h = 92.5 GHz, so this changes little.

**Literature.** Eq. 4 is the thin-film Mattis–Bardeen form (recall; not checked against [36]–[38]).

**Alternatives.** A lower gap in the patterned Ti/TiN film, sample temperature above the thermometer, or stray radiation. The frequency shift (−0.84 MHz at 500 mK) also needs Δ0/h near 90 GHz by a Mattis–Bardeen estimate, which favours a real low effective gap.

**Standard practice.** Report both fitted parameters and measure Tc of the patterned film.

**Strongest reading.** A TLS plus quasiparticle model with effective Δ0/h ≈ 94 GHz describes the HR bulk data; the gap is about 30 % below BCS and unexplained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, Eq. 4; C-011
- **Would settle it:** Tc of the patterned resonator film.
- **Summary:** The fit is reproduced, but 95 GHz predicts 37 times more quasiparticle loss at 500 mK than the BCS gap, and Qi,sat was also refitted.

### C-03: Model accounts for initial rise

**Claim (verbatim).** "The initial increase is well accounted for with this model but it fails to capture accurately the decrease with temperature above 250 mK." (Sec. IV, p12–13)

**Internal evidence.** Fig. 3a: at 200 mK the dashed curves lie at about 3.9e4 (Qc) and 5.5e4 (Qc+) against data of 2.6e4 and 3.5e4. The notebook function model_TLS_QP_traprich has no Qi,other term. Recomputed (Qc+, Table II values): plotted model / data = 31200/25000 at 25 mK, 45100/33900 at 150 mK, 54900/35300 at 200 mK. With Qi,other = 1.9e5 included: 26800, 36400, 42600. For the Qc device the plotted model rises 70 % from 50 to 200 mK; the data rise 11 %.

**Literature.** Thermal saturation as tanh(hf/2k_BT) is standard [C-010].

**Alternatives.** A second loss channel that grows from below 150 mK; or TLS that are only partly thermally saturable.

**Standard practice.** Include all fitted terms in a prediction (P-14).

**Strongest reading.** With Qi,other included the Qc+ data are matched to about 10 % up to 150 mK; beyond that the model is too high.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Table II; C-011
- **Would settle it:** Replot with the full Table II model.
- **Summary:** The plotted curves omit Qi,other and depart from the data by 20 % (Qc+) to 50 % (Qc) already at 200 mK.

### C-04: Second mechanism in trap-rich

**Check.** At 350 mK the data are 28100 and the model with Qi,other 56000; the discrepancy survives the correction in C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The measured Qi falls while the TLS plus quasiparticle model, even corrected, rises.

### C-05: No frequency shift with the decrease

**Check.** Deposited fits: trap-rich Δf_r goes from +26 kHz at 250 mK to −88 kHz at 400 mK; HR bulk from +1 to −118 kHz, so nothing extra accompanies the trap-rich decrease.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shifts at 250–400 mK are below 0.1 MHz and match those of HR bulk.

### C-06: Standard SOI exponential

**Check.** Refit of the high-power data: Q0 = 5660, TX = 295 mK, rms 3.3 %. It is one adequate description, not a unique one (C-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Refit gives TX = 295 mK with 3 % rms residual.

### C-07: Not activated, not VRH

**Claim (verbatim).** "The temperature dependence does not match a single activation energy (Ea ), which would give a temperature variation following" (Sec. V.C, p17)

**Internal evidence.** No fit is shown; the next sentence adds that variable range hopping (VRH) does not match. Refits of 1/Qi for the high-power standard-SOI data (rms fractional residual): empirical exponential 3.3 %; Arrhenius alone 28 %; constant + Arrhenius 3.0 % (E_a/k_B = 0.61 K); constant + exp[−(T0/T)^p] with p = 1/2, 1/3, 1/4: 0.8 %, 0.4 %, 0.6 %. Low-power data: 4.2 %, 2.8 %, about 1.4–1.5 %. See figures/std_soi_reanalysis.png, panel b.

**Literature.** Not needed.

**Alternatives.** The three-parameter forms have one more parameter than the exponential, so the fits do not select a mechanism; they show none is excluded.

**Standard practice.** Show the rejected fits (P-7).

**Strongest reading.** A pure activated law without a residual loss is excluded. A residual plus activated or hopping loss is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011; paper: Sec. V.C
- **Would settle it:** Data to 1 K or above, where the forms diverge.
- **Summary:** True only without a temperature-independent loss; with one, Arrhenius and variable-range-hopping forms fit as well or much better than the exponential.

### C-08: Activation energy below 50 mK

**Claim (verbatim).** "Losses in standard SOI are sensitive to temperature, with activation energy as low as 50 mK or less." (Sec. V.C, p17)

**Internal evidence.** No figure, fit or estimate yields 50 mK. The data only start to change between 50 and 100 mK.

**Literature.** [50] reports about 70 mK for a different observable [C-006].

**Alternatives.** Constant + Arrhenius gives E_a/k_B = 0.61 K (high power) and 0.70 K (low power).

**Standard practice.** State how an energy was extracted (P-3).

**Strongest reading.** Loss already varies by about 100 mK.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V.C; C-011
- **Would settle it:** The fit that gives the energy.
- **Summary:** No fit or derivation gives this number; an activated fit to the data gives about 0.6–0.7 K.

### C-09: HR SOI frequency trend

**Claim (verbatim).** "Finally no clear trend is observed in high-resistivity SOI substrates." (Sec. IV, p13, Fig. 3b)

**Internal evidence.** Fig. 3b, bottom panel, hollow markers. Deposited high-power values relative to 25 mK (kHz), 25 to 500 mK: 0, 32, 85, 134, 282, 364, 381, 368, 276, 47, −313; fit errors of order 6 kHz. The low-power points scatter by about 0.2 MHz and show no clear trend.

**Literature.** Not needed.

**Alternatives.** A background or thermometry artefact; standard SOI in the same setup does not show it.

**Standard practice.** Report the trend and compare it with the Δf_r expected from a conducting sheet.

**Strongest reading.** No clear trend at low power; a clear non-monotonic one at high power, which is information about the reactive response of the PSC.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-011
- **Would settle it:** An impedance model of the sheet compared with Δf_r(T) and Qi(T) together.
- **Summary:** The high-power points trace a smooth rise to +0.38 MHz at 300 mK and fall to −0.31 MHz at 500 mK.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
