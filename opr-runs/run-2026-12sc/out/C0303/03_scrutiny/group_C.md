# Phase 3: Group C: Power dependence and its models

### C-01: Positive power shift

**Claim (verbatim).** "The resonance frequency initially increases with both temperature and readout power, contradicting the standard TLS model predictions." (Abstract)

**Internal evidence.** Fig. 3a,b shows the 7.53 GHz resonance rising by 23±1 kHz at 27 mK up to n ≈ 1.5×10⁴, then falling; Fig. 11 and Fig. 12 show the same device. Temperature behaviour is in A-01. Power calibration affects the n axis but not the sign.

**Literature.** A positive power shift in grAl resonators is reported in [47] [C-003].

**Alternatives.** Drive heating is what the paper proposes; a standard TLS bath driven symmetrically gives no shift.

**Standard practice.** The attenuation chain and uncertainty on n are not given (P-2).

**Strongest reading.** The claim as written, the power part resting on the device shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 2a; C-003
- **Summary:** Both rises are plainly visible.

### C-02: Power anomaly in all samples

**Check.** No power-dependence data for the other six devices appear in the figures, table or appendices. The statement may well be true, and [47] finds such shifts in some resonators and not others [C-003], which is why the other six matter.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, App. A; no figure
- **Would settle it:** Plot Δf(n) at base temperature for all seven devices.
- **Summary:** Data for six of seven devices are not shown.

### C-03: Where the power shift vanishes

**Claim (verbatim).** "at the same temperature at which the low-power frequency shift reaches its maximum value for this device (Tmax ∼ 200 mK, see Fig. 2), the positive frequency shift with power completely vanishes too" (Sec. III, p.5)

**Internal evidence.** In Fig. 3b the 110 mK curve is already flat within about 1 kHz at 36 kHz, and 150 mK is flat at 47 kHz; Fig. 8a shows a rise of only about 2 kHz at 100 mK. The low-power frequency is still rising steeply at 110 mK (36 to 51 kHz up to 195 mK).

**Literature.** None needed.

**Alternatives.** Kerr pulling of −0.54 Hz/photon can cancel a small heating shift well below Tmax.

**Standard practice.** Extract the positive component after subtracting K0 n and plot it against T.

**Strongest reading.** The raw positive power shift is absent at 200 mK, and already unresolved from about 110 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 8a
- **Would settle it:** Plot the Kerr-corrected positive shift against T and locate its zero.
- **Summary:** Visible power rise is gone by about 110 mK, not only at 200 mK.

### C-04: Quasiparticle heating as explanation

**Claim (verbatim).** "our theory explains the non-monotonic dependence of resonance frequency on microwave power: increasing power heats up the quasiparticles thereby reproducing the anomalous temperature dependence" (Introduction, p.2)

**Internal evidence.** Fig. 8 maps Δf(n,T) − K0 n onto the measured low-power Δf(T) and finds Teff^a − T^a roughly common to T ≤ 100 mK up to n ≈ 4.5×10³ with a fitted a = 3.8. This is a consistency test on one device over roughly a tenth of the measured n range in linear terms; above it the curves separate and bend. It needs no gap-disorder model, only that f0 depends on one effective temperature.

**Literature.** Microwave drive can produce a non-thermal quasiparticle distribution whose response an effective temperature does not describe, shown in Al resonators [C-013].

**Alternatives.** Non-thermal distributions and direct drive effects on TLS or quasiparticles are not excluded; no independent thermometry of Teff.

**Standard practice.** An absolute estimate of absorbed power against cooling, with Σ and β, would test heating (P-10).

**Strongest reading.** The power data at low T and moderate n are consistent with an effective-temperature description.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Sec. V E; C-013
- **Would settle it:** Quantitative heat balance with independently measured cooling, or a two-tone pump-probe test separating heating from drive at f0.
- **Summary:** Consistency check with a fitted exponent, not a demonstration.

### C-05: Constant C against measured Qi(n)

**Check.** C contains Qi/β, where β is the quasiparticle fraction of the loss (Eq. 11), so C is constant only if the quasiparticle loss β/Qi is. Fig. 3c shows total 1/Qi falling from about 0.45×10⁻⁶ at n ≈ 1–10 to about 0.25×10⁻⁶ at n of a few 10³. If the falling part is saturating TLS loss, C can still be constant; if β is fixed, it is not. The paper states neither condition nor measures β. Sec. V E fixes the quasiparticle density, but the loss also depends on Teff.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Eq. 11, Eq. 14
- **Would settle it:** State and justify that β/Qi is independent of n, or redo Fig. 8b against βn/Qi and refit a.
- **Summary:** Holds only if quasiparticle loss is independent of n, which is not shown.

### C-06: Collapse in Fig. 8b

**Check.** Within the grey region most curves agree to about ±20 % at n ≈ 4×10³, with the warmest curve offset; 'reasonably well' is a fair description. The sensitivity of the collapse to a and to K0 is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b
- **Summary:** Approximate collapse is visible as described.

### C-07: Stated power range

**Check.** With Qe = 0.6×10⁶, Qi = 1.85×10⁶, Eq. 1 gives n = 4.5×10³ at Pin ≈ −118 dBm and n = 4×10⁴ at −109 dBm; −90 dBm would be n ≈ 2.9×10⁶. Fig. 3a ends near −106 dBm. The stated limit is about 28 dB above the range Fig. 8b supports.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Table I, Fig. 8b, Fig. 3a
- **Would settle it:** Replace with the power corresponding to n ≈ 4.5×10³, about −118 dBm.
- **Summary:** The collapse holds only up to about −118 dBm.

### C-08: Recomputed Kerr estimate

**Claim (verbatim).** "we estimate the Kerr shift to be in the range 0.5–5 Hz/photon, depending on the effective grain size. This range matches the value of K0 /(2π) = −0.54 Hz/photon" (Sec. V D, p.9)

**Internal evidence.** R = 80 sq × 820 µΩcm / 91 nm = 7.2 kΩ; EJ/h = 87 GHz × 25813 Ω/(8R) = 39 GHz; EC/h = f0²/(8EJ/h) = 0.18 GHz; NJ = 160 µm/dg = 1.07–3.2×10⁴ for dg = 5–15 nm. Eq. 9 then gives 0.18–1.6 Hz/photon, not 0.5–5. With the 3±1 nm grain size of [20] [C-005] it gives about 0.03–0.11 Hz.

**Literature.** [63] reports grains of 5–10 nm in STM and warns they may appear larger [C-007].

**Alternatives.** The effective junction may span several grains; current is not uniform for all geometries.

**Standard practice.** Show the arithmetic and the uncertainty in dg.

**Strongest reading.** 0.54 Hz/photon lies within an order of magnitude of the junction-array estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 9–10, Table I; C-005; C-007
- **Would settle it:** Give the inputs that yield 0.5–5 Hz and justify dg.
- **Summary:** Stated inputs give 0.18–1.6 Hz/photon.

### C-09: Kerr shift as corroboration

**Check.** The model named is grains of random gap joined by Josephson junctions. The Kerr estimate (C-08) uses only a uniform junction chain: it does not involve the gap spread or quasiparticles, and agrees only to within the range set by the assumed junction length. It supports a junction-network picture of the nonlinearity, not the gap-disorder mechanism. Sec. V D and the Fig. 8 caption tie the estimate to the junction array only, and Sec. VI does not rest its explanation on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V D, Eq. 9
- **Would settle it:** A test that depends on the gap spread itself.
- **Summary:** Order-of-magnitude support for a junction network only.

### C-10: Conventional theory and power shift

**Check.** Kerr nonlinearity gives the opposite sign and a standard TLS bath gives no dispersive shift under a resonant drive (Sec. V B). Within those two mechanisms the statement holds. Drive-induced non-equilibrium quasiparticles [C-013] are an established, though less routine, effect that the paper's own heating account draws on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V B; C-013
- **Summary:** Kerr and standard TLS cannot give it.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
