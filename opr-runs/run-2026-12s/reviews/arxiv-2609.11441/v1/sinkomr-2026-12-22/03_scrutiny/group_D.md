# Group D: Electrical transport

### D-01: resistivity rises on cooling

**Check.** Fig. 4a: 0.521 mΩ cm at 400 K to 0.643 at 2 K, dρ/dT < 0 throughout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The sign of dρ/dT is as stated.

### D-02: activation energies

**Claim (verbatim).** "The ﬁtting results shown by the red and blue solid lines give Ea =8.5 meV and 2.9 meV respectively." (p. 12)

**Internal evidence.** Inset slopes reproduce the numbers with Ea = 2kB × slope (about 48 K and 17 K). The windows drawn are about 327-400 K and 208-273 K, not quite the 330-400 and 200-250 K of the text. Over them kBT is 28-34 meV and 18-24 meV, well above Ea, and ln ρ changes by about 0.03 and 0.02. Two windows give values differing threefold.

**Literature.** None needed.

**Alternatives.** Disorder scattering, weak localization or bad-metal behaviour also give a small negative slope.

**Standard practice.** An activated fit needs Ea/2 comparable to or above kBT and a large change in ρ (P-25, P-12).

**Strongest reading.** These are local slopes of ln ρ against 1/T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** an optical or tunnelling measurement of a gap.
- **Summary:** Slopes reproduce, but they are not activation energies when far below kBT.

### D-03: semiconductor with gap below 10 meV

**Claim (verbatim).** "Electrical transport measurements show that Fe0.68 Pd0.80 Te is a semiconductor with very small band gap below 10 meV." (Abstract)

**Internal evidence.** ρ(2 K)/ρ(400 K) = 1.23 and ρ stays at 0.64 mΩ cm as T → 2 K. The Hall coefficient at 2 K, 1.2×10⁻⁹ m³/C, gives a single-band density n = 1/(RH e) ≈ 5×10²¹ cm⁻³, about 0.26 holes per formula unit (V(f.u.) = 3.936² × 6.441/2 = 49.9 Å³); at 300 K about 1.1×10²². An undoped gapped semiconductor freezes out carriers; this does not. The authors could reply that vacancies and interstitials dope a narrow-gap semiconductor into a degenerate state (p. 9 reports the vacancies); transport would then be metal-like at low T and could not fix a gap value, and no band calculation or spectroscopy is shown. The fits behind the gap are invalid as activation (D-02). The paper itself says it is "possibly also a bad metal", yet abstract and conclusion state a semiconductor.

**Literature.** Related FexPdyTe2 compounds are metallic [C-004] (different structure; context only).

**Alternatives.** Disordered metal with many vacancies and interstitials; Kondo-like or localization corrections.

**Standard practice.** Gap established by optics, tunnelling or photoemission, or by activated ρ over decades (P-25).

**Strongest reading.** A poorly conducting material with weakly negative dρ/dT and high carrier density to 2 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a,c, p. 12
- **Would settle it:** STS or optical conductivity at low temperature.
- **Summary:** Finite resistivity and high carrier density at 2 K give no evidence of a gap; the activation fits do not apply.

### D-04: possibly a bad metal

**Check.** Hedged; consistent with ρ of 0.5-0.6 mΩ cm, weak temperature dependence and the Hall density (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c
- **Summary:** The hedged statement fits the data.

### D-05: weak negative magnetoresistance

**Check.** Fig. 4b shows negative MR at 2, 100, 200 and 300 K, at most about −0.3% at 7 T. Fig. 4a's 0 T and 5 T curves give a larger value near 2 K (about −0.5% against −0.19% at 5 T in Fig. 4b); see D-06 and the methods topic. The sign below room temperature is consistent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Small negative MR is seen at all four temperatures.

### D-06: much stronger below 40 K

**Claim (verbatim).** "as it gets much stronger below 40 K." (p. 13)

**Internal evidence.** Fig. 4b has only 2 and 100 K at low temperature: MR at 7 T is about three times larger at 2 K (−0.31%) than at 100 K (−0.105%). Nothing locates a change at 40 K, and the Fig. 4a difference grows gradually. Figs. 4a and 4b also disagree in size (5 T, 2 K) and, above about 320 K, Fig. 4a shows positive MR of about 0.3%.

**Literature.** None needed.

**Alternatives.** Smooth temperature dependence; drift between separate sweeps.

**Standard practice.** MR at several temperatures around Tg (P-3).

**Strongest reading.** Negative MR is larger at 2 K than at 100 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** MR(T) at fixed field through 40 K.
- **Summary:** Larger at 2 K, but no onset at 40 K is shown.

### D-07: hole-like carriers

**Check.** ρxy has positive slope at 2-300 K. An anomalous Hall part from the paramagnetic magnetization is not separated, so "hole-like" describes the measured sign; the paper's wording claims no more. Antisymmetrization is not stated (P-10).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Positive Hall slope at all measured temperatures.

### D-08: RH(T) like a semiconductor

**Claim (verbatim).** "RH decreases quickly with increasing temperature, which agrees well with the behavior in semiconductors." (p. 13)

**Internal evidence.** RH falls only by a factor of about 2 from 2 to 300 K and stays finite, large-density, at 2 K; activated carriers would change by orders of magnitude for kBT below the gap, and saturate only above it.

**Literature.** None needed.

**Alternatives.** Multiband compensation, or a temperature-dependent anomalous Hall contribution that follows χ(T) (which also falls on heating).

**Standard practice.** Separate ordinary and anomalous Hall terms (P-9).

**Strongest reading.** RH halves between 2 and 300 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Hall data analysed against M(H,T).
- **Summary:** A twofold, finite-density change does not indicate semiconducting behaviour.

### D-09: Hall coefficients and their units

**Claim (verbatim).** "Through linear ﬁts of ρxy (H), the Hall coeﬃcients RH at diﬀerent temperatures were obtained and presented in the inset of Fig. 4(c)." (p. 13)

**Internal evidence.** 0.86 mΩ cm / 7 T = 1.23×10⁻⁶ m³/C, 1000 times the inset value; 0.86 µΩ cm / 7 T = 1.23×10⁻⁹ m³/C matches. The other three temperatures agree the same way. A ρxy in mΩ cm would also exceed ρxx, so the axis is almost certainly µΩ cm.

**Literature.** None needed.

**Alternatives.** Inset units wrong instead; less plausible given ρxx.

**Standard practice.** P-3.

**Strongest reading.** The inset is right if the axis is in µΩ cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** correct the axis unit.
- **Summary:** RH matches the curves only if the ρxy axis is µΩ cm, not mΩ cm.

### D-10: anomaly near 320 K as order-disorder

**Check.** Hedged. No diffraction or thermal measurement across 320 K, and a second kink near 265 K is not discussed. The cited analogy (different compounds) [C-004] does not test it here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** XRD satellites against temperature from 250 to 400 K, or calorimetry.
- **Summary:** Only a resistive kink; no structural evidence.

## Group D summary
- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
