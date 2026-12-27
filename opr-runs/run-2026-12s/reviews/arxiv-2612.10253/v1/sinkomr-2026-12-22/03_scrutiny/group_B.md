# Group B: Angular magnetoresistance of the 10 nm film

### B-01: In-plane fit parameters

**Check.** ρ1+ρ2 = 0.037 and ρ1−ρ2 = 0.131 µΩ·cm match the two in-plane curves in Fig. 2b (read at 400 dpi). No uncertainties are given, and ρ3 = 0.0002 µΩ·cm is not distinguishable from zero on the plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The parameters reproduce the plotted in-plane curves.

### B-02: Out-of-plane data depart from cubic prediction

**Check.** Recomputing Eqs. (2)–(3) from B-01 gives cos2 amplitudes 0 and 0.047 (β) and −0.037 and −0.084 µΩ·cm (γ) at θ = 0° and 45°. The data read about 0.058, 0.106, 0.020 and −0.028. The departure, 0.057 µΩ·cm, is far above the symbol scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The departure from the cubic prediction is large and reproducible in two Hall bars.

### B-03: Symmetry of the residual

**Claim (verbatim).** "The additional MR component exhibits a distinctive angular symmetry: identical twofold responses for the two out-of-plane rotations, ρxx (β) = ρxx (γ), but no corresponding in-plane response, ρxx (α) = 0" (p. 3)

**Internal evidence.** The description matches Fig. 2: residuals of 0.057 µΩ·cm in all four out-of-plane panels. Its two parts are not independent tests. Derivation: the three rotations pass through the same three states M∥x, y, z. With B and C the cos2 amplitudes of the β and γ scans and A that of the α scan, B = (ρz−ρy)/2, C = (ρz−ρx)/2, so B − C = (ρx−ρy)/2 = A. The theory satisfies the same identity, and ρ1, ρ2, ρ3 are fitted to the α data, so the α residual is zero by construction and the β and γ residuals must then be equal. The data close as expected: 0.058 − 0.020 = 0.038 against 0.037 (θ = 0°), and 0.106 + 0.028 = 0.134 against 0.131 (θ = 45°). The independent content is that ρ(M∥z) differs from the cubic value by the same amount in two separate devices. Any in-plane strain effect would have been absorbed into ρ1–ρ3.

**Literature.** The same closure relation is stated as a "universal sum rule" for the unusual magnetoresistance of single-layer films [C-001].

**Alternatives.** A term Δ·mz² of any origin (interface, film shape, texture, tetragonality) gives exactly this pattern.

**Standard practice.** A symmetry fingerprint should be one the data could have failed (P-12). This limits how much the two equalities add as evidence, not whether the residual has them; what the symmetry can discriminate is judged in B-07 and D-02.

**Strongest reading.** The claim as written, as a description of the residual: a perpendicular-axis anisotropy of ρxx that cubic symmetry does not allow, equal in two Hall bars. Caveat: β = γ and α = 0 are not independent tests.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b–g; C-001
- **Summary:** The residual has the stated symmetry; β=γ and α=0 follow from geometry and the fit, so are not separate evidence.

### B-04: Which anisotropies AMR and spin MR give

**Claim (verbatim).** "Conventional AMR corresponds approximately to ∆ρ1 ≈ ∆ρ2 , whereas spin- and orbital-related MR effects are characterized by ∆ρ2 ≈ 0." (p. 3)

**Internal evidence.** The paper writes ρxx ≈ ρ0 + Δρ1 mx² + Δρ2 mz². Conventional AMR depends only on M·J = mx, so Δρ2 ≈ 0. Spin Hall magnetoresistance depends on 1 − my² = mx² + mz², so Δρ1 ≈ Δρ2. The two are exchanged, and Fig. 1a,b show them the right way round.

**Literature.** The cited two-vector paper states that conventional AMR depends on the magnetization component along the current only [C-002].

**Alternatives.** A transposition in writing.

**Standard practice.** P-9.

**Strongest reading.** The sentence with the two conditions swapped. The later statement that the added term has Δρ1 ≈ 0 is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 and Fig. 1a,b; C-002
- **Would settle it:** correcting the sentence.
- **Summary:** The conditions for AMR and spin-related MR are swapped.

### B-05: Geometric size effect

**Claim (verbatim).** "The geometric size effect generally produces a higher resistance for magnetization along the in-plane y direction than along the out-of-plane z direction [26–28], opposite to the behavior observed here." (p. 3)

**Internal evidence.** For Fe85Mn15, ρε > 0 means ρz above the cubic value, opposite to the stated size-effect sign. For Fe50Co50, ρε < 0 (Fig. 3b), which is the stated size-effect sign, and it decays with thickness. The argument is not applied to that alloy.

**Literature.** Geometric and interfacial effects can give several angular correlations in Fe films depending on thickness, texture and interfaces [C-011]. An interface-origin cos² term, separate from the geometric size effect, peaks along the film normal in Pt/Co/Pt [C-003], the sign seen in Fe85Mn15. The size-effect source [26] states that its results depend on electronic structure [C-012].

**Alternatives.** Interface anisotropic magnetoresistance at MgO/film and film/Al is not discussed; nothing excludes it.

**Standard practice.** Thickness scaling and interface variation separate these terms (P-13).

**Strongest reading.** A size effect of the usual sign does not by itself explain Fe85Mn15.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 and Fig. 3b; C-003; C-011
- **Would settle it:** films with a different capping layer or buffer at fixed strain and thickness.
- **Summary:** The sign argument covers only one alloy and leaves interface terms untested.

### B-06: Field independence

**Claim (verbatim).** "field-dependent measurements (Supplemental Note S2 [29]) show that the amplitude of the additional MR remains essentially unchanged with magnetic-field strength, ruling out ordinary MR" (p. 3)

**Internal evidence.** No field-dependent data are in the paper.

**Literature.** None used; no outside source can replace the missing data.

**Alternatives.** Ordinary (Lorentz) MR at 9 T also gives an orientation dependence; the field series is the test.

**Standard practice.** P-5.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; paper: ref. [29] placeholder
- **Would settle it:** Supplemental Note S2 with ρε against field.
- **Summary:** The data are in supplementary material that was not supplied.

### B-07: No established mechanism explains it

**Claim (verbatim).** "The observed angular symmetry therefore represents a distinct MR response that cannot be explained by established magnetoresistance mechanisms." (p. 3)

**Internal evidence.** The paper compares with cubic AMR, spin/orbital MR, the size effect and ordinary MR.

**Literature.** A two-vector theory, which the paper cites as [25], gives ρxx = ρy + Δρ1 mx² + Δρ2 mz² from the magnetization and an interface normal [C-002]. Its experimental test [24] reports this mz² term, with the same closure relation, in single-layer magnetic metals and assigns it an interface origin [C-001]. Ref. [24] appears in the paper only for spin/orbital MR symmetry.

**Alternatives.** The interface-normal mechanism has precisely the symmetry of Fig. 1c.

**Standard practice.** P-5, P-13.

**Defence.** The paper uses the two-vector form [25] itself and calls Δρ1 ≈ 0 an unexplored regime. The interface-normal source allows any Δρ1 and Δρ2 [C-002], and an interface cos² term along the normal was measured in 2011 [C-003], so this does not answer the finding.

**Strongest reading.** The term is not explained by cubic AMR or by a spin Hall or orbital mechanism with ρxx(γ) = 0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003; paper: ref. [24] on p. 2
- **Would settle it:** showing that ρε does not change when the interfaces are changed at fixed strain.
- **Summary:** Published interface and two-vector mz² terms have the same angular symmetry.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
