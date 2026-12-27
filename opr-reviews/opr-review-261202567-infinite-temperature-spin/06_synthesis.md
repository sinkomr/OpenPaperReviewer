# Review of "Infinite-Temperature Spin Transport in a Strongly-Interacting Two-Dimensional Ensemble of Color Centers in Hexagonal Boron Nitride"

| | |
|---|---|
| Paper | arXiv:2612.02567, v1 (1 Dec 2026), main text and Supplemental Material in one PDF |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports dense V_B^− ensembles in neutron-irradiated h10B15N, in 3 nm and 30-70 nm flakes, and makes three claims: that XY-8 coherence saturation near 850 ns in dilute samples comes from hyperfine-mediated nuclear dynamics, not dipolar interactions; that the densest 3 nm flake shows dipolar-dominated two-dimensional dynamics, read from a stretch exponent β = 0.69 ± 0.06; and that local spin autocorrelations, extracted by disorder winding, show transport of the conserved S^z component that is slower in 2D than in 3D. The measurements behind each claim are shown and the main observations hold: thin and thick flakes decay differently (C-04), S^z outlives S^x (E-03), and C^ZZ decays more slowly in the thin flake (E-06). The interpretations are stated more strongly than the paper's own Supplement supports. Its model for H2 predicts β ≈ 0.83, not 2/3, and gives dipolar and nuclear decay comparable weight, so "dominated" is not shown (C-05, C-07). Its dilute control shows the C^ZZ > C^XX hierarchy without any interactions (E-04). The 2D-vs-3D transport comparison lacks error bars and an extrinsic-decay characterisation for the 2D sample (E-07). The densities that set the 2D criterion come from a model and carry no uncertainty (D-01). No claim was found Contradicted and none is Critical.

**In plain language.** The authors made very thin flakes of boron nitride containing many magnetic defects and watched how the defects lose their quantum coherence and how magnetization moves between them. In the thinnest, densest flake the loss of coherence has a different shape, as expected if the defects interact in a flat layer. The authors also find that magnetization lingers longer in the thin flake than in a thick one. Both observations are real, but the paper's own calculations show that a second, non-interacting effect is about as large as the interactions, so the evidence for "interaction-dominated, two-dimensional" behaviour and for "slower transport" is weaker than the abstract says.

## 2. What the paper establishes

- **Samples and setup (A-01 to A-03).** 3 nm flakes by AFM; three fluences; partial driving of one hyperfine manifold, quantified by a single-spin pulse simulation (driven fraction 0.34).
- **The 850 ns plateau and the DROID null (B-01, B-02).** Dilute flakes saturate near 850 ns and gain nothing under DROID, while M3 gains (683 vs 388 ns). Saturation alone is therefore not a valid interaction diagnostic in these samples. Two independent model estimates of the hyperfine-mediated limit (0.5 and 0.6-0.9 µs) agree with the plateau in order of magnitude (B-03, B-04).
- **Thickness-dependent decay shape (C-03, C-04, C-08).** At the highest fluence, XY-8 decay is near-exponential in 70 nm and stretched (β ≈ 0.7) in 3 nm, with a 10 nm flake in between. The 3 nm flakes at lower fluence (L2, M2) stay exponential, which is a useful control: thinness alone, or proximity to the substrate, does not produce β < 1.
- **Local autocorrelation measurements (E-01, E-03, E-06).** The disorder-winding protocol is carefully implemented: its conditions are checked for H3, pulse-error mixing is corrected with explicit coefficients, raw C^XY and C^XZ signals are shown, and a dilute control is measured. C^ZZ decays more slowly than C^XX in H3, and more slowly in H2 than in H3.
- **Density discussion (D-04).** The SM compares density methods carefully and shows that a Coulomb-correlated charge model can make ODMR E-splitting densities lower.
- **Simulations.** DTWA convergence in system size is reported, and the C^ZZ model comparison has no parameter fitted to the C^ZZ data (Topic 7).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The stretch exponent does not match the paper's own model, and interactions do not dominate (C-05, C-07, C-02, F-04).** The main text reads β = 0.69 ± 0.06 as "consistent with" the 2D value 2/3 and as "direct evidence" that dynamics "are governed by inter-defect dipolar interactions". SM Fig. 8(b) gives the paper's own prediction for H2. The interaction-only DTWA decay has β = 0.53 (T2 = 1.31 µs); multiplied by the nuclear decay, it gives β = 0.83 (T2 = 0.41 µs). The measured 0.69 is about 2.3 standard deviations from 0.83. By SM Eq. (11), dipolar interactions carry ~45% of H2's decay rate, and SM IV says both processes "are both important". The main text does not mention SM Fig. 8(b). Eq. (1) is imported from Ref. [19] [C-001], which derives β = D/α for probe dephasing in the early-time regime of DEER/Ramsey sequences; other sequences and times give other powers. What stands is a qualitative change of decay shape with thickness at the highest density, consistent with a reduced-dimension dipolar contribution comparable to the nuclear one. To resolve it: fit H2 with the product model (measured nuclear decay × free-β dipolar decay), test the fit window, and repeat on a second 3 nm high-fluence flake.

**M2. The densities that set the 2D criterion are model-derived and carry no uncertainty (D-01, D-02, D-03).** 68 and 27 ppm follow from SM Eq. (11), recomputed here as 68.6 and 26.5 ppm. They depend on a DTWA constant, a simulated driven fraction and a rate-additive nuclear baseline, and none of these carries an uncertainty. The ODMR cross-check uses a donor ratio chosen to agree, so it is not independent. The conventional random-charge model gives 130 and 320 ppm for the same spectra (SM Fig. 7), and at 320 ppm the mean spacing (~3 nm) would equal the flake thickness. The ppm basis (per atom) is not stated. To resolve it: an independent spin count on the bulk crystals and a propagated uncertainty.

**M3. The C^ZZ > C^XX hierarchy is present without interactions; transport is separated from extrinsic decay only by a model (E-04, E-11, E-02).** In the dilute control L3, C^XX vanishes by ~0.5 µs while C^ZZ holds near 0.15 (SM Fig. 13), so the hierarchy is not itself a transport signature. In H3 the interaction-driven factor, inferred through the multiplicative model C1·C2·C3, is a factor of a few against a total decay of ~100. In H3 the dynamic-disorder envelope falls to ~0.2 (SM Fig. 16), contrary to the general statement that dynamic disorder is minor, which was based on L3. The model is shown only by eye, without error bars or a C1·C2-only comparison. To resolve it: plot C^ZZ/(C1·C2) with uncertainties against DTWA.

**M4. Slower transport in 2D is not separated from differences in extrinsic decay (E-07, F-01).** C^ZZ decays more slowly in H2 than in H3 (factor ~7 at 2 µs), but no spin-locking envelope is reported for H2, Fig. 3(d) has no error bars, and H2's C^ZZ (~0.12 at 3 µs) is close to the non-interacting L3 C^ZZ (~0.15). The two samples are also compared at equal volumetric density, so the thin flake has weaker coupling per spin. To resolve it: measure the H2 envelope, add error bars, and compare C^ZZ/(C1·C2) between H2 and H3.

**M5. The nuclear mechanism is plausible but untested by experiment (B-05).** The DROID null shows that saturation is not a sufficient diagnostic. The attribution to hyperfine-mediated nuclear dynamics rests on order-of-magnitude modelling, and no parameter the mechanism predicts the plateau to depend on (Rabi frequency, isotope, field) is varied. To resolve it: measure the plateau against Rabi frequency and compare with the ED.

## 4. Minor and cosmetic points

- "Consistent with spin diffusion" (E-05) and the t^(−d/2) comparison (E-08) are not tested by the data: the paper's own DTWA places diffusive tails far beyond the measured window (SM Fig. 17), and the non-interacting control also shows S^z outliving S^x.
- DTWA tails start at ~20-30 µs for H3 in SM Fig. 17(a), not "t ≳ 100 µs" (E-09); either way, they are beyond the window.
- M2's measured T2 (830 ns) is longer than the paper's own model for a 3 nm, 27 ppm flake (0.61 µs, SM Fig. 8c) (C-06).
- The nuclear correction explains a factor 1.3-1.8 of the density gap to Ref. [51], not all of it (D-05).
- Values that differ between sections: 28 ppm (main p. 4) vs 27 ppm (Table I, SM); driven fraction 3/8 and "26 ppm" (Ref. [57]) vs 0.34 (SM III.A); SM Fig. 7 caption "donor-to-vacancy ratios of 20 and 30" vs text N_D/N_VB ≈ 0.04; flux "approximately 10^12" n cm^-2 s^-1 vs fluences that imply ~3.9e12 for 1 h and 60 h.
- No T1 is reported, and its contribution to C^ZZ over 3 µs is not discussed.
- Whether DTWA runs for 3 nm flakes use periodic images in z, and how undriven spins enter, is not stated.
- Number of flakes per condition is not stated.
- Ref. [42] has a "[URL]" placeholder; Refs. [8] and [63] are duplicates; Ref. [41] lacks its volume (23, 1379); Ref. [60] is cited for disorder-induced cluster memory but treats clean integrable systems [C-005].
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Five references were read in full. Ref. [19] supports Eq. (1) only in part (narrower protocol and regime) [C-001]. Ref. [26] supports the disorder-winding method [C-002]. Ref. [12] supports the t^(−d/2) law and the anomalously slow relaxation of disordered dipolar ensembles; the paper's use of the law in a pre-asymptotic window is its own step [C-003]. Ref. [51] supports the densities attributed to it [C-004]. Ref. [60] does not support the sentence it is cited for [C-005]. All 74 references with identifiers have records matching the reference list, and none carries a notice. Refs. [25], [53], [61], [62] are mentioned in this review but were not opened (unverified, C-006 to C-009); no verdict rests on them.

## 7. Methods

Sample preparation and thickness are sound, but replication across flakes is not stated (Topic 1). The XY-8 fits use a single stretched exponential where the paper's own physics is a product of two decays, and fit details are missing (Topic 2). The density calibration is transparent and reproducible, but it has no uncertainty and no independent check (Topic 3). The nuclear model is a sound calculation, but no experiment tests it (Topic 4). The disorder-winding protocol and coefficient extraction are well designed, but the extracted correlators have no error bars (Topic 5). Separating transport from extrinsic decay is the weakest step (Topic 6). The DTWA reports convergence, but its boundary conditions for 2D runs are not stated (Topic 7). No data or code are available (Topic 8).

## 8. What would settle the open questions

1. Fit H2's XY-8 decay with the product of the measured nuclear decay and a free-β dipolar decay, with fit-window tests, and report β against the model's prediction; repeat on a second 3 nm high-fluence flake (M1).
2. Measure the disorder-winding spin-locking envelope on H2, add error bars to Fig. 3(c,d), and show C^ZZ/(C1·C2) for H2 and H3 against DTWA (M3, M4).
3. An independent density measurement (e.g. calibrated spin counting on the irradiated bulk crystals) with propagated uncertainty (M2).
4. The T2XY8 plateau against Rabi frequency, compared with the exact-diagonalisation prediction (M5).
5. Data and code deposition.

No Critical finding needs resolving.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: hyperfine-induced limit ~1 µs consistent with 850 ns | established |
| B-05: hyperfine coupling invalidates the saturation diagnostic | established in part |
| C-04: H2 stretch exponent 0.69 ± 0.06 | established |
| C-05: β = 0.69 shows a 2D ensemble governed by dipolar interactions | established in part |
| C-07: dipolar-interaction-dominated 2D spin dynamics (abstract) | established in part |
| D-01: ρ ≈ 68 ppm from DTWA calibration | established in part |
| E-04: local autocorrelations distinguish S^z transport from transverse decay | established in part |
| E-06: C^ZZ decays more slowly in H2 than H3 | established |
| E-07: transport substantially slower in 2D than 3D | established in part |
| F-01: V_B^− ensembles established as a new platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 3 nm flake by AFM | 1 | Supported | none | High |
| A-02 | Fluence sets density; exfoliation | 1 | Supported | none | High |
| A-03 | Single hyperfine manifold driven | 1 | Supported | none | High |
| B-01 | XY-8 saturation ~850 ns | 1 | Supported | none | High |
| B-02 | No DROID gain in dilute samples | 1 | Supported | none | High |
| B-03 | Mediated nuclear interactions dominate | 2 | Supported | none | Medium |
| B-04 | Hyperfine limit ~1 µs consistent with 850 ns | 2 | Supported | none | Medium |
| B-05 | Hyperfine coupling invalidates diagnostic | 2 | Partially Supported | Major | Medium |
| C-01 | Dense samples below nuclear limit | 2 | Supported | none | Medium |
| C-02 | Eq. (1), β = D/3 | 2 | Partially Supported | Major | Medium |
| C-03 | H3 near-exponential | 1 | Supported | none | High |
| C-04 | H2 β = 0.69 ± 0.06 | 2 | Supported | none | Medium |
| C-05 | 2D, dipolar-governed H2 | 2 | Partially Supported | Major | Medium |
| C-06 | M2 nuclear-limited, fewer neighbours | 2 | Partially Supported | Minor | Medium |
| C-07 | Dipolar-dominated 2D dynamics (abstract) | 2 | Partially Supported | Major | Medium |
| C-08 | 10 nm flake intermediate | 2 | Supported | none | Medium |
| D-01 | ρ ≈ 68 ppm | 2 | Partially Supported | Major | Medium |
| D-02 | Spacing ~5 nm | 1 | Partially Supported | Minor | Medium |
| D-03 | Sublinear density, other charge states | 2 | Partially Supported | Minor | Medium |
| D-04 | ODMR can overestimate density | 2 | Supported | none | Medium |
| D-05 | Nuclear noise key to discrepancy | 2 | Partially Supported | Minor | Medium |
| E-01 | Disorder winding isolates local correlators | 2 | Supported | none | Medium |
| E-02 | Dynamic disorder minor | 2 | Partially Supported | Major | High |
| E-03 | C^ZZ slower than C^XX in H3 | 1 | Supported | none | High |
| E-04 | Distinguishes S^z transport | 2 | Partially Supported | Major | Medium |
| E-05 | Consistent with spin diffusion | 2 | Unsupported | Minor | High |
| E-06 | C^ZZ slower in H2 than H3 | 2 | Supported | none | Medium |
| E-07 | Transport slower in 2D | 2 | Partially Supported | Major | Medium |
| E-08 | Consistent with t^(−d/2) | 2 | Unsupported | Minor | High |
| E-09 | Diffusive tails only at t ≳ 100 µs | 2 | Partially Supported | Minor | Medium |
| E-10 | Disorder-induced cluster memory | 1 | Supported | none | Medium |
| E-11 | Model agreement shows transport captured | 2 | Partially Supported | Major | Medium |
| F-01 | New platform | 2 | Partially Supported | Major | Medium |
| F-02 | Pulse engineering could relax density needs | 1 | Supported | none | Medium |
| F-03 | Interacting ensembles typically 3D | 1 | Supported | none | Medium |
| F-04 | Noise spectroscopy characterises dimension | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Davis et al., Nat. Phys. 19, 836 (2023) | full_text | confirmed |
| C-002 | Peng et al., Nat. Phys. 19, 1027 (2023) | full_text | confirmed |
| C-003 | Zu et al., Nature 597, 45 (2021) | full_text | confirmed |
| C-004 | Gong et al., Nat. Commun. 14, 3299 (2023) | full_text | confirmed |
| C-005 | Bulchandani et al., PRL 119, 220604 (2017) | full_text | confirmed |
| C-006 | Ivády et al., npj Comput. Mater. 6, 41 (2020) | metadata | unverified |
| C-007 | Martin et al., PRL 130, 210403 (2023) | metadata | unverified |
| C-008 | Nakamura et al., APL 129, 094002 (2026) | metadata | unverified |
| C-009 | Sadi et al., ACS Nano 20, 18219 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or code were available; values read from figures are approximate (rendered at 100-250 dpi).
- Four references mentioned were not opened (C-006 to C-009); no verdict rests on them. The other medium-priority references ([48], [52], [54]-[56], [58], [59], [64]-[66]) were record-checked only.
- The Ref. [26] full text was read from its arXiv version; the Nature page gave the abstract only.
- No sub-agents were available; all phases, including verification, were run by one agent (07_verification.md).
- The whole PDF (35 pages) was read as text, and the figure pages relied on (Figs. 1-3; SM Figs. 1, 2, 8, 12-17) were viewed as images.
