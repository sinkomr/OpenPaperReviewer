# Group F: Low-Sn (8.5 at.%) nano-Hall bars

Re-read: Sec. 3.5–3.6 (pp. 14–17), Fig. 4 (viewed at 300 dpi), Fig. SI-4 (viewed at 300 dpi), SI S6 (Eqs. 7–10), Fig. SI-2a, Table 1.

### F-01: reduced buffer p-type conductivity confirmed

**Check.** Fig. SI-2a shows the 8.5 at.% buffer with the lowest conductivity at every temperature (≈20 Ω⁻¹cm⁻¹ at 2 K, ≈85 at 25 K), and Table 1 the lowest 300 K hole density (6 × 10¹⁷ cm⁻³). The reduction relative to the high-Sn buffers is shown. (How large the remaining buffer is relative to the device is F-02 and G-02.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: linear Hall shows single-electron-channel transport

**Claim (verbatim).** "The Hall resistance remains linear throughout the investigated magnetic-field range and exhibits the negative slope characteristic of n-type conduction (Fig. 4b), indicating that transport is dominated by a single electron channel, consistent with conduction primarily through the L valley at the reduced Sn content." (Sec. 3.5, p. 14)

**Internal evidence.** With μ ≈ 30–70 cm²V⁻¹s⁻¹, μB ≤ 0.1 at 14 T, so any mixture of low-mobility channels (L electrons, p-type buffer holes) gives a linear Rxy; linearity cannot discriminate (P-27). The paper's own data argue against a single degenerate channel: the Hall slope changes with temperature (Fig. 4b), and Fig. SI-4d shows the single-channel "n3D" rising from ≈1.6 to ≈4.1 × 10¹⁹ cm⁻³ and μ falling from ≈68 to ≈28 cm²V⁻¹s⁻¹ between 1.6 and 8 K. A single degenerate electron gas at 10¹⁹ cm⁻³ (Fermi temperature hundreds of kelvin) has a temperature-independent Hall density between 1.6 and 10 K. A p-type parallel channel whose conductance grows with T (Fig. SI-2a) reduces |RH| and so raises the apparent n, which is the observed trend. On a sheet basis the 8.5 at.% buffer at 2 K (≈20 Ω⁻¹cm⁻¹ × 294 nm ≈ 0.6 × 10⁻³ S) is about two thirds of the device's own sheet conductance (≈0.9 × 10⁻³ S, from Rxx ≈ 900 Ω, L = 800 nm, W = 1 μm), if it is connected.

**Literature.** Not needed.

**Alternatives.** The paper's single-channel reading needs the temperature dependence of n to be explained; none is offered.

**Standard practice.** T-TRANSPORT 4 (P-27): test the single-carrier assumption; P-28.

**Strongest reading.** The Hall response is electron-like and dominated by low-mobility electrons; the temperature-dependent Hall density shown in the paper is inconsistent with a single degenerate channel and consistent with a second, temperature-activated (e.g. p-type buffer) channel.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. SI-4d; Fig. SI-2a; SI S1 Table 1
- **Would settle it:** Hall data at several temperatures fitted with a two-channel model including the measured buffer, or a device with the buffer removed under the channel.

### F-03: n ≈ 10¹⁹ cm⁻³ and μ ≈ 50 cm²/Vs

**Claim (verbatim).** "Simultaneous analysis of the longitudinal and Hall resistances yields an electron concentration of approximately 1019 cm- 3 and a mobility of approximately 50 cm² V-1 s-1 (Fig. SI-4d), in good agreement with previous magnetotransport studies18." (Sec. 3.5, pp. 14–15)

**Internal evidence.** Fig. 4b is labelled n3D = 2–4 × 10¹⁹ cm⁻³ and μ = 30–70 cm²V⁻¹s⁻¹; Fig. SI-4d shows n3D = 1.6–4.1 × 10¹⁹ cm⁻³. "Approximately 10¹⁹" is below the range the paper's own figures give by a factor 1.6–4. The mobility of ≈50 cm²V⁻¹s⁻¹ is within the figure range. No uncertainties (P-3).

**Literature.** Ref. 18 [C-001], abstract only.

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** Single-channel analysis gives n ≈ 2–4 × 10¹⁹ cm⁻³, temperature dependent, and μ ≈ 30–70 cm²V⁻¹s⁻¹.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b label; Fig. SI-4d; Sec. 3.5 p. 14
- **Would settle it:** One stated value with uncertainty and temperature.

### F-04: reduced mobility from disorder, boundary scattering, fabrication

**Claim (verbatim).** "The reduced mobility is consistent with increasing contributions from disorder, boundary scattering, and fabrication-induced imperfections as the device dimensions approach the nanoscale35." (Sec. 3.5, p. 15)

**Internal evidence.** "Reduced" relative to what is not stated: no unpatterned 8.5 at.% film mobility is given. The paper's own mean free path, lmfp ≈ 2–3 nm (Fig. SI-4d), is about 400 times smaller than the 1 μm width, so boundary scattering cannot affect the mobility. The p-type parallel channel (F-02) would also lower the apparent single-channel mobility.

**Literature.** Ref. 35 (InAs nanowires of much smaller diameter) not opened; the regime differs.

**Alternatives.** Parallel conduction (F-02); intrinsic disorder of the 8.5 at.% alloy and doping.

**Standard practice.** P-6: compare with the unpatterned layer.

**Strongest reading.** The device mobility is ≈30–70 cm²V⁻¹s⁻¹; its cause is not established, and boundary scattering is excluded by the paper's own lmfp.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-4d (lmfp = 2–3 nm); Sec. 3.5
- **Would settle it:** Mobility of the unpatterned 8.5 at.% layer measured the same way.

### F-05: fluctuations are UCF (headline)

**Claim (verbatim).** "Unlike SdH oscillations, these fluctuations exhibit no periodicity in inverse magnetic field (1/B). Instead, their reproducibility together with their characteristic temperature dependence identify them as UCFs arising from mesoscopic quantum interference28–30." (Sec. 3.5, p. 15; Abstract)

**Internal evidence.** Fig. 4a shows aperiodic structure on Rxx of a few ohms on ≈900 Ω, present in the raw data (P-18). In Fig. 4d the background-subtracted δGxx at 1.6–6 K shows features at the same fields at all temperatures (e.g. ±1.2, ≈−5.5, ≈+5 T), whose amplitude falls smoothly with T (SI-4b: δGrms ∝ T^-0.78 from 0.04 to ≈0.009 × 2e²/h), and the pattern is roughly symmetric in B. A second device shows similar fluctuations with a different pattern (SI-4e). This is the usual evidence for UCF. Not shown: repeated sweeps at one temperature or up/down sweeps (the "reproducibility" is across temperatures), the noise floor, and the background-subtraction procedure (P-17, P-19). The largest feature in Fig. 4d is the residual of the WL cusp at B = 0 (≈0.18 × 2e²/h), which is not a fluctuation; whether it was excluded from the rms is not stated (Q-13). The Rxx curves in Fig. 4a are not ordered in temperature (4 K highest, 6 K lowest), which suggests offsets or drift between runs that are not discussed.

**Literature.** UCF theory (refs. 28–30): fluctuations of order e²/h reduced by finite lφ and lT [C-006, C-005]; amplitude ≈0.08 e²/h at 1.6 K is in that range for this geometry.

**Alternatives.** Instrument noise: excluded by the same features recurring at several temperatures and the smooth T dependence. SdH: excluded by aperiodicity in 1/B and low mobility (μB ≪ 1). Drift or thermal cycling artefacts: not excluded for the absolute traces, but the fluctuation pattern recurs.

**Standard practice.** T-QUANTUM-TRANSPORT 3 (P-37); repeated sweeps and a noise floor are normal but optional for identification.

**Strongest reading.** As written: aperiodic, temperature-damped magnetoconductance fluctuations that recur at the same fields across temperatures in two devices, consistent with UCF.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c,d; Fig. SI-4b,e

### F-06: WL lφ approaching 200 nm at 1.6 K, T^-0.5, e–e dephasing

**Claim (verbatim).** "The analysis yields phase-coherence lengths approaching 200 nm at 1.6 K, following an approximate lφ ~T-0.5 dependence, consistent with electron–electron interactions being the dominant low-temperature dephasing mechanism.37" (Sec. 3.6, p. 16)

**Internal evidence.** Fig. 4e: WL lφ ≈ 230 nm at 1.6 K and ≈290 nm at 2 K, ≈115 nm at 10 K, fit T^-0.46. The value at 1.6 K is below that at 2 K, matching Fig. SI-4a, where the 1.6 K WL dip is smaller than the 2 K one; this is not discussed (P-45). Fits use the reduced HLN expression with no free prefactor (SI Eq. 4) over ±1 T; the 1.6 K fit deviates from the data at 0.3–0.6 T. No uncertainties. The regime condition W > lφ > t (1 μm > 200 nm > 56 nm) holds. A concern for the applicability of perturbative WL theory: with the paper's own numbers (n ≈ 1–2 × 10¹⁹ cm⁻³, meff = 0.08 m0, μ ≈ 50 cm²V⁻¹s⁻¹) kF·lmfp ≈ 1.5–2.3 for a single valley and below 1 if the density is shared among four L valleys; HLN assumes kF·l ≫ 1. The T^-0.46 exponent is what 2D Nyquist (small-energy-transfer e–e) dephasing gives (τφ ∝ 1/T, lφ ∝ T^-1/2).

**Literature.** Lin & Bird [C-009] (abstract) report e–e (Nyquist) scattering as the dominant dephasing in semiconductor wires at a few kelvin; consistent with the attribution. Ref. 37 not opened.

**Alternatives.** Electron heating or saturation at the lowest T (would explain the 1.6 K point); parallel-channel contributions to ΔG (F-02); a prefactor different from 1 (multivalley, multichannel) shifting lφ.

**Standard practice.** T-QUANTUM-TRANSPORT 4 (P-36), P-41, P-3.

**Strongest reading.** Fixed-prefactor HLN fits give lφ ≈ 200–290 nm at 1.6–2 K decreasing roughly as T^-0.5, consistent with e–e dephasing, in a regime (kF·l ≈ 1–2) where the formula is near its limit of validity.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; Fig. SI-4a,d; SI Eq. 4; C-009
- **Would settle it:** HLN fits with a free prefactor and uncertainties, an excitation-dependence check at 1.6 K, and the kF·l estimate stated.

### F-07: UCF lφ ≈ 100 nm

**Claim (verbatim).** "Analysis of the UCF amplitudes yields systematically shorter phase-coherence lengths of approximately 100 nm at low temperature." (Sec. 3.6, p. 16)

**Internal evidence.** Recomputed with SI Eq. 7 from Fig. SI-4b: δGrms = 0.04 × 2e²/h = 0.08 e²/h gives √(2N) = 0.86/0.08, N ≈ 58, lφ = √(LW/N) ≈ 118 nm with L = 800 nm and W = 1 μm. This agrees with Fig. 4e. Eq. 7 has no thermal averaging. The paper's own diffusion constant (D ≈ 13 cm²s⁻¹ at 1.6 K, Fig. SI-4d) gives lT = (ħD/kBT)^{1/2} ≈ 79 nm at 1.6 K and ≈28 nm at 10 K. These are shorter than the WL lφ (230–290 nm) at all temperatures. BvH [C-005] state that thermal averaging "may be neglected if lφ ≪ lT"; when lφ ≫ lT the amplitude is reduced by a factor of order lT/lφ. Applying that reduction to the 2D box estimate gives δG ≈ (e²/h)·lT/√(LW) ≈ 0.088 e²/h at 1.6 K, the observed amplitude, and nearly independent of lφ. BvH caution that the energy-interval argument is derived for 1D and "not in higher dimensions" exactly, so this is an order-of-magnitude estimate. Within that accuracy, the measured amplitude is what thermal averaging alone would give, and Eq. 7 then returns a length set mainly by lT rather than lφ. The value "≈100 nm" is therefore not a measurement of lφ. The SI caption calls Fig. SI-4d's lT "denoted", but no lT value appears in the figure.

**Literature.** C-005 (full text), C-006 (abstract: LSF "calculate the effects of finite temperature on both the amplitude of the fluctuations and their scale").

**Alternatives.** Genuine shorter dephasing for UCF (the paper's view, F-08); thermal averaging (above); inclusion of the WL-cusp residual in the rms (would raise δGrms and so raise, not lower, the inferred lφ).

**Standard practice.** P-36, P-41: use the finite-temperature UCF expression when lT < lφ.

**Strongest reading.** Eq. 7 applied to the measured amplitude gives ≈100 nm; because lT ≈ 80 nm < lφ, this number reflects thermal averaging and is not an independent coherence length.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Eq. 7; Fig. SI-4b,d; Fig. 4e; C-005
- **Would settle it:** Reanalysis of δGrms with the finite-temperature LSF expression using the measured D (lT), giving lφ for comparison with WL.

### F-08: WL–UCF difference expected from disorder sensitivity

**Claim (verbatim).** "The difference is expected because weak localization probes ensemble-averaged interference corrections, whereas UCF originate from sample-specific interference trajectories and are therefore more sensitive to the microscopic disorder potential38–40." (Sec. 3.6, p. 16)

**Internal evidence.** No calculation. The ordinary explanation for UCF-derived lengths being shorter and more steeply T-dependent than WL lengths when lT < lφ is the omission of thermal averaging (F-07).

**Literature.** The paper's own ref. 42, Shamim et al. [C-007] (abstract), measured both in Si:P and Ge:P δ-layers and found "The phase breaking rate extracted experimentally from measurements of WL correction to conductivity and UCF agree well with each other", concluding WL and UCF "are governed by the same dephasing rate". Refs. 38–40 were not opened.

**Alternatives.** Thermal averaging (F-07).

**Standard practice.** P-8: test the explanation against thermal averaging.

**Strongest reading.** A difference of a factor ≈2 is found; the explanation offered is not demonstrated, and a cited group-IV study found agreement.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-005; paper: Fig. 4e
- **Would settle it:** The F-07 reanalysis; if a difference remains, a test of its disorder dependence across devices.

### F-09: ACF also gives ≈100 nm

**Claim (verbatim).** "The conductance fluctuations are also analyzed using the auto-correlation function method30,41 which also yields values of approximately 100 nm (Fig. SI-4c), showing the two UCF relevant analyses result in similar values." (Sec. 3.6, p. 16)

**Internal evidence.** SI-4c inset: half-width ΔB ≈ 0.45 T; lφ = (h/eBc)^{1/2} ≈ 96 nm, consistent with the plotted 85–118 nm. The two UCF methods agree near 1.6–2 K (≈110–118 nm), but not in temperature dependence: ACF lengths barely change (118 → 100 nm, 1.6–6 K), while rms lengths fall from ≈110 to ≈45 nm over the same range (Fig. 4e). The SI acknowledges the ACF's weak temperature dependence. Whether the WL cusp was excluded from the correlation is not stated; a cusp of width ≈0.5 T (Fig. 4d) would contribute to the correlation width.

**Literature.** Refs. 30, 41 not opened.

**Alternatives.** WL-cusp contribution to the ACF; thermal averaging affecting rms but not Bc.

**Standard practice.** P-10.

**Strongest reading.** At 1.6–2 K both UCF analyses give ≈100–120 nm; at higher T they diverge.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-4c; Fig. 4e
- **Would settle it:** ACF computed with the |B| < 1 T region excluded, at each temperature.

### F-10: UCF T^-0.78 from thermal averaging and e–ph

**Claim (verbatim).** "The UCF-derived coherence lengths exhibit a stronger apparent temperature dependence of approximately T-0.78, distinct from the T-0.5 behaviour obtained from weak localization. In addition to electron–electron interactions, thermal averaging and electron–phonon interactions likely contribute to the suppression of the conductance fluctuations36,43." (Sec. 3.6, p. 17)

**Internal evidence.** The exponent matches Fig. 4e and SI-4b. Thermal averaging alone predicts δG ∝ lT ∝ (D/T)^{1/2} in the regime of F-07; with D falling from 13 to 10 cm²s⁻¹ (Fig. SI-4d) that is ≈T^-0.6 from D(T) and T, close to the observed T^-0.78. Electron–phonon dephasing is not tested, and the WL lφ (which would also feel e–ph dephasing) follows T^-0.46, which argues against a strong e–ph contribution.

**Literature.** Lin & Bird [C-009] (abstract) discuss e–ph dephasing in 3D metal films and e–e in semiconductor wires; they do not establish e–ph here.

**Alternatives.** Thermal averaging (consistent); e–ph (not tested; WL argues against).

**Standard practice.** P-8.

**Strongest reading.** The steeper UCF exponent is consistent with thermal averaging; an e–ph contribution is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; Fig. SI-4b,d; C-005
- **Would settle it:** The F-07 reanalysis; if lφ(UCF) then follows WL, e–ph is not needed.

### F-11: UCF difficult to resolve above 6 K, WL to 10 K

**Claim (verbatim).** "the conductance fluctuations become difficult to resolve above approximately 6 K, whereas the weak-localization correction remains clearly observable up to 10 K." (Sec. 3.6, p. 17)

**Internal evidence.** Fig. 4d shows δG only to 6 K; but Fig. SI-4b gives δGrms at 7, 8, 9 and 10 K, Fig. 4e plots UCF lφ to 10 K, and Fig. SI-4e shows fluctuations of device 2 at 7–15 K. So the fluctuations were resolved well enough above 6 K to be analysed. WL to 10 K is shown (Fig. 4e).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-13, P-15.

**Strongest reading.** UCF amplitudes fall faster with T than the WL correction; both are analysed to 10 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e; Fig. SI-4b,e
- **Would settle it:** The noise floor of δGrms and the temperature at which δGrms reaches it.

### F-12: reproduced on an independently fabricated device

**Claim (verbatim).** "Similar conductance fluctuations and comparable phase-coherence lengths are obtained from independently fabricated nano-Hall-bar devices (Fig. SI-4e,f), confirming that the observed mesoscopic transport behaviour is reproducible in the investigated GeSn heterostructures." (Sec. 3.6, p. 17)

**Internal evidence.** One further device on the same sample ("a different device…on the same sample", SI S6). Fig. SI-4e shows fluctuations of ≈±0.1 × 2e²/h with a pattern different from device 1, as expected for UCF. lφ: WL ≈300 nm, UCF ≈200 nm at 1.6 K (SI-4f), vs ≈230 and ≈110 nm for device 1: comparable within a factor 2. Inconsistencies: the SI text gives WL T^-0.6 and "ACF … T^-0.79", whereas Fig. SI-4f is labelled WL T^-0.44 and UCF T^-1; the SI-4e caption gives "an average amplitude of 0.01 e²/h", which with Eq. 7 implies lφ ≈ 15 nm, not ≈200 nm (P-13).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-47, P-48: same wafer, so not independent material.

**Strongest reading.** A second device on the same wafer shows UCF-like fluctuations and lφ of the same order (factor ≲2); its reported exponents and amplitude are internally inconsistent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-4e,f; SI S6 text
- **Would settle it:** Consistent exponents and amplitude for device 2.

## Group F summary

- Verdicts: 2 Supported, 5 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05, F-06, F-07, F-08 (G-02, G-03)
- Registry changes made in this phase: none
