# Group C: Critical fields and derived lengths

### C-01: H_c1(0)

**Claim (verbatim).** "Data were fitted using Eq. (2), resulting in an extrapolated value of Hc1 (0) = 5.76(6) mT." (§III.b)

**Internal evidence.** Points cover only t = 0.79-1.0 (Fig. 2(c)), so H_c1(0) is 2.5 times the largest measured value. The ±1% uncertainty is that of a one-parameter fit with the form and T_c fixed. No demagnetization correction or deviation criterion is given. The resulting λ and H_c disagree with other numbers in the paper (C-07, E-05).

**Literature.** None needed.

**Alternatives.** With pinning, the first visible departure from linearity lies above the true first-penetration field, which would raise H_c1.

**Standard practice.** Data to lower t, a stated criterion, demagnetization factor (P-11, P-13).

**Strongest reading.** A fit value of order 6 mT, with a systematic uncertainty much larger than quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** M-H data well below 1 K with a stated criterion and demagnetization correction.
- **Summary:** Long extrapolation with an unrealistic uncertainty.

### C-02: H_c2(0) from magnetization

**Claim (verbatim).** "the upper critical field Hc2 (0) is estimated to be 3.79(8) T from magnetization" (§III.b)

**Internal evidence.** The magnetization points in Fig. 2(d) lie at t ≥ 0.925 and H ≤ 0.3 T. The value at t = 0 is 13 times the largest measured field and comes from the form (1-t²)/(1+t²).

**Literature.** The WHH construction from the initial slope [C-003 applies the same GL form] gives 0.693 × 3.9 T ≈ 2.7 T from the same points (coordinates taken from the figure's vector graphics; subsets give 2.5-3.1 T).

**Alternatives.** Other forms give other extrapolations; the spread between 2.7 T and 3.8 T is larger than ±0.08 T.

**Standard practice.** Data down to low t, or the model dependence stated (P-17).

**Strongest reading.** H_c2(0) is a few tesla; 3.8 T is one model-dependent extrapolation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** M(T) or C(T) transitions at several fields up to a few tesla, down to below 0.5 K.
- **Summary:** Extrapolated from t ≥ 0.93; model uncertainty not included.

### C-03: H_c2(0) from resistivity

**Claim (verbatim).** "and 5.57(8) T from resistivity measurements." (§III.b)

**Internal evidence.** The points reach t = 0.71 and 1.75 T. They are normalized to the resistive transition (about 2.9-3.1 K), which the paper says may be filamentary (B-03). The value therefore describes that path, not the bulk. The criterion used on the broadening curves is not stated.

**Literature.** Filaments can have a higher critical field than the bulk [C-006].

**Alternatives.** Filamentary or minority-phase superconductivity.

**Standard practice.** Stated criterion; bulk probe for bulk H_c2 (P-11, P-17).

**Strongest reading.** The resistive onset field of the highest-T_c path extrapolates to roughly 4-6 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), §III.b
- **Would settle it:** Bulk-probe H_c2(T) down to low temperature.
- **Summary:** Belongs to a transition the paper calls possibly filamentary.

### C-04: coherence length

**Check.** sqrt(2.07e-15 / (2π × 3.79)) = 93 Å. It inherits the uncertainty of C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra from H_c2 = 3.79 T.

### C-05: GL penetration depth from H_c1

**Claim (verbatim).** "At zero temperature, the GL penetration depth, λGL (0), is calculated to be 3238(103) Å." (§III.b)

**Internal evidence.** Eq. 5 with 5.76 mT and 93 Å does give 3238 Å. The value is 0.57 of the µSR λ. A dirty-limit estimate from the paper's own n, m*, ρ0 and ξ0/l, λ = sqrt(m*/(μ0 n e²)) × sqrt(1+ξ0/l) = 86 nm × 5.8 ≈ 500 nm, agrees with µSR and not with this value. The dirty-limit form λ = sqrt(ħρ0/(π μ0 Δ0)), which does not use n, gives about 490 nm.

**Literature.** None needed.

**Alternatives.** An overestimated H_c1 (C-01).

**Standard practice.** Cross-check independent estimates (P-8).

**Strongest reading.** The algebra is right; the number is probably too small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Eqs. 5, 20-22, §III.c
- **Would settle it:** An H_c1 measurement free of pinning effects.
- **Summary:** Inconsistent with µSR and with the paper's transport estimate.

### C-06: type-II

**Check.** κ is 35 from these inputs (3238/93 = 34.8, quoted 34) and about 60 with the µSR λ; both are far above 0.71.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** κ is far above the type-II boundary for any of the values.

### C-07: thermodynamic critical field

**Claim (verbatim).** "resulting in Hc (0) = 78(7) mT." (§III.b)

**Internal evidence.** The arithmetic is right. But γ_n = 7.51 mJ mol⁻¹ K⁻² (molar volume 9.89 cm³) and T_c = 2.33 K give, for the weak-coupling s-wave gap the paper finds, μ0H_c = sqrt(2 μ0 × 0.236 γ_v T_c²) = 49.5 mT. The µSR λ = 572 nm with ξ = 93 Å gives Φ0/(2√2 π λ ξ) = 44 mT. Both are far below 78 mT.

**Literature.** The relation H_c1 H_c2 = H_c² ln κ is used as in [C-011].

**Alternatives.** An overestimated H_c1 (C-01).

**Standard practice.** Check against the condensation energy (P-4, P-8).

**Strongest reading.** H_c is about 45-50 mT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Eqs. 8, 14-16; §III.b
- **Would settle it:** The entropy integral of the specific heat across a complete transition.
- **Summary:** γ_n, T_c and µSR each imply about 45-50 mT.

### C-08: Ginzburg number

**Claim (verbatim).** "the Ginzburg number was calculated as Gi = 2.08(2)×10−7, which is comparable to the typical values observed in low-temperature superconductors (≃ 10−8) that indicate weak thermal fluctuations" (§III.b)

**Internal evidence.** Eq. 7 reproduces 2.1 × 10⁻⁷ if H_c is read as μ0H_c. Gi ∝ H_c⁻⁴ ξ⁻⁶, so H_c = 78(7) mT alone gives a 36% uncertainty, not 1%. With H_c = 49.5 mT, Gi ≈ 1.3 × 10⁻⁶.

**Literature.** Not needed for the conclusion.

**Alternatives.** None.

**Standard practice.** Propagate uncertainties (P-13).

**Strongest reading.** Gi is between 10⁻⁷ and a few 10⁻⁶; fluctuations are weak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Eq. 7
- **Would settle it:** Recompute with a consistent H_c and propagated uncertainty.
- **Summary:** Conclusion holds; value and uncertainty do not.

### C-09: WHH orbital field

**Claim (verbatim).** "Hc2 (orb), it is evaluated to be 2.15(6) T." (§III.b)

**Internal evidence.** The text uses "T_c dH_c2/dT = -3.10(6) T". The data in Fig. 2(d), read from the vector graphics, give a larger slope: a line through the resistivity points above 0.1 T gives T_c dH_c2/dT ≈ -6.1 T (orbital field 4.2 T); all magnetization points give -3.9 T (2.7 T), and subsets of them -3.6 to -4.5 T; the plotted GL curves have initial slopes -5.57 and -3.79 T (3.9 and 2.6 T). None gives -3.10 T. Both fitted H_c2(0) values also exceed 2.15 T by factors of 1.8 and 2.6, which a single-band orbital limit does not allow.

**Literature.** The same WHH relation and 0.693 are used in [C-001].

**Alternatives.** A slope taken from a data set or fit range not shown; positive curvature is absent from the GL fits used.

**Standard practice.** Show the fitted slope and range (P-17).

**Strongest reading.** From the plotted data the orbital field is about 2.6-4.2 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Eq. 6
- **Would settle it:** The linear fit near T_c that gave -3.10 T.
- **Summary:** The slope used is not that of the plotted data.

### C-10: orbital pair breaking, Pauli negligible

**Claim (verbatim).** "This value being less than unity indicates that the dominant pair-breaking mechanism is the orbital effect, with a negligible influence from the Pauli paramagnetic effect." (§III.b)

**Internal evidence.** The bulk H_c2(0) = 3.79 T is 88% of the quoted Pauli field 4.33 T, and the conclusion says both values "approach the Pauli limit". With orbital fields from the Fig. 2(d) slopes, α_M = √2 × H_orb/H_P is about 0.9 (magnetization) and 1.1 (resistivity, with H_P = 1.86 × 2.94 = 5.47 T). Even α_M = 0.70 would reduce H_c2 by 1/sqrt(1+α²) = 0.82 without spin-orbit scattering.

**Literature.** WHH include spin paramagnetism and spin-orbit scattering, which counteracts the paramagnetic limiting [C-013, abstract].

**Alternatives.** The authors could reply that spin-orbit scattering from Ta (§IV) suppresses paramagnetic limiting. That could make the claim true, but no scattering rate is fitted, and α_M < 1 does not show it.

**Standard practice.** Full WHH fit with α_M and λ_so (P-10, P-17).

**Strongest reading.** Orbital and paramagnetic effects are of comparable size unless spin-orbit scattering is strong.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §III.b, Fig. 2(d), §IV; C-013
- **Would settle it:** H_c2(T) to low temperature with a WHH fit.
- **Summary:** α_M near or below 1 does not make Pauli limiting negligible; the plotted slopes give α_M near 1.

### C-11: high H_c2 approaching the Pauli limit

**Claim (verbatim).** "the upper critical fields derived from both magnetization and resistivity measurements are relatively high and approach the Pauli limit." (§IV)

**Internal evidence.** 5.57 T (resistive) is compared with a Pauli field computed from the bulk T_c. With the resistive T_c the limit is 5.47 T, so each value taken with its own T_c is still near a Pauli field and the word "approach" survives for the plotted fits. The bulk value rests on a long extrapolation (C-02).

**Literature.** Cr-bearing HEAs with H_c2 near the Pauli value are reported [C-003]; TiVNbTa has 5.9 T at T_c 4.65 K, well below its limit [C-001].

**Alternatives.** Filamentary path for the resistive value.

**Standard practice.** Same T_c for field and limit (P-10).

**Strongest reading.** A model extrapolation from near T_c suggests a bulk H_c2(0) of 2.7-3.8 T, 60-90% of the Pauli field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-03
- **Basis:** paper: Fig. 2(d), §III.b
- **Would settle it:** Low-temperature bulk H_c2.
- **Summary:** Rests on long, model-dependent extrapolation; the resistive value belongs to a possibly filamentary path.

### C-12: proposed cause of the enhancement

**Claim (verbatim).** "This enhancement may be attributed to the strong disorder inherent to HEAs and spin-orbit interaction from heavy element Ta" (§IV)

**Internal evidence.** None beyond ρ0; no spin-orbit scattering rate is fitted and no comparison sample is used.

**Literature.** Disorder raising orbital H_c2 is established in general; not sourced here.

**Alternatives.** No enhancement at all relative to the extrapolation uncertainty.

**Standard practice.** Fit λ_so (P-7). The paper calls for further work.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §IV
- **Would settle it:** WHH fit with spin-orbit term over the full temperature range.
- **Summary:** Hedged suggestion with no test.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-05
- Registry changes made in this phase: none
