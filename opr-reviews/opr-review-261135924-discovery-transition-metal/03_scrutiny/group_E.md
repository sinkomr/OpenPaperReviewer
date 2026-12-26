# Group E: Anomalous Hall effect and coupling

Re-read for this group: p. 7-9, Fig. 4 (rendered at 220 dpi), Figs. S8, S9.

Reviewer's recomputation used below: GSO film, 2 K: R_AHE ≈ 0.0100 Ω, t = 58 nm, so ρAHE ≈ 5.8×10⁻⁸ Ω cm; ρxx ≈ 1.01×10⁻⁴ Ω cm (Fig. 2 inset), so σxx ≈ 9.9×10³ S/cm and σAHE ≈ ρAHE/ρxx² ≈ 5.7 S/cm. LSAT film, 2 K: R_AHE ≈ 0.022 Ω, t = 57 nm, ρAHE ≈ 1.25×10⁻⁷ Ω cm; ρxx ≈ 5.5×10⁻⁴ Ω cm (Fig. S5), so σxx ≈ 1.8×10³ S/cm and σAHE ≈ 0.41 S/cm. Both agree with the plotted Fig. 4(e,f) and S9 values (≈6 and ≈0.4 S/cm). The exponent between the two points is ln(5.7/0.41)/ln(9.9×10³/1.8×10³) ≈ 1.5.

### E-01: AHE emerges below 20 K

**Claim (verbatim).** "A finite anomalous Hall resistance (RAHE) emerges below 20 K for both EuTaO3/GSO and EuTaO3/LSAT." (p. 8)

**Internal evidence.** R_AHE is what remains after subtracting a straight line fitted "in the high-B region" (field range not stated) at each T; raw Ryx(B) is not shown and antisymmetrisation is not stated (P-8, P-26). At 30-50 K the magnetisation is still nearly linear in B up to 5 T (Fig. 4c), so an AHE proportional to M is itself nearly linear in B and is removed together with the ordinary term. The extraction therefore detects only the part of the AHE that is nonlinear in B. Fig. S8 shows the consequence: R_AHE(5 T) extrapolates to zero at M(5 T) ≈ 1.5-2 μB/Eu, not at M = 0.

**Alternatives.** An AHE present at all temperatures where M is finite, made invisible above ≈20 K by the processing. Not excluded; the processing favours this reading.

**Standard practice.** Separate ordinary and anomalous terms using the measured M(B), e.g. ρyx = R0B + RsM fitted with M from magnetometry (P-7, P-9).

**Strongest reading.** A Hall component nonlinear in B, which saturates with M, is clear below ≈20 K; the onset temperature reflects the subtraction, not where the AHE begins.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 4(a-c), Fig. S8
- **Would settle it:** raw antisymmetrised ρyx(B) at each T fitted with ρyx = R0B + RsM(B) using measured M(B).

### E-02: AHE driven by Eu2+ 4f spins

**Claim (verbatim).** "Therefore, the observed linear scaling between RAHE and M in our EuTaO3 films demonstrates that the AHE is driven by the Eu2+ 4f spins." (p. 8)

**Internal evidence.** Fig. S8: R_AHE(5 T) of the GSO and LSAT films is linear in M(5 T) for 2-20 K, with non-zero M-intercepts explained by the subtraction (E-01). M was measured on the STO film, not on the films whose Hall effect is plotted, so the plot assumes the three films share M(T, B). Since Eu 4f moments are essentially the only magnetisation in the system (Eu2+, C-01; no magnetic transition-metal ion; the LSAT substrate is non-magnetic and the effect also appears there), no other source of an M-following AHE is apparent.

**Literature.** An AHE proportional to M is the standard empirical form ρAH = RsM [C-006]; the source treats it as empirical, not as a theorem.

**Alternatives.** A field-induced band effect not proportional to M (as in EuTiO3 [C-007]) would show as curvature; within Fig. S8's eight points per film none is apparent.

**Standard practice.** M measured on the transport film or on a film grown identically (P-39); M-intercept discussed (P-41). These limit confidence rather than the conclusion.

**Strongest reading.** As claimed: the AHE tracks the Eu 4f magnetisation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Ferromagnetic 4f-5d interaction detected by transport

**Claim (verbatim).** "These results demonstrate the presence of a ferromagnetic interaction between the localized Eu 4f spins and the Ta 5d conduction electrons, as detected through electrical transport measurements." (Abstract s8; Summary)

**Internal evidence.** An AHE that follows the Eu magnetisation (E-02) shows that the conduction electrons are coupled to the 4f moments (by exchange spin polarisation, possibly also by the 4f moments' own contribution to Berry curvature). It does not fix the sign of the f-d exchange: the sign of an AHE depends on band Berry curvature, not on whether the exchange is ferro- or antiferromagnetic. The other transport evidence, the resistivity drop (B-07), is not established as a property of the film. That the carriers have Ta 5d character is plausible for Eu2+Ta4+ but no band calculation or spectroscopy is given.

**Literature.** For EuMoO3 the cited work also infers 4f-4d coupling from the AHE [C-004]; it supports the reasoning for coupling, not for its sign.

**Alternatives.** The "ferromagnetic interaction" may be read as the Eu-Eu interaction (D-04); that is a magnetisation result, not a transport one.

**Standard practice.** The sign of the f-d exchange is normally obtained from spectroscopy (spin-resolved photoemission, XMCD) or from band calculations matched to the AHE (CL-TOPOLOGICAL-SEMIMETALS item 5, P-38).

**Strongest reading.** Transport shows an exchange coupling between the Eu 4f moments and the conduction electrons; its ferromagnetic sign and the 5d character of the carriers are not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b), Fig. S8, p. 5, p. 8; C-004
- **Would settle it:** Eu M4,5 and Ta L2,3 XMCD on a metallic film at low T and high field, giving the relative sign of 4f and 5d polarisation.

### E-04: GSO film reaches the intrinsic regime

**Claim (verbatim).** "EuTaO3/LSAT film falls within the regime (i), whereas EuTaO3/GSO film reaches the regime (ii)." (p. 8)

**Internal evidence.** By the paper's own boundary (regime (ii) for σxx = 10⁴-10⁵ S/cm), the GSO film's σxx ≈ 9.9×10³ S/cm is just inside regime (i) (preamble). Regime (ii) is defined by σAHE independent of σxx (α ≈ 0); the paper's Fig. 4(f) draws a σxx^1.6 line through both EuTaO3 points, and the two points scale with exponent ≈1.5 (preamble). The paper's own data thus place both films on the σ^1.6 branch.

**Literature.** The intrinsic regime is 10⁴ < σxx < 10⁶ (Ω cm)⁻¹ with σAH roughly independent of σxx [C-006].

**Alternatives.** The GSO film could lie at the crossover; two points cannot show a plateau.

**Standard practice.** A regime assignment needs σAHE over a range of σxx in one family of samples, and a comparison with a calculated intrinsic value (P-38).

**Strongest reading.** Both films lie in or at the upper edge of the σ^1.6 regime; the GSO film is near the crossover.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset, Fig. 4(a), Fig. 4(f) and caption, p. 8; C-006
- **Would settle it:** σAHE for several films spanning σxx from 10³ to above 3×10⁴ S/cm.

### E-05: AHE regimes as stated

**Check.** [C-006] gives the intrinsic regime as 10⁴-10⁶ (Ω cm)⁻¹ (the paper's 10⁴-10⁵ is narrower, harmless) and the σ^1.6 regime below 10⁴, but describes the latter's origin as not yet understood and observed mainly in hopping conductors; the paper's label "disorder-suppressed Berry-curvature regime" is an interpretation the source does not give.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** describing regime (i) as the source does.

### E-06: σAHE compared with EuTiO3 and EuMoO3

**Check.** In Fig. 4(f) the EuTaO3 points lie close to the plotted EuMoO3 film and EuMoO3/SrTiO3 superlattice values at similar σxx, but below the EuTiO3 band by a factor of roughly 2-3 at the GSO film's σxx and 3-7 at the LSAT film's; "slightly lower" understates the gap. The literature values are as plotted by the authors; I could check the EuTiO3 source only at abstract level [C-007], which gives no values.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f), Fig. S9; C-007
- **Would settle it:** a tabulated comparison at matched σxx with sources for each literature point.

### E-07: Small hump suggests a topological Hall effect

**Claim (verbatim).** "A very small peak was observed in the low-field region for EuTaO3/GSO film (as clearly seen in the magnified plot in the right panel of Fig. S9), suggesting the presence of the topological Hall effect (THE)." (p. 9)

**Internal evidence.** Fig. S9 (right) and Fig. 4(a) show a small overshoot near ±1-2 T at 2 K for the GSO film only, of about 3% of the saturated σAHE. The feature appears in processed data (E-01), with no raw ρyx, no statement of antisymmetrisation, no M(B) of the same film, and no temperature dependence shown.

**Literature.** In EuTiO3 a nonmonotonic AHE is attributed to Weyl-node motion [C-007]. GdScO3 is magnetic and its field-induced transition near 3 T and magnetocaloric response produce transport artefacts in films on it at T < 2.5 K [C-009].

**Alternatives.** (a) A two-component AHE with M-dependence not captured by a single Rs; (b) mixing of magnetoresistance into the Hall signal; (c) substrate effects specific to GSO [C-009]; (d) an M(B) of the GSO film differing from the STO film. None excluded.

**Standard practice.** A THE is inferred only after subtracting an AHE computed from M(B) measured on the same sample, with antisymmetrised data and both sweep directions (P-6, P-9).

**Strongest reading.** A small non-monotonic feature in the processed Hall signal of one film at 2 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. S9, p. 9; C-009
- **Would settle it:** antisymmetrised ρyx(B) of the GSO film at fine field steps and several T, with the AHE computed from M(B) of a matched film subtracted.

### E-08: Carrier densities at 2 K

**Claim (verbatim).** "the carrier concentrations at 2 K for EuTaO 3/LSAT (1.3×1022cm-3) and EuTaO3/GSO (1.1×10 22cm-3) are nearly identical, yet THE appears exclusively in EuTaO3/GSO." (p. 9)

**Internal evidence.** The ordinary Hall slopes from which these values come are not shown, nor the carrier sign or the single-band assumption (P-27). The values are plausible: about 0.7-0.8 electrons per formula unit for a = 0.4015 nm (my calculation), consistent with a partly reduced Ta. The data needed to check the numbers are not in the paper.

**Alternatives.** Multi-band transport would make single-band densities effective values only.

**Standard practice.** Show Ryx(B) and the fit range (T-TRANSPORT items 3-4).

**Strongest reading.** Not checkable from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9 (values stated without the underlying Hall data)
- **Would settle it:** the raw Ryx(B) at 2 K with the high-field fit.

### E-09: Mobility cannot explain the THE difference

**Claim (verbatim).** "For a band-crossing-induced THE, its magnitude plausibly depends on the Fermi surface size, meaning variations in carrier mobility cannot explain this difference." (p. 9)

**Internal evidence.** Asserted. The sentence's premise (dependence on Fermi-surface size, i.e. on carrier density) bears on density, not mobility; the step to excluding mobility is not argued, and the THE itself is not established (E-07). As written the statement is not testable.

**Alternatives.** Mobility (ωcτ) does control whether band-structure features in the Hall signal are resolved, as the EuTiO3 work emphasises long lifetimes [C-007].

**Standard practice.** A model calculation of the THE magnitude for the two films' parameters would make it testable.

**Strongest reading.** A conjecture.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: p. 9; C-007
- **Would settle it:** a calculation of the band-crossing Hall contribution versus mobility and density for the measured parameters.

### E-10: THE smaller than in EuTiO3

**Check.** Fig. 4(e) and S9: the EuTiO3 curve has a hump of order 10 S/cm, the GSO film's feature is of order 0.2 S/cm, so the feature is much smaller as stated. Whether it is a THE is not established (E-07).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Fig. 4(e), Fig. S9
- **Would settle it:** establishing the origin of the feature (see E-07).

### E-11: Pronounced AHE where M saturates

**Check.** Fig. 4(a,b): R_AHE is large and saturating at 2-6 K, where M(B) of the STO film saturates (Fig. 4c); the anomalous term is a clear, step-like signal well above the noise. The magnetisation comes from a different film, which limits confidence slightly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03 (F-01, F-05)
- Registry changes made in this phase: E-11 separated from E-01 (abstract sentence 7 vs the 20 K onset statement); E-01 marked not headline
