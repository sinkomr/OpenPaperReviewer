# Group D: Magnetocaloric effect

### D-01: ΔSm from the integrated Maxwell relation

**Check.** Eq. (2) is the standard Maxwell-relation expression, and the isotherm set (Fig. S4: 1.8, 2, 3, ..., 8, 10, 12, ... 36 K, steps of 1-2 K) is adequate in principle; the legend temperatures in Fig. 4 (2.5, 3.5, ..., 9, 11, ...) are the midpoints of adjacent isotherms, consistent with a finite-difference ∂M/∂T. Missing: the numerical scheme, field step, treatment of the 2 K spacing above 8 K, sample-temperature stability, and any uncertainty on ΔSm (P-2, P-4, P-8). The method is the standard indirect one (record only, C-009). Whether its output in the lowest-T region is correct is judged in D-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D (p. 5), Eq. (2), Fig. S4 legends
- **Would settle it:** the scheme and step sizes, an uncertainty estimate, and a check against heat-capacity data.
- **Summary:** The method is standard but its implementation and uncertainty are not described.

### D-02: |ΔSm| increases with field at all temperatures

**Check.** Fig. 4(a): for Dy at T ≲ 10 K the curves reach a maximum near 13-30 kOe and then fall back in magnitude (the 2.5 K curve from ≈ −4.1 near 14 kOe to ≈ 0 at 70 kOe). Fig. 4(c): for Ho the 3, 5, 7 K curves peak at ≈ −3.1, −4.4, −5.4 near 30-42 kOe and fall to ≈ −1.4, −2.7, −4.1 at 70 kOe (readings ± 0.15). The sentence is contradicted by the figure it describes and by the paper's next sentences ("a change in slope at the critical fields after achieving its maximum value").

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,c) vs Sec. III.D (p. 6)
- **Summary:** Fig. 4(a,c) shows |ΔSm| falling with field at low T, contrary to the sentence.

### D-03: Fall-back of |ΔSm|(H) at low T "consistent with isothermal M(H) data"

**Claim (verbatim).** "At low temperatures (T < 10 K), the entropy variation depicts a change in slope at the critical fields after achieving its maximum value, which is consistent with isothermal M(H) data." (Sec. III.D, p. 6)

**Internal evidence.** By Eq. (2), d ΔSm/dH = (∂M/∂T)_H. For |ΔSm| to fall with field, M must increase with T at that field. Fig. S4(a,b) show the isotherms ordered with M decreasing with temperature at every field (Dy: 5.58 ± 0.03 μB at 70 kOe for 1.8 K, lower at each higher T up to 3.3 μB at 36 K; no crossing of isotherms at fields ≥ 20 kOe was seen in the 400 dpi crop). The Dy fall-back in Fig. 4(a) is about 4 J kg-1 K-1 between 15-25 kOe and 70 kOe. Converting (1 μB/f.u. = 5585 emu/mol ÷ 750.9 g/mol = 7.44 emu/g; ΔS[J kg-1 K-1] = 10^-4 × ΔM/ΔT[emu g-1 K-1] × ΔH[Oe]): a rebound of +4 J kg-1 K-1 over 50 kOe needs ⟨∂M/∂T⟩ = 4/(10^-4 × 5×10^4) = +0.8 emu g-1 K-1 = +0.11 μB/f.u./K, i.e. M(3 K) larger than M(2 K) by about 0.11 μB (2%) at 20-70 kOe. The isotherms in Fig. S4(a) differ at this level and in the opposite order. For Ho the same applies with a rebound of about 1.7-3 J kg-1 K-1. A thermodynamic sanity check points the same way: at 70 kOe and 2.5 K a polarised doublet has little entropy left, so |ΔSm| should approach the zero-field doublet entropy (≤ R ln 2 = 7.7 J kg-1 K-1), not zero; Fig. S6(a) shows ΔSm(70 kOe) ≈ 0 (about +0.1) at 2.5 K. Phase 7 re-check (500 dpi crops of Fig. S4a,b): the isotherms are ordered with M falling with T at every field above 20 kOe with no crossing; for Ho at 70 kOe the 1.8, 2, 3, 4 K isotherms sit near 7.28, 7.25, 7.15, 7.0 μB, i.e. ∂M/∂T ≈ −0.1 μB/f.u./K, while the Fig. 4(c) 3 K curve rebounds from −3.1 (30 kOe) to −1.35 (70 kOe), which needs ⟨∂M/∂T⟩ ≈ +0.44 emu g-1 K-1 (+0.06 μB/f.u./K) over 30-70 kOe: the opposite sign.

**Literature.** The relation is standard (C-009, abstract). **Alternatives.** A real positive (∂M/∂T) at high field requires an excited CEF level with a larger moment populated at 2-4 K; that would make the isotherms cross, which Fig. S4 does not show. **Standard practice.** A check of ΔSm against heat capacity (P-20).

**Strongest reading.** For 10 K ≲ T the ΔSm values in Figs. 4 and S6 are consistent with the isotherms; the low-T fall-back is not demonstrated to follow from them and appears to conflict with Fig. S4. It feeds the quoted "4.2 at 24 kOe" (D-04), the negative n of Fig. 6(b) (D-11), and the low-T ends of Fig. S6.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,c), Fig. S4(a,b), Fig. S6(a), Eq. (2)
- **Would settle it:** a table of M(T) at 50 kOe and 70 kOe for the 2, 3 and 4 K isotherms, and ΔSm recomputed from them.
- **Summary:** |ΔSm| returning toward zero at high field needs ∂M/∂T > 0, which the Fig. S4 isotherm order does not show.

### D-04: Dy maximum ΔSm = 4.2 J kg-1 K-1

**Claim (verbatim).** "For the Dy compound, a maximum entropy change of approximately −∆Sm ≈ 4.2 J kg−1 K−1 is observed at 24 kOe" (Sec. III.D, p. 6)

**Internal evidence.** The abstract attributes 4.2 to a field change of 70 kOe; the text attributes it to 24 kOe, a field at which the 3.5 K curve peaks in Fig. 4(a). Fig. 6(a) (right axis) puts ΔSm^max(70 kOe) at 4.49 ± 0.03 (500 dpi re-reading in Phase 7; the first reading, 4.45, had taken the neighbouring RCP circle for the ΔSm triangle), and Fig. S6(a) gives −4.50 ± 0.05 at 19 K for 70 kOe (−4.38 at 15 K, −4.42 at 17 K, a plateau-like maximum at 15-19 K). 4.5 vs 4.2 is 7%, larger than the reading uncertainty (0.1). The ΔSm^max(H) series in Fig. 6(a) is non-monotonic (4.18 at 25 kOe down to 4.02 at 50 kOe, then 4.49), which is not the behaviour expected for a quantity integrated over increasing field and reflects the D-03 feature at low T.

**Strongest reading.** The largest |ΔSm| for ΔH = 70 kOe is ≈ 4.5 J kg-1 K-1 at 15-19 K; 4.2 is the peak of a lower-field, low-temperature curve. Not headline: the discrepancy moves the quoted figure by 7% and no conclusion depends on it; the Ho value (D-05) and RCP (D-06, D-07) carry the performance claim.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract vs Sec. III.D (p. 1, p. 6); Fig. 6(a); Fig. S6(a)
- **Would settle it:** a table of ΔSm^max and its temperature at each field.
- **Summary:** The abstract's 4.2 at 70 kOe disagrees with ≈ 4.5 in Fig. 6(a) and S6(a); 4.2 is a 24 kOe value.

### D-05: Ho maximum ΔSm = 7.3 J kg-1 K-1 at ΔH = 70 kOe

**Claim (verbatim).** "the Ho counterpart exhibits a significantly larger maximum value of −∆Sm ≈ 7.3 J kg−1 K−1 under ∆H = 70 kOe" (Sec. III.D, p. 6)

**Internal evidence.** Fig. 6(c): 7.25 ± 0.1 at 70 kOe; Fig. S6(b): −7.4 ± 0.15 at ≈ 15 K; Fig. 4(c): curves for 11-17 K end near −7.3 ± 0.15 at 70 kOe. The three agree within reading uncertainty. Order-of-magnitude check: ΔS = 7.3 J kg-1 K-1 corresponds to ⟨∂M/∂T⟩ = 7.3/(10^-4 × 7×10^4) = 1.04 emu g-1 K-1 = 0.14 μB/f.u./K over 0-70 kOe, which the isotherm spacing in Fig. S4(b) (a few tenths of a μB between adjacent isotherms near 15 K) allows. The peak at 15 K is not in the region affected by D-03. Per mole: 7.3 × 0.7533 = 5.50 J mol-1 K-1 = 0.95 R ln 2 (M of Ba3Ho(BO3)3 = 3 × 137.33 + 164.93 + 3 × 10.81 + 9 × 16.00 = 753.3 g/mol).

**Literature.** Table II lists larger values for other Ho compounds (refs. [39]-[49], not opened); the number itself is not in dispute. No uncertainty is quoted (P-3), the number is a single-sample value, and the sample mass is not stated, but a systematic of order 10% would not change what is claimed.

**Strongest reading.** For ΔH = 70 kOe the largest |ΔSm| of the Ho sample is 7.3 ± 0.2 J kg-1 K-1 near 15 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c), Fig. S6(b), Fig. 4(c)
- **Summary:** Three figures agree on ≈ 7.3 at 70 kOe near 15 K; no uncertainty is quoted.

### D-06: Dy RCP = 204 J kg-1

**Claim (verbatim).** "relative cooling power (RCP) values were found to be 204 (Dy)" (Sec. IV, p. 8; also Abstract, Sec. III.D)

**Internal evidence.** RCP ≈ |ΔSm^max| × δT_FWHM (Eq. 6). 204/4.2 = 48.6 K, or 204/4.5 = 45.3 K, is the implied width. The data span 2.5-35 K. Fig. S6(a) (re-read at 500 dpi in Phase 7): at 70 kOe, ΔSm(2.5 K) ≈ 0, half of the 4.5 peak (2.25) is crossed near 7 K (an earlier draft said 3.5-4 K, which was wrong), and at 35 K ΔSm is still −3.28 ± 0.05, above half height. The FWHM therefore extends beyond 35 K and is not bounded by the data. A width of 45-49 K from a lower edge at 7 K needs an upper half-height at ≈ 52-56 K; a linear or quadratic extrapolation of the last six points gives ≈ 43-48 K, i.e. a FWHM of 36-41 K and Eq. (6) = 4.5 × (36-41) ≈ 160-185 J kg-1, 10-25% below 204. Direct integration of |ΔSm| over 2.5-35 K (trapezoid, curve read from Fig. S6a, ± 15%) gives ≈ 1.1-1.25 × 10^2 J kg-1. The 204 J kg-1 thus is not obtainable from the measured data by Eq. (5) or by Eq. (6) without an extrapolation that the paper does not state, and even a generous extrapolation falls short of it. The paper states neither T_cold, T_hot nor the extrapolation.

**Literature.** The definition (Wood and Potter, C-014, record only) is an integral or a width product over the working span; Table II compares RCP values from other works with unstated field changes and spans.

**Alternatives.** An extrapolation of ΔSm(T) beyond 35 K, or a different T_hot; neither is stated.

**Strongest reading.** Within the measured 2.5-35 K window, RCP(70 kOe) for Dy is ≈ 1.1-1.25 × 10^2 J kg-1 (about 100-145 allowing for reading error) and the half-height width exceeds 28 K (≈ 7 K to beyond 35 K); 204 requires unmeasured data. Also see D-03 for the low-T end of the curve: the 2.5-6.5 K part contributes about 4 J kg-1 as drawn, and even if |ΔSm| there were at its plateau of ≈ 4.5 the integral would rise by at most about 15, to ≈ 130-140, so D-03 does not change the conclusion.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(a), Sec. III.D (p. 7), Eq. (5)-(6); Table II
- **Would settle it:** ΔSm(T) measured to ≈ 55 K at 70 kOe, or the stated T_cold and T_hot and the integral.
- **Summary:** The 204 J kg-1 implies a 45-49 K width, beyond the 35 K data limit; the window integral is ≈ 110-125.

### D-07: Ho RCP = 230 J kg-1

**Check.** 230/7.3 = 31.5 K. Fig. S6(b) (re-read at 500 dpi in Phase 7): at 70 kOe the lower half-height (3.65) is crossed at ≈ 6.4 K (an earlier draft said 4-5 K) and ΔSm(35 K) = −4.28 ± 0.1, still above half height. The window-limited width is 35 − 6.4 ≈ 28.6 K (rectangle 7.3 × 28.6 ≈ 209), and a linear extrapolation of the last six points puts the upper half-height at ≈ 38 K, i.e. FWHM ≈ 32 K and 7.3 × 32 ≈ 233, which matches 230: the Ho value needs an unstated extrapolation of about 3 K beyond the data, not a truncated width. The trapezoid integral over 3-35 K is ≈ 1.8 × 10^2 J kg-1 (± 15%). The Dy and Ho values were therefore not obtained by one stated rule applied to a bounded peak (see D-06), but the Ho one is close to a reasonable FWHM. No uncertainty. Not headline: the extrapolation is small and leaves every conclusion unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(b), Eq. (6)
- **Would settle it:** data above 35 K, or T_cold/T_hot and the integral stated.
- **Summary:** 230 matches a FWHM of about 32 K, whose upper edge (≈ 38 K) lies just above the data.

### D-08: RCP "comparable" to other materials (Table II)

**Check.** Table II (copied values, not verified at their sources): for Dy-based entries ΔS^max = 10.9-43.7 J kg-1 K-1 against 4.2 here (2.6 to 10 times larger); RCP = 236-444 against 204 (1.2 to 2.2 times). For Ho: ΔS^max = 5.96-34.5 against 7.3 (the compound is within the low end; HoBO3 is 0.9); RCP = 111.7-495.9 against 230. The field change of each entry is not given, "RC" and "RCP" appear mixed, and the basis is per kg for a compound with only one RE ion per 751-753 g/mol. "Comparable" is fair for RCP within a factor of about two for some entries; for ΔS the Dy compound is among the lowest. The Dy RCP is itself in question (D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II (p. 8)
- **Would settle it:** a table at one stated field change, with a common definition.
- **Summary:** RCP is within a factor of 2 for some entries; ΔSm of Dy is 3-10 times lower and fields are unstated.

### D-09: Nearly universal scaling of ΔSm/ΔSm^max

**Check.** Fig. 5(a,b): the curves for 15-70 kOe overlap within marker size over most of the range; the Dy tail at 15-25 kOe departs slightly. By Eqs. (3)-(4), t = −1 at T = T_r1 and t = +1 at T = T_r2 whatever their values; T_peak, T_r1 and T_r2 are not given. The t axes span only −0.002 to 0.008 (Dy) and −0.002 to 0.006 (Ho), with half height at t ≈ −0.0007 and +0.0015 (Dy) (± 0.0003). With T − T_peak ≈ 20 K at t = 0.008 (35 K vs a ≈ 15 K peak), the denominator (T_r2 − T_peak) is ≈ 20/0.008 = 2.5 × 10^3 K, which is not a temperature in the measured window. The axis therefore does not follow Eqs. (3)-(4) with half-height reference temperatures. The collapse as drawn is also a weak test: a family of single-peaked curves that shift with field, rescaled by field-dependent widths, collapses without any particular physics, and the left branch (T < T_peak) has only a few points. The text also says ΔH = 10-70 kOe whereas the legend starts at 15 kOe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Eqs. (3)-(4) (p. 6)
- **Would settle it:** T_peak, T_r1, T_r2 at every field and the rescaled plot with t = ±1 at half height.
- **Summary:** Collapse is visible, but the t axis cannot follow Eqs. (3)-(4) as printed.

### D-10: Arrott slope, scaling and exponent c indicate a "second-order nature of entropy distribution"

**Claim (verbatim).** "indicate a second-order nature of entropy distribution" (Abstract; full sentence: "Overall, the positive slopes of Arrott plots, the universal scaling behaviour ... and the field exponent c of the RCP versus H curves indicate a second-order nature of entropy distribution")

**Internal evidence.** Fig. S5: Arrott plots (M² vs H/M) have positive slope at all temperatures. Fig. 5: collapse (D-09). Fig. 6(a,c): c = 1.61 (Dy) and 1.16 (Ho), no uncertainties, no fit range other than 25-70 kOe, no reference value or model to compare with; two near-identical compounds differ by 40% in c. Fig. 6(b,d): n(T) → 2 at high T, decreasing on cooling, no minimum, and for Dy negative at low T (≈ −1.8 at 2.5 K and 25 kOe), which comes from the D-03 feature. The paper reports no magnetic transition above 1.8 K (Sec. III.B, B-01).

**Literature.** The Arrott-plot slope criterion (Banerjee, record only, C-008) distinguishes first- from second-order transitions in a material that has one. The universal curve, per its source abstract, collapses "for materials with second-order phase transition as opposed to the first-order phase transition compounds" and so serves to distinguish the order of a transition in materials that have one (C-003, abstract); ref. [38] (C-007, abstract) treats the exponent n(T) of a magnetoelastic inverse-MCE model similarly. All three are tests applied around a transition temperature.

**Alternatives.** A polarising paramagnet gives positive Arrott slopes trivially (H/M = 1/χ + b M² with b > 0), a broad single-peaked ΔSm(T) that shifts with field, n → 2 at high T and decreasing n on cooling as the response saturates, and an RCP ∝ H^c with 1 < c < 2: i.e. every cited diagnostic, with no transition. The paper rules none of this out and itself says the system does not order.

**Standard practice.** A "nature of the transition" is assigned only when a transition is observed (heat capacity or susceptibility anomaly) and its criteria are met around it (P-22).

**Strongest reading.** The response is smooth and reversible: no hysteresis (Fig. 3a,d), no metamagnetic step (C-05), and no first-order-like jumps in ΔSm(T). That is a useful statement for cycling, but it is not a classification of a transition that is not observed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, Fig. 5, Fig. 6, Abstract; B-01; C-003
- **Would settle it:** drop the "second-order" wording, or show the transition (low-T heat capacity) that the criteria apply to.
- **Summary:** The criteria presuppose a transition; the data show a reversible paramagnet, which is what stands.

### D-11: n(T) "implies a possible transition ... in the millikelvin range"

**Check.** In Fig. 6(b,d), n falls on cooling, lowest at the lowest T and highest field (25 kOe). That is the saturation of a polarising two-level or doublet system (n → 0 when μH ≫ kT) and needs no transition; for Dy the negative values (to ≈ −1.8) trace the D-03 feature. The paper words it as "possible" and the data end at 2.5 K, so the statement is a conjecture with no data at millikelvin temperatures (E-02). A minor, self-hedged speculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b,d); D-03
- **Would settle it:** n(T) and heat capacity measured to below 1 K.
- **Summary:** Falling n on cooling is saturation; it implies no transition.

### D-12: Dy better than Ho at low fields (H < 10 kOe)

**Check.** Reading Fig. 4: at 10 kOe the lowest-T Dy curve (2.5 K) is at ≈ −3.3 ± 0.3 J kg-1 K-1, the lowest-T Ho curve (3 K) at ≈ −1.6 ± 0.3. The statement therefore holds for ΔSm per kg at T ≈ 2.5-3 K and ≤ 10 kOe. The lowest temperature differs between the two samples (2.5 vs 3 K), "better" is not defined (no ΔT_ad, no volumetric basis, no RCP at low field), and the Dy values at the lowest T are those affected by D-03 only at higher fields (> 15 kOe), not at 10 kOe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,c), Fig. S6 (p. 5; SI p. 4)
- **Would settle it:** ΔSm and ΔT_ad at identical temperatures and low fields, per kg and per volume.
- **Summary:** Dy has the larger ΔSm per kg near 2.5-3 K at ≤ 10 kOe; "better" is not defined.

### D-13: Ho3+ "frequently exhibits a singlet ground state"

**Check.** Offered, with ref. [31], as the reason for the Dy-Ho difference. No heat-capacity or neutron evidence on these compounds is shown. Internal tension: a singlet ground state has no zero-field entropy to remove, yet the Ho sample reaches 0.95 R ln 2 (D-05) and the paper in the same paragraph treats both as at the "doublet limit". Ho at 7.3 μB (C-03) exceeds the Ising-doublet powder scale of 5 μB, so no simple doublet fits Ho either; a low-lying quasi-doublet would fit both statements but is not shown. Ref. [31] is a study of DyV6Sn6 and HoV6Sn6 kagome metals (record only, C-011), a different system with no obvious bearing on the CEF scheme of an oxide borate; its text could not be opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D (p. 6); D-05; C-03; C-011
- **Would settle it:** low-T heat capacity or INS on the Ho compound.
- **Summary:** A singlet Ho ground state is asserted from a different compound and sits poorly with 0.95 R ln 2.

### D-14: Doublet limit R ln 2 = 5.763 J mol-1 K-1 (7.67 J kg-1 K-1)

**Check.** R ln 2 = 8.314 × 0.6931 = 5.763 J mol-1 K-1. Per kg: 5.763/0.7509 = 7.67 J kg-1 K-1 for Ba3Dy(BO3)3 (M = 3 × 137.33 + 162.50 + 3 × 10.81 + 9 × 16.00 = 750.9 g/mol) and 5.763/0.7533 = 7.65 for Ba3Ho(BO3)3. The numbers are right. As a cap on ΔSm it holds for T well below the first excited CEF level, which the paper asserts ("excitation gap vastly exceeds laboratory Zeeman energies") without measurement and which sits uneasily with its own statement that the magnetization deviates from H/T scaling up to 20 K because of CEF (C-01). For the Er analogue the heat-capacity entropy shows a plateau at 4/3 R ln 2 near 10 K (C-001), i.e. above R ln 2 in the same temperature range as the ΔSm peaks here (≈ 15 K), so the cap is not safe at 15 K. "Polycrystalline averaging and magnetic frustration" as the cause of values below the cap is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D (p. 6); recomputation; C-001
- **Would settle it:** heat capacity giving the entropy at 15 K.
- **Summary:** The R ln 2 numbers are right; the cap's validity at 15 K is not shown.

## Group D summary

- Verdicts: 1 Supported, 9 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05, D-06, D-10
- Registry changes made in this phase: none
