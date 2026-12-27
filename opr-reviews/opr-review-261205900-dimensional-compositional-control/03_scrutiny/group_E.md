# Group E: Buffer conduction in high-Sn nanowires

Re-read: Sec. 3.4 (pp. 12–14), Fig. 3a,b,e, Fig. SI-2a (viewed at 300 dpi), SI S4, Table 1, Fig. SI-3.

### E-01: buffer conduction increases with Sn content

**Check.** Fig. SI-2a shows buffer conductivity ordered 8.5 < 12 < 14 at.% at each of the four temperatures (e.g. ≈20, 45, 185 Ω⁻¹cm⁻¹ at 2 K), so the conductivity does increase with Sn. The 300 K hole densities in Table 1 (6, 22, 11 × 10¹⁷ cm⁻³) are not monotonic, so "systematically" holds for the low-temperature conductivity, not for the hole density; the attribution to vacancies is A-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: buffer conductance approaches the nanowire conductance and contributes significantly

**Claim (verbatim).** "As the conductance of the GeSn buffer approaches that of the nanowire devices (Fig. SI-2a), it contributes significantly to the measured transport." (Sec. 3.4, p. 12)

**Internal evidence.** Fig. SI-2a compares conductivities (Ω⁻¹cm⁻¹), not conductances, though the text says "conductance". The buffer is 279 nm thick and the 12 at.% GeSn:P layer 40 nm (Table 1). On a sheet basis, the 12 at.% buffer at 2 K gives ≈45 × 2.79 × 10⁻⁵ ≈ 1.3 × 10⁻³ S, against ≈0.4–0.9 × 10⁻³ S for the shaded nanowire range times 40 nm: the buffer sheet conductance already exceeds the wire layer's at 2 K, whereas the SI says it is lower below about 2 K and only "comparable" at 5 K. (The nanowire conductivity, recomputed from Rxx = 3.4 kΩ, L = 500 nm, W = 300 nm, t = 40 nm, is ≈120 Ω⁻¹cm⁻¹, within the shaded band.) Whether the buffer actually carries current between the device contacts depends on the mesa etch depth and on whether the contacts reach the buffer, neither stated (SI S2; A-05); current would otherwise have to cross an n⁺–p junction twice. So the comparison both understates the buffer's possible size and leaves open whether the path exists.

**Literature.** Not needed.

**Alternatives.** Buffer contacted only through the junction (small, rectifying at low T); buffer etched through under the wires (no contribution). Neither is excluded.

**Standard practice.** T-TRANSPORT 5 and T-THIN-FILM-GROWTH 7 (P-28, P-51): show that the current flows where assumed; compare sheet conductances in the same geometry.

**Strongest reading.** The 12 at.% buffer's sheet conductance is comparable to or larger than the wire layer's at 2–5 K; that it is electrically in parallel with the wires is plausible but not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-2a; SI S1 Table 1; SI S2, S4
- **Would settle it:** The mesa etch depth and a measurement of the current through the buffer under a device (e.g. a device with the GeSn:P layer removed between the contacts).

### E-03: buffer conduction, not loss of coherence, limits UCF visibility in high-Sn nanowires (headline)

**Claim (verbatim).** "In high-Sn content nanowires, residual parallel conduction through the p-type GeSn buffer limits the visibility of universal conductance fluctuations, rather than the disappearance of phase coherence." (Abstract; Sec. 3.4; Conclusion)

**Internal evidence.** What is shown: WL persists in the wires (Fig. 3a1, Fig. SI-3), so phase coherence is not lost; UCF are not identified; the buffer is conducting (E-01, E-02). What the causal link rests on is the mechanism E-04, that UCF "scale with the fractional contribution of the coherent electronic channel to the total conductance". A conductor in parallel adds its own conductance, Gtot = Gn + Gb; an absolute fluctuation δGn of the coherent channel appears unchanged in Gtot, as does the WL correction of the same channel. Only the relative fluctuation δR/R is diluted, and the paper converts to conductance. The WL correction in the wires is ≈0.025–0.06 × 2e²/h (Fig. SI-3), so a parallel buffer that leaves WL visible would leave UCF of comparable or larger size visible as well. With L = 500 nm and lφ ≈ 100–300 nm there are only a few phase-coherent segments, so UCF of order 0.1 e²/h or more would be expected before thermal averaging [C-005]. The paper gives no estimate of the expected UCF amplitude, no noise floor, and no analysis of the aperiodic low-field structure of order 10 Ω (≈0.02 e²/h) visible in Fig. 3b at |B| < 5 T. A buffer that carries part of the current could still affect the measurement through current redistribution between layers, but this is neither modelled nor measured. The supporting evidence offered, the heavy apparent mass (E-06), is not demonstrated.

**Literature.** LSF [C-006] (abstract): UCF are "of order e²/h independent of sample size and degree of disorder at zero temperature", an absolute amplitude. BvH [C-005] (full text) discusses independent conductance contributions whose "variances add". Neither supports dilution of the absolute δG by a parallel channel.

**Alternatives.** (i) UCF present but masked by the large SdH background and its subtraction; (ii) UCF reduced by thermal averaging (lT vs lφ not given for these wires); (iii) the low-field structure in Fig. 3b being UCF; (iv) current redistribution between the n-layer and the buffer. None is tested.

**Standard practice.** C-CONTROLS 3 (P-8): an interpretation of an absence should be tested against an expected amplitude; a same-geometry device on a buffer-isolated wafer would be the direct control (P-6, P-49).

**Strongest reading.** In the high-Sn wires, WL shows that phase coherence persists while UCF were not identified, and the buffer conduction is substantial; that the buffer is what suppresses the UCF is not demonstrated, and the stated mechanism does not follow from the cited theory.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04, E-06
- **Basis:** paper: Fig. 3a1,b; Fig. SI-3; Fig. SI-2a; Sec. 3.4 p. 13; C-006; C-005
- **Would settle it:** An estimate of the expected UCF amplitude and the measured noise floor in the wires, and a same-geometry wire on the 8.5 at.% wafer or on a buffer-isolated high-Sn wafer.

### E-04: UCF scale with the fractional contribution of the coherent channel

**Claim (verbatim).** "Universal conductance fluctuations, in contrast, arise from phase-coherent interference of all electrons and scale with the fractional contribution of the coherent electronic channel to the total conductance28,29." (Sec. 3.4, p. 13)

**Internal evidence.** No derivation. The same paragraph says SdH "remain observable because the buffer contribution primarily adds a smooth background" — the same applies to absolute UCF in conductance.

**Literature.** LSF 1987 [C-006], abstract: amplitude "of order e²/h independent of sample size and degree of disorder". BvH [C-005], full text, §II.C: δG ≈ e²/h at T = 0, reduced at finite T by lφ and lT, with variances of independent contributions adding. Neither states the fractional scaling claimed. Full text of refs. 28 and 29 was not reached, so a statement elsewhere in them cannot be excluded.

**Alternatives.** The relative quantity δR/R does scale with the fraction; the claim may confuse δR/R with δG.

**Standard practice.** Not applicable.

**Strongest reading.** The relative resistance fluctuation is reduced by a parallel conductor; the absolute conductance fluctuation is not, in standard theory.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; C-005; paper: Sec. 3.4 p. 13
- **Would settle it:** A derivation or citation showing how a parallel incoherent channel changes the measured UCF in this four-terminal geometry.

### E-05: apparent mass 0.157 m0 in the wires

**Check.** Fig. 3e shows LK fits from 1.6 to 15 K for two extrema giving 0.157 ± 0.015 m0; Fig. SI-2f gives 0.166 ± 0.019 m0 for the 200-nm wire. The values are as stated and are well above 0.034–0.061 m0. (Fig. 3e's ln(dRxx/T) at 7 K for one extremum lies well below the curve; the fit uses about nine temperatures.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: heavy mass from buffer-induced temperature damping

**Claim (verbatim).** "Instead, the larger fitted effective mass is consistent with additional temperature-dependent damping arising from the residual buffer contribution, whose relative influence increases with temperature (Fig. SI-2a)." (Sec. 3.4, p. 13)

**Internal evidence.** Fig. SI-2a has buffer data at only 2, 5, 15 and 25 K; the 12 at.% buffer conductivity rises ≈1.6× from 2 to 5 K. A parallel conductance would reduce the SdH amplitude in Rxx by a temperature-dependent factor, which could steepen the apparent damping. The paper states that "the individual temperature-dependent contributions cannot be quantitatively separated", and no correction using the measured buffer conductivity is attempted, although Fig. SI-2a and the measured Rxx(T) would allow a first estimate. The second wire (0.166 m0) is on the same wafer and buffer, so it does not discriminate between explanations.

**Literature.** Not needed.

**Alternatives.** Oscillations from a heavier pocket; temperature-dependent background subtraction; electron heating at 100 nA (≈0.34 mV across a 500-nm segment, eV/kB ≈ 4 K, Q-18) — heating flattens the low-T amplitudes and would lower, not raise, the fitted mass, so it does not explain the effect but does affect the fit. None is tested.

**Standard practice.** P-8: test the explanation quantitatively.

**Strongest reading.** A buffer-induced damping is a possible explanation that has not been tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 13; Fig. SI-2a,f
- **Would settle it:** Correct the oscillation amplitudes for the measured buffer conductance at each temperature and refit the mass.

### E-07: width ≫ Larmor radius (~15 nm)

**Claim (verbatim).** "Because the nanowire width (~300 nm) greatly exceeds both the characteristic dimensions required for quantum-confinement-induced effective-mass enhancement33 and the Γ-electron Larmor radius (~15 nm)34, this increase is unlikely to originate from lateral confinement." (Sec. 3.4, p. 13)

**Internal evidence.** SI S4 computes rL = ħkF/eB with kF = (3π²n3D)^{1/3} and "B…chosen to be 1 T". Recomputed with n = 8 × 10¹⁶ cm⁻³: kF = 1.33 × 10⁸ m⁻¹ and rL(1 T) = 88 nm; with the 3D-consistent 3.7 × 10¹⁷ cm⁻³, 146 nm. "~15 nm" is reproduced only at B ≈ 6 T (13.5 nm) with the lower density. At the fields where the oscillations are seen (≈4.6–11 T), rL is 8–19 nm (lower density) or 13–32 nm (higher), well below 300 nm. So the comparison holds at the relevant fields, but the stated derivation (1 T, "upper limit where oscillations disappear") gives a value six times larger than quoted.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-14.

**Strongest reading.** At the fields where the oscillations are observed, rL ≈ 10–30 nm, much smaller than the 200–300 nm width; the ~15 nm value does not follow from the SI's stated inputs.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S4 Eq. 5; Sec. 3.3 p. 11
- **Would settle it:** Stating the field and density used for rL.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (headline, G-02, G-05); E-06 (D-03)
- Registry changes made in this phase: none
