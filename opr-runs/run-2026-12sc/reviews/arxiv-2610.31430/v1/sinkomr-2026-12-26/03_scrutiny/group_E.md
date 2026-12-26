# Phase 3: Group E, Projected sensitivity

### E-01: Optimized circuit solutions

**Check.** Only the 5 kHz solution's η, detuning and minima are given; L_Aout, L_s, L_i, k_SQ for the 39 circuits and the code are not (P-2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V.A
- **Would settle it:** A table or file of the 39 parameter sets.
- **Summary:** Solutions for 39 circuits are not reported.

### E-02: 5 kHz reference solution

**Check.** Reproduced independently: with η = 11.34, Δω = −2π×3.92 and fitted L_Aout ≈ 72 µH, k_SQ ≈ 0.60, L_s ≈ 0.97 µH, L_i ≈ 0.52 µH, minima fall at −33.33 and +34.18 Hz, ripple 1.092, Z_n 0.529 Ω (P-15). Several values sit at the Table I bounds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by an independent calculation with fitted parameters.

### E-03: 5 kHz noise budget and cooling gain

**Check.** Table III adds in quadrature to 4.36 and 3.45e-21; ratio 1.26. The recomputed 5 kHz circuit gives S_d, S_ba, S_add = 2.68, 3.42, 0.30e-21. This is model output under the assumptions judged in A-02 and D-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed.

### E-04: Projected sensitivity 1e-21

**Claim (verbatim).** "Under the assumed flux coupling and an idealized quantum-limited SQUID noise model, optimized circuits yield projected strain sensitivities of order 10−21 Hz−1/2 over 100 Hz bands in the 1–20 kHz range." (Abstract)

**Internal evidence.** Figs. 4-5 and Table III follow from the stated model; 5 kHz numbers were reproduced. The abstract states the assumptions (flux coupling, quantum-limited SQUID, and Q = 1e7 as a target). The blocking problem is the coupling, which the abstract names as assumed but the paper presents as physical (A-02). Fig. 4 shows about 1e-20 at 1 kHz, so 'order 10^-21' applies to the upper part of the band.

**Literature.** [C-001] [C-002]: see A-02. Demonstrated SQUID resolution on an AURIGA-type setup was 200 ħ [C-010]; with the same circuit S_ba + S_add scales with ε, giving about 4.9e-20 at 5 kHz (not re-optimized). Both SQUID terms scale with ε, so re-optimizing leaves a factor sqrt(200) ≈ 14 on the SQUID floor.

**Alternatives.** Prototype Q = 5e5 instead of 1e7 raises the detector thermal ASD from 2.7e-21 to 1.2e-20 at 5 kHz, 10 mK.

**Standard practice.** P-4: no uncertainty or sensitivity band on the coupling, Q or ε. P-22.

**Strongest reading.** The paper states the condition in the Abstract, Sec. V and Sec. VII. With unit coupling, Q = 1e7 and ε = ħ, the circuit model gives a few times 1e-21 above several kHz (about 1e-20 at 1 kHz). It is not a strain sensitivity of the described detector (A-02).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Figs. 4-5, Table III; C-001; C-002; C-010
- **Would settle it:** The transfer function of A-02, then the same optimization.
- **Summary:** Stands only as a conditional circuit projection; the assumed coupling is not established.

### E-05: Temperature set of the comparison

**Claim (verbatim).** "The same optimized circuit settings are then copied without further adjustment to the 1, 0.1, and 0.01 mK evaluations." (Sec. V.A, p. 9)

**Internal evidence.** Sec. V.A and the Fig. 5 caption include 0.01 mK; Eq. (62), Table II and Table III list 10, 1 and 0.1 mK.

**Literature.** Not a literature question.

**Alternatives.** None.

**Standard practice.** P-14.

**Strongest reading.** Fig. 4 uses three temperatures and Fig. 5 four.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (62), Sec. V.A, Fig. 5
- **Would settle it:** Make the lists agree.
- **Summary:** Temperature lists differ between sections.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
