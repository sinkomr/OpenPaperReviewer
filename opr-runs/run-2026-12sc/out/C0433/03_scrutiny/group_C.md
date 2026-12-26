# Group C: Drude-Lorentz analysis and transport parameters

### C-01: One-Drude Drude-Lorentz description

**Claim (verbatim).** "A one-Drude-Lorentz model was found to describe successfully the optical response of Na0.27K0.27Rb0.27Fe1.7Se2 in the normal state." (Sec. 4, p. 9; abstract)

**Internal evidence.** The fits follow σ1 closely at the four temperatures shown (Fig. 5) and across the broad range at 40 K (Fig. 3).

**Literature.** The same form is standard for this family (C-002).

**Alternatives.** A good fit with many oscillators does not make the decomposition unique: the Drude term and the broad band overlap.

**Standard practice.** Parameter uncertainties and correlations would be given (P-18).

**Strongest reading.** The spectra can be reproduced with one Drude term plus Lorentzians.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 5; C-002
- **Summary:** The fits reproduce the data; uniqueness is addressed under C-02.

### C-02: Temperature dependences of Drude parameters

**Claim (verbatim).** "The temperature dependences of the plasma frequency, optical conductivity, scattering rate, and dc resistivity of the Drude term in the normal state are presented." (Abstract; Sec. 4, p. 9; Fig. 6)

**Internal evidence.** For 100-300 K γ is fixed (≈ 100 cm−1), as the text and Fig. 6b show, so there γ(T) is an input, not a result, and σ1 and ρ vary only through ωpl². Only 40 and 50 K have a free γ. No uncertainties are given. The Drude term overlaps the broad band (at 40 K the Drude σ1 at zero frequency is about 70 Ω−1cm−1, the band peak about 63 Ω−1cm−1 near 85 cm−1, Fig. 5), so the two are likely correlated.

**Authors' best reply.** Sec. 3, p. 9 says that γ is fixed and why, and compares ρ(T) with transport [40]; the zero-frequency value is also tied to the lowest-frequency data, so ρ(T) may depend little on the fixed γ. But the abstract and Sec. 4 list the temperature dependence of the scattering rate without that restriction, the comparison could not be checked, and the sensitivity is not tested.

**Literature.** C-002 reports parameter errors from the covariance.

**Alternatives.** The same data might be fitted with constant ωpl and varying γ, or with a different band shape; neither is tested.

**Standard practice.** Show fits with γ free and with other fixed values (P-14, P-18).

**Strongest reading.** Model-dependent estimates of the zero-frequency conductivity and, under fixed γ, of ωpl(T).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 9; Fig. 5; Fig. 6; C-002
- **Would settle it:** Refit with γ free and fixed at 70-130 cm−1, and give covariance errors.
- **Summary:** Above 100 K the scattering rate is fixed rather than measured, and no uncertainties are given.

### C-03: Plasma frequency at 40 K

**Claim (verbatim).** "The plasma frequency ωpl = 586 cm−1 determined from the Drude-Lorentz fit to the optical conductivity at 40 K" (Sec. 3, p. 9; Fig. 6a)

**Internal evidence.** σ(0) = ωpl²/(60 γ) in cm−1 units gives 586²/(60 × 82) = 70 Ω−1cm−1, matching Fig. 6c. No uncertainty is given.

**Literature.** C-002 quotes its Drude scattering rate with an uncertainty.

**Alternatives.** The split between Drude and broad band can move ωpl.

**Standard practice.** An uncertainty from fit and extrapolation (P-15).

**Strongest reading.** ωpl of order 600 cm−1 for this decomposition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. 6
- **Would settle it:** Uncertainty from refits with varied band model and extrapolation.
- **Summary:** Internally consistent, but given without uncertainty and dependent on the decomposition.

### C-04: Comparison of plasma frequencies

**Check.** BaFe1.85Co0.15As2 has a Drude plasma frequency of 7840 cm−1 (C-012) and FeTe0.55Se0.45 7200 cm−1 (C-013); the ratios to 586 are 13.4 and 12.3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-012; C-013
- **Summary:** The ratios are 12-13 against the cited values.

### C-05: Growth of the Drude response on cooling

**Check.** Fig. 6c gives about 30 Ω−1cm−1 at 300 K, 24 at 200 K and 70 at 40 K: the response first falls and then rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Would settle it:** State that the rise is below 200 K.
- **Summary:** The rise holds below 200 K only; Fig. 6c has a minimum at 200 K.

### C-06: Agreement with measured resistance

**Check.** The measured resistance curve is not reproduced here and [40] could not be read, so the one independent check of Fig. 6 cannot be assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 9; C-019
- **Would settle it:** Overlay the measured resistivity on Fig. 6d.
- **Summary:** The comparison curve is only in an unavailable paper.

### C-07: Resistivity units in Fig. 6d

**Check.** ρ = 1/σ1 = 1/(70 Ω−1cm−1) = 1.4e-2 Ω cm at 40 K. The axis reads 0.0143 in units of 10−4 Ω cm, that is 1.4e-6 Ω cm, too small by 10^4. All seven points scale the same way. For comparison, a related crystal has about 18 mΩ cm just above Tc (C-002).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c, Fig. 6d; C-002
- **Would settle it:** Relabel the axis as Ω cm.
- **Summary:** The labelled unit disagrees with 1/σ1 from the same figure by a factor of 10^4.

### C-08: Shape of the resistivity curve

**Check.** Fig. 6d shows this shape (0.014 to 0.042 to 0.033 in the plotted numbers). Above 100 K it is produced entirely by ωpl(T) at fixed γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 6
- **Would settle it:** Compare with the measured R(T).
- **Summary:** The shape is that of the fixed-γ fit and lacks an independent check shown here.

### C-09: Phase separation as origin of the hump

**Check.** Stated as a possibility. Phase separation and a broad resistive hump are both reported for this family (C-002, C-003).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** A hedged and standard explanation.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other claims depend on: C-01, C-02, C-03, C-08
- Registry changes made in this phase: none
