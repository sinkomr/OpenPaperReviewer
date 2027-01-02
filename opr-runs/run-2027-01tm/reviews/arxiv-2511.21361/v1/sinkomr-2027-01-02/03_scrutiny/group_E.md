# Group E: Transverse thermoelectric conductivity

### E-01: Formula for the transverse thermoelectric conductivity

**Claim (verbatim).** "The transverse thermoelectric conductivity (αzx) (Figure 3d) can be calculated using our measured 𝜎𝑧𝑧 , 𝜎𝑧𝑥 , 𝑆𝑧𝑧 , and 𝑆𝑧𝑥 according to Equation: 𝛼𝑧𝑥 = 𝜎𝑧𝑧 𝑆𝑧𝑥 + 𝜎𝑧𝑥 𝑆𝑧𝑧" (Sec. 2, p. 7)

**Internal evidence.** Heat runs along c (z), field along b, Nernst voltage along a (x) (Fig. 1b, Sec. 4). Open circuit gives α = σS as matrices, so the element measured is α_xz = σ_xx·S_xz + σ_xz·S_zz. The first term needs the a-axis σ_xx. The paper's formula has σzz, which it defines with current along c (p. 4, Fig. 1g).

Which σ entered the numbers is unclear. Fig. 1g (ρzz ≈ 6.1 µΩ cm at 20 K, 14 T), Fig. 3a (Szx = −1.43 µV/K) and Fig. 3f (second term +2.7) give αzx ≈ −21 A/K·m, but Fig. 3d shows −14.7. Fig. 3d needs ρ ≈ 7, 8, 10 and 12 µΩ cm at 10, 20, 34 and 40 K. This is close to the in-plane resistivity of the authors' earlier study [C-001] (about 6, 6, 9 and 10 µΩ cm at zero field, 9, 9, 11 and 12 at 14 T with H ∥ c). The methods also say crystals of both orientations were taken from one batch.

**Literature.** The same component relation appears in [C-003]. FeGe's a-axis resistivity exceeds the c-axis one [C-001], [C-002].

**Alternatives.** σzz may be a labelling slip for the in-plane conductivity. Fig. 3f's first term at 20 K fits either choice within reading error.

**Standard practice.** P-4, P-5.

**Strongest reading.** The correct expression uses the in-plane conductivity. The plotted αzx may have been computed that way, but the paper does not show it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 7; Fig. 1b, 1g, 3a, 3d; C-003; C-001; C-002
- **Would settle it:** State which resistivity entered, and show the a-axis ρ(T,B) used.
- **Summary:** As written, the formula puts the c-axis conductivity where the in-plane one belongs; the plotted values suggest other data were used, which the paper does not show.

### E-02: αᴬ of 15 A/K·m

**Claim (verbatim).** "we report the observation of a significant transverse thermoelectric conductivity 𝜶𝑨 𝒛𝒙 of 15 A K-1m-1 at low temperatures" (Abstract)

**Internal evidence.** Fig. 3e gives 14 ± 1 A/K·m at 20 K and Fig. 3d saturates near 14.7. Fig. 3f's terms sum to 12.8. The conductivity behind these is not the one the text names, or is not shown (E-01).

**Check with other data.** With in-plane ρ from [C-001] at 20 K, −1.02 µV/K divided by ρ plus the second term gives about 13 A/K·m (ρ ≈ 6.4 µΩ cm, zero field) or 9 (ρ ≈ 9 µΩ cm, 14 T with H ∥ c). The magnetoresistance for H ∥ ab with current in the plane was not measured.

**Alternatives.** Part of the signal may be ordinary (D-05). Geometry factors enter S and σ from separate crystals, with no uncertainty given.

**Standard practice.** P-4, P-6.

**Strongest reading.** FeGe shows a low-temperature transverse thermoelectric conductivity of about 9–15 A/K·m, which is large for an antiferromagnet.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 3; Fig. 1g; C-001
- **Would settle it:** Show the a-axis ρ(T,B) used and recompute, with geometry uncertainties.
- **Summary:** The figures give 13–15 A/K·m, but the in-plane conductivity this needs is not shown; other data on FeGe allow about 9–15.

### E-03: Record among antiferromagnets

**Claim (verbatim).** "This value is the highest record among known AFM materials" (Abstract; Introduction; Conclusion)

**Internal evidence.** Fig. 4c places FeGe first at about 15, with YbMnBi₂ next among antiferromagnets at about 10. The introduction (p. 3) also says "one of the largest transverse TE conductivities".

**Literature.** YbMnBi₂: maximum |α| of 10 A/m·K [C-004]. The search for other antiferromagnets was not exhaustive.

**Alternatives.** The margin depends on a conductivity the paper does not show (E-01). The lower end of the range in E-02 falls below 10.

**Standard practice.** P-12: a record needs benchmarks computed the same way and uncertainties smaller than the margin.

**Strongest reading.** FeGe's value is among the larger ones reported for antiferromagnets, and would be the largest in Fig. 4c if the plotted 14–15 is confirmed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-02
- **Basis:** paper: Fig. 4c; Introduction, p. 3; C-001; C-004
- **Would settle it:** α from shown in-plane data on the same batch, with uncertainties, exceeding 10 A/K·m.
- **Summary:** A large value for an antiferromagnet is shown, but first place depends on an unshown conductivity and a margin that may close.

### E-04: Comparable to UCo0.8Ru0.2Al

**Claim (verbatim).** "is also comparable to the value reported for the ferromagnetic metal UCo0.8Ru0.2Al[23]" (Conclusion, p. 10)

**Internal evidence.** Fig. 4c shows the two bars nearly equal.

**Literature.** UCo₀.₈Ru₀.₂Al has 15 A/m·K as quoted in [C-004]. [C-005] is the original study.

**Alternatives.** The FeGe value may be lower (E-02).

**Strongest reading.** The two are comparable within a factor of about 1.7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4c; C-004; C-005
- **Would settle it:** As E-02.
- **Summary:** Comparable in order of magnitude; FeGe's value is about 0.6–1.0 of the 15 A/K·m quoted for the uranium compound.

### E-05: Orders of magnitude above other magnets

**Claim (verbatim).** "one or two orders of magnitude higher than those of the antiferromagnets Mn3X (X = Sn and Ge)[20] and YMn6Sn6[14]" (Sec. 2, p. 7)

**Internal evidence.** Fig. 4c: Mn₃Sn ≈ 0.3, Mn₃Ge ≈ 0.8, YMn₆Sn₆ ≈ 1.7 A/K·m. With 9–15 for FeGe the ratios are 30–50, 11–19 and 5–9. The conclusion does not repeat this sentence.

**Literature.** [C-004] puts YbMnBi₂ one order above Mn₃X. The YMn₆Sn₆ source was not opened.

**Alternatives.** As E-02.

**Strongest reading.** One order of magnitude or more above Mn₃X, and somewhat less than one above YMn₆Sn₆.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4c; C-004
- **Would settle it:** As E-02.
- **Summary:** Holds against Mn₃X; against YMn₆Sn₆ the margin is 5–9 times, short of an order of magnitude.

### E-06: Which term dominates

**Claim (verbatim).** "The former component is almost one order of magnitude larger than the latter one at 20 K, dominating the 𝛼 𝐴 𝑧𝑥" (Sec. 2, p. 7, Fig. 3f)

**Internal evidence.** Fig. 3f at 20 K: −15.5 and +2.7 A/K·m; ratio 5.7.

**Alternatives.** None needed; the two plotted values are compared directly.

**Strongest reading.** The σS term dominates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Would settle it:** Correct the wording.
- **Summary:** The first term dominates, but by about 6 times, and with the opposite sign to the second.

### E-07: Consistency of the α extraction

**Claim (verbatim).** "As a comparison, we also calculated the 𝛼 𝐴 𝑧𝑥 using the sum of two contributions 𝜎𝑧𝑧 𝑆 𝐴 𝑧𝑥 and 𝜎 𝐴 𝑧𝑥 𝑆𝑧𝑧 in Figure 3f" (Sec. 2, p. 7, Fig. 3d–f)

**Internal evidence.** Sum of the Fig. 3f terms against Fig. 3e, in A/K·m: 6.9 and 7.2 at 5 K, 8.9 and 10.5 at 10 K, 12.8 and 14.0 at 20 K, 5.9 and 6.2 at 34 K, 2.2 and 2.4 at 40 K (magnitudes, read from the plots). They agree to 4–18 %. Fig. 3e agrees with the high-field values of Fig. 3d.

**Alternatives.** The gap can arise from extrapolating a product of field-dependent quantities rather than its factors. The paper does not say which σ(B) entered either route (E-01).

**Standard practice.** P-5.

**Strongest reading.** The two routes agree in sign, trend and, to within about 20 %, in size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, 3e, 3f
- **Would settle it:** Publish σ(B), S(B) and the α computed from them.
- **Summary:** The comparison holds to 4–18 %, but the differences are not mentioned and the conductivity inputs are not given.

### E-08: Role of large conductivity

**Claim (verbatim).** "This suggests that the large electrical conductivity and relatively small thermopower play a crucial role in enhancing the 𝛼𝑧𝑥" (Sec. 2, p. 7)

**Internal evidence.** The first term of Fig. 3f, σ×Sᴬ, is about six times the second, with σ of order 10⁷ S/m.

**Literature.** Both the in-plane and c-axis conductivities of FeGe are of this order at low temperature [C-001].

**Alternatives.** None that changes the statement, whichever component was used (E-01).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-001
- **Summary:** Fig. 3f shows the conductivity-times-Nernst term dominating, and the conductivity is large with either component.

### E-09: α/T and band structure

**Claim (verbatim).** "the unconventional large 𝛼 𝐴 𝑧𝑥 /T appears below Tcant in Figure 3g indicates that the non-trivial spin texture in the entrance of CAFM state may appropriately modify the band structure" (Sec. 2, p. 7)

**Internal evidence.** Fig. 3g rises from near 0 at 50 K to 1.4 A/K²·m at 5 K, still rising at the lowest point, so no T→0 Mott limit is reached.

**Alternatives.** Multiband ordinary terms, scattering changes, or extrinsic terms.

**Strongest reading.** αᴬ/T grows steeply below the canting temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Would settle it:** Band-resolved calculation or spectroscopy tied quantitatively to α/T.
- **Summary:** A rise of α/T on cooling does not identify a band-structure change or its cause.

## Group E summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-06
- Registry changes made in this phase: none
