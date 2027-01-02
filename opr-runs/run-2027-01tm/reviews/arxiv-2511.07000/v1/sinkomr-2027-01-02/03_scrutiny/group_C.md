# Phase 3: Group C, Specific heat and magnetization

### C-01: One expression over the whole range

**Claim (verbatim).** "the single … expression … fits over the entire 𝑇 regime" (SI IV(b), p. 25; Figs. 1(c), 4(b))

**Internal evidence.** With the tabulated A = 8.61×10⁻⁴ J K⁻⁴ mol⁻¹, γ, β3, B and TMFL = 10 K the expression gives C ≈ 27 J/K/mol at 30 K, 340 at 60 K, 2.0×10³ at 100 K and 2.1×10⁴ at 200 K. SI Fig. 4(b) shows data and fit near 30, 45 and 80 J/K/mol at 60, 100 and 200 K, and the Dulong–Petit limit for 7 atoms is 175 J/K/mol.

**Literature.** The cited source fits this form only between 2 and 10 K [C-008].

**Alternatives.** The plotted red line is a different function or parameter set than the one tabulated.

**Standard practice.** P-18: a log term in T³ cannot be extended to 200 K.

**Strongest reading.** SI Table I labels β3 = 2.18×10⁻⁵ a high-T saturation value and quotes a separate low-T combination β3 − A ln TMFL, so the authors may intend the log term to stop at high T. The single expression written on p. 25 has no such cut-off, and β3T³ alone would give about 174 J/K/mol at 200 K against about 80 plotted. The parameters could describe C(T) below about 30 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI IV(b) table and Fig. 4(b); C-008
- **Would settle it:** Publish the function and parameters actually plotted.
- **Summary:** The tabulated parameters give thousands of J/K/mol at 100–200 K, not the plotted fit.

### C-02: Magnetic-fluctuation term

**Claim (verbatim).** "Below 𝑇𝑔 the 𝐶(𝑇) data fits to … indicating diminishing magnetic fluctuations down to 𝑇𝑀𝐹𝐿" (Results, pp. 4-5; Fig. 1(d))

**Internal evidence.** Fig. 1(d) is labelled |C_data − C_fit| in 10⁻³ J/K/mol, but its size (about 0.7×10⁻³ at 20 K for γT alone, where C is several J/K/mol) matches a residual in C/T³. A term that goes to zero and changes sign at the fitted TMFL vanishes there by construction; it does not show that fluctuations diminish.

**Literature.** The log term is described in the cited work as exchange-enhanced paramagnetism or any Fermi-liquid correction, fitted at 2–10 K [C-008]. SmB6 specific heat above 15 K has been modelled with a Sm Einstein mode (ΘE ≈ 106 K) [C-009]; muon spin relaxation finds fluctuations appearing below about 15 K [C-003].

**Alternatives.** Lattice: an Einstein mode with ΘE = 106 K gives about 5 J/K/mol at 23 K, a large share of the measured value and of the C/T³ peak. It is not in the paper's model.

**Standard practice.** P-4: no LaB6 or other non-magnetic reference is subtracted.

**Strongest reading.** C/T³ has a bump near 23 K that a logarithmic term can be fitted to.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(c,d); C-003; C-008; C-009
- **Would settle it:** Subtract a LaB6 lattice reference including the Sm Einstein mode and refit.
- **Summary:** The bump can be lattice; the log term does not show fluctuations diminishing.

### C-03: Schottky term

**Claim (verbatim).** "Below 𝑇𝑀𝐹𝐿 , 𝐶(𝑇) fits to 𝐶𝑆𝑐ℎ𝑜𝑡𝑡𝑘𝑦 = 𝐵 𝑇 −2 (blue circles), confirming Schottky contribution from in-gap states" (Results, p. 5)

**Internal evidence.** SI tables give B = 22–25 J·K/mol, so B/T² = 5.5 J/K/mol at 2 K, while the measured C at 2 K is about 0.08 J/K/mol (C/T³ ≈ 10⁻² J K⁻⁴ mol⁻¹, SI Fig. 4(a)), about 70 times less. If B is really in mJ·K/mol, the term is 5.5 mJ at 2 K and under 1 mJ at 5 K against γT = 196 mJ, well under 1% of C.

**Literature.** The cited form in [43] reports B in mJ·K/mol and calls it a minor contribution below about 2.8 K [C-008].

**Alternatives.** C below 10 K is accounted for by the linear term.

**Standard practice.** P-18: show the term's share of C against temperature.

**Strongest reading.** Fig. 1(d) treats BT⁻² as a stand-alone description of one temperature window rather than as a term added at 2 K. The single expression of SI IV(b) does add it, and a term falling as T⁻² cannot by itself describe a C that rises between 7 and 10 K. A weak T⁻² tail may exist below 3 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI IV tables and Fig. 4(a); C-008
- **Would settle it:** Give B's correct units and C/T against T² down to the lowest temperature.
- **Summary:** In the stated units B exceeds the measured C 70-fold; in mJ it is negligible.

### C-04: Linear term

**Check.** At 2 K, γT = 78 mJ/K/mol matches the measured C ≈ 80 mJ/K/mol read from C/T³. A linear term of this order in flux-grown SmB6 agrees with other work (about 25 to 50 mJ K⁻² mol⁻¹ [C-008]; 36 [C-009]). The ±1.0 omits fit-choice spread (37.5–45.1 across fields).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI IV; C-008; C-009
- **Summary:** A linear term near 40 mJ K⁻² mol⁻¹ describes the low-temperature C.

### C-05: Field suppression

**Check.** Table I gives B = 22.18 ± 4.20, 21.15 ± 3.59, 20.52 ± 2.79, 20.27 ± 3.33 and 22.12 ± 4.37 at 0, 1, 4, 7 and 9 T: no change within the errors. The main claims do not use this sentence.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Table I
- **Would settle it:** Show the fitted term's amplitude against field.
- **Summary:** The fitted Schottky coefficient does not change with field.

### C-06: Susceptibility hump

**Check.** SI Fig. 5 shows a maximum near 62 K with ZFC = FC, so the bump is there and history independent. A broad maximum alone does not identify fluctuations; SI V itself reads it as the onset of Kondo hybridization. The muon study cited as [45] reports fluctuating fields below about 15 K [C-003], not a signature in this hump.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 5; C-003
- **Would settle it:** Probe spin dynamics between 10 and 60 K.
- **Summary:** The hump and its reversibility are shown; its link to fluctuations is not.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04, C-06
- Registry changes made in this phase: none
