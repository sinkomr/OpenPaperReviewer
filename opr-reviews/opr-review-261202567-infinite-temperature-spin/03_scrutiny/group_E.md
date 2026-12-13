# Group E: Local autocorrelations and transport

Re-read: main p. 4-5, Eq. (2), Fig. 3 (rendered at 250 dpi), SM V, SM VI (Figs. 9-16, Eqs. 65-68), SM VII (Fig. 17). References [26], [12], [60] read in full (04_references/).

Values read from the rendered figures (approximate). Dilute control L3 (SM Fig. 13): C^XX falls to ~0 by ~0.5 µs; C^ZZ falls to a plateau of ~0.15 by ~1.5 µs and stays there to 4 µs. Spin-locking (dynamic disorder) envelope (SM Fig. 16): L3 ~0.5 at 2-4 µs; H3 ~0.2 from ~1 µs on. H3 C^ZZ (Fig. 3c,d): ~0.8 at 70 ns, ~0.1 at 0.6 µs, ~0.02-0.03 at 2 µs, ~0.01 at 3 µs. H2 C^ZZ (Fig. 3d): ~0.5 at 150 ns, ~0.25 at 0.7 µs, ~0.15 at 2 µs, ~0.12 at 3 µs. No error bars on Fig. 3(c,d) or SM Figs. 14(b), 15(b).

### E-01: Disorder winding isolates local infinite-temperature autocorrelations

**Check.** SM V derives the cancellation of cross-site terms for uniformly random phases, following Ref. [26] [C-002], which introduced and validated the method. The conditions are checked for H3: W ≈ 2π×25 MHz gives Wτ_wind ≈ 5.5 rad at τ_wind = 35 ns, and T2* (~10 ns) < 35 ns < echo T2 (~70 ns) (SM VI.A); Fig. 3(b) shows the echo revival at τ_unwind = τ_wind in H2. Pulse errors mix in other components; the paper corrects for them with computed coefficients (Eqs. 65-68). The same W and window are assumed for H2 without a separate check (P-47).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Dynamic disorder causes only minor extra decay

**Claim (verbatim).** "This observation indicates that dynamic fluctuations induce only minor additional decay, supporting the assumption that the disorder is predominantly quasi-static on the timescale of the experiment." (SM VI.B)

**Internal evidence.** For L3 the normalized spin-locking signal stays ~0.5 or above to 4 µs (SM Figs. 11, 16), which fits the claim. For H3 the same measurement decays to ~0.2 within ~1 µs (SM Fig. 16), and the paper itself says this suggests "additional dynamic noise sources". No spin-locking measurement is shown for H2. The statement is therefore true of the dilute sample but not of the dense samples whose transport is analysed.

**Literature.** Method from Ref. [25] [C-007] (record matches; not opened, unverified); not needed for the verdict, which rests on the paper's own figures.

**Alternatives.** Not applicable.

**Standard practice.** P-29: decoherence time scales should be given for each sample next to the protocol duration.

**Strongest reading.** In the dilute sample, imperfect unwinding from dynamic disorder is a minor effect over 4 µs; in H3 it is a large effect, and in H2 it was not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Figs. 11, 16
- **Would settle it:** the disorder-winding spin-locking measurement on H2.

### E-03: C^ZZ decays more slowly than C^XX in H3

**Check.** Fig. 3(c) and SM Fig. 14(b): at 1-2 µs C^ZZ is ~0.03-0.05 while C^XX is ~0.003-0.01, a difference far larger than the visible point scatter. The observation stands; what it means is E-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Local autocorrelations distinguish transport of S^z from decay of transverse components

**Claim (verbatim).** "Our measurements of the local autocorrelations distinguish transport of the conserved component of the spin magnetization from the decay of the transverse components." (Abstract)

**Internal evidence.** The C^ZZ > C^XX hierarchy in H3 (E-03) is presented as the diagnostic. But the dilute control L3, where the paper says interaction dynamics are negligible, already shows the same hierarchy: C^XX vanishes by ~0.5 µs while C^ZZ holds at ~0.15 (SM Fig. 13). So the hierarchy alone does not indicate transport. What does indicate it is that H3's C^ZZ falls far below the L3 plateau (~0.01 at 3 µs vs ~0.15), and that a multiplicative model C1·C2·C3 (pulse errors × measured dynamic-disorder envelope × DTWA autocorrelation at the XY-8-derived density) reproduces H3 (SM Fig. 14). Reading the figures: C1 (L3 C^ZZ ÷ L3 envelope ≈ 0.3) times the H3 envelope (~0.2) gives ~0.06 at late times, leaving a factor of ~3-6 for the interaction part C3, against a total decay of ~100. The transport signal is thus a minority factor, separated from the extrinsic decay only by assuming the channels multiply independently; no uncertainties or goodness-of-fit are given.

**Literature.** Method of Ref. [26] [C-002]; transport framing of Ref. [12] [C-003].

**Alternatives.** Extra extrinsic decay in dense samples (dynamic noise from impurities or off-resonant spins, which the paper observes in H3) would reduce C^ZZ without transport; T1 relaxation over 3 µs is not separately listed (P-29).

**Standard practice.** P-6, P-27, P-41: the dilute control is the right control and is shown; what is missing is a quantitative separation with uncertainties, and the same control set for H2.

**Strongest reading.** In H3, the extracted local C^ZZ decays more slowly than C^XX and well below what the dilute control shows, and a model combining independently characterised extrinsic decays with interaction-driven DTWA dynamics reproduces it. The hierarchy itself is not a signature of transport, since the non-interacting control shows it too.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 13, SM Fig. 14, SM Fig. 16, Fig. 3(c)
- **Would settle it:** C^ZZ(H3)/[C1·C2] with propagated uncertainties, shown against DTWA C3, so the interaction-driven part is displayed directly.

### E-05: Consistent with spin diffusion

**Claim (verbatim).** "The conserved S^z density relaxes more slowly than the transverse S^x spin components, consistent with spin diffusion" (main p. 2)

**Internal evidence.** The first half is E-03. For the second half, the paper's own DTWA (SM Fig. 17; main p. 5) shows that diffusive power laws appear only at times far beyond the measured window (≤ 3-4 µs). The non-interacting control also shows S^z outliving S^x (SM Fig. 13). Slower relaxation of a conserved component follows from conservation alone and does not discriminate diffusion from any other form of transport.

**Literature.** Diffusion is expected only after local equilibration [C-003].

**Alternatives.** Pre-asymptotic, non-diffusive relaxation (the paper's own DTWA says this is the regime measured).

**Standard practice.** P-48: transport-type language is normally tied to an observed power law or scaling in the hydrodynamic regime.

**Strongest reading.** S^z relaxes more slowly than S^x, as conservation of total S^z implies; nothing in the data tests diffusion.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: main p. 5, SM Fig. 17, SM Fig. 13
- **Would settle it:** measurements extending into the window where DTWA predicts t^(−d/2), or an observable sensitive to the transport exponent.

### E-06: C^ZZ decays more slowly in H2 than in H3

**Check.** Fig. 3(d): at 2 µs C^ZZ is ~0.15 in H2 against ~0.02 in H3, a factor ~7, larger than the visible scatter of either set. No error bars are drawn, and H2 has about 15 points with more scatter. The observation stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: Transport substantially slower in 2D than in 3D

**Claim (verbatim).** "The transport is substantially slower in two-dimensional flakes than in three-dimensional ensembles." (Abstract)

**Internal evidence.** The evidence is E-06. Three things limit it. (i) Extrinsic decay differs between the samples: H3 has strong dynamic noise (envelope ~0.2, SM Fig. 16), while for H2 no envelope is shown (E-02). Part of H3's faster decay is therefore extrinsic, and the extrinsic part of H2 is unknown. (ii) H2's C^ZZ (~0.12 at 3 µs) is close to the non-interacting L3 C^ZZ (~0.15 plateau, SM Fig. 13); without error bars, how much of H2's decay is interaction-driven at all cannot be read from the data. (iii) H2 and H3 are compared at the same volumetric density, so the thin flake has fewer neighbours and weaker typical coupling (its XY-8 T2 is 470 vs 210 ns); slower decay in absolute time is expected from this alone, which the claim's wording allows but which is not a property of transport per se (P-49). The DTWA curves with modelled extrinsic decays do follow both data sets (Fig. 3d).

**Literature.** The t^(−d/2) law [C-003] applies only at late times (E-08).

**Alternatives.** Different extrinsic decay; weaker coupling per spin.

**Standard practice.** P-8, P-29, P-48, P-49: the comparison needs the same extrinsic characterisation on both samples and uncertainties on the extracted correlators.

**Strongest reading.** In the 3 nm flake, the extracted local S^z autocorrelation decays more slowly than in the 70 nm flake at the same fluence, and the paper's model reproduces both; how much of the difference is slower interaction-driven transport, rather than smaller extrinsic decay, is not separated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d), SM Figs. 13, 15, 16, Table I
- **Would settle it:** the spin-locking envelope for H2 and error bars on both C^ZZ curves, with C^ZZ/(C1·C2) compared between H2 and H3.

### E-08: Consistent with t^(−d/2) diffusion being slower in 2D

**Claim (verbatim).** "This is consistent with the fact that conventional spin diffusion predicts C^ZZ(t) ∝ t^{−d/2}, corresponding to a slower decay in 2D than in 3D [12]." (main p. 5)

**Internal evidence.** The next sentences state that disorder delays the asymptotic regime beyond the experimental window (SM Fig. 17). The t^(−d/2) law therefore does not describe the data being compared.

**Literature.** Ref. [12] [C-003] states the law for late times after local equilibration, and observed it in 3D for over a decade after ~12 µs; it supports the law, not its use in a pre-asymptotic window.

**Alternatives.** Weaker coupling in the thin flake gives slower decay without reference to the asymptotic exponent.

**Strongest reading.** Both the measured pre-asymptotic decay and the asymptotic diffusive law are slower in 2D; the data do not test the law.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: main p. 5, SM Fig. 17; C-003
- **Would settle it:** data in the window where the paper's DTWA shows power-law tails.

### E-09: Diffusive power laws only at t ≳ 100 µs

**Claim (verbatim).** "our DTWA simulations recover the expected diffusive power-laws only at times t ≳ 100 µs, beyond the experimentally accessible evolution times for both H2 and H3 [42]." (main p. 5)

**Internal evidence.** SM Fig. 17(b) (H2) shows the t^(−1) guide from ~300 µs; SM Fig. 17(a) (H3) shows the t^(−3/2) guide from ~10-20 µs and the curve meeting it by ~30 µs, earlier than 100 µs. Both are beyond the ~3-4 µs measured window, so the conclusion holds; the quoted onset is too late for H3. Convergence of the ~1000-spin runs is asserted, not shown (P-42).

**Strongest reading.** The DTWA tails appear at ≳ 20-30 µs (H3) and ≳ 300 µs (H2), both beyond the experimental window.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 17
- **Would settle it:** the fitted onset times of the power laws for both geometries.

### E-10: Disorder lets strong clusters retain memory

**Check.** Ref. [12] [C-003] reports that relaxation in disordered 3D dipolar ensembles "can occur anomalously slowly" and that disorder gives a distribution of local diffusion coefficients, which supports the hedged statement. The co-cited Ref. [60] [C-005] treats clean integrable systems and does not discuss disorder; it does not support this sentence (citation-form issue).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-11: Model agreement demonstrates interaction-driven transport is captured

**Claim (verbatim).** "The decay profile is then modeled as C(t) = C1(t) C2(t) C3(t), which also agrees well with the experimental results [Fig. 14]. This agreement demonstrates that the measured signals capture the local spin autocorrelation associated with interaction-driven transport dynamics." (SM VI.C.3)

**Internal evidence.** SM Fig. 14(b) shows the dashed model following the H3 points for C^XX and C^ZZ. C1 uses Gaussian broadening from ODMR, C2 is a stretched-exponential fit to the H3 spin-locking data, and C3 is DTWA at the D-01 density, so no parameter appears to be fitted to the C^ZZ data, which is a strength. But the agreement is shown by eye only, with no error bars, residuals or a comparison with C1·C2 alone; since C1·C2 already accounts for most of the decay (E-04), agreement does not by itself show that the C3 factor is needed or correct. The independence of the three channels is assumed.

**Alternatives.** Any additional extrinsic decay of comparable size would be indistinguishable from C3.

**Standard practice.** P-28, P-41: compare data with the model with and without the term in question, with uncertainties.

**Strongest reading.** A parameter-free multiplicative model including DTWA interaction dynamics is consistent with the H3 data; that the interaction term is required is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Figs. 13, 14, 16
- **Would settle it:** overlay C1·C2 alone on SM Fig. 14(b) with error bars on the data.

## Group E summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07 (F-01)
- Registry changes made in this phase: E-05 headline changed from yes to no (the abstract and title do not rest on diffusion)
