# Group G: Hall effect and the anomalous Hall analysis

Passages re-read: p. 8–10; Fig. 8 cropped at 450–500 dpi (all nine panels); Fig. 7(e)–(h) for ρxx.

Readings and calculations used in several blocks. Fig. 8(h), seven distinguishable points (ρxx in μΩ cm, ρAyx/ρxx): (34.40, −0.01305), (34.45, −0.0129), (34.53, −0.01275), (34.85, −0.01245), (35.62, −0.0108), (36.18, −0.0095), (38.03, −0.00565). A least-squares line through them gives A = −0.0833, B = 2039 S cm⁻¹, reproducing the printed A = −0.083, B = 2036 S cm⁻¹, so the readings are sound. With the paper's σyx = −ρyx/(ρ²yx + ρ²xx) and ρyx ≪ ρxx, the anomalous conductivity implied by a point is −(ρAyx/ρxx)/ρxx: 379 S cm⁻¹ at 34.40 μΩ cm and 149 S cm⁻¹ at 38.03. In the fit, the linear term is −A/ρxx = 2413 S cm⁻¹ at 34.40 μΩ cm and the quadratic term is −B = −2036 S cm⁻¹; their sum is 377 S cm⁻¹. The longitudinal conductivity is 1/(34.4 μΩ cm) = 2.9 × 10⁴ S cm⁻¹. e²/(ha) = 351 S cm⁻¹ for a = 11.03 Å.

### G-01: Irreversible Hall response following the magnetization

**Claim (verbatim).** "shows an irreversible Hall response, closely following the hysteretic magnetization behaviour associated with the field-induced metamagnetic transition" (p. 8; Fig. 8(a), (b))

**Internal evidence.** Fig. 8(a) is the as-measured transverse resistivity at 2 K. It runs from ≈ −3.7 μΩ cm at −9 T to ≈ −8.6 at +9 T, so it has an even-in-field offset of ≈ −6.1 μΩ cm, about 18 % of ρxx: a longitudinal pickup from contact misalignment, which the paper acknowledges in general terms (p. 9). Near the switching fields ρxx changes by ≈ 6 μΩ cm (Fig. 7(e)); 18 % of that is ≈ 1.1 μΩ cm, the size of the dips and steps marked 2 and 4 in Fig. 8(a). So most of the structure near the transitions can be pickup. One feature cannot: at H = 0 the two remanent branches read ≈ −6.6 and ≈ −5.5 μΩ cm, while ρxx is the same in both polarized states, so a Hall signal of ≈ ∓0.55 μΩ cm, odd in M, survives at zero field.

**Literature.** Not applicable.

**Alternatives.** Longitudinal pickup, as above, for everything except the remanent difference.

**Standard practice.** In a hysteretic loop the Hall part is isolated by antisymmetrizing an up-sweep against the down-sweep at −H, which removes pickup at all fields (P-28; reviewer's judgement, no source opened). Raw data are shown (P-9), which allows the check above.

**Strongest reading.** The transverse signal is hysteretic and the two remanent states differ by ≈ 1.1 μΩ cm at H = 0. How closely the Hall part follows M(H) through the transitions cannot be read from data that contain an 18 % longitudinal admixture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8(a), (b); Fig. 7(e)
- **Would settle it:** the 2 and 3 K loops antisymmetrized against the opposite-direction sweep at −H.
- **Summary:** A zero-field Hall difference of about 1.1 μΩ cm between remanent states is real, but the as-measured traces carry a longitudinal pickup of about 18 % of ρxx that accounts for most structure near the transitions.

### G-02: Conventional antisymmetrization cannot be used in the hysteretic range

**Check.** Eq. (5) applied to a single sweep pairs ρyx(+H) with ρyx(−H) taken in different magnetic states when the loop is hysteretic, so it does distort the result, as the paper says. The statement is correct as written. It leaves out the standard remedy of pairing each point with the opposite-direction sweep at −H, which is legitimate because the loop is symmetric under (H, M) → (−H, −M) (Fig. 4(a)); see G-01 and P-28.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Single-sweep antisymmetrization is indeed invalid in a hysteretic loop; the branch-paired form that avoids the problem is not used.

### G-03: Magnetic origin of the anomalous Hall effect

**Check.** Fig. 8(f) overlays the 7 K antisymmetrized ρyx(H) with R0μ0H + RsM built from the measured M(H); the curves coincide over 0–4 T, including the step near 0.7 T. The anomalous part therefore scales with M. R0 and Rs are not reported; from Fig. 8(c) the high-field slope is ≈ −0.22 μΩ cm T⁻¹ (a single-band density of ≈ 2.8 × 10²¹ cm⁻³) and the step ≈ −0.6 μΩ cm. Eq. (6) is the standard form [C-002]. The magnetization and Hall samples may differ in demagnetizing factor, which would shift the step field slightly; no mismatch is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 7 K Hall curve is reproduced by an ordinary term plus a term proportional to the measured magnetization.

### G-04: Anomalous Hall conductivity of 500 S/cm at 2 K

**Claim (verbatim).** "reaches 500 S cm−1, and gradually decreases in magnitude with increasing temperature" (p. 10; Fig. 8(d), (e), (g))

**Internal evidence.** Fig. 8(g) gives 497 S cm⁻¹ at 2 K, obtained as the zero-field intercept of a line fitted to σyx(H) at high field. Reviewer's check of that route: σyx in Fig. 8(d) goes from ≈ 830 at 2 T to ≈ 1520 S cm⁻¹ at 6 T, intercept ≈ 485. An independent estimate from the raw data: the remanent branches of Fig. 8(a) differ by 1.1 ± 0.15 μΩ cm at H = 0, so ρAyx ≈ 0.55 μΩ cm and, with ρxx(H = 0) ≈ 32.6 μΩ cm in the polarized state (Fig. 7(e)), σAyx ≈ 520 ± 70 S cm⁻¹. These agree with 500. The paper's own Fig. 8(h) does not: its 2 K point implies 379 S cm⁻¹, and the "Total" curve of Fig. 8(i) reads ≈ 380. At 25 K panel (g) gives 65 S cm⁻¹ and panels (h), (i) give ≈ 150. The two sets differ by 24 % at 2 K and by a factor of 2.3 at 25 K, well beyond reading uncertainty (P-15). The paper does not say how ρAyx in panel (h) was obtained or at which field ρxx was taken (34.4 μΩ cm corresponds to ≈ 6 T at 2 K, not zero field). ρxx rises by 8 % between 1 and 9 T, so an intercept taken in σyx and one taken in ρyx and divided by a high-field ρ²xx differ systematically. No uncertainty is quoted (P-3).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** One stated extraction, with its uncertainty, used consistently (P-8, P-10).

**Strongest reading.** At 2 K the anomalous Hall conductivity of the polarized state is 380–520 S cm⁻¹ depending on the extraction; it is roughly constant to 10 K and falls above, to 65–150 S cm⁻¹ at 25 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8(a), (d), (g), (h), (i); Fig. 7(e)
- **Would settle it:** a statement of how ρAyx and ρxx in Fig. 8(h) were obtained, and one extraction applied to all panels.
- **Summary:** Fig. 8(g) and the zero-field remanent Hall signal give about 500 S/cm, but Fig. 8(h) and (i) correspond to about 380 S/cm at 2 K and disagree with panel (g) by a factor of 2.3 at 25 K.

### G-05: Quadratic term of about 2000 S/cm

**Claim (verbatim).** "The quadratic contribution reaches a magnitude of ≈ 2000 S cm−1, indicating a substantial contribution from the intrinsic and side jump mechanism." (p. 10; Eq. (7); Fig. 8(h), (i))

**Internal evidence.** B = 2036 S cm⁻¹ is the slope of the line in Fig. 8(h), and the reviewer's fit of the read points reproduces it. Whether that slope measures a scattering-independent conductivity is the question. (1) The points span ρxx = 34.4–38.0 μΩ cm, a 10 % window; four of the seven lie within 0.45 μΩ cm of each other. The slope is carried by the three highest-temperature points: leaving out the last gives B = 1950, the last two 1790, and the four lowest alone give B = 1230 S cm⁻¹ with A = −0.055. The printed ± 40.59 S cm⁻¹ is the statistical error of one line, not the uncertainty of B (P-4, P-10). (2) Temperature is the implicit variable, from 2 to 25 K, and T_N ≈ 19 K lies inside the range. Eq. (7) with constant A and B assumes a constant magnetization. Here the extracted anomalous signal itself falls by a factor of 2.5 to 7.6 across the range (G-04), as the ordered moment at the extrapolated zero field must on approaching and passing T_N. The fit assigns all of that fall to a 10 % rise of ρxx. (3) The inputs to panel (h) disagree with panel (g) (G-04).

**Literature.** [C-002], the paper's [9], describes the same separation done properly: coefficients written as a(M) and b(M), the quantity plotted is ρAH/(M(T)ρxx), and the straight line holds "For T < 0.8TC". [C-003] shows that the plain plot of ρAH against ρxx with temperature as the variable has "fundamental flaws", because phonon and impurity scattering do not contribute to the skew term alike, and that the residual resistivity must enter. The paper cites neither point and normalizes by nothing (P-23, P-24).

**Alternatives.** A constant AHC proportional to M(T), with no ρxx dependence at all, produces a falling |ρAyx/ρxx| against rising ρxx in such a plot, and a straight-line fit to it returns large A and B of opposite sign.

**Standard practice.** Scaling at fixed T ≪ T_N against residual resistivity varied between samples, or M-normalized data restricted to T well below T_N.

**Strongest reading.** A straight line describes seven points in Fig. 8(h) and has slope ≈ 2000 S cm⁻¹. That the slope is an intrinsic-plus-side-jump conductivity is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(g), (h), (i), p. 10; C-002; C-003
- **Would settle it:** the scaling repeated at fixed temperature well below T_N on crystals of different residual resistivity, or with ρAyx normalized by M(T) and limited to T < 10 K.
- **Summary:** The 2000 S/cm slope comes from a 10 % window of ρxx whose lever arm is three points at 15–25 K, across T_N ≈ 19 K, where the magnetization, not ρxx, changes the anomalous signal.

### G-06: Side-jump estimate

**Check.** (e²/ha)(εso/EF) with a = 11.03 Å is 351 S cm⁻¹ × 10⁻² = 3.5 S cm⁻¹, as stated. The expression is in [C-001]: "The side-jump contribution is smaller and of the order of (e2/h)(εSO/EF)". The ratio 10⁻² is an assumed typical value, not a property measured or calculated for this compound, and the estimate inherits that; as an order of magnitude it stands. It says how small the side jump should be, not how large the intrinsic term is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic and the cited expression are right; the 10⁻² ratio is assumed.

### G-07: Skew term of about 2500 S/cm compensating the quadratic term

**Claim (verbatim).** "the contribution of skew scattering reaches ≈ 2500 S cm−1. The skew-scattering and quadratic contributions have opposite signs and largely compensate each other, resulting in a net anomalous Hall conductivity of approximately 500 S cm−1." (p. 10; Fig. 8(h), (i))

**Internal evidence.** From the printed fit, the linear term is |A|/ρxx = 0.083/(34.4 μΩ cm) = 2413 S cm⁻¹ at 2 K, and Fig. 8(i) plots ≈ 2410. The two fitted terms sum to 377 S cm⁻¹, which Fig. 8(i) shows as "Total" ≈ 380, not to the 500 S cm⁻¹ of the text and Fig. 8(g) (P-15, P-16). So the sentence joins the output of the fit to a number the fit does not return. The fit itself is the one examined in G-05.

**Literature.** A linear coefficient of 0.083 is an anomalous Hall angle of 8.3 % from skew scattering alone, at σxx = 2.9 × 10⁴ S cm⁻¹ (ρxx ≈ 34 μΩ cm). [C-001], the paper's [40], states that the intrinsic mechanism dominates when "the resistivity ρxx is larger than (ha/e2)(εSO/EF) ∼ 1-10 µΩ cm", and that the skew contribution "can be larger than e2/h in the superclean case" but decays otherwise. [C-002] places skew dominance at σxx ≳ 10⁶ (Ω cm)⁻¹ and scattering-independent behaviour at 10⁴–10⁶. This sample is 30 times below the skew regime. A skew term of 7 e²/ha here is outside what the paper's own references describe, and the paper does not remark on it (P-14, P-25).

**Alternatives.** The two large opposite terms are what a straight-line fit returns when a quantity that falls for another reason (G-05) is extrapolated over ten times the fitted window to ρxx = 0. Their near-cancellation is then arithmetic.

**Standard practice.** As G-05.

**Strongest reading.** The fit of Eq. (7) returns terms of ≈ +2400 and ≈ −2040 S cm⁻¹ whose sum, ≈ 380 S cm⁻¹, restates the data of Fig. 8(h). Neither a skew contribution of that size nor a physical compensation is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(g), (h), (i), p. 10; C-001; C-002
- **Would settle it:** as G-05; a skew term would show as AHC proportional to σxx across samples of different purity.
- **Summary:** The fitted terms sum to about 380, not 500 S/cm, and a skew-scattering Hall angle of 8 % at ρxx ≈ 34 μΩ cm contradicts the regime picture of the paper's own references.

### G-08: A significant intrinsic contribution is observed

**Claim (verbatim).** "A significant intrinsic contribution to the anomalous Hall conductivity is observed" (Abstract; p. 10; Conclusion)

**Internal evidence.** The claim rests on one analysis: the fit of Eq. (7) in Fig. 8(h), whose quadratic term (G-05) is assigned to intrinsic plus side-jump mechanisms, and the estimate that the side jump is small (G-06). There is no second line of evidence (P-12): no first-principles Hall conductivity, no samples of different purity, no temperature-independent plateau of the total AHC shown against σxx. The fit fails as a measurement of an intrinsic term for the reasons set out in G-05 and G-07: a 10 % lever arm in ρxx; a slope fixed by points at 15–25 K, across T_N ≈ 19 K, where the anomalous signal falls with the magnetization; values of B from 1230 to 2040 S cm⁻¹ depending on which points are kept; inputs that disagree with Fig. 8(g) by 24 % at 2 K and a factor of 2.3 at 25 K; and a companion skew term (Hall angle 8 %) that the paper's own references place far outside this conductivity regime. In the paper's own decomposition the measured AHC has the sign of the "skew" term, so even on its terms the observed effect is not mainly intrinsic.

**Literature.** [C-001] and [C-002] say that at this conductivity scattering-independent mechanisms usually dominate and give e²/ha as their scale, about 10³ Ω⁻¹ cm⁻¹ for a lattice constant near 4 Å. For a = 11.03 Å, e²/ha is 351 S cm⁻¹, and the measured total, 380–520 S cm⁻¹ (G-04), is 1.1–1.5 e²/ha. That makes an intrinsic origin of the whole signal plausible on general grounds. It is an argument from typical behaviour, which the paper does not make and which does not need the fit. [C-003] and [C-002] describe what a valid separation requires (G-05).

**Alternatives.** (1) The entire AHC is scattering-independent and of ordinary size (≈ 400–500 S cm⁻¹), with no large compensating terms. (2) Some mixture. The data cannot tell these apart, nor from the paper's picture.

**Standard practice.** Tier-3 evidence would exclude the ordinary explanations (P-11): scaling against residual resistivity at fixed low temperature, or a calculation. Neither is present (P-23, P-24, P-25).

**Strongest reading.** In the field-polarized state below ≈ 10 K the anomalous Hall conductivity is 380–520 S cm⁻¹, of the order of e²/ha. That statement is F-01 and G-04, not this claim. A separately identified intrinsic contribution, of 2000 S cm⁻¹ or any other size, has not been observed. Because no narrower form of an observed intrinsic contribution is supported by the evidence shown, the headline rule gives Critical.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(g), (h), (i), p. 10; C-001; C-002; C-003
- **Would settle it:** AHC against residual resistivity at fixed T ≪ T_N across crystals of different purity, or a first-principles AHC for the polarized state compared with the measured 380–520 S/cm.
- **Summary:** The only evidence is a two-term fit over a 10 % range of ρxx spanning T_N, whose inputs conflict with Fig. 8(g) and whose terms are implausible for this conductivity; no intrinsic part is isolated.

### G-09: Intrinsic mechanism generated by a topological band structure

**Claim (verbatim).** "The large quadratic contribution is therefore consistent with an intrinsic mechanism generated by the topological band structure." (p. 10; Abstract; Conclusion)

**Internal evidence.** The paper contains no band-structure calculation, no photoemission, no quantum oscillations and no symmetry analysis of band crossings. "The topological band structure" appears for the first time in this sentence, with the definite article, as if established. The abstract's "Berry curvature effects arising from the system's momentum-space topology" and the Conclusion's "suggesting the presence of topological electronic band structure" rest on the same inference: quadratic term large (G-05), side jump small (G-06), therefore intrinsic (G-08), therefore topological.

**Literature.** [C-001] recalls that the intrinsic mechanism was introduced "in a band model for ferromagnetic metals with the spin-orbit interaction" and is enhanced near anti-crossings of spin-orbit-split bands. An intrinsic anomalous Hall effect is thus a general property of spin-polarized bands with spin-orbit coupling; it does not by itself indicate Weyl points or other topological features. The HoAgGe precedent [C-006] supports its Weyl-point reading with calculations, which this paper lacks.

**Alternatives.** An ordinary intrinsic or mixed anomalous Hall effect of a ferromagnetically polarized 4f–conduction-electron system with no topological band feature near the Fermi level. Nothing in the paper excludes it (P-7, P-11).

**Standard practice.** A calculated band structure and Berry-curvature-derived σxy for the polarized state, compared with experiment (P-12).

**Strongest reading.** None beyond G-04: an anomalous Hall conductivity of the order of e²/ha exists. The step to band topology has no evidence, and the step before it (G-08) does not stand.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** G-08
- **Basis:** paper: p. 10; Abstract; Conclusion; C-001
- **Would settle it:** a first-principles band structure and intrinsic AHC for the field-polarized state.
- **Summary:** No band-structure evidence of any kind is presented, and the inference to topology runs through an intrinsic term that is not established.

## Group G summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-04, G-08, G-09
- Registry changes made in this phase: none
