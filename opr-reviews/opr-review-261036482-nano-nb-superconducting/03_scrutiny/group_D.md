# Group D: Derived superconducting parameters

Re-read: Eqs. 4–18 (pp. 7–19), Table 2, Eqs. 31–37 (pp. 28–29). All numbers below were recomputed in this run (Python, constants Φ0 = 2.0678 × 10⁻⁷ G cm², ħ = 1.0546 × 10⁻²⁷ erg s, kB = 1.3807 × 10⁻¹⁶ erg/K).

### D-01: defects and grain boundaries have no impact on superconductivity

**Claim (verbatim).** "imperfections (or singularities) such as defects, grain boundaries, dislocations and defects on atomic scale have no impact whatsoever on the consistency of superconductivity in the samples Cuxwt%Nb studied in this work" (p. 8)

**Internal evidence.** The basis is Eq. 5, U ≈ n(Δ/E_F)ξ³Δ ≈ 1 eV per coherence volume (recomputed with the stated inputs: 2 eV; same order). An energy per coherence volume much larger than kBT says that thermal fluctuations do not destroy the condensate locally; it says nothing about grain boundaries as weak links or pinning sites. The paper's own argument elsewhere is that grain boundaries and Cu barriers control the intergranular response: Jc "is determined by the critical inter-granular current … limited by its weakest link" (p. 11), and TcJ is "an extrinsic property … strongly dependent on the conditions of preparation" (p. 8). The claim is inconsistent with the paper's main thesis.

**Alternatives.** none needed.

**Standard practice.** P-13.

**Strongest reading.** The condensation energy per coherence volume of Nb greatly exceeds kBT at the measuring temperatures.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 5 and p. 8 vs p. 11 and p. 8 (TcJ extrinsic)
- **Would settle it:** remove or restrict the statement to thermal fluctuations of the condensate.

### D-02: ξ ≈ 122 nm from ξ·Tc ≈ 1 µm K

**Claim (verbatim).** "ξ Cuxwt %Nb × 8.2 K ≈ 1 μm → ξ Cuxwt %Nb ≈ 0.122 μm=122 nm" (Eq. 8, p. 17)

**Internal evidence.** With v_F = 10⁸ cm/s and Δ = 1.76 kBTc, ξ0 = ħv_F/(πΔ) gives ξ0·Tc ≈ 1.38 µm K, hence ξ0 ≈ 168 nm at 8.2 K; the paper rounds to 1 µm K (122 nm). Eq. 6 is written with h, not ħ, which would give 2π times more. The estimate uses only Tc from the sample and an assumed free-electron v_F; it is a clean-limit BCS value, valid only if l ≫ ξ (as the paper says), which is not shown for Nb grains with dissolved Cu. The paper's own Hc2-based value at 2 K is 18.75 nm (D-04), seven times smaller, and the paper does not reconcile the two.

**Literature.** v_F cited to [36] (book, not opened).

**Alternatives.** In the dirty limit the GL coherence length is set by the mean free path, so the sample's ξ can be far below the clean BCS value.

**Standard practice.** P-4.

**Strongest reading.** A clean-limit BCS estimate with assumed v_F gives ξ0 of order 0.1–0.2 µm; this is not a measured property of the samples.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 6–8, Eq. 14
- **Would settle it:** a coherence length from the measured resistive Hc2(T) slope with the normal-state resistivity (dirty-limit analysis).

### D-03: ξ(TcJ) ≈ 1430 Å, 21 Å above the bulk value

**Claim (verbatim).** "thus, we found the value ξ Cuxwt %Nb ( T CJ ) ≈ 1430 Å , for the granular coupling temperature, which It is 21 Å greater than the coherence length from bulk pure Nb" (p. 17)

**Internal evidence.** 1 µm K / 7.01 K = 0.143 µm is arithmetically right, but 1430 Å − 1220 Å = 210 Å, not 21 Å; and 1220 Å is the value for this sample's Tc = 8.2 K, not for "bulk pure Nb". More fundamentally, ξ0 ∝ 1/Tc relates the pairing gap of a superconductor to its coherence length; TcJ is the temperature at which grains phase-lock, not a pairing temperature, so inserting it in Eq. 7 has no physical meaning. TcJ = 7.01 K is from Cu10wt%Nb (Fig. 1) and the result is attributed to both samples.

**Standard practice.** P-16.

**Strongest reading.** 1 µm K divided by 7.01 K is 0.143 µm.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 7–10, Fig. 1
- **Would settle it:** none needed beyond removing the calculation; if a coupling length is wanted, derive it from a model of the junctions.

### D-04: ξ(2 K) = 187.5 Å and ξJ(2 K) = 1248 Å

**Claim (verbatim).** "Thus, in the region H C 2 ( T =2 K ) we have ξ 2(T)=187.5Å … Thus, in the region H C 2 ( T =2 K ) we have ξ J ( T =2 K ) =1248 Å ." (Eqs. 13–14, p. 18)

**Internal evidence.** Eq. 12 is ξ² = Φ0/(2πHc2) · (1 − T/Tc) (Eq. 11 calls the left side Hc1J but uses the Hc2 form). With Hc2 = 15 kOe, T = 2 K, Tc = 8.2 K: ξ = 129 Å with the (1 − T/Tc) factor as written, 148 Å without it, 170 Å if it divides. None gives 187.5 Å. With Hc2J = 199.25 Oe: 1118, 1285 or 1478 Å; none gives 1248 Å. Applying a GL upper-critical-field formula to Hc2J, a feature of the intergranular response, is also not justified in the paper. Both inputs carry the identification problems of B-05.

**Standard practice.** P-16, P-4.

**Strongest reading.** If Hc2(2 K) ≈ 15 kOe, the GL coherence length at 2 K is about 130–150 Å.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 11–14 (p. 18), inputs on p. 18
- **Would settle it:** the calculation as performed, with every factor.

### D-05: λ, κ ≈ 2.858 and "very small differences" from pure Nb

**Claim (verbatim).** "κ ( T =2 K ) = 535.94 Å / 187.5 Å ≈ 2.858 … comparing with the results for the pure Nb [38] and [36], we will realize that there are very small differences in the values of λ ( T ) ξ ( T ) and κ ( T )" (p. 19)

**Internal evidence.** λ0 is not measured: it is the mean of a free-electron estimate (Eq. 15; recomputed in cgs with n = 10²² cm⁻³: 532 Å; the paper gives 600 Å using SI charge in a Gaussian formula) and the Table 2 value for Nb, 470 Å. λ(2 K) = 535.94 Å follows correctly from Eq. 16 (the text prints "53,594 nm" and "53.594 nm"). κ therefore combines a literature-averaged λ with a ξ that cannot be reproduced (D-04). No value of ξ or κ for pure Nb is quoted, so "very small differences" is not a comparison the paper makes. As a consistency flag (unverified judgement, from Ginzburg–Landau theory, Hc2/Hc1 ≈ 2κ²/ln κ), κ = 2.86 implies Hc2/Hc1 ≈ 16, while the paper's own Hc2/Hc1 = 15 kOe/400 Oe ≈ 37.

**Standard practice.** P-4, P-15.

**Strongest reading.** Using a literature-averaged λ and the paper's ξ, κ is of order 3.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 15–18, Table 2 (p. 19)
- **Would settle it:** λ measured (for example from low-field ac susceptibility or µSR) and κ from the measured Hc1 and Hc2 with demagnetization corrected.

### D-06: E_J ranges from E_J ≈ kB TcJ

**Claim (verbatim).** "1.0093 × 10− 22 J ≤ E JMXT ≤ 1.0549 × 10− 22 J (36) … 0.87812 × 10− 22 J ≤ E Jχ ≤ 0.94854 × 10− 22 J (37)" (pp. 28–29)

**Internal evidence.** The products kB × T are arithmetically right. But E_J^MXT uses "7.31 K ≤ TcJ^MXT ≤ 7.64 K: For dc magnetic fields 15 Oe ≤ H ≤ 150 Oe" (p. 28). The M(T) values of TcJ at 15–150 Oe (Figs. 1–2) are 6.5–7.01 K, and they are for Cu10wt%Nb; 7.31–7.64 K are the χ onsets Tc(H) of Cu20wt%Nb at 1–5 Oe (Figs. 3–6), the intragranular transition by the paper's own labelling. The text also says the E_J values are "for the sample Cu20wt%Nb through of the M × T measures figures 1 and 2", but Figs. 1–2 are Cu10wt%Nb. Setting E_J = kB TcJ is itself a definition (the criterion for phase locking), so the values add nothing beyond TcJ, and five significant figures are not warranted.

**Standard practice.** P-15.

**Strongest reading.** E_J^χ ≈ kB × (6.36–6.87 K) ≈ 0.9 × 10⁻²² J for Cu20wt%Nb at 1–5 Oe, by definition; for M(T) of Cu10wt%Nb, kB × (6.5–7.01 K).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 28–29 vs Figs. 1–6
- **Would settle it:** use the TcJ values of the figures cited, with sample identity, or derive E_J from measured junction critical currents via Eq. 30.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none of the headline claims
- Registry changes made in this phase: none
