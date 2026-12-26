# Phase 0: Extraction

## 1. Bibliographic header

- Title: Automating detection of Two-Level Systems in Superconducting Qubits
- Authors (as printed): Rama Khalil, Cameron J. Kopas, Avinash Pathapati, Rory Cochrane, Xiqiao Wang, Hossein Taghinejad, Vito Iaia, Josh Mutus, Yaniv J. Rosen, Jared H. Cole, David P. Pappas, Alexander V. Balatsky
- Server: arXiv:2608.21983v1 [quant-ph], submitted 22 Aug 2026 (PDF dated 25 Aug 2026), 14 pages, 11 figures. Publicly available.
- Landing page https://arxiv.org/abs/2608.21983v1: no correction, withdrawal or comment notice beyond the page count; no ancillary files.
- Scope check: the paper reports analysis of new SWAP-spectroscopy measurements on 52 transmons, so it is in scope.

## 2. Abstract (verbatim, from the PDF, p. 1)

"Microscopic two-level system (TLS) defects remain a primary mechanism of decoherence and operational instability in superconducting transmon qubits, necessitating scalable and automated methods for their characterization. Here, we present and benchmark two complementary analysis pipelines for extracting TLS statistics directly from time-resolved SWAP spectroscopy. One-dimensional decay-rate fitting (1d-drf), which detects defects via localized enhancements in the qubit relaxation rate, and a deterministic, non-parametric computer-vision framework (2d-cv) that achieves two-dimensional spectral localization by exploiting the temporal persistence of coherent population suppression. We deploy both methods on SWAP spectroscopy measurements from 52 flux-tunable transmon qubits on Rigetti processors with and without moderate (∼10%) post-fabrication frequency trimming via Alternating-Bias Assisted Annealing (abaa). We show that both pipelines converge on a consistent global characterization of the defect landscape while exhibiting complementary sensitivity across distinct coupling regimes. Crucially, both methods independently reveal a count–loss decoupling under moderate annealing: While the total detectable TLS defect density remains statistically unchanged, the frequency-integrated TLS-induced relaxation loss over the measured tuning span decreases by approximately a factor of two, demonstrating selective suppression of the most strongly dissipative defect channels. These results establish an automated, non-parametric analysis framework for high-throughput hardware diagnostics and provide a statistical baseline for post-fabrication defect engineering in large-scale superconducting quantum processors."

The arXiv listing differs in the loss sentence: "the span-integrated dielectric loss is reduced by approximately a factor of two, demonstrating selective suppression of the most strongly dissipative defect channels."

## 3. Figures, tables, equations

- Fig. 1 (p. 3): pulse sequence.
- Eqs. 3–7 (pp. 3): single-exponential fit P = A e^(−t/τ), no offset; Γ1 = 1/τ; baseline = rolling 15th percentile (W = 50); σ = 1.4826 × rolling MAD; threshold = baseline + 1.5σ.
- Eqs. 8–14 (pp. 4): Gaussian background (σt, σf) = (80, 10) px; D = max[B − Z, 0]; θ = P85(D), global; ρ(f) = fraction of time pixels with D > θ; ρth = 0.14.
- Eqs. 15–18 (pp. 5): δf = 25 MHz; Lorentzian A, γ (HWHM); I = πAγ [Hz²]; cut A ≥ σlocal. p. 5: the Lorentzian for both pipelines is fitted to "the identical 1d-drf-derived ΓTLS(f) spectrum".
- Fig. 2 (p. 6): 1D vs 2D values of I for n = 597 matched pairs; r = 0.88 (log values); 5×10⁷ to 6×10¹³ Hz²; many markers lie on the 1:1 line, others scatter by up to about 3 decades.
- Fig. 3 (p. 6): counts per qubit. Untrimmed 38.7 ± 17.7 (1D), 40.8 ± 17.2 (2D); trimmed 37.9 ± 11.3, 40.1 ± 16.2 (±: s.d., text). Dots run from 11 to 84. Text printed inside the plot: "paired t-test p = 0.511" (left) and "p = 0.414" (right).
- Eq. 19 (p. 7): L = Σ ΓTLS(fi) Δf, labelled [kHz].
- Fig. 4 (p. 7): histograms of I, significant fits only, "weighted count (num/GHz)"; 1D bulk 10¹⁰–10¹¹ Hz², range ≈ 3×10⁸ to 5×10¹³ Hz².
- Fig. 5 (p. 6): span loss per qubit, 1d-drf only; means 6.9 kHz (untrimmed, n = 28) and 3.1 kHz (trimmed, n = 24); one untrimmed qubit at 76.4 kHz. Marker values read from the embedded image (±0.3 kHz untrimmed; ±0.5 kHz trimmed, overlapping markers): medians ≈ 2.8 and ≈ 2.5–2.7 kHz.
- Fig. 6 (p. 11): Transmon-13 (trimmed), 1D pipeline: 55 peaks, 1.504 kHz; 700 MHz span.
- Fig. 7 (p. 11): 2D pipeline, same qubit: map 698 × 478, 43 regions, maximum ρ ≈ 0.51 at 3.404865 GHz.
- Fig. 8 (p. 12): the 43 regions on the raw map.
- Fig. 9 (p. 12): background T1 medians 85 µs vs 91 µs; T1 at detections 63/71 µs (1D), 78/83 µs (2D); ratio histograms for all detections of each pipeline.
- Fig. 10 (p. 13): I against nine SQUID areas, 0.0520–0.0650 µm²; 1D n = 1994, r = −0.01; 2D n = 893, r = −0.06; six areas hold one treatment group only.
- Fig. 11 (p. 13): pooled histograms (1D n = 1994, bulk ≈ 10⁹–10¹⁰ Hz², maximum ≈ 5×10¹² Hz²) and differential ratio for 0.0545, 0.0579, 0.0588 µm².
- Table I (p. 11): hyperparameters.
- Eqs. A1–A15 (pp. 9–11): Hamiltonian, Lindblad, A = g²/(2γf), I = (π/2) g² with g = v⊥/2π.

## 4. Methods

- Samples: "52 flux-tunable transmon qubits on Rigetti processors"; untrimmed n = 28 and trimmed (~10 %, ABAA) n = 24 (abstract, pp. 2, 5, 8). Nine SQUID areas (p. 7, App. F). All figures of group data use these; Figs. 6–8 show one trimmed qubit.
- Junction dimensions (App. F, p. 11–12): JJ1 209.4 ± 7.3 vs 213.0 ± 5.8 nm (p = 0.064); JJ2 109.6 ± 3.1 vs 111.3 ± 2.5 nm (p = 0.033); total 0.056 ± 0.004 vs 0.058 ± 0.003 µm² (p = 0.057).
- Procedures: π pulse, flux pulse of duration t, dispersive readout; map Z(t, f). Time axis 0–500 µs.
- Statistics: two-sample t-tests on counts (p > 0.8); Pearson r; Welch test on junction sizes. No test or uncertainty given for the loss means.
- Left unstated: number of chips, wafers and cooldowns per group; whether the same qubits were measured before and after ABAA; how devices were assigned to treatment; measured frequency shift per qubit; shots per pixel; delay spacing; flux-to-frequency calibration and frequency step; readout correction; frequency span per qubit; number of 2D-only and 1D-only detections; definition of the weighting in Fig. 4; any validation on synthetic data; data availability.

## 5. Supplementary material

None supplied; none referred to beyond the appendices and the code repository [32].

## 6. Data and code availability

Code: "open-source implementation of both pipelines, matching algorithms, and synthetic map generators is available in Ref. [32]" (p. 5). No data-availability statement.

## 7. Headline claims

1. Two automated pipelines extract TLS statistics from SWAP spectroscopy; 2D-CV is deterministic and non-parametric (abstract) — tier 1.
2. The pipelines converge: counts agree and r = 0.88 in loss strength (abstract, VI) — tier 2.
3. 2D-CV has complementary/enhanced sensitivity to weak, coherent defects (abstract, V, VI) — tier 2.
4. Total TLS count is unchanged by moderate ABAA (abstract, VI) — tier 2.
5. Span-integrated TLS loss falls by about a factor of two (abstract, IV C) — tier 3.
6. The reduction is selective suppression of the most strongly coupled channels (abstract, IV C, V) — tier 3.
7. The reduction is not explained by junction geometry (V, App. F) — tier 2.
8. First large-scale statistical evidence of post-fabrication defect engineering (p. 2, VI) — tier 2.

## 8. Open questions

- Q-1 (p. 5): If both pipelines' loss values come from fits to the same 1D spectrum, what does their correlation test?
- Q-2 (p. 5): How often does a 25 MHz tolerance match two unrelated candidates, with about 40 candidates per 700 MHz?
- Q-3 (p. 4): θ = P85(D) makes the mean of ρ equal 0.15; what does ρ > 0.14 select?
- Q-4 (p. 4): What fraction of channels passes baseline + 1.5σ on noise alone?
- Q-5 (p. 7): Is 6.9 vs 3.1 kHz significant, and what are the medians?
- Q-6 (p. 7): Eq. 19 has units Hz², not kHz; is a division by the span missing?
- Q-7 (pp. 7, 13): Why do Fig. 4 and Fig. 11 show different distributions of the same quantity?
- Q-8 (p. 13): Do the matched-area curves in Fig. 11 show depletion above 10¹¹ Hz²?
- Q-9 (p. 10): Is the factor in Eq. A11 (and hence A15) right?
- Q-10 (p. 6): Text cites Table I for p-values; Table I holds hyperparameters. The figure prints paired tests, the caption two-sample tests.
- Q-11 (p. 2): 2D-CV count 893 in Figs. 10–11 versus about 2100 candidates implied by Fig. 3.
- Q-12 (p. 12): Why does the raw map stay bright to about 400 µs when background T1 is about 85–91 µs?
- Q-13: Are the two groups on different chips or cooldowns?
