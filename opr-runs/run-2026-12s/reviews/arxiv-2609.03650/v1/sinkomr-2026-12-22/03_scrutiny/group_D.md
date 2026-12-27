# Phase 3: Group D, Qubit estimates and significance

### D-01: relaxation time

**Claim (verbatim).** "our median charge-noise level predicts a charge qubit relaxation time at zero detuning of T1 = 410 ps." (p. 6)

**Internal evidence.** Derivation: at δ = 0, H = (Δ/2)σz + (δ(t)/2)σx. Golden rule [C-001]: Γ1 = [S(ω) + S(-ω)]/(4ħ²) = Sδ(f)/(4ħ²), with Sδ one-sided per Hz as in Eq. (1). f = Δ/h = 4 GHz. With Sδ = 1.35 µeV²/Hz × (1 Hz/f) = 3.4e-10 µeV²/Hz and ħ = 6.58e-10 µeV s: Γ1 = 2.0e8 /s, T1 = 5.1 ns. With γ = 0.97: 2.6 ns. The quoted 410 ps equals ħ²/(πS) with γ = 1, a rate 4π times larger. This match is a reconstruction, since S6 was not available. Using the DQD value for Sδ (0.76) would lengthen T1; 2Sµ (two uncorrelated dots) gives 2.6 ns at γ = 1. A γ near 0.89 would give 410 ps, but the paper's Tφ = 140 ps implies γ near 0.99 if Tφ = √2ħ/σ.

**Literature.** Ref. [52] [C-002] measured 0.5 neV/√Hz from 4 to 10 GHz, about 27 times the 1/f value of 0.018 neV/√Hz in amplitude (about 20 times for γ = 0.97), white and not attributed to TLFs. So the extrapolated 1/f value is not the noise at the qubit frequency either.

**Alternatives.** A different spectral convention or ∆ definition in S6. Δ/h = 2 GHz would give 2.6 ns, still not 410 ps.

**Standard practice.** State the rate formula and spectral convention (P-25).

**Strongest reading.** The extrapolation itself gives T1 of a few ns, varying from about 60 ps (γ = 0.8) to about 50 ns (γ = 1.1).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 6; C-001; C-002
- **Would settle it:** The S6 formula with its spectral-density convention.
- **Summary:** The golden rule with the stated S1 and Δ gives about 5 ns, not 410 ps.

### D-02: far-detuned dephasing

**Claim (verbatim).** "the qubit is dephased by fluctuations of the electrochemical potential of each dot, resulting in Tφ = 140 ps." (p. 6)

**Check.** σ² = 1.35 µeV² × ln(5e12) = 39.5 µeV², σ = 6.3 µeV, Tφ = √2ħ/σ = 148 ps. The paper states the 1/f assumption; a different γ changes the result strongly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, Eq. (1)
- **Summary:** √2ħ/σ with a 1/f extrapolation from 1 mHz to 5 GHz gives 148 ps.

### D-03: sweet-spot dephasing

**Claim (verbatim).** "Here, we predict a dephasing time of Tφ = 720 ps" (p. 6)

**Internal evidence.** The scale ħΔ/σ² is 0.28 ns with σ = 6.3 µeV and Δ = 16.5 µeV; 720 ps is 2.6 times that, plausible for a non-exponential decay but dependent on the definition used.

**Literature.** Not checked beyond the scale.

**Alternatives.** Different decay criterion.

**Standard practice.** State the formula (P-16).

**Strongest reading.** Order 1 ns under the 1/f assumption.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6
- **Would settle it:** The S6 expression.
- **Summary:** The second-order prefactor and criterion are only in the supplement.

### D-04: validity of 1/f in Si

**Claim (verbatim).** "This has been confirmed in Si QDs [28, 36] (Si/SiGe and SiMOS, respectively), but not yet verified for BLG." (p. 6)

**Internal evidence.** Checked against the sources.

**Literature.** Ref. [36] [C-007] is Si/SiGe, about 12 decades, approximately 1/f. Ref. [28] [C-008] is Si-MOS with exponent about 0.7 over 9 decades. The parenthesis "Si/SiGe and SiMOS, respectively" reverses the order. An exponent of 0.7 is not the 1/f used to extrapolate.

**Alternatives.** Not applicable.

**Standard practice.** Sweep γ in the estimate (P-24).

**Strongest reading.** Power-law noise over many decades has been seen in Si dots, with exponents that need not be 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; C-008
- **Would settle it:** Qubit estimates quoted for a range of γ.
- **Summary:** Both find power-law noise over many decades, but [28] with exponent near 0.7, and the materials are listed in reverse.

### D-05: coherence limited by charge noise

**Claim (verbatim).** "predict a charge-qubit coherence time of T2∗ = 390 ps, which agrees well with the measured range of T2∗ = 400−500 ps [6]. The agreement suggests that at this qubit frequency, coherence is primarily limited by charge noise." (p. 6)

**Internal evidence.** 1/T2 = 1/(2 T1) + 1/Tφ with 410 and 720 ps gives 383 ps. With T1 = 5.1 ns it gives 670 ps.

**Literature.** Ref. [6] [C-003] reports 416 ± 110 ps (photon-assisted tunnelling, stated to be only a lower bound) and 483 ± 24 ps (interferometry at finite detuning). Ref. [52] [C-002] concludes that TLFs are not the dominant decoherence source at 4 to 10 GHz, a range that contains this qubit's Δ/h = 4 GHz, although p. 6 presents it as bounding where the prediction applies.

**Alternatives.** Power broadening, finite detuning, phonons or Johnson noise; none excluded.

**Standard practice.** Compare at the same detuning and protocol (P-26).

**Strongest reading.** Extrapolated charge noise predicts coherence times of order 1 ns or less, the same order as measured lower limits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 6; C-003; C-002
- **Would settle it:** Time-domain T1 and T2* at δ = 0 on the measured device.
- **Summary:** The agreement rests on the T1 that does not follow from the inputs, and compares with what Ref. [6] calls lower bounds.

### D-06: high-frequency study

**Check.** Ref. [52] [C-002] states a frequency-independent spectral density of about 0.5 neV/√Hz from 4 to 10 GHz (0.5 to 0.9 over temperature).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Ref. [52] reports this.

### D-07: GaAs comparison

**Claim (verbatim).** "our estimate for BLG is consistent with T2∗ reported for charge qubits in GaAs quantum dots (250 ps [22], 400 ps [53]), reflecting the comparable charge-noise amplitudes between the two materials (Fig. 2), supporting a direct link" (p. 6)

**Internal evidence.** The paper's 390 ps is computed for zero detuning.

**Literature.** Ref. [22] [C-004]: 250 ps is from the minimum linewidth of a continuously driven resonance; the maximum coherence time at the charge degeneracy point is about 7 ns, 18 times longer than the BLG estimate. Ref. [53] [C-005]: 400 ps is a lower bound, called a worst-case estimate, with T1 = 16 ns, 39 times the paper's T1. The GaAs points in Fig. 2 also span 0.08 to 7.5 µeV/√Hz, from other devices.

**Alternatives.** Numerical coincidence.

**Standard practice.** Same operating point (P-26).

**Strongest reading.** Some GaAs measurements away from the sweet spot gave sub-nanosecond values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Comparison with sweet-spot values from devices whose noise was measured.
- **Summary:** The quoted GaAs values are a far-detuned linewidth value and a stated lower bound; [22] reports about 7 ns at degeneracy.

### D-08: viable platform

**Claim (verbatim).** "These results validate BLG as a viable platform for coherent quantum information processing." (abstract)

**Internal evidence.** A-04 is established. Page 6 says no quantitative prediction can be made for spin and valley qubits, and the charge-qubit estimate has the problems in D-01, D-05 and D-07; its predicted times are sub-nanosecond.

**Literature.** Coherent charge oscillations in BLG are reported in Ref. [6] [C-003].

**Alternatives.** Other decoherence channels can limit qubits regardless of 1 Hz noise.

**Standard practice.** Qubit coherence measurements (P-13).

**Strongest reading.** By the 1 Hz charge-noise figure of merit BLG shows no disadvantage against established platforms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: pp. 6-7
- **Would settle it:** Measured coherence times of BLG qubits tied to measured noise on the same device.
- **Summary:** The data show noise amplitude is not an outlier; they do not by themselves validate coherent operation.

### D-09: no obstacles

**Claim (verbatim).** "We find that, from a charge-noise perspective, there are no obstacles for coherent control of spin, valley or spin–valley qubits in BLG." (p. 7)

**Internal evidence.** Page 6 argues that spin and valley qubits couple to charge noise only indirectly, so should outlast charge qubits, but calls the coupling undetermined and makes no quantitative prediction. Longer than a sub-nanosecond charge qubit does not show "no obstacles".

**Literature.** Spin and valley lifetime references were not opened.

**Alternatives.** Strong spin-orbit or valley-orbit mixing, for example with TMD proximity, would transmit charge noise.

**Standard practice.** Coupling estimate (P-12).

**Strongest reading.** No evidence of unusually large low-frequency noise that would by itself disfavour such qubits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6-7
- **Would settle it:** Spin or valley dephasing measured against gate-voltage susceptibility.
- **Summary:** The paper says it cannot predict spin or valley coherence because the mixing strength is unknown.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
