# Group B: Continuous-wave performance

### B-01: 53.0 dB contrast at 4.6 dB insertion loss

**Claim (verbatim).** "Our niobium nitride (NbN) device reaches a directional contrast of 53.0 dB at an insertion loss of 4.6 dB" (Abstract; Directional transmission; Fig. 4c)

**Internal evidence.** -4.6 - (-57.6) = 53.0 dB. Downward sweeps give 52.8 dB at another power. The contrast is a ratio whose path factors are fixed by low-power reciprocity. Backward -57.6 dB is well above the receiver noise implied by the stated added noise and 1 kHz bandwidth.

**Literature.** None needed.

**Alternatives.** Best point of a large grid over a narrow null: the 50 dB bandwidth is 0.24 MHz (six points), so the peak is resolved but selected. Absolute insertion loss has 0.7 dB systematic uncertainty.

**Standard practice.** Uncertainty stated in the body, not in the abstract (P-2). It is a continuous-wave swept value from two separate acquisitions.

**Strongest reading.** The claim as written, for swept CW tones with the DC port unbonded. With the port bonded the CW maximum is about 35 dB (B-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c,f; Directional transmission; Methods, Calibration
- **Summary:** Two sweep directions give 53.0 and 52.8 dB; chip-power pairing keeps 52.3-52.8 dB; stated uncertainty about 1 dB.

### B-02: 20 dB bandwidth

**Claim (verbatim).** "and it exceeds 20 dB over 9.7 MHz" (Abstract; Performance; Fig. 5d)

**Internal evidence.** Fig. 5d reads about 10 ± 1 MHz at 20 dB for the stated -6 dB forward condition. In Fig. 4c the upward-sweep high-contrast region above about 0.2 dBm begins sharply at 10.016 GHz, where a switching event occurs at all powers in both directions. The Fig. 4 caption calls it a source transient; Methods says its origin is unclear. The paper states its exclusion for fits only. Fig. 5d gives a similar width for downward sweeps, so the headline figure does not rest on upward sweeps alone.

**Literature.** None needed.

**Alternatives.** Upward-sweep width set by the switching event; the paper does not say which sweep gives 9.7 MHz.

**Standard practice.** Bandwidth should be quoted per sweep direction with event-affected points removed (P-6, P-10).

**Strongest reading.** About 10 MHz of swept-CW window at a single source power. A tone switched on at a fixed frequency was not tested over this band.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; Fig. 4c,f
- **Summary:** Fig. 5d shows about 10 MHz at a 20 dB threshold; part of the upward-sweep window starts at the unexplained 10.016 GHz switching event; downward sweeps give a similar width.

### B-03: minimal nonlinear model agrees

**Check.** Fig. 4 lines follow the edges within a few MHz. The model does not reproduce the peak contrast (33 dB against 53 dB), the upper-branch level or the zero deepening; the paper says so. The qualifier "few megahertz" is coarse compared with the 0.24 MHz 50 dB bandwidth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 5b,c
- **Summary:** Model fold lines follow the data within a few MHz, which is a sizeable fraction of the 10.7 MHz linewidth.

### B-04: insertion loss near the linear loss limit

**Check.** Fig. 5a envelope is -3.8 to -3.95 dB; limit recomputed as -3.97 dB. The bound -0.8 dB and the 3.2 dB difference check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** The envelope line lies at -3.8 to -3.95 dB against a -4.0 dB limit.

### B-05: excess over the linear ceiling

**Claim (verbatim).** "The measured contrast exceeds the linear ceiling of 45.8 dB because the transmission minimum becomes deeper at high power" (Performance, Fig. 5b,c)

**Internal evidence.** Both directions deepen together (Fig. 5c). Effective ε = 0.026 gives 53 dB, recomputed. The paper assigns no mechanism, and its model predicts the opposite trend.

**Literature.** Saturable two-level-system loss is a candidate the paper raises [45]; not opened.

**Alternatives.** Coherent measurement-chain leakage interfering at the null was not tested; it would not be expected to depend on power.

**Standard practice.** Temperature dependence of the minimum would help assign a mechanism (optional).

**Strongest reading.** The claim as written: it is an arithmetic account, not a physical one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c; Performance
- **Summary:** Fig. 5c shows the minimum falling from -50 to about -57 dB with power; mechanism left open.

### B-06: photon number at the contrast maximum

**Claim (verbatim).** "At the contrast maximum the chip receives about -42 dBm (60 nW) and the resonator holds a few times 10^7 photons (Methods)." (Performance; Methods, Nonlinear model)

**Internal evidence.** |a|^2 = 2γ1P/[(ω-ωc)^2+γ^2] with γ1/2π = 2.60 MHz, γ/2π = 5.35 MHz, P = 60 nW, h f = 6.64e-24 J gives 2.7e8 photons on resonance. Eq. (1) with the fitted Z and tb = -14.6 dB gives |S21|^2 = -4.6 dB at (ω-ωc)/γ = 0.8 or -0.08, hence 1.6e8 to 2.6e8. Independently of detuning and loss, the far-port output is the direct wave plus k2 a with |k2|^2 = 2γ2; going from |tb|^2 = -14.6 dB to -4.6 dB needs |a|^2 ≥ (0.589-0.186)^2 P/(2γ2), at least 1.1e8 photons. Reaching 3e7 needs |ω-ωc| ≈ 2.8γ, where Eq. (1) gives -8.4 dB, the level the minimal model predicts and the paper says is 4 dB below the data. Also, +0.7 dBm minus 41.6 dB is -40.9 dBm (81 nW), not -42 dBm.

**Literature.** None needed.

**Alternatives.** A much larger loss on the upper branch would lower the stored energy but also the transmission to about -8 dB, against the data. The authors could reply that couplings or background change at high power; γ2 would have to be several times larger to give a few 1e7, and the paper reports no such change. Division of the Kerr shift by a per-photon coefficient gives the paper's value only if that coefficient holds at high energy.

**Standard practice.** Cross-check of photon number from power balance and from frequency shift (P-6).

**Strongest reading.** The model-inferred value is a few 1e7; the power balance from measured quantities gives 1e8 or more, so the effective shift per photon at high energy is uncertain by about an order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Operating principle (stored-energy formula); Directional transmission; Device and linear response
- **Would settle it:** Report the stored energy from measured input, reflected and transmitted power at the maximum, and reconcile it with χ.
- **Summary:** With the paper's own stored-energy formula, fitted rates and measured -4.6 dB forward transmission, 60 nW stores about 1.6-2.6 x 10^8 photons (at least 1.1 x 10^8 whatever the loss), far above a few 10^7.

### B-07: DC bond lowers CW contrast

**Check.** Stated twice with γi rising to about 1.5 MHz. Scaling the fitted Z to the new linewidth lowers the ceiling by about 3 dB, consistent in size with "about 2 dB". The 18 dB drop is unexplained; the paper says the bond probably alters the coherent channel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Time-domain operation; Methods, Tuning with a direct current
- **Summary:** The drop is disclosed; no CW data for the bonded state are shown in the main text.

### B-08: contrast window in power

**Check.** Fig. 5b crosses 20 dB near -4.5 dBm and ends near +2.3 dBm (reading ± 0.5 dB), consistent with 6.9 dB. The 2.1-2.4 dB value is not plotted but follows from the offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Fig. 4
- **Summary:** Fig. 5b shows peak contrast above 20 dB from about -5 to +2 dBm; the fixed-frequency window matches the 2.43 dB offset.

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
