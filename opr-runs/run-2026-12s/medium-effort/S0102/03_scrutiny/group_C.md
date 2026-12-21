# Group C: Ho longitudinal-field µSR and Redfield analysis

### C-01: Incomplete decoupling, finite λ at all fields

**Check.** Figs. 5–7 show spectra and parameters at 25–3000 G. At 5 K the total A1 + A2 rises from ≈ 4.5 % (25 G) to ≈ 9.8 % (3000 G), against ≈ 22 % at high temperature; λ2 falls from ≈ 0.62 to ≈ 0.05 µs⁻¹ (± 0.03) but not to zero. The text says "several kG", while the maximum field in Figs. 5–7 is 3000 G (2000 G in Fig. 8); this is a modest overstatement of the range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Decoupling is partial up to the 3000 G maximum; "several kG" overstates the field range.

### C-02: Incomplete decoupling shows dynamics survive in the ordered phase

**Claim (verbatim).** "The remaining relaxation, therefore, shows that dynamic magnetic fluctuations survive deep inside the ordered phase. This means that the low-temperature state of Ba3 HoRu2 O9 is not uniformly static." (p. 5)

**Internal evidence.** The argument: in a "fully homogeneous static magnetic state, nearly complete decoupling would normally be expected" at "sufficiently high field". Decoupling requires H to exceed the static internal field. The paper's own estimates give fields of ≈ 0.8–1.7 kG (dipole sums, p. 9) and Hloc ≈ 1.4–1.5 kG (Table I), and the Ho moments are 5–10 µB ([18]). ZF asymmetry is ≈ 80 % lost at 2 K (B-03), which indicates fields so large that part of the signal precesses faster than the pulse width allows. A distribution of static fields with a tail above 3 kG (powder-averaged, with Ho 4f moments) leaves part of the asymmetry undecoupled at 3000 G without any dynamics. At 5 K, 55 % of the high-T asymmetry is still unrecovered at 3000 G (9.8 of ≈ 22 %). The authors could reply that their own computed fields (≤ 1678 G, p. 9) and Hloc (≈ 1.4–1.5 kG) lie below 3000 G, so a static state should decouple almost fully; but those are one value per site (no powder-averaged distribution is computed), the Ho moments used are the 8.1 K values rather than the larger 1.5 K ones, and the 55 % still unrecovered is itself direct evidence that part of the sample sees fields at or above the applied field.

Separately, a finite ZF λ2 at 2 K (≈ 0.26–0.4 µs⁻¹, Fig. 3b) is the usual 1/3-tail relaxation in ordered magnets, which has a dynamic origin; so dynamics in the ordered state do exist at that level (also seen in most ordered magnets), but that does not show spatial inhomogeneity.

**Literature.** No source cited for the decoupling criterion (P-26; textbook [C-004] unverified).

**Alternatives.** Static fields above 3 kG; a missing fraction at short times; dynamics of an ordinary 1/3 tail.

**Strongest reading.** Finite longitudinal relaxation survives at 2–10 K, in ZF and under 3 kG; its dynamic origin is plausible; the test cannot tell it from static fields beyond the field range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a, 5, 6, p. 5, p. 9
- **Would settle it:** LF fields to ≥ 1 T at 2 K, or ZF measurement at high time resolution.
- **Summary:** Persistent ZF relaxation at 2 K is real; incomplete decoupling at ≤ 3000 G does not separate dynamics from static fields larger than 3 kG.

### C-03: Redfield parameters

**Claim (verbatim).** "The Redfield analysis clearly reveals (shown in Table 1) that the local field Hloc remains quite large at low temperatures, with values of about 1488 G at 5 K, 1412 G at 10 K, and 1102 G at 30 K." (p. 7)

**Internal evidence.** Recomputed from Eq. 4 with Table I values, using γµ = 2π × 135.5 MHz/T = 0.0851 rad µs⁻¹ G⁻¹ (standard value, established fact; not re-sourced in this run, C-003 unverified):

- ZF limit λ(0) = 2 γµ² Hloc² τc = 2 × (0.0851)² × (1488.2 G)² × 0.0215 µs = 690 µs⁻¹ at 5 K; 362 µs⁻¹ (10 K); 107 µs⁻¹ (30 K); 57 µs⁻¹ (50 K); 47 µs⁻¹ (60 K).
- Fig. 7 shows low-field plateaus of λ2 ≈ 0.62, 0.85, 0.39, 0.31, 0.27 µs⁻¹ (± 0.03) for the same temperatures. The ratio of plotted to computed is 9 × 10⁻⁴ (5 K: 0.62/690) to 6 × 10⁻³ (60 K: 0.27/47).
- Omitting the 2π (γ = 0.01355 µs⁻¹ G⁻¹) gives 17.5 µs⁻¹ (5 K) and 1.2 µs⁻¹ (60 K), still 28 and 4 times the plotted values.
- Solving λ(0) = 0.62 µs⁻¹ for Hloc at 5 K with the table's τc = 0.0215 µs gives Hloc ≈ 45 G.

The half-decoupling field 1/(γµ τc) = 546 G (5 K) … 2216 G (60 K) is consistent with the curves' shape in Fig. 7, so the τc values are plausible; the Hloc values are not consistent with the plotted amplitudes. No uncertainties are given. At 50 and 60 K the curves are set by the last point (3000 G) alone (data flat up to ≈ 1000 G; Fig. 7d,e), so Hloc and τc cannot be fixed separately there.

**Literature.** Eq. 4 is the standard Redfield/Slichter form [36] (not opened).

**Alternatives.** The table may have been computed with a different definition of Hloc or units, or a typographical error. The paper does not say.

**Strongest reading.** λ2(H) decouples with a characteristic scale of order 10³ G; the quoted Hloc and the amplitude of the plotted fits cannot both be right as printed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Table I, Fig. 7a–e
- **Would settle it:** the fit parameters with uncertainties, the γµ and units used, and the fit ranges.
- **Summary:** Eq. 4 with Table I gives λ(0) of 47–690 µs⁻¹; Fig. 7 plots 0.27–0.85 µs⁻¹, which needs Hloc near 45 G at 5 K.

### C-04: Hloc at 50 and 60 K means correlations survive above TN1

**Claim (verbatim).** "Even at 50 and 60 K, the extracted values remain sizeable, around 842 G and 781 G, respectively. This clearly demonstrates that short-range magnetic correlations survive far above the long-range ordering temperature." (p. 7)

**Internal evidence.** The 50 and 60 K values rest on a decoupling seen only at the last field point (Fig. 7d,e), no uncertainties are given, and the values are subject to the amplitude inconsistency of C-03. Table I labels 50 and 60 K as "Paramagnetic". A paramagnet of Ho3+ (J = 8) moments produces relaxation from fluctuating electronic moments without any correlation between moments, with τc set by exchange or spin-lattice processes, so a non-zero Hloc and finite τc are expected in a paramagnet and do not by themselves show correlations. The fitted Hloc decreases from 1488 G (5 K) to 781 G (60 K) smoothly, with no change at 46 K.

**Literature.** [18] (C-002) mentions "short-range magnetic correlation above TN1" in its discussion (as an interpretation of entropy data); this supports the idea, not the Redfield argument.

**Alternatives.** Ordinary paramagnetic relaxation; fit degeneracy.

**Strongest reading.** Finite, field-dependent relaxation exists at 50–60 K with a decoupling scale of ≈ 2000 G; correlations are not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 7d,e, p. 7
- **Would settle it:** the same analysis on a paramagnetic reference, or on Ho data well above 100 K, plus uncertainties on Hloc.
- **Summary:** A finite paramagnetic relaxation and a decoupling seen at one field point do not show correlations.

### C-05: Redfield analysis confirms inhomogeneity

**Claim (verbatim).** "Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity." (Abstract; p. 7)

**Internal evidence.** Eq. 4 describes a single correlation time τc per temperature; the fit to one component (λ2) with one τc cannot demonstrate a distribution of timescales. The other component λ1 is not fitted ("weak and irregular", p. 7), so half of the data are excluded from the analysis, by the paper's own words. "Distributed" timescales are asserted from the existence of two components (B-02), which is not an independent result. "strong local magnetic fields" depends on Hloc whose amplitude does not fit the plotted curves (C-03), and "coexistence" of static and dynamic parts is the interpretation of C-02. The paper's statement "inconsistent with a homogeneous magnetic state" is not tested against a homogeneous model (for example a single-τ model with a stretched exponential or Kubo–Toyabe + dynamics).

**Literature.** [36] gives the formula, not the inference.

**Alternatives.** One site with one τc, plus a second site with different τc, i.e. the two-site case (E-01); a static Gaussian distribution with partial dynamics.

**Strongest reading.** λ2 decreases under LF with a decoupling scale of order 10³ G, consistent with fluctuation times of 5–20 ns; inhomogeneity is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Table I, p. 7, Fig. 7
- **Would settle it:** a model comparison between a single-τ Redfield fit and a distributed-τ one, fitting both components.
- **Summary:** One τc per temperature on one component cannot show distributed timescales; the Hloc values are inconsistent (C-03).

### C-06: A1/A2 covariance does not affect the interpretation

**Claim (verbatim).** "Importantly, our conclusions are based on the temperature dependence of the relaxation rates and local field distributions, which show clear anomalies at the magnetic transitions and remain robust within fitting uncertainties. Thus, the partial covariance between A1 and A2 does not affect the interpretation of the magnetic behavior discussed in this work." (p. 8)

**Internal evidence.** The paper's A1/A2 argument (p. 5, B-07, B-08), the "redistribution of muons among distinct magnetic environments" (p. 8) and the incomplete-decoupling discussion of A1 and A2 vs field (pp. 5–6, Fig. 6) all use amplitudes, so conclusions do depend on them. Fig. 6e (60 K): A1 goes from ≈ 5.3 at 75 G to ≈ 10 ± 4 at 100 G and back to ≈ 5 ± 1 at 500 G, with error bars of ±3–5. No test is shown (for example fits with shared rates, fixed amplitude ratios, or covariance matrices). The "clear anomalies at the magnetic transitions" are in λ(T) at 10 K (B-04); there is no anomaly in λ at 46 K (B-06). "Local field distributions" were not extracted (Hloc is a single parameter per temperature).

**Strongest reading.** The rates peak at 10 K regardless of the amplitude covariance; the amplitude-based statements are not shown to be independent of it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 5, 8, Fig. 3a, Fig. 6e, Fig. 8b
- **Would settle it:** a global fit with constrained amplitude fractions and a covariance matrix.
- **Summary:** The conclusions on pp. 5–6 do use A1/A2; the robustness statement has no test behind it.

*Severity lowered from Major in Phase 7:* the paper states the covariance caveat itself (p. 8), the rate-based conclusion (transition near 10 K, Fig. 3b) stands without the amplitudes, and the amplitude-based conclusions that fail are already rated under B-08.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
