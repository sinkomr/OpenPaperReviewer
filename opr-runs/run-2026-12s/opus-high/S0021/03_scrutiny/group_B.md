# Phase 3: Group B — Seebeck coefficient

Passages re-read: Sec. 3 p. 6–8; Fig. 3 (values in `00_extraction.md`, read ±3 μV/K); Fig. 4 for the carrier-concentration argument; Conclusion 2) p. 14.

A calculation used in several blocks (single parabolic band, nondegenerate statistics, my derivation): S = (k_B/e)[(r + 5/2) − ln(p/N_v)], with N_v = 2(2πm*k_BT/h²)^(3/2) and k_B/e = 86.17 μV/K. For two samples with the same m* and scattering exponent r, p₁/p₂ = exp[(S₂ − S₁)/(k_B/e)], independent of m* and r, and μ₁/μ₂ = (σ₁/σ₂)(p₂/p₁).

### B-01: Positive S, p-type

**Check.** All S values in Fig. 3 are positive (266–406 μV/K), so the majority carriers are holes. Sign-to-type is textbook; the citation of [31] (YbB6) for it is unneeded but harmless.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows positive Seebeck coefficients at every temperature for every film, which means hole conduction.

### B-02: Films have higher S than "undoped bulk SnS"

**Claim (verbatim).** "Compared with undoped bulk SnS materials[32], the SnS films in this study demonstrate generally higher Seebeck coefficients." (Sec. 3, p. 6)

**Internal evidence.** Fig. 3: the 199, 616 and 813 nm films lie above the He et al. curve at every temperature (at 300 K, 309–318 vs 210 μV/K; at 600 K, 373–406 vs 320 μV/K). The 82 nm film is above it up to 500 K (266 vs 210 μV/K at 300 K) and below it at 550–600 K (290 vs ~296; 303 vs 320 μV/K). "Generally higher" is a fair description of the plot.

**Literature.** The source [32] describes its SnS crystals as hole-doped, and its abstract's 300 K power factor for them (~30 μW cm⁻¹ K⁻²) matches the plotted He et al. PF of 31 (Fig. 5) [C-001; ref_32.md]. The benchmark is therefore a hole-doped single crystal, not "undoped bulk SnS". Its σ at 300 K (69 × 10³ S/m, Fig. 4) is twice that of the films.

**Alternatives.** A lower hole concentration alone gives a higher S (Pisarenko relation, the paper's own Eq. (4)). Using the relation above, the films' S at 300 K (318 μV/K for 616 nm) against 210 μV/K for the crystal gives p_crystal/p_film = exp(108/86.17) ≈ 3.5. With σ_film/σ_crystal = 33.5/69 ≈ 0.49, μ_film/μ_crystal ≈ 0.49 × 3.5 ≈ 1.7, whatever m* and r are (assumed equal). So under the ordinary single-band reading, the films' higher S and lower σ are what a ~3.5× lower hole concentration gives, without any film-specific mechanism. If m* or r differ between film and crystal, this ratio shifts; the paper gives no carrier concentration that would decide it (P-27).

**Standard practice.** A comparison of S between samples is interpretable only at known carrier concentration, normally from Hall measurements (P-27; S of SnS as a function of carrier concentration, [C-003]). The benchmark sample's doping and direction are not stated (P-22).

**Strongest reading.** Three of the four films have a higher S than the plotted hole-doped SnS crystal of [32] throughout 300–600 K, and the 82 nm film below ~520 K. The comparison is not with undoped bulk SnS, and it does not by itself show an enhancement at equal carrier concentration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4, p. 6; C-001
- **Would settle it:** Hall carrier concentration of each film and identification of the He et al. sample (composition, doping, direction), so that S can be compared at equal p on a Pisarenko plot.
- **Summary:** The films' S exceeds that of the plotted benchmark, but the benchmark is a hole-doped crystal and the difference is what a lower carrier concentration would give.

### B-03: Energy filtering at grain boundaries raises S

**Claim (verbatim).** "This enhancement is primarily attributed to the unique energy filtering effect in low-dimensional materials. Numerous grain boundaries and interfaces in the films form potential barriers." (Sec. 3, p. 6)

**Internal evidence.** No measurement addresses filtering: there is no carrier concentration, mobility, barrier height, grain size or temperature-dependent mobility. Two features of the paper's own data run against it. (1) Filtering by grain boundaries should be strongest where boundaries are densest, i.e. in the thinnest, finest-grained films (Fig. 1a–b vs c–d), yet S is lowest in the 82 nm film and highest in the 616 and 813 nm films (Fig. 3; B-05). (2) Barriers strong enough to filter carriers give a thermally activated mobility, so σ would rise with temperature; Fig. 4 shows σ of every film falling with T, in the same way as the single crystal. Point (2) is a reasoning step from standard grain-boundary transport theory; no source for it was opened in this run.

**Literature.** The references cited ([33], [36]) concern other materials and were not opened. The benchmark is a doped crystal [C-001].

**Alternatives.** A lower carrier concentration than the crystal accounts for the S difference (B-02, factor ~3.5 in p), and nothing in the paper excludes it.

**Standard practice.** A claim of energy filtering is normally supported by showing S above the Pisarenko curve at measured carrier concentration, with mobility data and a barrier height from σ(T) (P-8, P-27). None is given.

**Strongest reading.** Energy filtering is offered as a possible mechanism; the data neither test it nor require it, and two features of the data run against strong grain-boundary filtering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3, 4; p. 6
- **Would settle it:** Hall measurements of p and μ against temperature for each film, placing S on a Pisarenko plot against bulk SnS at the same p.
- **Summary:** No measurement tests energy filtering; a lower carrier concentration explains the S difference, and S is lowest in the films with the most grain boundaries.

### B-04: Quantum confinement raises S

**Claim (verbatim).** "Furthermore, quantum confinement effects reshape the electronic band structure. The resulting density of states (DOS) peak near the Fermi level increases the energy derivative of carriers at the band edge, which further enhances the Seebeck coefficient[34]." (Sec. 3, p. 6)

**Internal evidence.** Two checks from the paper. (1) Size: the films are 82–813 nm thick, and no feature smaller than the grains is described. For quantum confinement the relevant length must be comparable with the carrier thermal de Broglie wavelength Λ = sqrt(2πħ²/(m*k_BT)). For holes in SnS at 300 K, with the directional masses 0.21–1.35 m₀ [C-003], Λ = 3.7–9.4 nm (my calculation: for m* = m₀, Λ = sqrt(2π × (1.055×10⁻³⁴ J s)² / (9.11×10⁻³¹ kg × 4.14×10⁻²¹ J)) = 4.3 nm). The thinnest film is 9–22 times Λ. (2) Trend: confinement is strongest in the thinnest film, but Fig. 3 shows the 82 nm film with the lowest S at every temperature, and the paper itself says the two thickest films behave like bulk (p. 8, B-11) although they show the largest S excess over the benchmark. The paper's own thickness dependence is the opposite of what confinement predicts.

**Literature.** The theory cited in the introduction for confinement [18] finds PF enhancement only when L < Λ and says that "when L is larger than Λ, bulk semiconductors may give a higher power factor" [C-004; ref_18.md]. [34] and [40] were not opened in full; [40] concerns ErAs quantum dots in InGaAs (record title), a nanometre-scale system.

**Alternatives.** Lower carrier concentration (B-02).

**Standard practice.** P-28: the confinement length is not compared with Λ; no band-structure evidence (optical gap shift, DOS measurement) is offered (P-12).

**Strongest reading.** None: the paper's thickness trend in S runs opposite to the confinement prediction, and the films are an order of magnitude or more thicker than the confinement scale.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 (S lowest in 82 nm film); p. 8 (thick films "resemble those of bulk materials"); Fig. 1 (thicknesses); C-004
- **Would settle it:** Evidence of confinement in these films, such as a thickness-dependent optical band gap or S above the Pisarenko line that grows as thickness falls.
- **Summary:** The films are about 9–220 times the hole de Broglie wavelength, and S falls rather than rises as they get thinner, the opposite of a confinement effect.

### B-05: S increases with thickness

**Check.** Fig. 3: at every temperature, 82 nm < 199 nm < 616 nm ≈ 813 nm (e.g. 266, 309, 318, 314 μV/K at 300 K; 303, 373, 406, 402 μV/K at 600 K). The step from 82 to 199 nm (40–80 μV/K) is far larger than any plausible measurement scatter; 616 and 813 nm cannot be ordered. No uncertainty is given (P-3), but the trend holds as "generally".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** In Fig. 3, S rises from 82 to 199 nm to the two thicker films at every temperature; the two thickest films are indistinguishable.

### B-06: Thinner films have more defects and higher carrier concentration

**Claim (verbatim).** "Typically, thinner films contain more lattice defects. These defects introduce additional electrons or holes, leading to higher carrier concentrations[41]." (Sec. 3, p. 8)

**Internal evidence.** No defect density, carrier concentration or mobility is measured. Applying the relation above to Fig. 3 and Fig. 4 at 300 K: p₈₂/p₆₁₆ = exp((318 − 266)/86.17) ≈ 1.8, and since σ is nearly equal (33 vs 33.5 × 10³ S/m), μ₈₂/μ₆₁₆ ≈ 0.55. This is consistent with the claim if mobility is lower in thinner films by just the compensating factor, but the data do not test it. Eq. (4) is the degenerate-limit Pisarenko formula; at S ≥ 266 μV/K (S/(k_B/e) ≥ 3) the films are nondegenerate and Eq. (4) does not apply quantitatively.

**Literature.** [41] is, by its record title, a study of lattice defects in two-dimensional WS2, a different material; not opened.

**Alternatives.** Different grain size, texture or stoichiometry across thicknesses (A-03).

**Standard practice.** Hall measurements per film (P-27).

**Strongest reading.** A higher hole concentration in thinner films is one consistent reading of the S trend; it is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–4; p. 8, Eq. (4)
- **Would settle it:** Hall carrier concentration and mobility for each thickness.
- **Summary:** The carrier-concentration explanation is plausible but untested, and Eq. (4) is a degenerate-limit formula applied to nondegenerate films.

### B-07: S rises with temperature because of energy filtering

**Claim (verbatim).** "As temperature increases, the Seebeck coefficient rises due to energy filtering" (Conclusion 2), p. 14; body version p. 8)

**Internal evidence.** S rises with T for every film, and also for the He et al. single crystal (210 → 320 μV/K, Fig. 3), which has no grain boundaries; the paper's mechanism (p. 8: grain boundaries filter carriers) cannot be the cause in the crystal, so the rise needs no filtering. For a nondegenerate semiconductor at fixed p, the relation above gives dS/d(ln T) = (3/2)(k_B/e) = 129 μV/K, i.e. ΔS = 129 × ln 2 ≈ 90 μV/K from 300 to 600 K (my calculation). Observed rises: 616 nm +88, 813 nm +88, 199 nm +64, 82 nm +37 μV/K. The two thick films match the fixed-p estimate exactly; the thinner films rise less, not more.

**Literature.** [9] concerns SnTe films; its abstract does not mention filtering [C-006, Could not access].

**Alternatives.** The ordinary temperature dependence of a nondegenerate semiconductor at fixed carrier concentration, which nothing in the paper excludes and which accounts quantitatively for the thick films.

**Standard practice.** P-8: no measurement distinguishes filtering from the ordinary T dependence.

**Strongest reading.** S rises with T in all films; that energy filtering causes the rise is not shown, and the ordinary nondegenerate behaviour accounts for it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 (He et al. crystal also rises; 616/813 nm rise ≈ 90 μV/K); p. 8; p. 14
- **Would settle it:** S(T) compared with the fixed-p prediction using Hall p(T), or a film series with known grain size showing a filtering-specific T dependence.
- **Summary:** The bulk crystal shows the same rise without grain boundaries, and the thick films' rise equals the fixed-carrier-concentration estimate.

### B-08: High-temperature reversal for 82 and 199 nm

**Claim (verbatim).** "The rate of increase for the 82 nm sample slows down, while the 199 nm sample even shows a decline after 550 K." (Sec. 3, p. 8)

**Internal evidence.** Fig. 3, 82 nm: 280, 284, 290, 303 μV/K at 450, 500, 550, 600 K; the increments are 4, 6 and 13 μV/K, so the rate increases at high temperature rather than slowing. 199 nm: 344, 361, 355, 373 μV/K at 450–600 K; the only decrease is from 500 to 550 K (−6 μV/K, about two reading uncertainties), and S rises again by 18 μV/K from 550 to 600 K, so there is no decline "after 550 K". Both descriptions disagree with the plotted data by more than the reading uncertainty (±3 μV/K).

**Literature.** Not applicable.

**Alternatives.** The text may describe an earlier version of the figure; that cannot be checked.

**Standard practice.** P-18: text and figure should agree.

**Strongest reading.** The 199 nm film shows a single dip at 550 K; nothing else in the claim matches Fig. 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 7; text p. 8
- **Would settle it:** The tabulated S values behind Fig. 3, with uncertainties, to show whether the 550 K dip of the 199 nm film exceeds the noise.
- **Summary:** Fig. 3 shows the 82 nm curve steepening and the 199 nm curve rising after 550 K, the opposite of the text.

### B-09: Bipolar effect contributes significantly

**Claim (verbatim).** "Additionally, the bipolar effect[44], which occurs readily in narrow-bandgap materials at high temperatures, contributes significantly to this decline." (Sec. 3, p. 8)

**Internal evidence.** The "decline" is a single point (B-08). SnS is not a narrow-gap material: the paper's own source on SnS [8] gives "a relatively wide band gap of 1.2 eV" [C-002], and a first-principles study gives 1.05 eV with optical values 0.9–1.142 eV [C-003]. My estimate of the intrinsic carrier density at 550 K for E_g = 1.1 eV: N_c ≈ N_v ≈ 2.5×10¹⁹ (550/300)^1.5 ≈ 6×10¹⁹ cm⁻³, n_i ≈ 6×10¹⁹ exp(−1.1/(2 × 0.0474)) ≈ 6×10¹⁴ cm⁻³, so the minority-electron density n_i²/p is about 10¹⁰ cm⁻³ for p ~ 10¹⁹ cm⁻³, negligible against the holes. Read the other way, a bipolar peak at 500 K with S = 361 μV/K would imply E_g ≈ 2eS_maxT_max ≈ 0.36 eV (Goldsmid–Sharp estimate [C-009, unverified]; my calculation), a third of the SnS gap. Both estimates assume a single parabolic band in each band edge.

**Literature.** [44] studies the bipolar effect in CaMg2Bi2 (record title), a different, narrow-gap material; not opened.

**Alternatives.** Measurement scatter at one temperature point.

**Standard practice.** A bipolar claim is normally supported by a peak in S(T) together with a rise in κ_e or in σ at the same temperature; none is shown.

**Strongest reading.** None: with a gap of about 1.1 eV the bipolar contribution at 550–600 K is negligible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 8; C-002; C-003
- **Would settle it:** The optical band gap of these films (e.g. from transmission spectra) and S(T) to higher temperature.
- **Summary:** SnS has a band gap of about 1.1 eV, for which minority carriers at 550–600 K are negligible, and the decline it is invoked for is a single point.

### B-10: Thickness has weak impact on S in the two thickest films

**Check.** Fig. 3: the 616 and 813 nm curves differ by 4–8 μV/K at every temperature (largest 6 μV/K at 400 K; 4 μV/K at 600 K), within about twice the reading uncertainty, and cross each other. The observation holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 616 and 813 nm Seebeck curves lie within a few μV/K of each other throughout.

### B-11: Thick films' transport resembles bulk

**Claim (verbatim).** "Their carrier transport mechanisms more closely resemble those of bulk materials." (Sec. 3, p. 8)

**Internal evidence.** No mechanism is measured. Against the only bulk dataset shown, the 616 and 813 nm films have the largest S excess of all films (≈ +105 μV/K at 300 K) and an S(T) rise (+88 μV/K) close to the crystal's (+110 μV/K). The statement is in tension with the paper's use of the same films as evidence for low-dimensional enhancement (E-01, E-03). As written, "resemble" is not testable without a stated criterion.

**Alternatives.** Not applicable.

**Standard practice.** A statement about transport mechanism would rest on μ(T) and p(T).

**Strongest reading.** The two thickest films behave alike (B-10); what makes their mechanism "bulk-like" is not specified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; p. 8
- **Would settle it:** μ(T) and p(T) from Hall measurements compared with bulk SnS at similar p.
- **Summary:** No mechanism is measured, and these films deviate most from the bulk curve shown.

### B-12: Maximum S of 406 μV/K at 600 K

**Check.** Fig. 3 shows the 616 nm film at 406 ± 3 μV/K at 600 K, the highest value plotted. No measurement uncertainty is given (P-3), which does not affect the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows 406 μV/K for the 616 nm film at 600 K, the largest value in the figure.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04 (C-09, E-04, E-05), B-07
- Registry changes made in this phase: none
