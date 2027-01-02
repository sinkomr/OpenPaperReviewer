# Group E: Mechanism and comparison

### E-01: AHE mainly intrinsic

**Claim (verbatim).** "Here we report that the anomalous transport (AHE and ANE) in the compound is mainly dominated by the intrinsic Berry curvature effect." (Abstract (AHE part); Conclusion)

**Internal evidence.** In favour: ρAxy ∝ ρxx^1.75 (reproduced), a near-constant AHC from 2 to 140 K while ρxx rises by about 80%, and a two-term fit in which the ρxx² part is the larger. Against the stronger wording: the quoted parameters are not those of the drawn fit (B-08), the intrinsic share at 2 K is 66% for the drawn fit and 77% for the quoted σint (B-09), and the model overshoots the data five-fold at 270 K (B-10).

**Literature.** A ρxx² term includes side jump as well as Berry curvature [C-006, C-007]. The sample is a bad metal (σxx ≈ 600–1240 Ω⁻¹cm⁻¹), where the intrinsic term is expected to be damped and σAH ∝ σxx^1.6 often appears [C-008]; that law would give a threefold fall from 2 to 180 K, which is not seen.

**Alternatives.** Side jump: not excluded. Skew scattering as the main term: disfavoured by γ. Magnetization changes: small below 180 K but not modelled. Polycrystalline grain boundaries raising ρxx (an assumption; the sample form is stated only in [19] [C-001]) would distort the scaling.

**Standard practice.** Disorder-series scaling and a calculated σint (P-8, P-9).

**Strongest reading.** Below about 180 K the small AHC is mostly described by a scattering-independent term (intrinsic and/or side jump), with a sizeable skew contribution.

**Would settle it.** Samples of varied residual resistivity and a first-principles AHC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2(a); C-006; C-007; C-008
- **Summary:** The data support a largely scattering-independent AHE below 180 K, not specifically an intrinsic one.

### E-02: ANE mainly intrinsic

**Claim (verbatim).** "indicating that the ANE is predominantly driven by intrinsic Berry-curvature effects." (Sec. II.B, p.4; Abstract (ANE part); Conclusion)

**Internal evidence.** The argument is that fitted γ (1.6, 1.71) resembles the AHE exponent. The Sxy fit does not constrain γ (D-03); the αxy fit allows about 0.9–2.2 (D-04), spanning the values the paper assigns to skew scattering (1) and to intrinsic or side jump (2), and it uses a Fig. 3(c) that conflicts with Fig. 3(d) (E-04). The second argument, the size of α/σ, does not discriminate mechanisms (E-06). αxy in Fig. 3(c) changes sign twice and SAxy is non-monotonic, and only an intermediate window is fitted. A scattering-independent AHE (E-01) does not carry over through the Mott relation, which involves energy derivatives that were not measured.

**Literature.** Even a well-determined γ ≈ 2 would not separate intrinsic from side jump [C-006]; the cited methodology says the same [C-002].

**Alternatives.** Skew scattering; side jump; drag; competing carrier types [C-001]; an artefact in a nanovolt-level signal (C-06).

**Standard practice.** P-5, P-7.

**Strongest reading.** The ANE data are compatible with a Mott-relation form and do not identify the mechanism.

**Would settle it.** Nernst and Hall data on a disorder series, or a calculated αxy(T) compared with Fig. 3(c), including its sign changes.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c); C-006
- **Summary:** Nothing measured isolates an intrinsic Nernst contribution.

### E-03: α/σ a sizable fraction of kB/e

**Claim (verbatim).** "The ratio of anomalous Nernst conductivity to anomalous Hall conductivity (|αAxy/σAxy|) is a sizable fraction of kB/e" (Abstract; Conclusion)

**Internal evidence.** |αxy/σxy| from Fig. 3(c) divided by Fig. 1(e) is 1.4–10.5 µV/K (0.02–0.12 kB/e; 7.0 at 270 K). Fig. 3(d) plots 11–24 µV/K (0.13–0.28 kB/e). Fig. 3(d) is reproduced, within 0.6 µV/K from 2 to 160 K, by adding the two terms of Eq. (5), |Sxx| + σxx SAxy/σAxy, and Fig. 3(c) by subtracting them (E-04).

**Literature.** [33] calls room-temperature values of 0.2–0.9 kB/e a sizeable fraction [C-004]. The 270 K value is 0.27 kB/e in Fig. 3(d) and 0.08 kB/e from Figs. 3(c) and 1(e). [29] writes the Eq. (5) combination as (Sxy ρxx − Sxx ρxy)/ρ² [C-002], which with the paper’s signs would favour Fig. 3(d).

**Alternatives.** Either panel may carry the sign error; the paper states no sign convention for ρxy, Sxy and Sxx.

**Standard practice.** P-12.

**Strongest reading.** The ratio reaches at least about 0.1 kB/e; whether its maximum is 0.12 or 0.28 kB/e depends on which panel is right.

**Would settle it.** Stated sign conventions and the tables of α and σ behind Figs. 3(c) and 3(d).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (5), Figs. 3(c,d), 1(e); C-002; C-004
- **Summary:** The paper’s panels give a maximum of either 0.12 or 0.28 kB/e, depending on an unstated sign convention.

### E-04: Maximum ratio 20 µV/K

**Claim (verbatim).** "The maximum value of |αAxy/σAxy| for Mn3SnC is found to be ∼ 20 µV/K (0.23 kB/e) which is comparable to the other materials." (Sec. II.B, p.5, Fig. 3(d))

**Internal evidence.** Fig. 3(c) divided by Fig. 1(e) gives at most 10.5 µV/K (80 K); at 160 K, 7.2 against 23.7 plotted in Fig. 3(d). The cause can be traced. With |Sxx| = SAxy/θAN (Figs. 3b,f; it agrees with [19]) and σxx = 1/ρxx (Fig. 1f), σxx SAxy − σAxy|Sxx| reproduces Fig. 3(c), while |Sxx| + σxx SAxy/σAxy gives 10.7, 13.8, 13.9, 13.8, 17.0, 20.3, 21.8, 23.0, 23.9 µV/K from 2 to 160 K, against 11.2, 13.8, 13.7, 13.4, 16.4, 19.9, 21.5, 22.9, 23.7 in Fig. 3(d). The two panels use opposite relative signs in Eq. (5). The text’s "∼20" is also below the panel’s own 23.7.

**Literature.** Not applicable.

**Alternatives.** Fig. 3(d) is right and Fig. 3(c) carries the sign error: the form (Sxy ρxx − Sxx ρxy)/ρ² in the cited [29] [C-002] points that way, and with Eq. (2) and Eq. (5) as printed and negative Sxx [C-001] the opposite follows. The paper states no sign convention, so this review cannot decide.

**Standard practice.** P-12.

**Strongest reading.** The maximum is about 24 µV/K or about 10 µV/K; the paper does not establish which.

**Would settle it.** Stated sign conventions and one recalculation of Figs. 3(c–e).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (5), Figs. 1(e,f), 3(b–d,f); C-001; C-002
- **Summary:** Figs. 3(c) and 3(d) use opposite signs in Eq. (5), giving maxima of 10.5 and 24 µV/K.

### E-05: Ratio increases with T like Co3Sn2S2

**Check.** Fig. 3(d) rises from 11 to 24 µV/K between 2 and 160 K and then stays near 22–23. The quotient of Figs. 3(c) and 1(e), which differs from it by a sign in Eq. (5) (E-04), does not rise monotonically (8.8, 1.4, 10.5, 2.5, 7.0 µV/K at 2, 20, 80, 250, 270 K). Neither resembles the Co3Sn2S2 curve in the same panel, which dips near 70 K and then rises steeply. No headline conclusion rests on the trend (Sec. II.B, p.5, uses it only as a comparison).

**Would settle it.** Corrected panels (E-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3(c,d), 1(e)
- **Summary:** The rise depends on which of two conflicting panels is right, and the likeness to Co3Sn2S2 is not visible.

### E-06: Ratio points to Berry contribution

**Claim (verbatim).** "which points towards the stronger contribution of the Berry curvature to the ANE." (Abstract)

**Internal evidence.** The inference is from the magnitude of |α/σ|. The paper’s panels give a maximum of 0.12 or 0.28 kB/e (E-03, E-04); at 270 K, 0.08 or 0.27 kB/e, below or inside the 0.2–0.9 kB/e band the paper quotes. Even the larger value is compared with no skew-scattering expectation.

**Literature.** [33] argues the direction: when the response is intrinsic, α/σ approaches a sizeable fraction of kB/e at room temperature [C-004]. It does not state the converse. The ratio is a property of the energy dependence of σxy, and a Mott-type relation holds for extrinsic mechanisms too [C-002].

**Alternatives.** Skew scattering or side jump with any smooth energy dependence can give ratios of this size (for scale, Mott gives α/σ = (π²/3)(kB²T/e)/Δ, which is 0.1 kB/e at 270 K for an energy scale Δ ≈ 0.76 eV).

**Standard practice.** P-5.

**Strongest reading.** If Fig. 3(d) is right, the 270 K ratio lies in the range reported for topological magnets; that is compatible with a Berry-curvature origin and does not establish one.

**Would settle it.** Calculated intrinsic αxy and σxy for this compound, after the sign question is resolved.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(c,d), 1(e); C-004; C-002
- **Summary:** The size of α/σ, itself ambiguous in the paper, does not indicate an enhanced Berry-curvature contribution.

### E-07: Range for all topological materials

**Claim (verbatim).** "The value of |αAxy/σAxy| lies between 0.2 kB/e and 0.9 kB/e for all known topological materials [33, 37]." (Sec. II.B, p.4)

**Internal evidence.** Asserted with citations [33, 37].

**Literature.** [33] states that the room-temperature ratio in known topological magnets lies between 0.2 and 0.9 kB/e [C-004]. The preprint of [37] reports αij/σij reaching 170 µV/K ≈ 2 kB/e at 47 K in UCo0.8Ru0.2Al [C-005], which the paper lists among examples that approach "fraction of kB/e".

**Alternatives.** The published [37] may differ from the preprint.

**Standard practice.** Keep the source’s qualifier.

**Strongest reading.** Room-temperature values in the magnets surveyed in [33] lie between 0.2 and 0.9 kB/e.

**Would settle it.** Restoring "at room temperature".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005
- **Summary:** The range is a room-temperature statement, and one cited source reports about 2 kB/e.

### E-08: Room-temperature comparison confirms Berry origin

**Claim (verbatim).** "These observations suggest that the mechanism underlying the ANE in Mn3SnC is consistent with other magnetic topological materials, confirming its Berry curvature driven nature." (Sec. II.B, p.5, Fig. 3(e))

**Internal evidence.** Fig. 3(e) places Mn3SnC at σ = 0.125 Ω⁻¹cm⁻¹, α = 2.8×10⁻⁴ A/mK (ratio 22 µV/K = 0.26 kB/e), consistent with Fig. 3(d). Figs. 3(c) and 1(e) give, at the same 270 K, α = 1.0×10⁻⁴ and σ = 0.146, ratio 7.0 µV/K = 0.08 kB/e, below kB/5e = 17 µV/K. The difference is the sign question of E-04.

**Literature.** The band is from [33] [C-004]. Lying in it would not by itself confirm an intrinsic origin.

**Alternatives.** Fig. 3(e) may be right and Fig. 3(c) wrong.

**Standard practice.** P-12.

**Strongest reading.** If Fig. 3(e) is right, Mn3SnC lies in the band of the compared magnets, which does not by itself confirm an intrinsic origin.

**Would settle it.** The resolution of E-04, and a test that separates intrinsic from extrinsic terms.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(c,e), 1(e)
- **Summary:** The band placement depends on a disputed sign, and lying in the band would not confirm a Berry-curvature origin.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
