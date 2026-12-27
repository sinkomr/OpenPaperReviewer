# Group C: Nernst coefficient and Hall resistivity across T_C

### C-01: ANE expected to vanish at T_C

**Check.** Eqs. (1)–(2) make S_ANE proportional to magnetisation and to ρ_AHE. Pu et al. [C-002] report S_yx "zero above Tc" in zero field, which supports the expectation for a ferromagnetic semiconductor; ref. 52 (SrRuO3) reports a pronounced Nernst signal near T_C, rising up to T_C [C-004]. In applied field the expectation is that ANE follows the in-field M(H,T), which does not vanish at T_C; the paper's own claim is made for the zero-field M_s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The expectation holds for the zero-field limit; a reader should keep in mind that it is a statement about zero-field M.

### C-02: finite S_xy across T_C while ρ_AHE disappears

**Claim (verbatim).** "In a series of ferromagnetic (Mn,Cr)Sb samples, the Nernst coefficients exhibit finite values even across the Curie temperatures, whereas the anomalous Hall resistivity disappears" (Abstract; p. 5)

**Internal evidence.** Fig. 4a (a = 0, T_C = 480 K): S_xy = −0.50 ± 0.17 (480 K), −0.24 ± 0.08 (498 K), −0.16 ± 0.08 (515 K), −0.11 ± 0.10 (533 K), −0.06 ± 0.08 (551 K), in 10⁻⁷ V/K, while M_s = 0 and ρ_AHE = 0.2×10⁻⁸ Ω m at 480 K (Extended Data Fig. 4c). Above T_C S_xy differs from zero by about 3σ at 498 K and 2σ at 515 K, and not beyond. Fig. 4b (a = 0.2, T_C = 450 K): S_xy = −0.14 ± 0.06 at 465 K (2σ) and ≤ 1σ above 485 K. a = 0.4 and 0.6 are not analysed in Fig. 4, so "a series" rests on two samples, one of which has a single 2σ point above T_C. The error bars are not defined (P-3).

**The comparison mixes magnetic states.** S_xy is measured in an in-plane field of 0.33 T; M_s is the zero-field intercept of the Arrott plot and ρ_AHE the intercept of a 2–3 T linear fit of out-of-plane Hall data. Extended Data Fig. 2a shows μ0M ≈ 0.12 T at 0.33 T for the 480 K isotherm of a = 0 (read ±0.03 T), about 15% of M(300 K), and M(H) at T > 480 K is not shown. Calculation: with the ferromagnetic-phase coefficient S_xy/μ0M_s = 0.64×10⁻⁷/0.38 T ≈ 1.7×10⁻⁷ V K⁻¹ T⁻¹ at 440 K (Fig. 4a, M_s ≈ 0.38 T) and μ0M = 0.12 T, an ANE of ≈ 0.2×10⁻⁷ V/K is expected at 480 K from the field-induced magnetisation alone, about 40% of the measured −0.50. The coefficient rises from 1.3 (335 K) to 1.7 (440 K) and about 2.3 (458 K) ×10⁻⁷ V K⁻¹ T⁻¹, and its value above T_C is unknown, so this is a scale, not a subtraction (a coefficient above 1.7 would raise the share). At T > 480 K the paper shows neither M(0.33 T) nor Hall data at 0.33 T.

**Literature.** Pu et al. [C-002] find S_yx zero above T_C in zero field, the baseline the paper tests against. Nothing opened reports a finite Nernst signal above T_C at zero field.

**Alternatives.** (i) Field-induced magnetisation at 0.33 T (calculation above; not tested by a measurement). (ii) A distribution of T_C: nominally pure MnSb is expected at T_C ≈ 577–587 K [C-003], and the sample's 480 K corresponds to δ ≈ 0.1 in that relation, so Mn-excess or inhomogeneous regions are likely and give a tail above the Arrott T_C; no transition-width or composition data are shown. (iii) Ordinary Nernst effect (B-04): the one-band estimate is at least 9–13 times below the signal at 498–515 K and about 3 times below at 551 K, where the signal is 0.06 ± 0.08. (iv) Thermal artefacts of LIT at 500 K (B-01). The paper addresses none of (i)–(ii) by measurement.

**Standard practice.** P-25: compare transport and magnetisation in the same field and geometry; P-11: show that the tail survives the choice of T_C and the f-extrapolation; P-20: more than one sample per composition.

**Strongest reading.** For a = 0 the S_xy measured at 0.33 T remains finite (≈ 2–3σ) up to about 35 K (T/T_C ≈ 1.07) above the Arrott T_C, where the zero-field M_s and ρ_AHE vanish; for a = 0.2 there is a single 2σ point above T_C. Whether this is more than the response to field-induced magnetisation or a spread of T_C is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Extended Data Figs. 2a, 4c; C-003; C-002
- **Would settle it:** S_xy at several fields (0.1–1 T) with M(H,T) and the Hall voltage measured on the same bar in the same field orientation, up to 1.2 T_C.
- **Summary:** S_xy at 0.33 T stays finite above the zero-field T_C in a = 0 (2–3σ to about +35 K), thinly in a = 0.2, but field-induced M and T_C spread are not excluded.

### C-03: the Nernst effect "manifests around T_C"

**Claim (verbatim).** "Here, we observe the Nernst effect which rather manifests around the Curie temperature." (Abstract; p. 3)

**Internal evidence.** The measured S_xy of both samples decreases monotonically with temperature through T_C (a = 0: −0.95 at 335 K, −0.50 at T_C, −0.06 at 551 K; a = 0.2: −0.66 to −0.40 at T_C to ≈ 0, Fig. 4a,b top panels). Only the derived S_I = S_xy − S_II has a local maximum at T_C, and only for a = 0 (−0.17 at 440 K, −0.28 at 458 K, −0.44 ± 0.18 at 480 K, −0.24 at 498 K), i.e. one point (C-04). For a = 0.2, S_I is at its largest at 415–430 K (−0.31, −0.32), below T_C = 450 K. Fig. 1 is a schematic with no data. The observation reported is a tail of S_xy above T_C, not an effect that "manifests around T_C" as a maximum.

**Alternatives and practice.** See C-02, C-04.

**Strongest reading.** S_xy has a tail 30–35 K above the zero-field T_C (a = 0), and the derived S_I of a = 0 has one enhanced point at T_C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4a,b top and middle panels
- **Would settle it:** a denser temperature scan of S_xy and S_I within ± 5% of T_C with defined error bars.
- **Summary:** The measured S_xy falls monotonically through T_C; only the derived S_I of one sample has a one-point maximum there.

### C-04: peak of α_xy around T_C

**Claim (verbatim).** "These surviving Nernst and vanishing Hall effects result in a peak behavior of the transverse thermoelectric conductivity around the Curie temperature" (Abstract; p. 5; Fig. 4c)

**Internal evidence.** α_xy = S_I/ρ_xx: at 480 K, 0.44×10⁻⁷ V/K ÷ 3.95×10⁻⁶ Ω m = 1.1×10⁻² A K⁻¹ m⁻¹, matching Fig. 4c (−1.11), so the derivation is consistent. In Fig. 4c a = 0 reads (×10⁻²): −0.72 ± 0.20 (T/T_C = 0.955), −1.11 ± 0.27 (1.00), −0.59 ± 0.26 (1.035). The excess at T_C is 0.39 and 0.52 over its neighbours against combined uncertainties of about 0.34 and 0.37, so 1.1–1.4σ, and the ferromagnetic-side points scatter between −0.45 and −0.91 with a minimum at 0.92. For a = 0.2 the value at T/T_C = 0.995 (−0.52 ± 0.13) is smaller than at 0.92 and 0.955 (−0.66); there is no maximum at T_C. The caption says both samples "show the peak near T/T_C = 1". S_II has no error bars, so the uncertainty of S_I is the uncertainty of S_xy only (P-4).

**Sensitivity to the subtraction.** S_II = ρ_AHE S_xx/ρ_xx ≈ 3.4 V K⁻¹ Ω⁻¹ m⁻¹ × ρ_AHE (it reproduces the plotted S_II at 407 K: 3 × 2.0×10⁻⁸ = 0.6×10⁻⁷ vs 0.55 plotted). It is built from the 2–3 T Hall intercept. If the in-field (0.33 T) Hall resistivity at 480 K were 0.5×10⁻⁸ Ω m rather than 0.2×10⁻⁸ (an assumption; Extended Data Fig. 4a shows ρ_xy,odd(0.33 T) ≈ 0.85×10⁻⁸ for the curve near 460 K), S_II would be ≈ −0.17×10⁻⁷ and S_I = S_xy − S_II at 480 K would fall in magnitude from −0.44 to −0.33, only 0.05 beyond the 458 K value (−0.28), a third of the ±0.18 uncertainty; α_xy at T_C would be about 0.8×10⁻² against 0.72 and 0.59 for its neighbours, so the one-point maximum would no longer stand out of the noise.

**Alternatives.** The enhancement is an artefact of single-point noise or of the S_II definition (above).

**Strongest reading.** For a = 0, the derived α_xy has one enhanced point at T/T_C = 1.00, about 1–1.5σ above its neighbours; a = 0.2 has no peak.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4a,b middle panels, Fig. 4c; Extended Data Figs. 3, 4
- **Would settle it:** repeated measurements on more samples, error bars on S_II and a scan near T_C at the same field for S_xy and ρ_xy.
- **Summary:** One a = 0 point at T_C is 1–1.5σ above neighbours and depends on the S_II subtraction; a = 0.2 shows no peak.

### C-05: "suggesting the breakdown of the Mott relation"

**Claim (verbatim).** "suggesting the breakdown of the Mott relation" (Abstract; pp. 5, 7)

**Internal evidence.** The Mott relation connects α_xy with the energy derivative of σ_xy. The paper never evaluates σ_xy(ε) or any substitute (for example via a power law ρ_AHE ∝ ρ_xx^n, which Pu et al. use [C-002]); its test is a visual comparison of S_xy with ρ_AHE and M_s. Since S_I is defined as S_xy − S_II (Eq. 2), "α_xy is large where ρ_AHE is small" follows from the decomposition and from the in-field/zero-field mismatch (C-02), not from a test of the relation.

**Literature.** Pu et al. verify the Mott relation in GaMnAs with all four coefficients measured at zero field [C-002]; He et al. note that "the Mott relation breaks down in the presence of drag contributions" [C-001], so a departure does not by itself point to fluctuations (D-02).

**Alternatives.** Field-induced M, T_C spread, magnon or paramagnon drag.

**Strongest reading.** S_xy and the zero-field ρ_AHE do not scale together near and above T_C in a = 0. Whether the Mott relation fails is not tested; the sentence is hedged ("suggesting").

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02, C-04
- **Basis:** paper: p. 5 (no σ_xy(ε) analysis), Eq. (2); C-002; C-001
- **Would settle it:** a direct test: measure α_xy independently (or σ_xy(T, gate or composition) as in Pu et al.) and compare with the relation across T_C.
- **Summary:** A mismatch between S_xy and zero-field ρ_AHE is shown; the Mott relation itself is not tested.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
