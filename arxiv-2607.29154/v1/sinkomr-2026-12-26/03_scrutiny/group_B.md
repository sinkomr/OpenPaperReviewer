# Group B: Power dependence

### B-01: Ranking of substrates

**Check.** At <n> ≈ 1 the deposited fits give 1202, 3943, 22549–26625 and about 2.4e5. The order holds at all powers, with one device per substrate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a and the deposited fits show this order at every photon number.

### B-02: Two couplings agree

**Claim (verbatim).** "Qi data for trap-rich SOI substrates obtained using Qc values of ∼ 58 000 and 5 300 yield similar values, yet with a lower error bar for Qc ∼ 58 000, supporting our analysis." (Sec. III, p7, Fig. 2a)

**Internal evidence.** Deposited fits: Qi = 22549 against 26625 at <n> ≈ 1 and 35295 against 49194 at <n> ≈ 1e4. Fig. 2a shows the two curves separated throughout. Table II: Qi,sat 19000±4000 against 28000±1000, β 0.17±0.04 against 0.27±0.01.

**Literature.** None needed.

**Alternatives.** The two are different resonators (f_r 5.033 and 5.064 GHz), so device-to-device TLS scatter, or a Q_i/Q_c-dependent systematic (impedance mismatch), can both produce the difference. Neither is separated.

**Standard practice.** Replicates on one design would give the device scatter (P-11).

**Strongest reading.** Both couplings give Qi of the same order (2–5e4) with the same trend; they agree to 20–40 %. That spread is a useful measure of the unreplicated uncertainty on the other substrates, and is small against the factors of 2–20 between substrates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Table II; C-011
- **Would settle it:** Several resonators of each coupling on one chip.
- **Summary:** The two devices differ by about 18 % at <n> ≈ 1 and 39 % at 1e4, well outside their error bars.

### B-03: HR bulk plateau

**Claim (verbatim).** "Qi in the HR bulk substrate reaches about 250 000 at the single photon level and it approaches a plateau with Qi,other ≈ 6 × 106 at large photon number" (Sec. III, p9)

**Internal evidence.** Deposited data: Qi = 2.4e5 at <n> = 1.7 and 3.9e6 at <n> = 2.6e5, still rising. Q_c = 63000, so Qi/Qc ≈ 60 at the top. The Fig. 3 caption says high-power values at this ratio 'only provide an order of magnitude'; Table II still quotes (5.8±0.9)e6.

**Literature.** Over-coupling limits Qi extraction [C-010].

**Alternatives.** Fano asymmetry or background error can move an extracted Qi by large factors at Qi/Qc ≈ 60.

**Standard practice.** A systematic error estimate (P-12).

**Strongest reading.** Single-photon Qi ≈ 2.5e5 on this device and high-power Qi of several million, order of magnitude only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 3 caption; C-011
- **Would settle it:** A near-critically coupled HR bulk resonator at high power.
- **Summary:** The data reach 3.9e6 while still rising at Qi/Qc ≈ 60; 6e6 is an extrapolation with a fit-only error bar.

### B-04: HR bulk is TLS dominated

**Check.** Qi rises from 2.4e5 to 3.9e6; the refit reproduces Table II (Qi,sat 245000, β 0.81). β = 0.81 agrees with the CPW surface-TLS value of Wang et al. [C-005], whose voltage exponent 1.6 corresponds to 0.8 in photon number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A 16-fold saturable rise is the standard TLS signature, and β = 0.81 matches the CPW value.

### B-05: Trap-rich against HR bulk

**Check.** Fits give 25200–26600 for the high-Qc trap-rich device at low power against 2.4e5 for HR bulk. The HR bulk device, made with the same metal process, is a useful control on metal-related loss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 2.5e4 against 2.5e5.

### B-06: TLS model fits trap-rich

**Check.** Refitting the deposited data with Eq. 3 plus Qi,other reproduces Table II (rms residual 1.9 % trap-rich, 3.0 % trap-rich high-Qc, 6.7 % HR bulk). Reduced χ² of 17 for the high-Qc trap-rich fit shows the quoted parameter errors leave out model misfit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Refits reproduce Table II with rms residuals of 2–7 %.

### B-07: Standard SOI and Eq. 3

**Claim (verbatim).** "Turning now to standard SOI and high-resistivity SOI substrates, we found that the observed power dependence cannot be fitted using the TLS model of Eq. 3." (Sec. III, p10)

**Internal evidence.** No fit is shown. A refit of the deposited lowR_Power.csv (standard SOI) with Eq. 3 plus Qi,other gives rms residual 1.9 % and reduced χ² 1.56: Qi,other = 4650, Qi,sat = 2.0e4, n_c = 1.8, β = 1.22. With β fixed at 1: reduced χ² 1.74, Qi,sat = 1.8e4. For comparison, the fits shown in the paper have reduced χ² of 2.3, 17 and 2.4. See figures/std_soi_reanalysis.png, panel a. The statement is true for HR SOI, whose Qi falls at high power (reduced χ² 139).

**Literature.** Eq. 3 is the usual TLS-plus-constant form [C-010].

**Alternatives.** The authors may have fitted without a constant term or with bounded parameters; Eq. 3 as printed includes Qi,other.

**Standard practice.** Show the attempted fit (P-7).

**Strongest reading (calculation).** Standard SOI is consistent with a dominant power-independent loss (1/4650) plus a smaller saturable part (1/2e4). The latter is close to the trap-rich Qi,sat (1.9–2.8e4); reading it as the same BOX TLS loss is a hypothesis.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011; paper: Sec. III, Eq. 3
- **Would settle it:** The authors' attempted fit and its constraints.
- **Summary:** Eq. 3 fits the deposited standard-SOI data as well as or better than it fits the substrates shown fitted.

### B-08: Standard SOI weak power dependence

**Check.** The deposited data give 3816 at the lowest power and 4652 at most. A refit puts 1/4650 of the loss in the non-saturating term, about 80 % of the total at low power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 3800 to 4600 is a 21 % rise; most of the loss does not saturate.

### B-09: HR SOI is not TLS-like

**Check.** Fits run from 949–990 to a maximum of 2155 and back to 1890. Eq. 3 is monotonic in <n>; the best fit has reduced χ² 139.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Non-monotonic data cannot follow a monotonic saturation law.

### B-10: HR SOI frequency shift

**Check.** Deposited fits: HR SOI Δf_r spans −0.46 to +0.16 MHz; standard SOI −0.03 to +0.10 MHz (noisy), trap-rich within 0.03 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 0.46 MHz below the high-power reference; other substrates stay within 0.1 MHz.

### B-11: Power modulates the PSC

**Claim (verbatim).** "These two observations taken together points towards a modulation of the PSC properties by the microwave power as the dominant mechanism for the high-resistivity SOI substrate." (Sec. III, p10)

**Internal evidence.** B-09 and B-10. The paper says the mechanism 'remains undetermined'.

**Literature.** No source gives a power dependence of PSC at millikelvin temperature.

**Alternatives.** Carrier heating by the drive, field-assisted release of trapped carriers, or a second saturable bath combined with a heating loss. Absence in trap-rich SOI ties the effect to the handle/BOX interface but does not choose among these.

**Standard practice.** A DC back-gate bias would change the PSC density independently of power (P-6).

**Strongest reading.** HR SOI has a non-TLS, power-dependent dissipative and reactive channel that trap-rich SOI lacks, plausibly the PSC.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Back-gate or substrate-bias dependence of Qi and f_r.
- **Summary:** The data show a power-dependent channel specific to HR SOI; that it is PSC modulation is not tested.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
